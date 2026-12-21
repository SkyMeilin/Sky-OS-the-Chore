# Sky Meilin – Allgemeine Wissensdatenbank Pascal

| Feld | Wert |
| --- | --- |
| Ökosystem | SkyOS & Sky Meilin Platform |
| System-Status | L4 Organized / Verifiziert |
| Stand | 14. Oktober 2026 |
| Urheberrecht | (c) 2026 SkyOS (Sky Meilin) / Pascal Weidermann / Agency Level Up |
| WORM-Block | `05663d5872c47730c3b9d9a74c63d314e6d8f24fa99cccb12f484e610ba3ef1f` |

## 1. Systemarchitektur & Schutz-Hierarchie

Das Gesamtsystem vereint autonome Multi-Agenten-Orchestrierung (Sky Meilin), kritische Infrastruktur-Härtung (Das Duisburg-Protokoll / KRITIS) und 100 % private, lokale Inferenz (LM Studio & Ollama).

## 2. Lizenz- und Rechtsschutz-Matrix

> **IMPORTANT**
>
> Kommerzielle Abgrenzung (Dual-Licensing-Doktrin):
> Die Kern-Software wird unter der SkyOS Sustainable Use License v1.0 bereitgestellt. Dies garantiert freie Entwicklung und interne Nutzung, unterbindet jedoch Trittbrettfahrer, die SkyOS als Managed Cloud SaaS ohne explizite Lizenzvereinbarung mit Pascal kommerziell weiterverkaufen.

| Lizenz / Schutzmechanismus | Anwendungsbereich | Erlaubte Nutzung |
| --- | --- | --- |
| SkyOS Sustainable Use License v1.0 | Core Engine, Workspaces & Agentur-Module | Privat, Bildung, Non-Profit, interne Firmennutzung frei |
| GNU AGPLv3 | Öffentliche Open-Source- & Schnittstellen-Module | Freie Verbreitung, Quellcode-Zugang |
| § 2 GeschGehG (Geschäftsgeheimnisse) | WORM-Salts, Heuristiken, Closer-Pitches, Visual Seeds | Streng intern / Enterprise-Mandanten |

## 3. Fortschritts- & Checklisten-Matrix (12 Aktionskarten)

Alle Schritte sind direkt in `progress_tracker.db` und im revisionssicheren WORM-Ledger `worm_ledger.jsonl` verankert:

| Karte | Status | Kategorie |
| --- | --- | --- |
| 0 | – | Setup |
| 1 | – | Security |
| 2 | – | Git |
| 3 | – | Security |
| 4 | – | Config |
| 5 | – | VS Code |
| 6 | – | Legal |
| 7 | – | Data Level L4 |
| 8 | – | Security Agent |
| 9 | – | Monitoring |
| 10 | – | Core DB |
| 11 | – | Deployment |

## 4. Master-Wissensmatrix: Entitäten, Audits & Ökosystem

Die vollständige Matrix (78 Entitäten) umfasst alle Kernkomponenten, Audits, Normen und Open-Source-Module:

> **TIP**
>
> Die gesamte tabellarische Ausarbeitung mit allen 78 Zeilen und 38 Quellen ist redundant im Hauptdokument `docs/ALLGEMEINE_WISSENSDATENBANK_PASCAL.md` hinterlegt.

### Auszug der Kern-Cluster

**Persona & Identität:**

- Sky Meilin: 25-jährige KI-Influencerin & Head of Automation (MolinaEngine / MiniMax-M3, `--cw 100`, Sommersprossen, Pfotentattoos).
- Gravatar-App: `sky_connection` (neu).

**Audits:**

- `AUD-2026-SKY-001` (Prompt-Bleeding-Fixierung)
- `AUD-2026-SKY-10F` (10-Finger-Imperium)
- `AUD-2026-FNG-006` (Coding-Automation)

**KRITIS & BOS-Hardware:**

