"""Versiegelt Dokumente im WORM-Ledger.

Die Wissensdatenbank enthaelt in Abschnitt 5 ihre eigene Asset-Hash- und
WORM-Block-Zeile. Damit das Versiegeln nicht zu einem Zirkelschluss wird,
wird der Dokument-Hash ueber die Datei mit maskierten Seal-Zeilen gebildet
(``Asset-Hash (SHA-256)`` und ``Aktueller WORM-Block``). Die Maskierung ist
stabil: Nach dem Eintragen der neuen Werte ergibt sich derselbe Hash.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from .worm_ledger import ROOT, append_event, ledger_path, verify_chain

DEFAULT_DOC = ROOT / "docs" / "ALLGEMEINE_WISSENSDATENBANK_PASCAL.md"
MASK = "<SEALED>"
ROW_RE = re.compile(
    r"^\| (Asset-Hash \(SHA-256\)|Aktueller WORM-Block) \| `([^`]*)` \|",
    re.MULTILINE,
)


def normalized_document_hash(text: str) -> str:
    """SHA-256 des Dokuments mit maskierten Seal-Zeilen."""
    masked = ROW_RE.sub(lambda match: f"| {match.group(1)} | `{MASK}` |", text)
    return hashlib.sha256(masked.encode("utf-8")).hexdigest()


def seal_file_path(ledger: str | Path | None = None) -> Path:
    return ledger_path(ledger).parent / "seal.json"


def seal_document(
    doc_path: str | Path | None = None,
    ledger: str | Path | None = None,
    actor: str = "seal",
) -> dict[str, Any]:
    """Versiegelt ``doc_path``: Ledger-Eintrag + Hash-Zeilen im Dokument."""
    doc = Path(doc_path) if doc_path is not None else DEFAULT_DOC
    raw = doc.read_bytes()
    text = raw.decode("utf-8")
    asset_hash = normalized_document_hash(text)

    try:
        relative_asset = doc.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        relative_asset = doc.as_posix()

    entry = append_event(
        "knowledge_base.sealed",
        {
            "asset": relative_asset,
            "asset_hash": asset_hash,
            "block": 5,
            "normalization": "section5 seal rows masked",
        },
        actor=actor,
        path=ledger,
    )

    def _replace(match: re.Match[str]) -> str:
        row = match.group(1)
        value = asset_hash if row.startswith("Asset-Hash") else entry["hash"]
        return f"| {row} | `{value}` |"

    updated = ROW_RE.sub(_replace, text)
    doc.write_bytes(updated.encode("utf-8"))

    seal = {
        "asset": relative_asset,
        "asset_hash": asset_hash,
        "worm_block": entry["hash"],
        "seq": entry["seq"],
        "timestamp": entry["timestamp"],
        "ledger": str(ledger_path(ledger)),
    }
    seal_path = seal_file_path(ledger)
    seal_path.parent.mkdir(parents=True, exist_ok=True)
    seal_path.write_text(json.dumps(seal, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return seal


def verify_seal(doc_path: str | Path | None = None, ledger: str | Path | None = None) -> dict[str, Any]:
    """Prueft Seal-Datei, Ledger-Kette und Dokument-Hash."""
    doc = Path(doc_path) if doc_path is not None else DEFAULT_DOC
    seal_path = seal_file_path(ledger)
    chain = verify_chain(ledger)
    if not chain["valid"]:
        return {"valid": False, "reason": "Ledger-Kette ungueltig: " + str(chain["reason"]), "chain": chain}
    if not seal_path.exists():
        return {"valid": False, "reason": "seal.json fehlt", "chain": chain}
    try:
        seal = json.loads(seal_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return {"valid": False, "reason": f"seal.json unlesbar: {error}", "chain": chain}

    text = doc.read_text(encoding="utf-8")
    current_hash = normalized_document_hash(text)
    if current_hash != seal.get("asset_hash"):
        return {
            "valid": False,
            "reason": "Dokument-Hash stimmt nicht mit seal.json ueberein",
            "expected": seal.get("asset_hash"),
            "actual": current_hash,
            "chain": chain,
        }
    if seal.get("worm_block") != chain.get("tip_hash"):
        return {
            "valid": False,
            "reason": "WORM-Block stimmt nicht mit Ledger-Spitze ueberein",
            "expected": seal.get("worm_block"),
            "actual": chain.get("tip_hash"),
            "chain": chain,
        }
    rows = {m.group(1): m.group(2) for m in ROW_RE.finditer(text)}
    if rows.get("Asset-Hash (SHA-256)") not in (current_hash, seal.get("asset_hash")):
        return {"valid": False, "reason": "Asset-Hash-Zeile im Dokument veraltet", "chain": chain}
    if rows.get("Aktueller WORM-Block") != seal.get("worm_block"):
        return {"valid": False, "reason": "WORM-Block-Zeile im Dokument veraltet", "chain": chain}
    return {"valid": True, "reason": "", "asset_hash": current_hash, "worm_block": seal.get("worm_block"), "chain": chain}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="SkyOS Wissensdatenbank versiegeln/pruefen")
    parser.add_argument("action", choices=["seal", "verify"])
    parser.add_argument("--doc", default=str(DEFAULT_DOC))
    parser.add_argument("--ledger", default=None)
    args = parser.parse_args()
    if args.action == "seal":
        result = seal_document(args.doc, args.ledger)
    else:
        result = verify_seal(args.doc, args.ledger)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    raise SystemExit(0 if (args.action == "seal" or result.get("valid")) else 1)
