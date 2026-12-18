"""Kommandozeilen-Einstieg für dein lokales Modell."""

import argparse
import os

from model_client import ask_model
from prompts import SYSTEM_PROMPT


def main():
    parser = argparse.ArgumentParser(description="SkyOS Code Assistant")
    parser.add_argument("prompt", help="Deine Frage oder Programmieraufgabe")
    args = parser.parse_args()

    endpoint = os.getenv("SKYOS_MODEL_URL", "http://127.0.0.1:11434")
    model = os.getenv("SKYOS_MODEL", "").strip()

    if not model:
        parser.error("Setze SKYOS_MODEL auf den Namen deines lokalen Modells.")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": args.prompt},
    ]
    reply = ask_model(endpoint, model, messages)
    print(reply)


if __name__ == "__main__":
    main()
