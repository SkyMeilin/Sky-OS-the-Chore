"""Tests fuer den Fortschritts-Tracker."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos.progress_tracker import CARDS, ProgressTracker  # noqa: E402


class ProgressTrackerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "progress_tracker.db"
        self.tracker = ProgressTracker(self.db)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_init_creates_twelve_cards(self) -> None:
        cards = self.tracker.list_cards()
        self.assertEqual(len(cards), 12)
        self.assertEqual([card["id"] for card in cards], list(range(12)))
        self.assertEqual([card["title"].split("– ")[1] for card in cards], [category for _, category in CARDS])
        self.assertTrue(all(card["status"] == "offen" for card in cards))
        self.assertTrue(all("?" not in card["title"] for card in cards))

    def test_update_card_and_summary(self) -> None:
        done = self.tracker.update(3, percent=100, note="Security abgeschlossen")
        self.assertEqual(done["percent"], 100)
        self.assertEqual(done["status"], "erledigt")
        started = self.tracker.update(0, percent=50, note="Setup laeuft")
        self.assertEqual(started["status"], "in_arbeit")

        summary = self.tracker.summary()
        self.assertEqual(summary["count"], 12)
        self.assertEqual(summary["status_counts"]["erledigt"], 1)
        self.assertEqual(summary["status_counts"]["in_arbeit"], 1)
        self.assertGreater(summary["average_percent"], 0)

    def test_invalid_updates_raise(self) -> None:
        with self.assertRaises(KeyError):
            self.tracker.update(99, percent=10)
        with self.assertRaises(ValueError):
            self.tracker.update(0, percent=101)
        with self.assertRaises(ValueError):
            self.tracker.update(0, status="unbekannt")


if __name__ == "__main__":
    unittest.main()
