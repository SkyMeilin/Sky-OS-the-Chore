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


def create_lead(name: str, email: str, company: str = "") -> int:
    """Store a validated lead using parameterized SQL."""
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_company = company.strip()
    if not clean_name or len(clean_name) > 160:
        raise ValueError("name must contain 1–160 characters")
    if len(clean_email) > 320 or "@" not in clean_email or any(char.isspace() for char in clean_email):
        raise ValueError("email must be a valid email address")
    if len(clean_company) > 200:
        raise ValueError("company must contain at most 200 characters")

    import psycopg

    dsn = os.environ.get("DATABASE_URL", "").strip()
    if not dsn:
        raise RuntimeError("DATABASE_URL is not set")
    with psycopg.connect(dsn, connect_timeout=5) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS skyos_leads (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                company TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'contacted', 'qualified', 'closed')),
                created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            )"""
        )
        row = connection.execute(
            "INSERT INTO skyos_leads (name, email, company) VALUES (%s, %s, %s) RETURNING id",
            (clean_name, clean_email, clean_company),
        ).fetchone()
    if row is None:
        raise RuntimeError("Lead insert returned no identifier")
    return int(row[0])


def list_leads(limit: int = 20) -> list[dict[str, Any]]:
    """Return a bounded list of leads; callers must enforce the policy gate."""
    safe_limit = max(1, min(int(limit), 100))
    import psycopg

    dsn = os.environ.get("DATABASE_URL", "").strip()
    if not dsn:
        raise RuntimeError("DATABASE_URL is not set")
    with psycopg.connect(dsn, connect_timeout=5) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS skyos_leads (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                company TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'contacted', 'qualified', 'closed')),
                created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            )"""
        )
        rows = connection.execute(
            "SELECT id, name, email, company, status, created_at FROM skyos_leads ORDER BY id DESC LIMIT %s",
            (safe_limit,),
        ).fetchall()
    return [
        {
            "id": int(row[0]), "name": row[1], "email": row[2], "company": row[3],
            "status": row[4], "created_at": row[5].isoformat(),
        }
        for row in rows
    ]


def subscribe_newsletter(email: str, consent: bool) -> None:
    """Record an explicit newsletter opt-in without collecting extra fields."""
    clean_email = email.strip().lower()
    local, separator, domain = clean_email.partition("@")
    if not consent:
        raise ValueError("Newsletter consent is required")
    if (
        not separator or not local or "." not in domain or any(char.isspace() for char in clean_email)
        or len(clean_email) > 320
    ):
        raise ValueError("Enter a valid email address")

    import psycopg

    dsn = os.environ.get("DATABASE_URL", "").strip()
    if not dsn:
        raise RuntimeError("DATABASE_URL is not set")
    with psycopg.connect(dsn, connect_timeout=5) as connection:
        connection.execute(
            """CREATE TABLE IF NOT EXISTS newsletter_subscriptions (
                id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                email TEXT NOT NULL UNIQUE,
                consent_at TIMESTAMPTZ NOT NULL,
                status TEXT NOT NULL DEFAULT 'subscribed' CHECK (status IN ('subscribed', 'unsubscribed'))
            )"""
        )
        connection.execute(
            """INSERT INTO newsletter_subscriptions (email, consent_at)
               VALUES (%s, NOW())
               ON CONFLICT (email) DO UPDATE
               SET consent_at = EXCLUDED.consent_at, status = 'subscribed'""",
            (clean_email,),
        )
