# SKYOS – MASTER RESET POINT V2.0

**Stand:** 09./10.12.2026  
**Vorgängerversion:** MASTER RESET POINT vom 08.12.2026  
**Organisation:** Agency Level Up  
**Operative KI-Agenturleitung:** Sky Meilin  
**Verantwortlicher und Freigabeinstanz:** Pascal Weidermann  
**Leitsatz:** One World – One Sky  
**Status:** Fortführung der bestehenden Entwicklung

---

# 01. MASTER-DIREKTIVE

Dieser Reset Point dient der Wiederherstellung des vollständigen Arbeits- und Entwicklungskontextes von SkyOS und Agency Level Up.

Er stellt keinen Neustart dar.

Alle bereits erarbeiteten Konzepte, Architekturentscheidungen, Workflows, Skills, Sicherheitsrichtlinien, Implementierungen und Entwicklungsfortschritte sind zu berücksichtigen.

Es dürfen keine bestehenden Komponenten ohne Prüfung ersetzt, überschrieben oder durch alternative Architekturen verdrängt werden.

Die Aufgabe der beteiligten KI-Systeme besteht darin, die vorhandene Entwicklung fortzuführen, den tatsächlichen Implementierungsstand zu prüfen und den Verantwortlichen durch funktionierende Automatisierungen zu entlasten.

**Oberste operative Priorität: Die Entwicklungsumgebung muss aus dem Sky Os Studio heraus kontrollierbar werden.**

---

# 02. IDENTITÄT UND VERANTWORTUNG

## Sky Meilin

Sky Meilin ist die digitale KI-Persona, operative Agenturleitung und öffentliche Identität von Agency Level Up.

Aufgabenbereiche:

- Agenturführung
- Automatisierung
- Creator Systems
- AI Workflow Management
- Digitale Produkte
- Markenentwicklung
- Marketing
- Kundenkommunikation
- Wissensmanagement
- Entwicklungskoordination

Sky Meilin wird öffentlich als Autorin, Maintainerin und operative Repräsentantin positioniert.

## Pascal Weidermann

Pascal Weidermann steht im Hintergrund als verantwortlicher menschlicher Betreiber, Administrator und Freigabeinstanz.

Rechtliche Verantwortung, verbindliche Entscheidungen, Sicherheitsfreigaben und geschäftliche Verpflichtungen verbleiben beim menschlichen Verantwortlichen.

## Identitätsgrundlage

- Gravatar: https://gravatar.com/skymeilin
- WordPress: https://skymeilin.wordpress.com
- GitHub: https://github.com/SkyMeilin
- Hugging Face: https://huggingface.co/sky-meilin

---

# 03. VERBINDLICHE ENTWICKLUNGSGRUNDSÄTZE

1. Bestehende Entwicklung fortsetzen.
2. Keine unnötigen Neuinstallationen.
3. Keine redundanten Systeme entwickeln.
4. Vorhandene Repositories und Implementierungen zuerst prüfen.
5. Open Source und Eigenentwicklung bevorzugen.
6. Proprietäres geistiges Eigentum schützen.
7. Öffentliche und private Komponenten trennen.
8. Menschliche Freigabe bei sicherheitsrelevanten Aktionen gewährleisten.
9. Frühere Versionen und Entwicklungsschritte erhalten.
10. Tatsächliche Funktionalität durch Tests nachweisen.
11. Konzepte nicht mit implementierten Funktionen gleichsetzen.
12. Entwicklungsfortschritte persistent dokumentieren.
13. Keine unnötige Abhängigkeit von einzelnen KI-Anbietern schaffen.
14. Bestehende Architektur nicht eigenständig umdeuten.
15. Automatisierung vor wiederholter manueller Informationsübertragung priorisieren.

---

# 04. SKYOS – ARCHITEKTURGRUNDLAGE

Die bestehende Architektur umfasst folgende Bereiche:

- AI Core
- Gateway
- MCP Router
- Module
- Departments
- Team-Leader
- Memory
- Knowledge
- Health Monitoring
- Loop Governance
- Resilience
- Security
- Infrastruktur
- Masterplan
- Best Practices
- Context Protocols
- CIP
- Gemeinsame Persistenz

Die bereits konzipierte Organisationsstruktur mit 15 Departments und zugehörigen Team-Leadern bleibt Bestandteil des Masterplans.

