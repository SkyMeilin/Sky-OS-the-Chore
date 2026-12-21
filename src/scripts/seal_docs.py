#!/usr/bin/env python3
"""Versiegelt die Wissensdatenbank im WORM-Ledger.

Aufruf:
    python src/scripts/seal_docs.py            # versiegeln
    python src/scripts/seal_docs.py --verify   # nur pruefen
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from skyos.seal import DEFAULT_DOC, seal_document, verify_seal  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="SkyOS Wissensdatenbank versiegeln")
    parser.add_argument("--doc", default=str(DEFAULT_DOC))
    parser.add_argument("--ledger", default=None)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()

    result = verify_seal(args.doc, args.ledger) if args.verify else seal_document(args.doc, args.ledger)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.verify:
        return 0 if result.get("valid") else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
