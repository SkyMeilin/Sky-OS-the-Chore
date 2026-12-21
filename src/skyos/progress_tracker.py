"""Fortschritts-Tracker fuer die 12 Aktionskarten (SQLite).

Karten 0-11: Setup, Security, Git, Security, Config, VS Code, Legal,
Data Level L4, Security Agent, Monitoring, Core DB, Deployment.

Default-Datenbank: ``data/L4_organized/progress_tracker.db`` (uebersteuerbar
mit ``SKYOS_PROGRESS_DB``). Alle Aenderungen werden zusaetzlich als
Fortschrittseintrag in ``progress`` protokolliert.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB_PATH = ROOT / "data" / "L4_organized" / "progress_tracker.db"
VALID_STATUS = ("offen", "in_arbeit", "erledigt", "blockiert")

CARDS: tuple[tuple[int, str], ...] = (
    (0, "Setup"),
    (1, "Security"),
    (2, "Git"),
    (3, "Security"),
    (4, "Config"),
    (5, "VS Code"),
    (6, "Legal"),
    (7, "Data Level L4"),
    (8, "Security Agent"),
    (9, "Monitoring"),
    (10, "Core DB"),
    (11, "Deployment"),
)


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def db_path(path: str | Path | None = None) -> Path:
    if path is not None:
        return Path(path)
    raw = os.getenv("SKYOS_PROGRESS_DB", "").strip()
    return Path(raw) if raw else DEFAULT_DB_PATH


class ProgressTracker:
    """Kapselt die Fortschrittsdatenbank."""

    def __init__(self, path: str | Path | None = None) -> None:
        self.path = db_path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    def _init_schema(self) -> None:
        with contextlib.closing(self._connect()) as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY,
                    title TEXT NOT NULL,
                    status TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS progress (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_id INTEGER NOT NULL,
                    percent INTEGER NOT NULL,
                    note TEXT,
                    created_at TEXT NOT NULL
                );
                """
            )
            stamp = now_iso()
            for card_id, category in CARDS:
                title = f"Karte {card_id} – {category}"
                row = connection.execute("SELECT id, title FROM tasks WHERE id = ?", (card_id,)).fetchone()
                if row is None:
                    connection.execute(
                        "INSERT INTO tasks(id, title, status, created_at) VALUES (?, ?, ?, ?)",
                        (card_id, title, "offen", stamp),
                    )
                    connection.execute(
                        "INSERT INTO progress(task_id, percent, note, created_at) VALUES (?, ?, ?, ?)",
                        (card_id, 0, f"{category} initialisiert", stamp),
                    )
                elif "?" in row["title"] or row["title"] != title:
                    connection.execute("UPDATE tasks SET title = ? WHERE id = ?", (title, card_id))
            connection.commit()

    def list_cards(self) -> list[dict[str, Any]]:
        with contextlib.closing(self._connect()) as connection:
            rows = connection.execute(
                """
                SELECT t.id, t.title, t.status, t.created_at,
                       COALESCE((SELECT p.percent FROM progress p
                                 WHERE p.task_id = t.id
                                 ORDER BY p.id DESC LIMIT 1), 0) AS percent,
                       COALESCE((SELECT p.note FROM progress p
                                 WHERE p.task_id = t.id
                                 ORDER BY p.id DESC LIMIT 1), '') AS note
                FROM tasks t
                ORDER BY t.id
                """
            ).fetchall()
        return [dict(row) for row in rows]

    def summary(self) -> dict[str, Any]:
        cards = self.list_cards()
        total_percent = round(sum(card["percent"] for card in cards) / len(cards), 2) if cards else 0.0
        counts = {status: sum(1 for card in cards if card["status"] == status) for status in VALID_STATUS}
        return {
            "path": str(self.path),
            "cards": cards,
            "count": len(cards),
            "average_percent": total_percent,
            "status_counts": counts,
        }

    def update(
        self,
        card_id: int,
        percent: int | None = None,
        status: str | None = None,
        note: str | None = None,
    ) -> dict[str, Any]:
        cards = {card["id"]: card for card in self.list_cards()}
        if card_id not in cards:
            raise KeyError(f"unbekannte Karte: {card_id}")
        if percent is not None and not 0 <= percent <= 100:
            raise ValueError("percent muss zwischen 0 und 100 liegen")
        if status is not None and status not in VALID_STATUS:
            raise ValueError(f"status muss einer von {VALID_STATUS} sein")
        current = cards[card_id]
        new_percent = current["percent"] if percent is None else percent
        new_status = status or current["status"]
        if status is None:
            if new_percent >= 100:
                new_status = "erledigt"
            elif new_percent > 0 and current["status"] == "offen":
                new_status = "in_arbeit"
        stamp = now_iso()
        with contextlib.closing(self._connect()) as connection:
            connection.execute(
                "INSERT INTO progress(task_id, percent, note, created_at) VALUES (?, ?, ?, ?)",
                (card_id, new_percent, note or f"Status {new_status}", stamp),
            )
            connection.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, card_id))
            connection.commit()
        return self.list_cards()[card_id]


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="SkyOS Fortschritts-Tracker (12 Aktionskarten)")
    parser.add_argument("--db", default=None, help="Pfad zur SQLite-Datenbank")
    sub = parser.add_subparsers(dest="command")

    list_parser = sub.add_parser("list", help="Alle Karten anzeigen")
    list_parser.add_argument("--json", action="store_true")

    summary_parser = sub.add_parser("summary", help="Zusammenfassung anzeigen")
    summary_parser.add_argument("--json", action="store_true")

    update_parser = sub.add_parser("update", help="Karte aktualisieren")
    update_parser.add_argument("card", type=int)
    update_parser.add_argument("--percent", type=int, default=None)
    update_parser.add_argument("--status", choices=VALID_STATUS, default=None)
    update_parser.add_argument("--note", default=None)

    init_parser = sub.add_parser("init", help="Schema und 12 Karten initialisieren")
    init_parser.add_argument("--json", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    tracker = ProgressTracker(args.db)

    if args.command in (None, "list"):
        cards = tracker.list_cards()
        if getattr(args, "json", False):
            print(json.dumps(cards, indent=2, ensure_ascii=False))
        else:
            for card in cards:
                print(f"{card['id']:>2} | {card['status']:<10} | {card['percent']:>3}% | {card['title']}")
        return 0
    if args.command == "summary":
        summary = tracker.summary()
        if getattr(args, "json", False):
            print(json.dumps(summary, indent=2, ensure_ascii=False))
        else:
            print(f"Karten: {summary['count']} | Durchschnitt: {summary['average_percent']}%")
            print("Status: " + ", ".join(f"{key}={value}" for key, value in summary["status_counts"].items()))
        return 0
    if args.command == "update":
        card = tracker.update(args.card, percent=args.percent, status=args.status, note=args.note)
        print(json.dumps(card, indent=2, ensure_ascii=False))
        return 0
    if args.command == "init":
        if getattr(args, "json", False):
            print(json.dumps(tracker.summary(), indent=2, ensure_ascii=False))
        else:
            print(f"{tracker.path} initialisiert ({len(tracker.list_cards())} Karten).")
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