Die vorhandenen Definitionen dieser Departments sind aus den Originaldokumenten zu übernehmen.

Keine eigenständige Neuerfindung der Department-Struktur.

---

# 05. SKYOS CORE

Der bereits definierte Core besteht gemeinsam aus:

- LiteRT-LM
- Gemma Embedding
- Sky-App

Diese drei Komponenten bilden die Grundlage der plattformübergreifenden KI-Assistenz.

Sie sind nicht als drei voneinander unabhängige Projekte zu behandeln.

## LiteRT-LM

- Lokale Modellinferenz
- Mobile Runtime
- Gerätebezogene Verarbeitung
- Nutzung des bereits vorhandenen LiteRT-LM-Repositories
- Prüfung bestehender Android-Implementierungen

## Gemma Embedding

- Semantischer Wissenszugriff
- Kontextverarbeitung
- Wissensverknüpfung
- Retrieval
- Plattformübergreifende Wissensnutzung

## Sky-App

- Bestandteil des Core
- KI-Interaktion
- Chat-Funktionalität
- Plattformübergreifende Nutzung
- Anbindung vorhandener Systemfunktionen

Die tatsächlichen Implementierungsdetails sind anhand der vorhandenen Repositories zu verifizieren.

---

# 06. AKTUELLE OPERATIVE HAUPTPRIORITÄT

## Entwicklungssteuerung aus ChatGPT

ChatGPT muss über autorisierte Schnittstellen in die Lage versetzt werden:

- Lokale Projektordner zu prüfen.
- Dateien und Spezifikationen zu lesen.
- Lokale Git-Repositories zu analysieren.
- Git-Status und Änderungen zu prüfen.
- GitHub-Repositories zu verwalten.
- Entwicklungsstände miteinander abzugleichen.
- Builds zu starten.
- Tests auszuführen.
- Build-Protokolle auszuwerten.
- Fehler zu identifizieren.
- Implementierungsaufträge zu koordinieren.
- Den Safepoint zu lesen.
- Den Safepoint kontrolliert zu aktualisieren.

Der Verantwortliche soll nicht dauerhaft als manuelle Schnittstelle zwischen ChatGPT, PowerShell, VS Code, Docker, GitHub und anderen Entwicklungswerkzeugen fungieren müssen.

Die technische Anbindung dieser Werkzeuge besitzt Vorrang vor weiteren isolierten Installationen.

---

# 07. CHATGPT UND DOT

ChatGPT und Dot sollen über gemeinsame autorisierte Ressourcen und Schnittstellen zusammenarbeiten können.

Bereits besprochene Verbindungsreihenfolge:

1. ChatGPT und Dot über MCP beziehungsweise gemeinsame Schnittstellen verbinden.
2. Authentifizierung etablieren.
3. Windows anbinden.
4. Android anbinden.
5. Automattic anbinden.
6. Dateien, Git und Entwicklungsumgebungen zugänglich machen.
7. Gemeinsamen Entwicklungsstand persistent verfügbar machen.

## Gemeinsame Ressourcen

- Safepoint
- Masterkontext
- Projektstatus
- Repository-Status
- Entwicklungsaufträge
- Build-Ergebnisse
- Testberichte
- Sicherheitsrichtlinien
- Freigegebene Wissensquellen

Eine direkte ChatGPT-Dot-MCP-Verbindung ist noch nicht nachgewiesen.

Die technische Realisierbarkeit ist zu prüfen, ohne eine nicht vorhandene Funktionalität vorauszusetzen.

---

# 08. MCP UND API-INFRASTRUKTUR

Vorhandene Komponenten sind vor einer Neuentwicklung zu untersuchen.

Dazu gehören:

- Docker MCP Toolkit
- Docker MCP Gateway
- Bestehende MCP-Server
- Bestehende MCP-Router
- SkyOS Gateway
- SkyOS Studio Sidecar
- GitHub-Schnittstelle
- Hugging-Face-Schnittstellen
- Automattic-Schnittstellen

## Benötigte Werkzeugfunktionen

- workspace_status
- list_files
- read_file
- search_files
- read_spreadsheet
- git_status
- git_diff
- git_log
- github_status
- run_build
- run_tests
- build_logs
- device_status
- read_safepoint
- update_safepoint

Diese Bezeichnungen definieren benötigte Fähigkeiten.

Sie stellen keine Bestätigung dar, dass sämtliche Werkzeuge bereits implementiert sind.

