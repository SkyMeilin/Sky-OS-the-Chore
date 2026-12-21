"""Tests fuer die zusammengefuehrten MCP-Komponenten unter ``src/MCP``."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MCP = ROOT / "src" / "MCP"
LEGACY_SERVER = MCP / "mcp-server.py"
ROUTER = MCP / "mcp_router.py"
GATEWAY = MCP / "mcp_server.py"


class McpTests(unittest.TestCase):
    def _run_stdio(self, script: Path, request: dict) -> dict:
        completed = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(ROOT),
            input=json.dumps(request) + "\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        lines = [line for line in completed.stdout.splitlines() if line.strip()]
        self.assertTrue(lines, f"keine Antwort: {completed.stderr}")
        return json.loads(lines[0])

    def test_files_present(self) -> None:
        for path in (LEGACY_SERVER, ROUTER, GATEWAY):
            self.assertTrue(path.exists(), f"fehlt: {path}")
            self.assertGreater(path.stat().st_size, 0, f"leer: {path}")

    def test_gateway_registered(self) -> None:
        text = GATEWAY.read_text(encoding="utf-8")
        self.assertIn("FastMCP", text)
        self.assertIn("skyos_worm_verify", text)

    def test_legacy_server_initialize_uses_repo_manifest(self) -> None:
        response = self._run_stdio(
            LEGACY_SERVER,
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        )
        self.assertEqual(response["result"]["serverInfo"]["name"], "skyos")

        info = self._run_stdio(
            LEGACY_SERVER,
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "project_info"}},
        )
        text = info["result"]["content"][0]["text"]
        self.assertTrue(text.startswith("SkyOS"), text)

    def test_router_forwards_to_legacy_server(self) -> None:
        response = self._run_stdio(
            ROUTER,
            {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "ping"}},
        )
        self.assertEqual(response["result"]["content"][0]["text"], "pong")

    def test_router_rejects_unknown_target(self) -> None:
        response = self._run_stdio(
            ROUTER,
            {"jsonrpc": "2.0", "id": 4, "method": "initialize", "params": {"target": "unbekannt"}},
        )
        self.assertIn("error", response)


if __name__ == "__main__":
    unittest.main()
