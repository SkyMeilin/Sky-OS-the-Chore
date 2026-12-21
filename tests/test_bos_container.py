"""Tests fuer BOS/KRITIS-Abrollbehaelter (DIN 14505 / DIN 30722-1)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos.bos_container import BosContainerPlannerAgent, ContainerSpec, validate_container  # noqa: E402


class BosContainerTests(unittest.TestCase):
    def test_default_spec_is_compliant(self) -> None:
        result = BosContainerPlannerAgent().validate()
        self.assertTrue(result["compliant"])
        self.assertEqual(result["calculated_area_m2"], 12.70)
        self.assertTrue(all(item["passed"] for item in result["complianceLog"]))
        checks = {item["check"] for item in result["complianceLog"]}
        self.assertTrue({"nutzflaeche", "hakenhoehe", "durchgangshoehe", "cbrn-ueberdruck"} <= checks)

    def test_violations_are_reported(self) -> None:
        spec = ContainerSpec(outer_width_m=2.60, hook_height_m=1.40, cbrn_overpressure=False, passage_height_m=2.00)
        result = validate_container(spec)
        self.assertFalse(result["compliant"])
        failed = {item["check"] for item in result["complianceLog"] if not item["passed"]}
        self.assertTrue({"aussenbreite", "hakenhoehe", "cbrn-ueberdruck", "durchgangshoehe"} <= failed)

    def test_area_sum_mismatch(self) -> None:
        result = validate_container(ContainerSpec(usable_area_m2=13.50))
        self.assertFalse(result["compliant"])
        area_check = next(item for item in result["complianceLog"] if item["check"] == "nutzflaeche")
        self.assertFalse(area_check["passed"])


if __name__ == "__main__":
    unittest.main()