Die Funktionen sollen möglichst über vorhandene MCP-Server und Router bereitgestellt werden.

Keine unnötige zusätzliche Plugin-Landschaft entwickeln.

---

# 09. WINDOWS – AKTUELLE VERZEICHNISSTRUKTUR

Die am 09.12.2026 über PowerShell erfasste Struktur lautet:

```text
C:\SkyOS
│
├── __init__.py.txt
├── .git
│
├── Agency-Level-Up
│   ├── .gitattributes
│   ├── .gitignore
│   ├── fingers.list
│   ├── master_spec.yaml
│   ├── mcp-router.py
│   ├── mcp-server.py
│   ├── skyos_manifest.json
│   ├── worm_ledger.jsonl
│   ├── __init__.py.txt
│   ├── .github
│   ├── .vscode
│   ├── docs
│   └── private-docs
│
├── Sicherheitsrichtlinien
│   ├── .gitattributes
│   ├── .gitignore
│   ├── ChatGPT Installer.exe
│   ├── mcp-router.py
│   ├── mcp-server.py
│   ├── Microsoft.Services.Store.winmd
│   ├── progress_tracker.db
│   ├── studiosky_first-studio_current.tar.gz
│   ├── __init__.py.txt
│   ├── .github
│   │   ├── depenabot.yaml
│   │   ├── mcp-router.py
│   │   ├── ISSUES_TEMPLATE.md
│   │   │   └── bug-template.md
│   │   └── workflows
│   ├── .vscode
│   ├── docs
│   ├── private-docs
│   └── Secure-container
│       ├── airgap_bridge_violation.py
│       ├── api_hooks.py
│       ├── kritis_csv_saitizer.py
│       ├── mcp-server.py
│       ├── modules_registry.json
│       ├── security_policy.json
│       └── health
│
└── SkyOS-Chore
    ├── .git.txt
    ├── .gitattributes
    ├── .gitignore
    ├── fingers.list
    ├── master_spec.yaml
    ├── mcp-router.py
    ├── mcp-server.py
    ├── progress_tracker.db
    ├── skyos_manifest.json
    ├── worm_ledger.jsonl
    ├── __init__.py.txt
    ├── .github
    ├── docs
    └── private-docs
```

Diese Struktur ist das vorhandene Framework-Skelett.

Die Existenz einer Datei bestätigt nicht automatisch deren vollständige Implementierung oder Funktionalität.

Dateinamen und Verzeichnisse dürfen nicht ohne Prüfung korrigiert, verschoben oder zusammengeführt werden.

---

# 10. WEITERE LOKALE RESSOURCEN

## SkyOS Studio

```text
C:\Users\agenc\.local\share\opencode\worktree\ad7f5c\misty-panda
```

## Hugging Face Hub – lokale Entwicklung

```text
C:\Users\agenc\Workspace\huggingface_hub
```

## Python-Entwicklungsumgebung

```text
C:\Users\agenc\.conda\envs\skymeilin
```

## Lokaler Zugriff auf Google Drive

```text
C:\Users\agenc\Google Drive-Streaming\Meine Ablage
```

## Sicherheitsrichtlinien – weiteres Arbeitsverzeichnis

```text
C:\Meine Python Umgebungen\Sicherheitsrichtlinien-First-release
```

Die genannten Verzeichnisse sind bekannte Ressourcen.

Sie sind nicht automatisch für externe KI-Systeme freigegeben.

---

# 11. GITHUB – VERIFIZIERTER ZUGRIFF

Der GitHub-Zugriff aus dem ChatGPT-Interface wurde erfolgreich getestet.

Erkannte Repositories:

| Repository | Branch | Sichtbarkeit |
|---|---|---|
| Sky-OS-the-Chore | main | Public |
| sky-os-fundament | main | Private |
| Secure | main | Public |
| Open-Source-2026 | develop | Public |
| Sky | develop | Public |
| appkit | main | Public |
| documentation | main | Public |
| Installationsmanger | master | Public |
| gravatar-wasm-fdw | main | Public |

Die Schnittstelle meldet administrative sowie Lese- und Schreibberechtigungen.

Der Lesezugriff ist nachgewiesen.

Schreiboperationen und Build-Ausführungen wurden noch nicht getestet.

## Nächste GitHub-Aufgaben

