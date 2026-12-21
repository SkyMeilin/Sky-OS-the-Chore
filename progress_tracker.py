"""Kompatibilitaets-Einstieg fuer den SkyOS Progress Tracker."""
from __future__ import annotations

import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from skyos.progress_tracker import *  # noqa: F403,E402
from skyos.progress_tracker import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
