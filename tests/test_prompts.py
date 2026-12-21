import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.prompts import SYSTEM_PROMPT  # type: ignore  # noqa: E402


class PromptTests(unittest.TestCase):
    def test_instructions_describe_code_assistance(self):
        self.assertIn("Codeassistenz", SYSTEM_PROMPT)


if __name__ == "__main__":
    unittest.main()