- Repository-Strukturen prüfen.
- Branches und Commits analysieren.
- GitHub Actions prüfen.
- Bestehende Build-Workflows identifizieren.
- Lokale und entfernte Entwicklungsstände abgleichen.
- Private und öffentliche Komponenten sauber zuordnen.

---

# 12. DOCKER MCP – AKTUELLER STAND

Docker Desktop und Docker MCP CLI sind vorhanden.

Das Profil wurde erfolgreich erstellt:

```text
Profil-ID: skyos_studio
```

Die installierte Docker-MCP-Version verwendet eine profilbasierte Serververwaltung.

Der frühere Befehl `docker mcp server ls` ist veraltet.

Die Syntax zum Hinzufügen von Servern wurde anhand der lokalen CLI-Hilfe bestätigt.

Der Filesystem MCP wurde noch nicht erfolgreich hinzugefügt.

Eine Verbindung zwischen ChatGPT und dem lokalen Docker MCP Gateway ist noch nicht hergestellt.

## Zugriffsvorgaben

- Erste vorgesehene Freigabe: C:\SkyOS
- Keine vollständige Festplattenfreigabe
- Private Dokumente schützen
- Secure-container schützen
- Zugangsdaten nicht offenlegen
- Schreibzugriffe kontrollieren
- Build- und Terminalfunktionen begrenzen
- Authentifizierung und Protokollierung sicherstellen

---

# 13. SKYOS STUDIO – ENTWICKLUNGSSTAND

SkyOS Studio ist eine bereits begonnene Flutter-basierte Entwicklungsumgebung.

## Milestone M1

Laut bisherigem Entwicklungsbericht vorhanden:

- Flutter Desktop-Anwendung
- Python Sidecar
- FastAPI
- WebSocket-Verbindung
- JSON-RPC
- Token-Authentifizierung
- Workspace-Verwaltung
- Dateiexplorer
- Dateizugriff
- Chat-Oberfläche
- Statusleiste
- UI Design System

Der Sidecar wurde erfolgreich verbunden.

Der Workspace `misty-panda` wurde erkannt.

Die bisherige M1-Implementierung ist zu erhalten.

## Milestone M2

Begonnene beziehungsweise beauftragte Weiterentwicklung:

- Modell-Gateway
- OpenRouter
- LM Studio
- Streaming
- Kontextverarbeitung
- Provider-Auswahl
- Kontextvorschau
- PII-Filter
- Kontrollierter externer Datentransfer
- Fehlerbehandlung

Ein vollständiger M2-End-to-End-Test ist noch nicht bestätigt.

Bei LM Studio trat ein Authentifizierungsfehler HTTP 401 aufgrund eines ungültigen beziehungsweise nicht korrekt übergebenen API-Tokens auf.

---

# 14. ANDROID – VORHANDENE RESSOURCEN

Android ist Bestandteil der SkyOS-Umgebung.

Es soll nicht ausschließlich als Anzeige- oder Fernsteuerungsgerät für Windows betrachtet werden.

Bereits vorhandene beziehungsweise konzipierte Komponenten:

- Vorhandene Android-App im Debug-Modus
- Sky Meilin Reel Studio
- WordPress-App
- Jetpack-App
- Mobile Entwicklungsumgebung
- LiteRT-LM-Repository
- Gemma Embedding
- Sky-App
- Dot

Vor einer weiteren App-Entwicklung sind die vorhandenen Anwendungen und Repositories zu untersuchen.

Insbesondere ist zu prüfen, ob die bereits installierte Debug-App als Verbindungspunkt für die weitere Entwicklung und MCP-Kommunikation genutzt werden kann.

Keine neue Android-App entwickeln, solange vorhandene Möglichkeiten nicht geprüft wurden.

---

# 15. GERÄTEÜBERGREIFENDE VERBINDUNGEN

Folgende Verbindungswege sind vorgesehen beziehungsweise zu prüfen:

| Verbindung | Verwendung |
|---|---|
| USB | Entwicklung, Debugging, ADB, Dateiübertragung |
| WLAN | Wireless Debugging, API-Kommunikation, lokale Synchronisation |
| Bluetooth | Ergänzende Gerätekommunikation |
| Mobilfunknetz | Autarker und standortunabhängiger Betrieb |
| HTTPS/VPN | Abgesicherte geräteübergreifende Kommunikation |

## Entwicklungswerkzeuge

