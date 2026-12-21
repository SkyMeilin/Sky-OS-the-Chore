"""Tests fuer das 4-Stufen-Laborprinzip."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos.labor_prinzip import LAB_ROLES, FourStageLab  # noqa: E402


class LaborPrinzipTests(unittest.TestCase):
    def test_four_roles_in_fixed_order(self) -> None:
        self.assertEqual(len(LAB_ROLES), 4)
        self.assertIn("Ombudsstelle", LAB_ROLES[-1])

    def test_clean_asset_is_certified(self) -> None:
        result = FourStageLab().evaluate("docs/beispiel.md", "# Beispiel\n\nVollstaendiger Inhalt.\n")
        certificate = result["certificate"]
        self.assertEqual(certificate["score"], 100)
        self.assertEqual(certificate["status"], "ZERTIFIZIERT")
        self.assertTrue(result["release"])
        self.assertEqual(len(certificate["stages"]), 4)
        self.assertEqual(len(certificate["sha256"]), 64)

    def test_placeholders_lower_score_and_review_blocks(self) -> None:
        result = FourStageLab().evaluate("docs/entwurf.md", "# Entwurf\nTODO: fehlt noch\n")
        certificate = result["certificate"]
        self.assertLess(certificate["score"], 100)
        self.assertTrue(any("Platzhalter" in issue for issue in certificate["issues"]))
        review = certificate["stages"][2]
        self.assertFalse(review["passed"])

    def test_low_score_is_rejected(self) -> None:
        result = FourStageLab().evaluate("docs/konzept.md", "Inhalt", score=48)
        self.assertEqual(result["certificate"]["status"], "ABGELEHNT")
        self.assertFalse(result["release"])

    def test_threshold_85(self) -> None:
        lab = FourStageLab()
        self.assertEqual(lab.evaluate("a", "Inhalt", score=85)["certificate"]["status"], "ZERTIFIZIERT")
        self.assertEqual(lab.evaluate("b", "Inhalt", score=84)["certificate"]["status"], "BEDINGT_VERKEHRSFAEHIG")


if __name__ == "__main__":
    unittest.main()
