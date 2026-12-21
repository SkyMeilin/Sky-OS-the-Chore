"""Tests for the workspace-scoped MCP tools."""

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("skyos_mcp_server", ROOT / "mcp-server.py")
assert SPEC is not None and SPEC.loader is not None
mcp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mcp)


class WorkspaceToolTests(unittest.TestCase):
    def test_workspace_status_reports_project_root(self):
        status = mcp.workspace_status()
        self.assertEqual(Path(status["root"]), ROOT)
        self.assertIn("git_status", status)

    def test_read_file_reads_workspace_file(self):
        content = mcp.read_file("skyos_manifest.json")
        self.assertIn('"name": "SkyOS"', content)

    def test_read_file_rejects_path_outside_workspace(self):
        with self.assertRaises((ValueError, FileNotFoundError)):
            mcp.read_file("../outside.txt")

    def test_search_files_returns_matching_path_and_line(self):
        matches = mcp.search_files('"name": "workspace_status"', limit=5)
        self.assertTrue(matches)
        self.assertEqual(matches[0]["path"], "mcp-server.py")
        self.assertGreater(matches[0]["line"], 0)

    def test_update_safepoint_requires_confirmation(self):
        result = mcp.handle(
            "tools/call",
            {"name": "update_safepoint", "arguments": {"note": "preview", "confirm": False}},
        )
        self.assertIn("human_gate_required", result["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