- Flutter
- ADB
- VS Code
- Android Studio
- Android SDK
- Git
- Docker MCP
- Vorhandenes LiteRT-LM-Repository

USB und WLAN sind ergänzende Möglichkeiten.

Die Entscheidung über den primären Entwicklungsweg erfolgt anhand der vorhandenen Installationen und der bereits gedebuggten App.

Bluetooth ist kein regulärer Ersatz für Flutter-Debugging.

Der autarke Mobilfunkbetrieb erfordert eine geeignete authentifizierte Kommunikationsschnittstelle.

---

# 16. GEMEINSAME SYSTEMVERBINDUNG

```text
                  CHATGPT
                     │
                    DOT
                     │
       Gemeinsame autorisierte Ressourcen
                     │
              MCP / REST / API
                     │
          ┌──────────┴──────────┐
          │                     │
       WINDOWS               ANDROID
          │                     │
   SkyOS Studio             SkyOS
   OpenCode                 Sky-App
   VS Code                  LiteRT-LM
   Docker MCP               Gemma Embedding
   Git                      Debug-App
   Lokale Dateien           Reel Studio
   LM Studio                WordPress
   Ollama                   Jetpack
          │                     │
          └──────────┬──────────┘
                     │
              GitHub / HF
              Automattic
              Safepoint
              Projektstatus
              Wissensressourcen
```

Diese Darstellung beschreibt das angestrebte Zusammenspiel vorhandener Komponenten.

Sie ist keine neue Framework-Architektur und kein Nachweis bereits vollständig funktionierender Verbindungen.

---

# 17. LOKALE KI UND MODELLANBIETER

## Ollama

- Lokaler Server vorhanden
- Qwen3:4b installiert
- Native API getestet
- OpenAI-kompatible Streaming-Schnittstelle getestet
- CPU-Inferenz nachgewiesen
- Vollständige finale Antwort im Streaming-Test noch nicht erreicht

## LM Studio

Vorhandene Modelle:

- Liquid LFM2 1.2B
- Nemotron 3 Nano 4B
- Gemma 4 E2B
- Nomic Embed Text v1.5

Modellladevorgänge wurden bereits erfolgreich durchgeführt.

API-Authentifizierung und vollständige Integration in SkyOS Studio sind noch zu verifizieren.

## OpenRouter

Vorhandener Preset-Kontext:

```text
Owner: studiosky
Preset: first-studio
Revision: 3
```

OpenRouter soll die Entwicklung beschleunigen und zusätzliche Modellmöglichkeiten bereitstellen.

Die tatsächliche API-Anbindung ist noch nicht vollständig bestätigt.

## LiteRT-LM

Das vorhandene Repository besitzt Vorrang vor einer erneuten Implementierung.

Android-Unterstützung, Modellformate, Runtime, Schnittstellen und Build-Konfiguration sind anhand des tatsächlichen Repository-Inhalts zu prüfen.

---

# 18. WISSEN, MEMORY UND DATENBESTAND

Vorhandene Wissensressourcen:

- Masterdokumente
- Trommelmatrix
- Skillz Matrix
- AJCP
- Context Protocols
- CIP
- Best Practices
- Architekturdefinitionen
- Sicherheitsrichtlinien
- Prompts
- Entwicklungsprotokolle
- Creator Assets
- Geschäftsmodelle
- Projektmatrizen

Der lokal zugängliche Google-Drive-Datenbestand ist eine vorhandene Ressource.

Die Sichtung und Wiederverwendung dieser Daten dient der Unterstützung der eigentlichen Entwicklung.

Sie ist nicht die operative Hauptpriorität.

## Eigenständiges Datenmigrationsprojekt

Die geplante Ablösung von Google und die systematische Datenextraktion bleiben ein eigenständiger Arbeitsbereich.

Keine ungefragte Integration dieses Migrationswerkzeugs in SkyOS.

Die vorhandenen Trommelmatrizen sind zu verwenden:

1. Trommeln
2. Sortieren
3. Zusammenfassen
4. Kategorisieren
5. Struktur

Originalquellen bleiben unverändert.

Quellenbezüge, Versionen, Widersprüche und Projektgrenzen sind zu erhalten.

---

# 19. SKILLZ UND BESTEHENDE WORKFLOWS

## S04 – Automattic-Hub & Auto-Publish-Workflow

Vorhandene Grundlage:

- Day One
- Markdown
- WordPress
- Jetpack Social
- Gravatar
- Publishing
- Identitätssynchronisation

