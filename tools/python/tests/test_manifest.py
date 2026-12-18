import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]


class ManifestTests(unittest.TestCase):
    def test_manifest_declares_supported_platforms(self) -> None:
        manifest_path = ROOT / "skyos_manifest.json"
        project = json.loads(manifest_path.read_text(encoding="utf-8"))

        self.assertEqual(project["name"], "SkyOS")
        self.assertEqual(project["platforms"], ["android", "desktop", "web"])


if __name__ == "__main__":
    unittest.main()
