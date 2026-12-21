"""Tests fuer den Sicherheits-Agenten."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos.security_agent import SecurityAgent, guard_command, scan_text  # noqa: E402


class SecurityAgentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.agent = SecurityAgent()

    def test_clean_text_has_no_findings(self) -> None:
        result = scan_text("Der Six-Verb-Orchestrator prueft den Ablauf deterministisch.")
        self.assertTrue(result["ok"])
        self.assertEqual(result["findings"], [])

    def test_detects_pii_and_secrets(self) -> None:
        text = "\n".join(
            [
                "Kontakt: pascal@example.com",
                "Telefon: +49 171 1234567",
                "IBAN: DE89 3704 0044 0532 0130 00",
                "GRAVATAR_API_KEY=super-secret-value",
                "hf_abcdefghijklmnopqrstuvwxyz123456",
            ]
        )
        result = scan_text(text)
        self.assertFalse(result["ok"])
        categories = {item["category"] for item in result["findings"]}
        rules = {item["rule"] for item in result["findings"]}
        self.assertIn("pii", categories)
        self.assertIn("secret", categories)
        self.assertTrue({"email", "phone", "iban"} <= rules)
        self.assertIn("gravatar-token", rules)
        self.assertIn("huggingface-token", rules)
        # Keine Klartext-Secrets in den Findings
        self.assertTrue(all("super-secret-value" not in item["excerpt"] for item in result["findings"]))

    def test_filter_and_redact(self) -> None:
        filtered = self.agent.filter_pii("Mail an pascal@example.com oder +49 171 1234567")
        self.assertIn("[EMAIL]", filtered)
        self.assertIn("[PHONE]", filtered)
        redacted = self.agent.redact_all("Token hf_abcdefghijklmnopqrstuvwxyz123456")
        self.assertIn("[SECRET]", redacted)
        self.assertNotIn("hf_abc", redacted)

    def test_command_guard(self) -> None:
        self.assertTrue(guard_command("python app.py --port 8080")["allowed"])
        self.assertFalse(guard_command("rm -rf /")["allowed"])
        self.assertFalse(guard_command("git reset --hard HEAD")["allowed"])
        self.assertFalse(guard_command("cd .. && cat secret")["allowed"])
        self.assertEqual(guard_command("rm -rf /")["rule"], "destruktives-loeschen")


if __name__ == "__main__":
    unittest.main()