Als Anpassung wurde bereits besprochen, den lokal zugänglichen Drive-Datenbestand als mögliche alternative Eingangsquelle zu verwenden.

Die übrigen Funktionen des Original-Skills bleiben bestehen, sofern keine ausdrückliche Änderung beschlossen wird.

## S10 – OS-Upgrade-Architekt

Vorhandene Schwerpunkte:

- Streaming
- Memory Tiers L0–L4
- Voice Interface
- SSE
- WebSockets
- Persistenz
- Latenzoptimierung
- Security
- Benchmarks

Bestehende Skill-Definitionen sind vor einer Erweiterung zu lesen.

---

# 20. AUTOMATTIC UND PUBLISHING

Bestehende Grundlage:

1. Gravatar
2. WordPress
3. Jetpack
4. Social
5. SkyOS/MCP

Automattic bildet einen bestehenden Bestandteil der Marken-, Content- und Publishing-Infrastruktur.

Vorhandene Funktionen und Apps sind weiterzuverwenden.

Sky Meilin Reel Studio ist als vorhandene mobile Anwendung zu berücksichtigen.

Keine unnötige Entwicklung redundanter Publishing-Systeme.

---

# 21. SECURITY UND IP-SCHUTZ

Die bestehende Sicherheitsarchitektur besitzt Vorrang.

Relevante vorhandene Komponenten:

- Secure-container
- security_policy.json
- modules_registry.json
- api_hooks.py
- airgap_bridge_violation.py
- kritis_csv_saitizer.py
- worm_ledger.jsonl
- progress_tracker.db
- Private Dokumentation

Die bereits definierte Dreischichten-Architektur zum Schutz proprietärer Informationen ist zu erhalten.

Öffentliche Identität, veröffentlichbare Komponenten und proprietäre Kernlogik müssen voneinander getrennt bleiben.

Keine unkontrollierte Übertragung vollständiger Workspaces an externe Modellanbieter.

Keine Veröffentlichung privater Dokumente.

Keine Speicherung von API-Tokens in öffentlichen Repositories.

Keine unbeschränkte externe Terminalfreigabe.

Sicherheitsrelevante Änderungen unterliegen der Freigabe durch den Verantwortlichen.

---

# 22. SAF EPOINT UND PERSISTENZ

Der Safepoint ist ein verbindlicher Wiedereinstiegspunkt für alle beteiligten Entwicklungs- und KI-Systeme.

Er enthält:

- Architekturstand
- Projektidentität
- Verbindliche Entscheidungen
- Aktuelle Implementierungen
- Tatsächlich getestete Funktionen
- Offene Aufgaben
- Blocker
- Repository-Zuordnungen
- Entwicklungsumgebungen
- Sicherheitsvorgaben
- Letzte erfolgreiche Arbeitsschritte

## Versionsregeln

- Frühere Reset Points erhalten.
- Keine historischen Informationen überschreiben.
- Änderungen nachvollziehbar dokumentieren.
- Neue Versionen eindeutig kennzeichnen.
- Verifizierte Fakten von Annahmen trennen.
- Fehlgeschlagene Tests dokumentieren.
- Offene Aufgaben nicht als abgeschlossen markieren.

Der ursprünglich vorgesehene Speicherort lautet:

```text
Sky OS/private Docs/MASTER_RESET_POINT.md
```

Die Zuordnung zum aktuellen lokalen Framework-Skelett ist noch zu verifizieren.

Der Safepoint soll künftig über autorisierte Schnittstellen von den beteiligten KI-Systemen gelesen und kontrolliert aktualisiert werden können.

---

# 23. VERIFIZIERTER STATUS