- Abrollbehälter DIN 14505 / DIN 30722-1: 12,7 m² Nutzfläche, CBRN-Überdruck, Hakenhöhe 1,57 m.
- Six-Verb-Protokoll: `SEARCH`, `RESOLVE`, `PREVIEW`, `HUMAN-GATE`, `EXECUTE`, `VERIFY/RECOVER`.
- Forensisches WORM-Ledger: Revisionssichere Beweisführung gem. ISO/IEC 27037 & § 8a BSIG.

**Open-Source & Inferenz-Tools:**

- Agentik & Orchestrierung: DSPy, LangGraph, CrewAI, AutoGen, Joy AI Orchester.
- Plattformen & Workflows: Twenty CRM, Plane (AGPLv3), ComfyUI, Docling, Apache Superset.
- Code-Modelle: Qwen2.5/Qwen3-Coder-Familie, GitHub Copilot & Autofix.

**Funding & Ecosystem:**

- GitHub Sponsors, GitHub Secure Open Source Fund, EU Sovereign Tech Fund, M12 GitHub Fund.

### Agenten & Orchestrierung

| Entität | Rolle / Kategorie | Beschreibung | Besonderheiten |
| --- | --- | --- | --- |
| System-Orchestrator | Core Engine | Steuert Abläufe über deterministische State Machine nach dem Six-Verb-Protokoll: `SEARCH -> RESOLVE -> PREVIEW -> HUMAN-GATE -> EXECUTE -> VERIFY/RECOVER`. | Formel: `State_{t+1} = T(State_t, Verb, Context)`. Erzwingt Timeouts, PII-Filter (DSGVO Art. 25) & HITL-Gates. |
| Planer-Agent | Agenten-Rolle | Nimmt Anforderungen entgegen, zerlegt Aufgaben strukturiert (Dekomposition) und definiert Ablaufpläne nach Vor-/Nachbedingungen. | Berücksichtigt spezielle Direktiven (z. B. Startzeiten nach 10:00 Uhr). |
| Sicherheits-Agent | Auditing / Security | Überwacht Systemgrenzen, führt Sandbox-Prüfungen durch und blockiert unbefugte Befehle oder Ausbruchsversuche. | Fokus auf PII-Filterung, Secrets-Schutz (`GRAVATAR_API_KEY`, Stripe, HF-Keys) und Container-Isolation. |
| Anwalts-Agent | Compliance / Recht | Begutachtet Artefakte und Pläne auf Rechtmäßigkeit (EU AI Act, Health-Claims-Verordnung, Urheberrecht, UWG, Impressum/AGB). | Erzwingt KI-Kennzeichnungspflichten und Rechtstexte. |
| Validierungs-Agent | Qualitätskontrolle | Prüft auf logische/mathematische Widersprüche gemäß 4-Stufen-Laborprinzip und vergibt Konsistenz-Scores (0–100). | Blockiert Freigaben strikt bei Konsistenz-Scores < 85. |
| Support-Agent | Ticketing / Kommunikation | Schnittstelle zu Anwendern für Intake, Statusberichte und Ergebnisübergabe. | Kommuniziert professionell, deeskalierend und strikt in der Du-Form. |
| BosContainerPlannerAgent | Controller / BOS- & KRITIS-Validierung | Controller im PlannerAgent zur Validierung von BOS/KRITIS-Abrollbehältern nach DIN 14505 / DIN 30722-1. | Generiert `complianceLog` und prüft Hakenhöhe (1,57 m), Breite (<= 2,55 m), lichte Höhe (>= 2,10 m) & CBRN-Schutz. |
| 4-Stufen-Laborprinzip | Prüf-Workflow | Forensisches Prüflabor („Agency in a Box“): 1. Dokumenten-Agent -> 2. Analyst -> 3. Gutachter-Agent -> 4. Neutrale Ombudsstelle. | Stellt digitale Validierungs-Zertifikate mit SHA-256-Hash und Ed25519-Signatur aus (Freigabe ab Score >= 85). |

