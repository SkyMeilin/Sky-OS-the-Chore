# SkyOS implementation coverage

This document tracks the Reset Point against files and checks observed in this workspace. A file or configuration is not treated as a working integration until its behavior has been exercised.

## P0 — Development control

| Capability | Workspace evidence | Status |
|---|---|---|
| Workspace status, file listing, file read and search | Root `mcp-server.py`; five unit tests | Implemented locally; MCP JSON-RPC calls exercised |
| Git status, diff and log | Root `mcp-server.py` | Implemented locally; calls exercised |
| GitHub authentication status | `github_status` in root `mcp-server.py` | Implemented locally; reports CLI unauthenticated in this environment |
| Build and test actions | Allowlisted `run_build` and `run_tests` | Implemented behind `confirm: true`; not run through MCP |
| Build/test output retrieval | `build_logs` | Implemented; no persisted run yet |
| Safepoint read and append-only update | `read_safepoint`, `update_safepoint` | Implemented; update has confirmation gate |
| PostgreSQL container | `postgres` service in `docker-compose.yml` | Running locally; Docker healthcheck is healthy |
| Python PostgreSQL access | `src/skyos/database.py` via Psycopg 3 | Verified through MCP: `configured=true`, `connected=true` |
| Hugging Face model metadata | `src/skyos/huggingface.py` and MCP tool | Dependency installed; external call remains behind policy confirmation |
| VS Code MCP wiring | `.vscode/mcp.json` launches root `mcp-server.py` | Config parsed; server protocol exercised directly |
| GitHub workflow | `.github/workflows/ci.yml` runs Python and structure checks | Updated locally; remote Actions run not verified |

## P1 — Android

| Capability | Workspace evidence | Status |
|---|---|---|
| Android app source | `composeApp/src/androidMain` and `commonMain` | Present; build not verified in this pass |
| ADB device discovery | `device_status` tool | Implemented; blocked because `adb` is not on PATH |
| LiteRT-LM repository/runtime | No linked integration found in the inspected project files | Not verified |

## P2 — Shared AI collaboration

| Capability | Workspace evidence | Status |
|---|---|---|
| ChatGPT to local MCP | VS Code MCP config and local server | Workspace-side config exists; external ChatGPT connection not verified |
| ChatGPT and Dot shared MCP | No configured connection found | Not implemented/verified |
| Shared persistent work state | Safepoint file and append-only update tool | Local only; cross-agent synchronization not implemented |

## P3 — Existing application and services

| Capability | Workspace evidence | Status |
|---|---|---|
| Compose Multiplatform app | Android, desktop and Wasm source sets | Present; full Gradle build not run |
| Department definitions | `departments.yaml` and 15 individual Markdown files | Created from supplied table; registry and files validated |
| Technical capability domains | `capability_domains.yaml` | 15 entries recorded; implementation mapping remains open |
| Gateway authentication, streaming, health and resilience | Existing project components require dedicated behavior review | Not verified in this pass |

## P4 — Supporting work

| Capability | Workspace evidence | Status |
|---|---|---|
| Python tests | `tests/test_mcp_server.py` | Five tests pass |
| Project structure check | `tools/node/check-project.mjs` | Passes |
| Data migration and Automattic workflows | No current integration verification recorded | Not verified |

## Next implementation order

1. Run the allowlisted Android debug build and the MCP test action after an explicit confirmation gate.
2. Verify workflow syntax and inspect the resulting GitHub Actions run once GitHub authentication is available.
3. Map each technical capability domain to existing modules and mark implemented behavior with evidence.
4. Inspect the existing Android/LiteRT-LM and gateway implementations before adding integrations.
5. Add shared ChatGPT/Dot persistence only after the actual authorized connectors and endpoints are identified.
