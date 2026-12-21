"""Kompatibilitaets-Einstieg fuer die SkyOS Agent Bridge."""
from __future__ import annotations

from packages.skyos_agent_bridge import main, run_self_test

__all__ = ["main", "run_self_test"]


if __name__ == "__main__":
    raise SystemExit(main())
