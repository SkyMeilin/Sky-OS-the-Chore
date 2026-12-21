import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "skyos_manifest.json"


def main() -> None:
    with MANIFEST.open(encoding="utf-8") as file:
        project = json.load(file)

    print(f"{project['name']} {project['version']}")
    print("Platforms: " + ", ".join(project["platforms"]))


if __name__ == "__main__":
    main()
