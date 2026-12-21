"""Kommandozeilen-Einstieg für dein lokales Modell."""

import argparse
import os

from model_client import ask_model
from prompts import SYSTEM_PROMPT


def main():
    parser = argparse.ArgumentParser(description="SkyOS Code Assistant")
    parser.add_argument("prompt", help="Deine Frage oder Programmieraufgabe")
    args = parser.parse_args()

    provider = os.getenv("SKYOS_MODEL_PROVIDER", "ollama").strip().lower()
    default_url = "http://127.0.0.1:1234" if provider in {"lmstudio", "lm-studio"} else "http://127.0.0.1:11434"
    endpoint = os.getenv("SKYOS_MODEL_URL", default_url)
    model = os.getenv("SKYOS_MODEL", "").strip()

    if not model:
        parser.error("Setze SKYOS_MODEL auf den Namen deines lokalen Modells.")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": args.prompt},
    ]
    api_token = os.getenv("LM_API_TOKEN") if provider in {"lmstudio", "lm-studio"} else None
    reply = ask_model(endpoint, model, messages, provider, api_token)
    print(reply)


if __name__ == "__main__":
    main()
