"""Tests fuer den Six-Verb-Orchestrator."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos.orchestrator import (  # noqa: E402
    VERBS,
    HumanGateRequired,
    InvalidTransition,
    OrchestratorError,
    SixVerbOrchestrator,
)
from skyos.worm_ledger import read_entries  # noqa: E402


class OrchestratorTests(unittest.TestCase):
    def test_tuple_order(self) -> None:
        self.assertEqual(
            VERBS,
            ("SEARCH", "RESOLVE", "PREVIEW", "HUMAN-GATE", "EXECUTE", "VERIFY/RECOVER"),
        )

    def test_run_requires_human_gate(self) -> None:
        orchestrator = SixVerbOrchestrator()
        with self.assertRaises(HumanGateRequired):
            orchestrator.run("Deploy", approved=False)

    def test_run_with_approval_and_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "worm_ledger.jsonl"
            orchestrator = SixVerbOrchestrator(ledger_path=str(ledger))
            state = orchestrator.run(
                "Wissensdatenbank pruefen",
                approved=True,
                handlers={"EXECUTE": lambda _state: {"ok": True}, "VERIFY/RECOVER": lambda _state: "verifiziert"},
            )
            self.assertEqual(state.verb, "VERIFY/RECOVER")
            self.assertTrue(state.context["completed"])
            self.assertEqual(state.result, {"ok": True})
            entries = read_entries(ledger)
            self.assertEqual([entry["payload"]["verb"] for entry in entries], list(VERBS))
            self.assertEqual(entries[0]["payload"]["verb"], "SEARCH")

    def test_recovery_after_execute_failure(self) -> None:
        def failing(_state: dict) -> None:
            raise RuntimeError("kaputt")

        orchestrator = SixVerbOrchestrator()
        state = orchestrator.run(
            "Recovery",
            approved=True,
            handlers={"EXECUTE": failing, "VERIFY/RECOVER": lambda _state: "wiederhergestellt"},
        )
        self.assertTrue(state.context.get("recovered"))
        self.assertEqual(state.result, "wiederhergestellt")
        self.assertIn("kaputt", state.error or "")

    def test_invalid_transition_and_secret_gate(self) -> None:
        orchestrator = SixVerbOrchestrator()
        state = orchestrator.start("Test")
        with self.assertRaises(InvalidTransition):
            orchestrator.transition(state, "EXECUTE")
        with self.assertRaises(OrchestratorError):
            orchestrator.transition(state, "RESOLVE", {"note": "mail an test@example.com"})


if __name__ == "__main__":
    unittest.main()
