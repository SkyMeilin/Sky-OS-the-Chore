"""Small PostgreSQL health check using the configured DATABASE_URL."""

from __future__ import annotations

import os
from typing import Any


def database_status() -> dict[str, Any]:
    """Check database reachability without returning the DSN or query data."""
    dsn = os.environ.get("DATABASE_URL", "").strip()
    if not dsn:
        return {"configured": False, "connected": False, "detail": "DATABASE_URL is not set"}

    try:
        import psycopg
    except ImportError:
        return {"configured": True, "connected": False, "detail": "Install project dependencies"}

    try:
        with psycopg.connect(dsn, connect_timeout=3) as connection:
            connection.execute("SELECT 1")
        return {"configured": True, "connected": True}
    except Exception as error:  # Driver errors can contain credential-bearing DSNs.
        return {"configured": True, "connected": False, "error_type": type(error).__name__}
