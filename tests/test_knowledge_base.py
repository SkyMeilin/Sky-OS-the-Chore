"""Konsistenztest fuer die Wissensdatenbank und die versiegelten Artefakte."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

DOC = ROOT / "docs" / "ALLGEMEINE_WISSENSDATENBANK_PASCAL.md"


class KnowledgeBaseTests(unittest.TestCase):
    def setUp(self) -> None:
        self.text = DOC.read_text(encoding="utf-8")

    def test_required_sections_and_entities_present(self) -> None:
        for needle in (
            "Six-Verb-Protokoll",
            "Dreischichten-Architektur",
            "BosContainerPlannerAgent",
            "DIN 14505",
            "AUD-2026-SKY-001",
            "AUD-2026-SKY-10F",
            "AUD-2026-FNG-006",
            "4-Stufen-Laborprinzip",
            "GRAVATAR_API_KEY",
            "data/L4_organized/worm_ledger.jsonl",
            "progress_tracker.py",
            "Quellenverzeichnis [1]–[38]",
        ):
            self.assertIn(needle, self.text, f"fehlt in Wissensdatenbank: {needle}")

    def test_sources_complete(self) -> None:
        for number in range(1, 39):
            self.assertIn(f"| [{number}] |", self.text)

    def test_referenced_core_files_exist(self) -> None:
        for relative in (
            "skyos/worm_ledger.py",
            "skyos/seal.py",
            "skyos/orchestrator.py",
            "skyos/bos_container.py",
            "skyos/labor_prinzip.py",
            "progress_tracker.py",
            "skyos/security_agent.py",
            "app.py",
            "skyos_agent_bridge.py",
            "data/L4_organized/worm_ledger.jsonl",
            "data/L4_organized/progress_tracker.db",
        ):
            path = ROOT / relative
            self.assertTrue(path.exists(), f"fehlt: {relative}")
            self.assertGreater(path.stat().st_size, 0, f"leer: {relative}")


if __name__ == "__main__":
    unittest.main()
