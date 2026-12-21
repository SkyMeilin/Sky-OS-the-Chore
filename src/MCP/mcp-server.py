"""Minimaler MCP-Server (Model Context Protocol) ueber stdio.

JSON-RPC 2.0, nur Standardbibliothek. Start:

    python mcp-server.py

Antwortet auf initialize, tools/list und tools/call.
"""
from __future__ import annotations

import json
import sys
from typing import Any

PROTOCOL_VERSION = "2024-11-05"
SERVER_NAME = "skyos"

TOOLS: list[dict[str, Any]] = [
    {
        "name": "ping",
        "description": "Prueft, ob der Server antwortet.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "project_info",
        "description": "Liefert Name und Version aus skyos_manifest.json.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


def project_info() -> dict[str, Any]:
    """Manifest des Projektstamms lesen (ohne Fehler, wenn nicht vorhanden)."""
    from pathlib import Path

    manifest = Path(__file__).resolve().parents[2] / "skyos_manifest.json"
    if manifest.exists():
        return json.loads(manifest.read_text(encoding="utf-8"))
    return {"name": "SkyOS", "version": "unbekannt"}


def handle(method: str, params: dict[str, Any]) -> Any:
    """Ein JSON-RPC-Methodenaufruf beantworten."""
    if method == "initialize":
        return {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": SERVER_NAME, "version": "0.1.0"},
        }
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method == "tools/call":
        name = params.get("name")
        if name == "ping":
            return {"content": [{"type": "text", "text": "pong"}]}
        if name == "project_info":
            info = project_info()
            return {
                "content": [
                    {
                        "type": "text",
                        "text": f"{info.get('name')} {info.get('version')}",
                    }
                ]
            }
        raise ValueError(f"unbekanntes Tool: {name}")
    raise ValueError(f"unbekannte Methode: {method}")


def main() -> int:
    """JSON-RPC-Requests zeilenweise von stdin lesen und beantworten."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            continue
        response: dict[str, Any] = {"jsonrpc": "2.0", "id": request.get("id")}
        try:
            response["result"] = handle(request.get("method", ""), request.get("params") or {})
        except (ValueError, KeyError) as error:
            response["error"] = {"code": -32601, "message": str(error)}
        sys.stdout.write(json.dumps(response) + "\n")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
