"""Einfache Anruf-Hooks fuer interne API-Aufrufe.

Jeder Aufruf laeuft ueber `call()`: vorher die Hook-Kette, nachher
Ergebnis oder Fehler protokolliert. Hooks dufen einen Aufruf
blockieren, indem sie einen `Blocked` werfen.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

Hook = Callable[["ApiCall"], None]


class Blocked(Exception):
    """Von einem Hook geworfen, um den Aufruf zu stoppen."""


@dataclass
class ApiCall:
    """Ein einzelner, geplanter API-Aufruf."""

    name: str
    payload: dict[str, Any] = field(default_factory=dict)
    blocked_by: str = ""

    def as_dict(self) -> dict[str, Any]:
        """Aufruf als JSON-faehiges Dict."""
        return {"name": self.name, "payload": self.payload, "blocked_by": self.blocked_by}


def audit_hook(call: ApiCall) -> None:
    """Hook: protokolliert jeden Aufruf im Klartext (ohne Secrets)."""
    print(f"[audit] {call.name} payload_keys={sorted(call.payload)}")


def deny_list_hook(names: frozenset[str]) -> Hook:
    """Factory fuer einen Hook, der bestimmte Aufrufe blockiert."""

    def hook(call: ApiCall) -> None:
        if call.name in names:
            call.blocked_by = "deny_list"
            raise Blocked(f"Aufruf '{call.name}' ist gesperrt")

    return hook


class ApiClient:
    """Client mit Hook-Kette vor jedem Aufruf."""

    def __init__(self, hooks: list[Hook] | None = None) -> None:
        self.hooks: list[Hook] = list(hooks or [])
        self.log: list[dict[str, Any]] = []

    def call(self, name: str, payload: dict[str, Any] | None = None) -> ApiCall:
        """Hooks ausfuehren und den Aufruf protokollieren."""
        call = ApiCall(name=name, payload=dict(payload or {}))
        for hook in self.hooks:
            hook(call)
        self.log.append(call.as_dict())
        return call
