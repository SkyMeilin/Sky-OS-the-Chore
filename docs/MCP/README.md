# SkyOS MCP

Die MCP-Bausteine liegen zusammengeführt unter `src/MCP/`:

- `src/MCP/mcp_server.py` – aktives FastMCP-Gateway (stdio), verbunden über
  `.vscode/mcp.json`.
- `src/MCP/mcp-server.py` – minimaler Legacy-JSON-RPC-Server (stdio).
- `src/MCP/mcp_router.py` – Router für Legacy-Ziele.

Der Self-Test `src/skyos_agent_bridge.py` prüft Handshake, Tool-Liste und
Router-Syntax. Die Tests liegen unter `tests/test_agent_bridge.py` und
`tests/test_mcp.py`.
