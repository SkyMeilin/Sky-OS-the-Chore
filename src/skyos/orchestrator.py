"""Six-Verb-Orchestrator: deterministische State Machine.

Verben: SEARCH -> RESOLVE -> PREVIEW -> HUMAN-GATE -> EXECUTE -> VERIFY/RECOVER

Formel: ``State_{t+1} = T(State_t, Verb, Context)``

Die Maschine erzwingt Reihenfolge, Human-in-the-Loop-Freigabe und den
Security-Gate (PII/Secrets). Optional werden alle Uebergaenge in das
WORM-Ledger geschrieben (nur wenn ``ledger_path`` explizit gesetzt ist).
"""
from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable

from skyos.security_agent import SecurityAgent
from skyos.worm_ledger import append_event

VERBS: tuple[str, ...] = (
    "SEARCH",
    "RESOLVE",
    "PREVIEW",
    "HUMAN-GATE",
    "EXECUTE",
    "VERIFY/RECOVER",
)

Handler = Callable[[dict[str, Any]], Any]


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@dataclass
class State:
    run_id: str
    task: str
    verb: str
    context: dict[str, Any] = field(default_factory=dict)
    history: list[dict[str, Any]] = field(default_factory=list)
    result: Any = None
    error: str | None = None
    created_at: str = field(default_factory=now_iso)

    def as_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "task": self.task,
            "verb": self.verb,
            "context": self.context,
            "history": self.history,
            "result": self.result,
            "error": self.error,
            "created_at": self.created_at,
        }


class OrchestratorError(RuntimeError):
    """Basis fuer State-Machine-Fehler."""


class InvalidTransition(OrchestratorError):
    """Verb passt nicht zur aktuellen Position der State Machine."""


class HumanGateRequired(OrchestratorError):
    """EXECUTE ohne HUMAN-GATE-Freigabe versucht."""


class SixVerbOrchestrator:
    def __init__(
        self,
        ledger_path: str | None = None,
        actor: str = "system-orchestrator",
        security: SecurityAgent | None = None,
    ) -> None:
        self.ledger_path = ledger_path
        self.actor = actor
        self.security = security or SecurityAgent()
        self._index = {verb: position for position, verb in enumerate(VERBS)}

    def start(self, task: str, context: dict[str, Any] | None = None) -> State:
        state = State(run_id=uuid.uuid4().hex[:12], task=task, verb="SEARCH", context=dict(context or {}))
        self._log(state, "SEARCH", {"task": task})
        return state

    def _log(self, state: State, verb: str, payload: dict[str, Any]) -> None:
        if not self.ledger_path:
            return
        append_event(
            "orchestrator.transition",
            {"run_id": state.run_id, "verb": verb, **payload},
            actor=self.actor,
            path=self.ledger_path,
        )

    def transition(
        self,
        state: State,
        verb: str,
        context: dict[str, Any] | None = None,
        approved: bool = False,
    ) -> State:
        """Wendet die Uebergangsfunktion T(State, Verb, Context) an."""
        if verb not in self._index:
            raise InvalidTransition(f"unbekanntes Verb: {verb}")
        expected_index = self._index.get(state.verb, -1) + 1
        if expected_index >= len(VERBS):
            raise InvalidTransition("Ablauf ist bereits abgeschlossen")
        expected = VERBS[expected_index]
        if verb != expected:
            raise InvalidTransition(f"erwartet {expected}, erhalten {verb}")
        if verb == "HUMAN-GATE" and approved:
            context = {**(context or {}), "human_approved": True}

        merged = dict(state.context)
        if context:
            merged.update(context)
            serialized = json.dumps(context, ensure_ascii=False, default=str)
            if self.security.scan_text(serialized):
                raise OrchestratorError("Security-Gate: PII oder Secret in Context erkannt")
        if verb == "EXECUTE" and not state.context.get("human_approved"):
            raise HumanGateRequired("EXECUTE erfordert abgeschlossenes HUMAN-GATE mit Freigabe")

        state.context = merged
        state.verb = verb
        state.history.append({"verb": verb, "timestamp": now_iso(), "approved": bool(approved or merged.get("human_approved"))})
        self._log(state, verb, {"approved": bool(approved), "context_keys": sorted((context or {}).keys())})
        return state

    def run(
        self,
        task: str,
        context: dict[str, Any] | None = None,
        handlers: dict[str, Handler] | None = None,
        approved: bool = False,
    ) -> State:
        """Fuehrt alle sechs Verben deterministisch aus."""
        handlers = handlers or {}
        state = self.start(task, context)

        for verb in VERBS[1:]:
            if verb == "HUMAN-GATE":
                state = self.transition(state, verb, approved=approved)
            elif verb == "EXECUTE":
                if not state.context.get("human_approved"):
                    raise HumanGateRequired("EXECUTE erfordert HUMAN-GATE-Freigabe")
                state = self.transition(state, verb)
            else:
                state = self.transition(state, verb)

            handler = handlers.get(verb)
            if handler is None:
                continue
            try:
                outcome = handler(state.as_dict())
                if verb == "EXECUTE":
                    state.result = outcome
                elif verb == "VERIFY/RECOVER":
                    if state.result is None:
                        state.result = outcome
                    state.context["verify"] = outcome
                else:
                    state.context[verb.lower()] = outcome
            except Exception as error:  # noqa: BLE001 - Recovery-Pfad
                state.error = f"{type(error).__name__}: {error}"
                if verb == "EXECUTE":
                    recovery = handlers.get("VERIFY/RECOVER")
                    state = self.transition(state, "VERIFY/RECOVER", {"recovered_from": state.error})
                    state.context["recovered"] = True
                    if recovery is not None:
                        try:
                            state.result = recovery(state.as_dict())
                        except Exception as recovery_error:  # noqa: BLE001
                            state.error = f"{state.error}; recovery: {recovery_error}"
                    return state
                raise
        state.context["completed"] = True
        return state


__all__ = [
    "HumanGateRequired",
    "InvalidTransition",
    "OrchestratorError",
    "SixVerbOrchestrator",
    "State",
    "VERBS",
]
