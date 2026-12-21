"""Minimaler MCP-Server (Model Context Protocol) ueber stdio.

JSON-RPC 2.0, nur Standardbibliothek. Start:

    python mcp-server.py

Antwortet auf initialize, tools/list und tools/call.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

PROTOCOL_VERSION = "2024-11-05"
SERVER_NAME = "skyos"
ROOT = Path(__file__).resolve().parent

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
    {
        "name": "workspace_status",
        "description": "Liefert den Projektstamm und Git-Status des SkyOS-Workspaces.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "list_files",
        "description": "Listet relative Dateipfade im Workspace (ohne versteckte Ordner).",
        "inputSchema": {
            "type": "object",
            "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 500}},
            "additionalProperties": False,
        },
    },
]


def workspace_status() -> dict[str, Any]:
    """Git-Status lesen; keine Dateien werden verändert."""
    try:
        result = subprocess.run(
            ["git", "status", "--short"], cwd=ROOT, capture_output=True,
            text=True, timeout=10, check=True,
        )
        return {"root": str(ROOT), "git_status": result.stdout.splitlines()}
    except (OSError, subprocess.SubprocessError) as error:
        return {"root": str(ROOT), "git_status_error": str(error)}


def list_files(limit: int = 200) -> list[str]:
    """Workspace-Dateien relativ listen, versteckte Bäume auslassen."""
    safe_limit = max(1, min(int(limit), 500))
    ignored = {".git", ".gradle", ".kotlin", "build", "node_modules", "__pycache__"}
    files: list[str] = []
    for current, dirs, names in os.walk(ROOT, followlinks=False):
        dirs[:] = [name for name in dirs if name not in ignored and not name.startswith(".")]
        for name in sorted(names):
            path = Path(current) / name
            if path.is_symlink():
                continue
            files.append(path.relative_to(ROOT).as_posix())
            if len(files) >= safe_limit:
                return files
    return files


def project_info() -> dict[str, Any]:
    """Manifest des Projektstamms lesen (ohne Fehler, wenn nicht vorhanden)."""
    from pathlib import Path

    manifest = Path(__file__).resolve().parent / "skyos_manifest.json"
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
        if name == "workspace_status":
            return {"content": [{"type": "text", "text": json.dumps(workspace_status(), ensure_ascii=False)}]}
        if name == "list_files":
            return {"content": [{"type": "text", "text": json.dumps(list_files(params.get("limit", 200)), ensure_ascii=False)}]}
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
