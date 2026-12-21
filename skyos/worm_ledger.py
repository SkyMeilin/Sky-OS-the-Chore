"""WORM-Ledger: append-only Audit-Log mit SHA-256-Hash-Kette.

Jeder Eintrag wird als JSON-Zeile an ``worm_ledger.jsonl`` angehaengt und
enthaelt den Hash des Vorgaengers. Nachtraegliche Aenderungen, geloeschte
Eintraege oder eine unterbrochene Sequenz werden von :func:`verify_chain`
erkannt.

Grenze: Das ist WORM auf Anwendungsebene (append-only Schreibpfad +
Hash-Kette). Unveraenderlicher Speicher braucht zusaetzlich Storage-
Immutability (Object Lock / WORM-Dateisystem).

Default-Pfad: ``data/L4_organized/worm_ledger.jsonl`` (uebersteuerbar mit
``WORM_LEDGER_PATH``).
"""
from __future__ import annotations

import hashlib
import json
import os
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LEDGER_PATH = ROOT / "data" / "L4_organized" / "worm_ledger.jsonl"
GENESIS_HASH = "0" * 64

_LOCK = threading.Lock()


def ledger_path(path: str | Path | None = None) -> Path:
    """Aktiver Ledger-Pfad; Argument schlaegt ``WORM_LEDGER_PATH``."""
    if path is not None:
        return Path(path)
    raw = os.getenv("WORM_LEDGER_PATH", "").strip()
    return Path(raw) if raw else DEFAULT_LEDGER_PATH


def canonical(entry: dict[str, Any]) -> bytes:
    """Kanonische JSON-Darstellung (sortierte Schluessel, kompakt, UTF-8)."""
    return json.dumps(entry, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def entry_hash(entry: dict[str, Any]) -> str:
    """SHA-256 ueber den Eintrag ohne sein eigenes ``hash``-Feld."""
    content = {key: value for key, value in entry.items() if key != "hash"}
    return hashlib.sha256(canonical(content)).hexdigest()


def _parse_lines(path: Path) -> list[str]:
    if not path.exists():
        return []
    return [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def read_entries(path: str | Path | None = None, limit: int | None = None) -> list[dict[str, Any]]:
    """Liest alle Eintraege (optional nur die letzten ``limit``)."""
    entries: list[dict[str, Any]] = []
    for index, line in enumerate(_parse_lines(ledger_path(path)), start=1):
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            entries.append({"seq": index, "event_type": "<unlesbar>", "hash": "", "raw": line[:120]})
            continue
        if isinstance(value, dict):
            entries.append(value)
        else:
            entries.append({"seq": index, "event_type": "<ungueltig>", "hash": "", "raw": line[:120]})
    return entries[-limit:] if limit else entries


def append_event(
    event_type: str,
    payload: dict[str, Any] | None = None,
    actor: str = "system",
    path: str | Path | None = None,
) -> dict[str, Any]:
    """Haengt genau einen Eintrag an das Ledger an und gibt ihn zurueck."""
    if not event_type or not isinstance(event_type, str):
        raise ValueError("event_type muss ein nicht-leerer String sein")
    target = ledger_path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with _LOCK:
        entries = [entry for entry in read_entries(target) if entry.get("hash")]
        previous_hash = entries[-1]["hash"] if entries else GENESIS_HASH
        entry: dict[str, Any] = {
            "seq": entries[-1]["seq"] + 1 if entries else 1,
            "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event_type": event_type,
            "actor": actor,
            "payload": payload or {},
            "prev_hash": previous_hash,
        }
        entry["hash"] = entry_hash(entry)
        with target.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
    return entry


def verify_chain(path: str | Path | None = None) -> dict[str, Any]:
    """Prueft Sequenz, Vorgaenger-Hash und Inhalt jedes Eintrags."""
    lines = _parse_lines(ledger_path(path))
    entries: list[dict[str, Any]] = []
    for index, line in enumerate(lines, start=1):
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            return {
                "valid": False,
                "entries": len(lines),
                "first_invalid_seq": index,
                "reason": "Eintrag ist kein gueltiges JSON",
                "anchor": None,
                "tip_hash": None,
            }
        if not isinstance(value, dict):
            return {
                "valid": False,
                "entries": len(lines),
                "first_invalid_seq": index,
                "reason": "Eintrag ist kein JSON-Objekt",
                "anchor": None,
                "tip_hash": None,
            }
        entries.append(value)

    previous: str | None = None
    anchor: str | None = None
    for expected_seq, entry in enumerate(entries, start=1):
        if entry.get("seq") != expected_seq:
            return {
                "valid": False,
                "entries": len(entries),
                "first_invalid_seq": expected_seq,
                "reason": "Sequenz unterbrochen oder Eintrag entfernt",
                "anchor": anchor,
                "tip_hash": previous,
            }
        prev_hash = entry.get("prev_hash")
        if previous is None:
            anchor = prev_hash if isinstance(prev_hash, str) else None
            if not isinstance(prev_hash, str) or len(prev_hash) != 64:
                return {
                    "valid": False,
                    "entries": len(entries),
                    "first_invalid_seq": expected_seq,
                    "reason": "Start-Anker fehlt oder ist kein 64-stelliger Hex-Hash",
                    "anchor": anchor,
                    "tip_hash": previous,
                }
        elif prev_hash != previous:
            return {
                "valid": False,
                "entries": len(entries),
                "first_invalid_seq": expected_seq,
                "reason": "Vorgaenger-Hash stimmt nicht",
                "anchor": anchor,
                "tip_hash": previous,
            }
        if entry.get("hash") != entry_hash(entry):
            return {
                "valid": False,
                "entries": len(entries),
                "first_invalid_seq": expected_seq,
                "reason": "Eintrag wurde nachtraeglich veraendert",
                "anchor": anchor,
                "tip_hash": previous,
            }
        previous = entry["hash"]

    return {
        "valid": True,
        "entries": len(entries),
        "first_invalid_seq": None,
        "reason": "",
        "anchor": anchor,
        "tip_hash": previous,
    }


__all__ = [
    "DEFAULT_LEDGER_PATH",
    "GENESIS_HASH",
    "append_event",
    "canonical",
    "entry_hash",
    "ledger_path",
    "read_entries",
    "verify_chain",
]
