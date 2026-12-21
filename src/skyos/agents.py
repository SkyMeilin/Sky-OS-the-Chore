"""Rollen-Agenten fuer SkyOS (deterministische Basis-Implementierungen).

Planer-, Anwalts-, Validierungs- und Support-Agent folgen den Rollen aus der
Wissensdatenbank. Sie sind bewusst ohne externe Abhaengigkeiten und ohne
Netzwerkzugriffe umgesetzt.
"""
from __future__ import annotations

import re
from typing import Any

from skyos.security_agent import SecurityAgent

AGENT_ROLES: dict[str, str] = {
    "planer": "Anforderungen zerlegen und Ablaufplan mit Vor-/Nachbedingungen erstellen",
    "sicherheit": "Systemgrenzen pruefen, PII/Secrets filtern, Befehle blockieren",
    "anwalt": "Rechtmaessigkeit pruefen (EU AI Act, Health Claims, UWG, KI-Kennzeichnung)",
    "validierung": "Konsistenz-Score vergeben, Freigabe erst ab 85/100",
    "support": "Anwenderkommunikation im Du-Formular, Statusberichte und Ergebnisuebergabe",
}


class PlanerAgent:
    def plan(self, request: str, earliest_start: str = "10:00") -> dict[str, Any]:
        raw_steps = [part.strip() for part in re.split(r"[\n;,]+|\b(?:und dann|danach|dann)\b", request) if part.strip()]
        steps = [{"index": index, "step": step} for index, step in enumerate(raw_steps or [request.strip()], start=1)]
        return {
            "agent": "Planer-Agent",
            "request": request,
            "steps": steps,
            "earliest_start": earliest_start,
            "precondition": "Auftrag vollstaendig beschrieben",
            "postcondition": "Alle Schritte pruefbar abgeschlossen",
        }


class AnwaltsAgent:
    HEALTH_CLAIM_RE = re.compile(r"\b(?:heilt|heilung|garantiert gesund|verhindert krankheit)\b", re.IGNORECASE)

    def review(self, content: str) -> dict[str, Any]:
        issues: list[str] = []
        if self.HEALTH_CLAIM_RE.search(content) and "Disclaimer" not in content:
            issues.append("Health-Claim ohne Disclaimer (EU VO 1924/2006)")
        if re.search(r"\bKI\b|\bAI\b|KI-generiert", content) and "KI-Kennzeichnung" not in content:
            issues.append("KI-Kennzeichnungspflicht fehlt")
        if re.search(r"Impressum|Datenschutz", content, re.IGNORECASE) is None and "AGB" in content:
            issues.append("Rechtstexte (Impressum/Datenschutz) pruefen")
        return {"agent": "Anwalts-Agent", "ok": not issues, "issues": issues}


class ValidierungsAgent:
    threshold = 85

    def evaluate(self, score: int) -> dict[str, Any]:
        if not 0 <= score <= 100:
            raise ValueError("score muss zwischen 0 und 100 liegen")
        return {
            "agent": "Validierungs-Agent",
            "score": score,
            "released": score >= self.threshold,
            "status": "FREIGEGEBEN" if score >= self.threshold else "BLOCKIERT",
        }


class SupportAgent:
    def status_message(self, ticket_id: str, status: str, detail: str = "") -> str:
        text = f"Hallo, dein Ticket {ticket_id} hat den Status '{status}'."
        if detail:
            text += f" {detail}"
        return text


class SecurityAgentAdapter(SecurityAgent):
    """Alias fuer den Sicherheits-Agent (Rolle aus der Wissensdatenbank)."""


__all__ = [
    "AGENT_ROLES",
    "AnwaltsAgent",
    "PlanerAgent",
    "SecurityAgentAdapter",
    "SupportAgent",
    "ValidierungsAgent",
]
