"""Pruefung, ob ein Bridge-Aufruf die Airgap verletzt.

Regel: Kein Prozess im gesperrten Netz darf Verbindungen nach
aussen oeffnen. Jeder Bruecken-Aufruf wird gegen die Allowlist
geprueft und als Verletzung protokolliert, falls er nicht erlaubt ist.
"""
from __future__ import annotations

from dataclasses import dataclass, field

# Erlaubte Ziele (Host:Port). Alles andere ist eine Verletzung.
DEFAULT_ALLOWLIST: frozenset[str] = frozenset({"127.0.0.1:11434", "localhost:11434"})


@dataclass(frozen=True)
class Violation:
    """Ein einzelner Airgap-Verstoß."""

    target: str
    reason: str
    allowed: bool = False

    def as_dict(self) -> dict[str, str | bool]:
        """Verstoß als JSON-faehiges Dict."""
        return {"target": self.target, "reason": self.reason, "allowed": self.allowed}


@dataclass
class AirgapChecker:
    """Prueft Bruecken-Ziele gegen eine Allowlist."""

    allowlist: frozenset[str] = field(default_factory=lambda: DEFAULT_ALLOWLIST)
    violations: list[Violation] = field(default_factory=list)

    def check(self, target: str) -> Violation:
        """Ziel pruefen und Ergebnis merken."""
        allowed = target in self.allowlist
        violation = Violation(
            target=target,
            reason="erlaubtes Ziel" if allowed else "Ziel nicht in der Allowlist",
            allowed=allowed,
        )
        if not allowed:
            self.violations.append(violation)
        return violation

    def report(self) -> list[dict[str, str | bool]]:
        """Alle bisher gefundenen Verletzungen als Liste."""
        return [item.as_dict() for item in self.violations]


def is_violation(target: str, allowlist: frozenset[str] = DEFAULT_ALLOWLIST) -> bool:
    """True, wenn das Ziel die Airgap verletzt."""
    return target not in allowlist
