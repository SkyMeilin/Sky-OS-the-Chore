"""Tests fuer die SkyOS-HTTP-App."""
from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

import app as skyos_app  # noqa: E402
from skyos.progress_tracker import ProgressTracker  # noqa: E402


class AppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        tmp = Path(self.tmp.name)
        self.ledger = tmp / "worm_ledger.jsonl"
        self.db = tmp / "progress_tracker.db"
        ProgressTracker(self.db)
        self.server = skyos_app.create_server("127.0.0.1", 0, ledger=self.ledger, db=self.db)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = f"http://127.0.0.1:{self.server.server_address[1]}"

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)
        self.tmp.cleanup()

    def _get(self, path: str) -> tuple[int, dict]:
        with urlopen(self.base + path, timeout=5) as response:
            return response.status, json.loads(response.read().decode("utf-8"))

    def test_health_and_components(self) -> None:
        status, payload = self._get("/health")
        self.assertEqual(status, 200)
        self.assertEqual(payload["service"], "SkyOS")
        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["progress"]["count"], 12)
        components = {item["name"]: item["present"] for item in payload["components"]}
        self.assertTrue(components["knowledge-base"])
        self.assertTrue(components["worm-ledger"])

    def test_worm_append_and_verify(self) -> None:
        body = json.dumps({"event_type": "app.test", "payload": {"ok": True}, "actor": "test"}).encode("utf-8")
        request = Request(self.base + "/api/worm/entries", data=body, method="POST", headers={"Content-Type": "application/json"})
        with urlopen(request, timeout=5) as response:
            self.assertEqual(response.status, 201)
            entry = json.loads(response.read().decode("utf-8"))
        self.assertEqual(entry["seq"], 1)

        status, verify = self._get("/api/worm/verify")
        self.assertEqual(status, 200)
        self.assertTrue(verify["valid"])
        self.assertEqual(verify["entries"], 1)

        status, entries = self._get("/api/worm/entries?limit=5")
        self.assertEqual(status, 200)
        self.assertEqual(entries["count"], 1)

        status, progress = self._get("/api/progress")
        self.assertEqual(status, 200)
        self.assertEqual(progress["path"], str(self.db))

    def test_unknown_route_404(self) -> None:
        from urllib.error import HTTPError

        with self.assertRaises(HTTPError) as caught:
            urlopen(self.base + "/gibt-es-nicht", timeout=5)
        self.assertEqual(caught.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
