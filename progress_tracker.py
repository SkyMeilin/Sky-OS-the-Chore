"""Kompatibilitaets-Einstieg fuer den SkyOS Progress Tracker."""
from __future__ import annotations

from packages.progress_tracker import *  # noqa: F403
from packages.progress_tracker import main


if __name__ == "__main__":
    raise SystemExit(main())
