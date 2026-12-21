"""WORM-Ledger-Tests (auch direkt ausfuehrbar: python tests/test_worm_ledger.py)."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos.seal import verify_seal  # noqa: E402
from skyos.worm_ledger import append_event, read_entries, verify_chain  # noqa: E402


class WormLedgerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "worm_ledger.jsonl"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_append_and_verify_chain(self) -> None:
        first = append_event("test.started", {"n": 1}, actor="tester", path=self.path)
        second = append_event("test.finished", {"n": 2}, actor="tester", path=self.path)
        self.assertEqual(first["seq"], 1)
        self.assertEqual(second["seq"], 2)
        self.assertEqual(second["prev_hash"], first["hash"])
        self.assertEqual(first["prev_hash"], "0" * 64)

        result = verify_chain(self.path)
        self.assertTrue(result["valid"], result)
        self.assertEqual(result["entries"], 2)
        self.assertEqual(result["tip_hash"], second["hash"])
        self.assertEqual(len(read_entries(self.path)), 2)

    def test_tampering_is_detected(self) -> None:
        append_event("test.one", {"value": "original"}, path=self.path)
        append_event("test.two", {}, path=self.path)
        lines = self.path.read_text(encoding="utf-8").splitlines()
        entry = json.loads(lines[0])
        entry["payload"]["value"] = "manipuliert"
        lines[0] = json.dumps(entry, ensure_ascii=False)
        self.path.write_text("\n".join(lines) + "\n", encoding="utf-8")

        result = verify_chain(self.path)
        self.assertFalse(result["valid"])
        self.assertEqual(result["first_invalid_seq"], 1)
        self.assertIn("veraendert", result["reason"])

    def test_removed_entry_is_detected(self) -> None:
        append_event("test.one", {}, path=self.path)
        append_event("test.two", {}, path=self.path)
        lines = self.path.read_text(encoding="utf-8").splitlines()
        self.path.write_text(lines[1] + "\n", encoding="utf-8")

        result = verify_chain(self.path)
        self.assertFalse(result["valid"])
        self.assertEqual(result["first_invalid_seq"], 1)
        self.assertIn("Sequenz", result["reason"])

    def test_repository_ledger_and_seal_are_valid(self) -> None:
        result = verify_chain()
        self.assertTrue(result["valid"], result)
        self.assertGreaterEqual(result["entries"], 2)
        seal = verify_seal()
        self.assertTrue(seal["valid"], seal)


if __name__ == "__main__":
    unittest.main()
