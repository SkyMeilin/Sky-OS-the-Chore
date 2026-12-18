"""Kleiner Ollama-Client für Python, nur mit Standardbibliothek."""

import json
from urllib.request import Request, urlopen


def ask_model(endpoint: str, model: str, messages: list[dict[str, str]]) -> str:
    payload: dict[str, object] = {"model": model, "messages": messages, "stream": False}
    request = Request(
        endpoint.rstrip("/") + "/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=120) as response:
        return json.load(response)["message"]["content"]
