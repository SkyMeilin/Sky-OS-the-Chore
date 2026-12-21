#!/usr/bin/env python3
"""Prueft alle SkyOS-Kernbausteine in einem Lauf (ohne externe Abhaengigkeiten)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from app import component_status, status_payload  # noqa: E402
from skyos.progress_tracker import ProgressTracker  # noqa: E402
from skyos.seal import verify_seal  # noqa: E402
from skyos.worm_ledger import verify_chain  # noqa: E402
from skyos_agent_bridge import run_self_test  # noqa: E402


def main() -> int:
    failures: list[str] = []

    chain = verify_chain()
    if not chain["valid"]:
        failures.append("WORM-Ledger ungueltig: " + str(chain["reason"]))
    print(f"WORM-Ledger: {'OK' if chain['valid'] else 'FEHLER'} ({chain['entries']} Eintraege)")

    seal = verify_seal()
    if not seal["valid"]:
        failures.append("Siegel ungueltig: " + str(seal["reason"]))
    print(f"Dokument-Siegel: {'OK' if seal['valid'] else 'FEHLER'}")

    progress = ProgressTracker().summary()
    if progress["count"] != 12:
        failures.append(f"Progress-Tracker: {progress['count']}/12 Karten")
    print(f"Progress-Tracker: {progress['count']}/12 Karten, Durchschnitt {progress['average_percent']}%")

    components = component_status()
    missing = [item["name"] for item in components if not item["present"]]
    if missing:
        failures.append("Fehlende Komponenten: " + ", ".join(missing))
    print(f"Komponenten: {len(components) - len(missing)}/{len(components)} vorhanden")

    bridge_ok, bridge_lines = run_self_test()
    if not bridge_ok:
        failures.append("Agent-Bridge Self-Test fehlgeschlagen")
    print("Agent-Bridge: " + ("OK" if bridge_ok else "FEHLER"))

    completed = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    if completed.returncode != 0:
        failures.append("Unittests fehlgeschlagen:\n" + completed.stderr[-2000:])
    print("Unittests: " + ("OK" if completed.returncode == 0 else "FEHLER"))

    health = status_payload()
    if health["status"] != "ok":
        failures.append("Status nicht ok")
    print(json.dumps({"status": health["status"], "seal": health["seal"]["valid"]}, ensure_ascii=False))

    if failures:
        print("\nFEHLER:")
        for failure in failures:
            print(" - " + failure)
        return 1
    print("\nALLE PRUEFUNGEN OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
