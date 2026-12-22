[![Code check](https://github.com/SkyMeilin/Sky-OS-the-Chore/actions/workflows/code-check.yml/badge.svg)](https://github.com/SkyMeilin/Sky-OS-the-Chore/actions/workflows/code-check.yml)[![SkyOS Core CI Pipeline](https://github.com/SkyMeilin/Sky-OS-the-Chore/actions/workflows/ci.yml/badge.svg)](https://github.com/SkyMeilin/Sky-OS-the-Chore/actions/workflows/ci.yml)
# SkyOS Workspace

Python-Projekt fuer lokale Modellaufrufe, die SkyOS-Kernbausteine und die
Compose-Multiplatform-App. Alle Python-Kernmodule nutzen nur die
Standardbibliothek.

## Orientierung im Repository

- `src/`: eigentlicher Code – `src/skyos/` (Python-Kernlogik wie Security-Agent,
  Orchestrator und WORM-Ledger), `src/MCP/` (MCP-Gateway, Legacy-Server, Router),
  `src/scripts/` (Siegel und Gesamtprüfung), `src/tools/` (Projektprüfung),
  `src/rag-v1/`, `src/Wasserkocher-Benchmark/` sowie Modell-Client und CLI
  inklusive Ollama/LM-Studio-Anbindung.
- `composeApp/`, `libs/`: Kotlin/Compose-App, Gradle-Wrapper und Versionskatalog.
- `tests/`, `docs/`: Tests (inklusive MCP-, Manifest- und Prompt-Tests) und
  Projektdokumentation (`docs/MCP/`, `docs/private_docs/`).
- `docs/README.md` erklärt, welche gemeinsame und projektspezifische Dokumente wohin gehören.
- `data/L4_organized/`: Laufzeitdatenbank, Ledger und Siegel.
- `Agency-Level-Up/`, `Sicherheitsrichtlinien/`, `SkyOS-Chore/`,
  `.vscode/js-code-sandbox/`: eigenständige Teilprojekte.

## Kernkomponenten

| Komponente | Datei | Zweck |
| --- | --- | --- |
| Six-Verb-Orchestrator | `src/skyos/orchestrator.py` | Deterministische State Machine mit Human-Gate und Security-Gate |
| WORM-Ledger | `src/skyos/worm_ledger.py` | Append-only Audit-Log mit SHA-256-Hash-Kette |
| Dokument-Siegel | `src/skyos/seal.py` | Versiegelt die Wissensdatenbank (`data/L4_organized/seal.json`) |
| Progress-Tracker | `src/skyos/progress_tracker.py` | SQLite mit 12 Aktionskarten (0-11) |
| Security-Agent | `src/skyos/security_agent.py` | PII-Filter, Secrets-Erkennung, Kommando-Guard |
| Rollen-Agenten | `src/skyos/agents.py` | Planer, Anwalt, Validierung, Support |
| BOS/KRITIS-Container | `src/skyos/bos_container.py` | DIN 14505 / DIN 30722-1 Validierung |
| 4-Stufen-Labor | `src/skyos/labor_prinzip.py` | Audits und Zertifikate (Score, SHA-256, optional Ed25519) |
| SkyOS MCP-Gateway | `src/MCP/mcp_server.py` | SkyOS-eigener FastMCP-Server ueber stdio |
| Agent-Bridge | `src/skyos_agent_bridge.py` | Self-Test des MCP-Handshakes |
| HTTP-App | `app.py` | Status-, Progress-, WORM- und Seal-Endpunkte |
| Wissensdatenbank | `docs/ALLGEMEINE_WISSENSDATENBANK_PASCAL.md` | Allgemeine Wissensdatenbank (38 Quellen) |

## In der IDE

Oeffne Dateien im Explorer. Aenderungen werden im Arbeitsbaum gespeichert.
Mit Importieren kannst du lokale Dateien oder einen Ordner aufnehmen.
Mit ZIP exportieren laedt eine Kopie des aktiven Projekts herunter.

## Python-Beispiel starten

Waehle Ollama oder LM Studio mit `SKYOS_MODEL_PROVIDER` (`ollama` oder
`lmstudio`) und setze `SKYOS_MODEL` auf einen installierten Modellnamen.
Ollama nutzt standardmaessig `http://127.0.0.1:11434`, LM Studio
`http://127.0.0.1:1234`. `SKYOS_MODEL_URL` ueberschreibt die Basisadresse;
`LM_API_TOKEN` wird bei gesetztem Wert als Bearer-Token gesendet.

```sh
python src/main.py "Wie schreibe ich einen Unit-Test in Python?"
python -m unittest discover -s tests
```

Fuer LM Studio den lokalen Server starten und den Provider waehlen:

```powershell
$env:SKYOS_MODEL_PROVIDER = "lmstudio"
$env:SKYOS_MODEL = "<Modellkennung aus LM Studio>"
python src/main.py "Wie schreibe ich einen Unit-Test in Python?"
```

## Tests und Pruefungen

```sh
python -m unittest discover -s tests
python src/skyos_agent_bridge.py
python src/scripts/verify_all.py
pytest -q
```

## L4-Wissensbasis: WORM und Fortschritt

```sh
python src/skyos/progress_tracker.py summary
python src/skyos/progress_tracker.py update 0 --percent 100 --note "Setup abgeschlossen"
python src/skyos/security_agent.py scan --text "Kontakt test@example.com"
python src/scripts/seal_docs.py --verify
python app.py --host 127.0.0.1 --port 8080
```

Die L4-Dateien liegen unter `data/L4_organized/` (`worm_ledger.jsonl`,
`seal.json`, `progress_tracker.db`). Die Hash-Kette ist append-only; das
Siegel wird mit `python src/scripts/seal_docs.py` erneuert.

## SkyOS MCP-Gateway

VS Code und andere MCP-Clients verbinden sich mit dem SkyOS-eigenen Gateway
`src/MCP/mcp_server.py`. Es stellt lesende Tools fuer Status, Komponenten, Fortschritt,
Security-Pruefung, WORM-Verifikation und Dokument-Siegel bereit. Schreibende
Aktionen werden nicht direkt ueber MCP angeboten.

## Deployment

```sh
docker compose -f docker-compose-v2.yml config
docker build -f deploy/Dockerfile.distroless -t skyos-core:local .
docker compose -f docker-compose-v2.yml run --rm checks
```
