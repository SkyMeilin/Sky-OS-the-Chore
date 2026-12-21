# Dokumentenstruktur

## SkyOS

- `architecture.md` beschreibt Module, Schnittstellen und den offenen Arbeitsstand.
- `ALLGEMEINE_WISSENSDATENBANK_PASCAL.md` ist die zentrale technische Wissensdatenbank.

## Teilprojekte

Jedes Teilprojekt behaelt seine eigenen Dokumente am jeweiligen Ort:

- `Agency-Level-Up/docs/` und `Agency-Level-Up/private-docs/`
- `Sicherheitsrichtlinien/docs/` und `Sicherheitsrichtlinien/private-docs/`
- `SkyOS-Chore/docs/` und `SkyOS-Chore/private-docs/`
- Weitere Projekt-README-Dateien bleiben bei ihren jeweiligen Projekten.

`docs/` enthaelt gemeinsame, projektuebergreifende SkyOS-Dokumentation.
`private-docs/` bleibt beim jeweiligen Teilprojekt für dessen interne Dokumente.
`libs/` ist Bibliotheks- und Build-Bereich, kein Dokumentenordner.

## Zusammengefuehrte Zielstruktur

- `docs/MCP/` sammelt die Dokumentation zum SkyOS-MCP-Gateway.
- `docs/private_docs/` ist der nicht-oeffentliche Dokumentenbereich.
- `.vscode/` enthaelt MCP-Konfiguration, `docs/`, `private_docs/`, `.ollama/`
  und `.LMstudio/`.
- `src/MCP/` enthaelt Gateway, Legacy-Server und Router; `src/skyos/` die
  Kernlogik; `src/scripts/` Wartungsskripte; `src/tools/` die Projektpruefung.
- `src/docs/` und `src/private_docs/` sind die vorgesehenen Dokumentenbereiche
  im Quellcodebaum.
- `tests/` buendelt die Testsuite inklusive MCP-, Manifest- und Prompt-Tests.
