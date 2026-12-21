"""Tests fuer die Agent-Bridge (MCP-Server-Handshake)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for candidate in (ROOT, SRC):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from skyos_agent_bridge import run_self_test  # noqa: E402


class AgentBridgeTests(unittest.TestCase):
    def test_self_test_passes(self) -> None:
        ok, lines = run_self_test()
        self.assertTrue(ok, "\n".join(lines))
        self.assertTrue(any("mcp.initialize" in line for line in lines))
        self.assertTrue(any("mcp.router.syntax" in line for line in lines))


if __name__ == "__main__":
    unittest.main()
