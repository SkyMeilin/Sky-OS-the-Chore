# SkyOS workspace layout

## Git markers and Python package markers

- The single Git repository root is `C:/SkyMeilin/SkyOS`; its metadata stays in the root `.git/` directory.
- The root `.gitattributes` applies shared text and line-ending rules. A nested `.gitattributes` is only for a subproject that needs different rules.
- `.gitkeep` is only an empty-directory placeholder. Keep one in an intentionally empty directory; remove it only after real files are added and the placeholder is no longer needed.
- `__init__.py` marks a Python import package. Do not create it in `.vscode/`, `.gradle/`, `.github/`, or documentation folders.

## Content locations

- Workspace-wide editor configuration: `.vscode/`.
- Architecture and project specifications: `docs/`.
- Agency department registry: `docs/departments.yaml`.
- Individual department documents: `docs/departments/`.
- SkyOS technical capability areas: `docs/capability_domains.yaml`.
- Root MCP development server: `mcp-server.py`, configured by `.vscode/mcp.json`.
- Shared multiplatform UI: `composeApp/src/commonMain/`; platform entry points stay in their corresponding `androidMain/`, `desktopMain/`, and `wasmJsMain/` source sets.
