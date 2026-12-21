"""BOS/KRITIS-Abrollbehaelter nach DIN 14505 / DIN 30722-1.

Prueft die Spezifikation deterministisch und erzeugt ein ``complianceLog``.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class ContainerSpec:
    length_m: float = 6.90
    outer_width_m: float = 2.55
    container_width_m: float = 2.50
    height_m: float = 2.50
    hook_height_m: float = 1.57
    passage_height_m: float = 2.10
    gross_weight_kg: float = 14000.0
    empty_weight_kg: float = 5200.0
    usable_area_m2: float = 12.70
    gross_area_m2: float = 14.50
    command_area_m2: float = 7.40
    tech_area_m2: float = 3.20
    decon_area_m2: float = 2.10
    hf_shielding_db: float = 60.0
    power_kva: float = 20.0
    cbrn_overpressure: bool = True


@dataclass
class ComplianceLog:
    checks: list[dict[str, Any]] = field(default_factory=list)

    def add(self, name: str, passed: bool, detail: str, expected: str, actual: str) -> None:
        self.checks.append(
            {"check": name, "passed": bool(passed), "detail": detail, "expected": expected, "actual": actual}
        )

    @property
    def passed(self) -> bool:
        return bool(self.checks) and all(item["passed"] for item in self.checks)


def validate_container(spec: ContainerSpec | None = None) -> dict[str, Any]:
    spec = spec or ContainerSpec()
    log = ComplianceLog()
    total_area = spec.command_area_m2 + spec.tech_area_m2 + spec.decon_area_m2
    log.add(
        "nutzflaeche",
        abs(total_area - spec.usable_area_m2) <= 0.05,
        "Summe der Sub-Kompartimente muss der Gesamt-Nutzflaeche entsprechen",
        f"{spec.usable_area_m2:.2f} m2",
        f"{total_area:.2f} m2",
    )
    log.add("laenge", 0 < spec.length_m <= 6.90, "Laenge max. 6,90 m", "<= 6.90 m", f"{spec.length_m:.2f} m")
    log.add(
        "aussenbreite",
        0 < spec.outer_width_m <= 2.55 and 0 < spec.container_width_m <= 2.50,
        "Aussenbreite <= 2,55 m, Container <= 2,50 m",
        "<= 2.55 m / <= 2.50 m",
        f"{spec.outer_width_m:.2f} m / {spec.container_width_m:.2f} m",
    )
    log.add("hoehe", 0 < spec.height_m <= 2.50, "Hoehe max. 2,50 m", "<= 2.50 m", f"{spec.height_m:.2f} m")
    log.add(
        "hakenhoehe",
        abs(spec.hook_height_m - 1.57) <= 0.02,
        "Aufnahmebeschlag DIN 30722-1 Klasse 1 (Hakenhoehe 1,57 m)",
        "1.57 m",
        f"{spec.hook_height_m:.2f} m",
    )
    log.add(
        "durchgangshoehe",
        spec.passage_height_m >= 2.10,
        "Lichte Durchgangshoehe >= 2,10 m",
        ">= 2.10 m",
        f"{spec.passage_height_m:.2f} m",
    )
    log.add(
        "gewichte",
        0 < spec.empty_weight_kg < spec.gross_weight_kg <= 14000.0,
        "Leergewicht < Gesamtgewicht <= 14.000 kg",
        "<= 14000 kg",
        f"{spec.empty_weight_kg:.0f} kg / {spec.gross_weight_kg:.0f} kg",
    )
    log.add(
        "cbrn-ueberdruck",
        spec.cbrn_overpressure is True,
        "CBRN-Ueberdruckkapselung erforderlich",
        "aktiv",
        str(spec.cbrn_overpressure),
    )
    log.add(
        "hf-schirmdaempfung",
        spec.hf_shielding_db >= 60.0,
        "HF-Schirmdaempfung > 60 dB",
        ">= 60 dB",
        f"{spec.hf_shielding_db:.1f} dB",
    )
    log.add(
        "notstrom",
        spec.power_kva >= 20.0,
        "Notstromversorgung mind. 20 kVA Aggregat + LiFePO4",
        ">= 20 kVA",
        f"{spec.power_kva:.1f} kVA",
    )
    return {
        "compliant": log.passed,
        "spec": asdict(spec),
        "calculated_area_m2": round(total_area, 2),
        "complianceLog": log.checks,
    }


class BosContainerPlannerAgent:
    """Controller im PlannerAgent fuer BOS/KRITIS-Abrollbehaelter."""

    def validate(self, spec: ContainerSpec | None = None) -> dict[str, Any]:
        return validate_container(spec)


__all__ = ["BosContainerPlannerAgent", "ContainerSpec", "validate_container"]
