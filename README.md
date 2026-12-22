# SkyOS

SkyOS is a multi-platform workspace with a Compose Multiplatform app, local model utilities, and development tooling.

## Project direction

The current architecture and priorities are documented in [the Master Reset Point](docs/MASTER_RESET_POINT_V2.md). It is the planning reference; its reported component statuses still need verification against the implementations.

## MCP development tools

The VS Code MCP entry in `.vscode/mcp.json` launches the workspace-root `mcp-server.py` using Python. Available tools provide read-only workspace status, file listing and search, file reading, and Git diff/log access. Build and test actions accept only allowlisted targets and require an explicit `confirm: true` argument.

For MCP configuration changes, reload the MCP server in VS Code after saving the file.

## Local model example

The optional Python example in `src/` uses an Ollama-compatible local API. In PowerShell, set the model for the current terminal and pass a prompt:

```powershell
$env:SKYOS_MODEL = "gemma3:1b"
python .\src\main.py "Wobei kannst du mir helfen?"
```

Set `SKYOS_MODEL_URL` only when the server does not use the default local address.

## PostgreSQL and Hugging Face

Copy `.env.example` to `.env`, then set `POSTGRES_USER` and `POSTGRES_PASSWORD` locally. Start PostgreSQL with:

```powershell
docker compose up -d postgres
```

The root MCP server exposes `postgres_status` for a local connectivity check. Hugging Face model metadata is available through `huggingface_model_metadata`; the call requires the MCP argument `confirm_external: true` before it contacts `huggingface.co`. Set `HF_TOKEN` in the local `.env` only when private model access is required.

## Lead intake

PostgreSQL stores lead name, email, company, status, and creation time. The MCP tools `create_lead` and `list_leads` require `confirm_policy: true` before writing or returning contact data. SQL values are parameterized; the database URL is never returned by status tools.

## Newsletter landing page

Start the local page and API with `.\.venv\Scripts\python.exe -m src.skyos.newsletter_api`, then open `http://127.0.0.1:8080`. The server reads database settings from the ignored local `.env`. The form requires an explicit newsletter opt-in and stores only the email address and consent timestamp. It binds to localhost by default. Docker Compose also defines the `newsletter` service for container deployment.