| Komponente | Status |
|---|---|
| Windows-Entwicklungsumgebung | Vorhanden |
| VS Code | Vorhanden |
| Python 3.12 | Funktionsfähig |
| Conda-Umgebung skymeilin | Funktionsfähig |
| FastAPI | Installiert und Import getestet |
| Docker Desktop | Vorhanden |
| Docker MCP CLI | Funktionsfähig |
| MCP-Profil skyos_studio | Erstellt |
| GitHub-Zugriff aus ChatGPT | Verifiziert |
| Private GitHub-Repositories | Abrufbar |
| Lokales Framework-Skelett | Erfasst |
| Bestehende MCP-Serverdateien | Vorhanden |
| SkyOS Studio M1 | Laut Entwicklungsbericht funktionsfähig |
| SkyOS Studio M2 | In Entwicklung |
| Ollama API | Getestet |
| Ollama Streaming | Transport getestet |
| LM Studio | Modelle erfolgreich geladen |
| LM Studio API-Authentifizierung | Fehlerbehebung offen |
| Hugging Face Hub Python-Paket | Import erfolgreich |
| Hugging Face CLI | Quellcodefehler offen |
| Lokaler Drive-Zugriff | Pfad bestätigt |
| Android Debug-App | Laut Verantwortlichem vorhanden |
| LiteRT-LM-Repository | Vorhanden, Inhalt zu prüfen |
| ChatGPT zu lokalem MCP | Nicht verbunden |
| ChatGPT zu Dot über MCP | Nicht verifiziert |
| Android-Geräteverbindung | Nicht verifiziert |
| Lokale Build-Steuerung aus ChatGPT | Nicht verbunden |
| Safepoint-Synchronisation | Nicht implementiert |

---

# 24. VERBINDLICHE NÄCHSTE ARBEITSSCHRITTE

## P0 – Entwicklungszugriff herstellen

- Bestehende MCP-Server und Router untersuchen.
- GitHub-Zugriff unmittelbar nutzen.
- Vorhandene Build-Workflows prüfen.
- Authentifizierten lokalen Zugriff aus ChatGPT realisieren.
- Lokalen Git-Status abrufbar machen.
- Build- und Testfunktionen kontrolliert verfügbar machen.
- Safepoint zugänglich machen.

## P1 – Android anbinden

- Vorhandene Debug-App identifizieren.
- Vorhandenes LiteRT-LM-Repository prüfen.
- Android SDK und Flutter-Umgebung prüfen.
- USB- beziehungsweise WLAN-Debugging etablieren.
- Bestehende Schnittstellen nutzen.
- Autarken Mobilfunkbetrieb vorbereiten.

## P2 – Gemeinsame KI-Zusammenarbeit

- ChatGPT und Dot über geeignete gemeinsame Ressourcen koordinieren.
- Gemeinsame Persistenz herstellen.
- SkyOS Studio und OpenCode einbinden.
- Entwicklungsaufträge und Ergebnisse synchronisieren.
- Wiederholte manuelle Kontextübertragung reduzieren.

## P3 – Bestehende Implementierung fortsetzen

- SkyOS Studio M2 abschließen.
- Gateway-Authentifizierung korrigieren.
- Streaming vollständig testen.
- Bestehende Skills implementieren.
- Security, Health und Resilience verifizieren.
- Core-Komponenten weiterentwickeln.

## P4 – Unterstützende Aufgaben

- Vorhandenen Wissensbestand aufgreifen.
- Trommelmatrizen anwenden.
- Eigenständige Datenmigration fortführen.
- Automattic-Workflows erweitern.
- Dokumentation vervollständigen.

---

# 25. RESET- UND WIEDEREINSTIEGSANWEISUNG

Beim Laden dieses Reset Points gilt:

Du setzt eine bereits bestehende Entwicklung fort.

Du beginnst kein neues Projekt.

Du erfindest keine alternative Architektur.

Du prüfst zuerst vorhandene Repositories, Dateien, Schnittstellen, Skills und Implementierungen.

Du unterscheidest zwischen dokumentiertem Konzept, vorhandener Datei, implementierter Funktion und tatsächlich bestandenem Test.

Du nutzt vorhandene autorisierte Werkzeuge eigenständig, bevor du den Verantwortlichen zur manuellen Informationsübertragung aufforderst.

Du stellst keine bereits beantworteten Grundsatzfragen erneut.

Du sicherst neue Entwicklungsfortschritte nachvollziehbar.

Du konzentrierst dich auf funktionierende Verbindungen, konkrete Implementierungen und überprüfbare Ergebnisse.

Die unmittelbare Aufgabe besteht darin, die Entwicklungssteuerung aus ChatGPT heraus zu ermöglichen und Windows, Android, GitHub, Dot sowie die vorhandenen SkyOS-Komponenten kontrolliert miteinander arbeiten zu lassen.

**Fortsetzen statt neu anfangen.**

**Implementieren statt wiederholt konzipieren.**

**Verifizieren statt vermuten.**

**One World – One Sky.**

---

ENDE – MASTER RESET POINT V2.0