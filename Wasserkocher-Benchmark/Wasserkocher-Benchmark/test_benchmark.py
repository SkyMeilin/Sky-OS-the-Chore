import contextlib
import importlib.util
import io
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).with_name("benchmark.py")
SPEC = importlib.util.spec_from_file_location("water_kettle_benchmark", SCRIPT)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Das Benchmark-Modul konnte nicht geladen werden.")
benchmark = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(benchmark)


class BenchmarkWorkspaceTests(unittest.TestCase):
    def test_workspace_environment_defaults_and_cli_overrides(self):
        observed = []

        def fake_measure(args, case):
            observed.append((args.model, args.url))
            return {
                "id": case["id"],
                "wertung": {"status": True, "belege": True, "rueckfrage": True},
                "antwort": {"status": case["erwartet"]["status"]},
                "sekunden": 0.0,
            }

        scenarios = [
            (
                ["benchmark.py", "--fall", "WK-01"],
                ("workspace-model", "http://localhost:12000/api/chat"),
            ),
            (
                [
                    "benchmark.py",
                    "--fall",
                    "WK-01",
                    "--model",
                    "cli-model",
                    "--url",
                    "http://127.0.0.1:12001",
                ],
                ("cli-model", "http://127.0.0.1:12001/api/chat"),
            ),
        ]
        with patch.dict(
            os.environ,
            {"SKYOS_MODEL": "workspace-model", "SKYOS_MODEL_URL": "http://localhost:12000"},
        ), patch.object(benchmark, "measure_case", side_effect=fake_measure):
            for arguments, expected in scenarios:
                with patch.object(sys, "argv", arguments), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(benchmark.main(), 0)
                self.assertEqual(observed[-1], expected)

    def test_command_line_help_exits_successfully(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--help"],
            cwd=SCRIPT.parent,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--model", result.stdout)
        self.assertIn("--url", result.stdout)


if __name__ == "__main__":
    unittest.main()
