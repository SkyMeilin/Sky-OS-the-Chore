import unittest

from src.prompts import SYSTEM_PROMPT  # type: ignore


class PromptTests(unittest.TestCase):
    def test_instructions_describe_code_assistance(self):
        self.assertIn("Codeassistenz", SYSTEM_PROMPT)


if __name__ == "__main__":
    unittest.main()
