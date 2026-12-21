"""Client fuer lokale Ollama- und LM-Studio-Chat-APIs."""

import json
from urllib.request import Request, urlopen


def ask_model(
    endpoint: str,
    model: str,
    messages: list[dict[str, str]],
    provider: str = "ollama",
    api_token: str | None = None,
) -> str:
    """Sendet Chat-Nachrichten an Ollama oder den OpenAI-kompatiblen LM-Server."""
    provider = provider.strip().lower()
    if provider == "ollama":
        path = "/api/chat"
    elif provider in {"lmstudio", "lm-studio"}:
        path = "/v1/chat/completions"
    else:
        raise ValueError("provider muss 'ollama' oder 'lmstudio' sein")

    payload: dict[str, object] = {"model": model, "messages": messages, "stream": False}
    headers = {"Content-Type": "application/json"}
    if api_token:
        headers["Authorization"] = f"Bearer {api_token}"
    request = Request(
        endpoint.rstrip("/") + path,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urlopen(request, timeout=120) as response:
        result = json.load(response)
    if provider == "ollama":
        return result["message"]["content"]
    return result["choices"][0]["message"]["content"]