### Infrastruktur & Laufzeitumgebung

| Entität | Rolle / Kategorie | Beschreibung | Besonderheiten |
| --- | --- | --- | --- |
| WSL2 & Windows Host Pfade | Arbeitsumgebung | Linux-Pfad: `/home/openclaw/sky-os-workspace` (Distribution: `OpenClawGateway`)<br>Windows-Host: `C:\SkyMeilin\SkyOS` | Ubuntu / WSL2 + Windows 11 |
| Google Distroless Debian 12 | Container-Runtime | Gehärtete Container-Laufzeitumgebung (Hardened OS Image) ohne Shell oder Paketmanager zur Minimierung der Angriffsfläche. | UID 65532 (non-root), Read-Only Filesystem, Multi-Stage musl-x64 |
| LM Studio (Lokale Inferenz) | Lokaler LLM-Server | Modell: `google/gemma-4-e4b` (oder `DeepSeek-R1-0528-Qwen3-8B-GGUF`). GUI/CLI: `lms load` & Server starten. | Port 1234 (HTTP API ohne/mit `LM_API_TOKEN`) |
| Ollama (Lokale Inferenz) | Lokaler LLM-Server | Modell: `qwen2.5-coder:3b` / Qwen3-Coder-Familie für lokale Code-Generierung und Agentic Coding. | Port 11434 |
| n8n Workflow Automation | Docker-Container | Fair-Code-Workflow-Automatisierungsplattform zur Verknüpfung von Webhooks, Datenbanken und Admin-Prozessen. | Port 5678 |
| CI/CD & Paketverwaltung | Repo-Konfiguration | `pyproject.toml`, `uv.lock`, `.github/workflows` (CodeQL, Trivy Security Scanning). | Python 3.10+, uv Package Manager |

## 5. Revisionssichere WORM-Signierung

Aktueller Ledger-Status für das Wissens-Update:

| Feld | Wert | Beschreibung |
| --- | --- | --- |
| Ökosystem & Status | SkyOS & Sky Meilin Platform · L4 Organized / Verifiziert | Stand: 14. Oktober 2026 · Urheberrecht: (c) 2026 SkyOS / Pascal / Sky-Meilin-Coaperation |
| Ledger-Datei | `data/L4_organized/worm_ledger.jsonl` (Block 5) | Revisionssicheres WORM-Ledger (Write Once Read Many) nach ISO/IEC 27037 & § 8a BSIG. |
| Ziel-Asset | `docs/ALLGEMEINE_WISSENSDATENBANK_PASCAL.md` | Zentrale Master-Wissensdatenbank mit 78 Entitäten und 38 verifizierten Quellen. |
| Asset-Hash (SHA-256) | `2b90eafd051b266a6033608e37eca21892e420b6450869c83ac71cd10468beee` | Kryptografischer Fingerabdruck des aktuellen Master-Dokuments. |
| Vorgänger-Hash | `ac64d3e93cad952e9c29ecc7bbb2b39cd5e8c712c7d553164717cb4670d2289c` | Verkettung zum vorherigen Revisionsstand (Hash-Chain). |
| Aktueller WORM-Block | `05663d5872c47730c3b9d9a74c63d314e6d8f24fa99cccb12f484e610ba3ef1f` | Unveränderlicher Block-Hash im WORM-Ledger. |
| GitHub Abschluss-Block | `67bc4f28...` (Commit `1b87b22` / Sync `910d447`) | Verankerung des finalen GitHub-Syncs nach `origin/main`. |
| Datenbank-Architektur | PostgreSQL 16 + WORM-Trigger (`fn_reject_audit_tampering`) | Blockiert jegliche UPDATE- oder DELETE-Befehle in Zone C; Stratum-1 PTP Drift <= 1,2 ms. |
