"""Tests fuer die Rollen-Agenten."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos.agents import AGENT_ROLES, AnwaltsAgent, PlanerAgent, SupportAgent, ValidierungsAgent  # noqa: E402


class AgentTests(unittest.TestCase):
    def test_planer_decomposes_request(self) -> None:
        plan = PlanerAgent().plan("Backup pruefen; Wissensdatenbank versiegeln", earliest_start="10:00")
        self.assertEqual(len(plan["steps"]), 2)
        self.assertEqual(plan["earliest_start"], "10:00")
        self.assertEqual(plan["precondition"], "Auftrag vollstaendig beschrieben")

    def test_anwalts_agent_flags_health_claim(self) -> None:
        review = AnwaltsAgent().review("Dieses Mittel heilt jede Krankheit.")
        self.assertFalse(review["ok"])
        self.assertTrue(any("Disclaimer" in issue for issue in review["issues"]))
        clean = AnwaltsAgent().review("Sachlicher Bericht mit Disclaimer und KI-Kennzeichnung.")
        self.assertTrue(clean["ok"])

    def test_validierungs_agent_threshold(self) -> None:
        agent = ValidierungsAgent()
        self.assertTrue(agent.evaluate(85)["released"])
        self.assertFalse(agent.evaluate(84)["released"])
        with self.assertRaises(ValueError):
            agent.evaluate(101)

    def test_support_agent_uses_du_form(self) -> None:
        text = SupportAgent().status_message("T-1", "in Bearbeitung", "Wir melden uns morgen.")
        self.assertIn("dein Ticket", text)
        self.assertNotIn("Ihr Ticket", text)

    def test_all_roles_documented(self) -> None:
        self.assertEqual(set(AGENT_ROLES), {"planer", "sicherheit", "anwalt", "validierung", "support"})


if __name__ == "__main__":
    unittest.main()
