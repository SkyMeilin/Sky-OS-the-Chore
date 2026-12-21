# Architecture status

## Basis (implementiert)

- `composeApp` enthaelt die gemeinsame Compose-UI und Plattform-Einstiegspunkte.
- Android-, JVM-Desktop- und Kotlin/Wasm-Web-Targets sind in einem Gradle-Modul konfiguriert.
- Die UI nutzt ein kompaktes Ein-Spalten-Layout unter 840 dp und ein Zwei-Spalten-Layout bei groesseren Breiten.
- Node/npm- und Python-Werkzeuge nutzen ausschliesslich Standardbibliothek bzw. Laufzeit-Bordmittel.

## SkyOS Core (Python, Standardbibliothek)

- **Six-Verb-Orchestrator** (`src/skyos/orchestrator.py`): State Machine mit `SEARCH -> RESOLVE -> PREVIEW -> HUMAN-GATE -> EXECUTE -> VERIFY/RECOVER`, Human-Gate-Pflicht und Security-Gate.
- **WORM-Ledger** (`src/skyos/worm_ledger.py`): append-only JSONL mit SHA-256-Hash-Kette, `verify_chain` erkennt Manipulation und geloeschte Eintraege.
- **Dokument-Siegel** (`src/skyos/seal.py`, `src/scripts/seal_docs.py`): versiegelt die Wissensdatenbank und prueft `data/L4_organized/seal.json`.
- **Progress-Tracker** (`src/skyos/progress_tracker.py`): SQLite-Datenbank mit 12 Aktionskarten (0-11) inklusive Historie.
- **Security-Agent** (`src/skyos/security_agent.py`): PII-Filterung, Secrets-Erkennung, Kommando-Guard.
- **Rollen-Agenten** (`src/skyos/agents.py`): Planer-, Anwalts-, Validierungs- und Support-Agent.
- **BOS/KRITIS-Container** (`src/skyos/bos_container.py`): Validierung nach DIN 14505 / DIN 30722-1 inkl. `complianceLog`.
- **4-Stufen-Laborprinzip** (`src/skyos/labor_prinzip.py`): Dokumenten-Agent, Analyst, Gutachter-Agent, Ombudsstelle; Zertifikate mit SHA-256 und optionaler Ed25519-Signatur.
- **SkyOS-MCP-Gateway** (`src/MCP/mcp_server.py`): zentraler FastMCP-Endpunkt ueber stdio fuer Status, Komponenten, Fortschritt, Security-Pruefung, WORM-Verifikation und Seal-Pruefung. Der REST-Endpunkt `/health` bleibt Fallback.
- **Legacy-MCP-Prototypen** (`src/MCP/mcp-server.py`, `src/MCP/mcp_router.py`): nicht Teil der aktiven VS-Code-Verbindung.
- **HTTP-App** (`app.py`): Endpunkte fuer Status, Komponenten, Fortschritt, WORM-Verifikation, Ledger-Eintraege und Siegel-Pruefung.
- **Deployment** (`deploy/Dockerfile.distroless`, `docker-compose-v2.yml`): Distroless Debian 12, non-root (UID 65532), read-only Root-Filesystem.

## Noch offen

- iOS-Unterstuetzung.
- USB-/ADB-Geraeteerkennung und -Steuerung.
- Externe Modell-Gateways (LM Studio/Ollama): `src/model_client.py` unterstuetzt die lokalen Chat-APIs; die Erreichbarkeit haengt von der lokalen Serverkonfiguration ab.

Diese Punkte bleiben bewusst aussen vor, bis Verhalten, Berechtigungen und lokale Komponenten verifiziert sind.
