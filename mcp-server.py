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
    {
        "name": "read_file",
        "description": "Liest eine Textdatei relativ zum Workspace; maximal 200 KB.",
        "inputSchema": {
            "type": "object",
            "properties": {"path": {"type": "string"}},
            "required": ["path"],
            "additionalProperties": False,
        },
    },
    {
        "name": "search_files",
        "description": "Sucht einen Textausdruck in Workspace-Textdateien.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "limit": {"type": "integer", "minimum": 1, "maximum": 100},
            },
            "required": ["query"],
            "additionalProperties": False,
        },
    },
    {
        "name": "git_diff",
        "description": "Liefert den aktuellen Git-Diff; Ausgabe wird begrenzt.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "git_log",
        "description": "Liefert die letzten Git-Commits in Kurzform.",
        "inputSchema": {
            "type": "object",
            "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 50}},
            "additionalProperties": False,
        },
    },
    {
        "name": "run_build",
        "description": "Startet einen erlaubten SkyOS Build nach expliziter Bestätigung.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "enum": ["android_debug", "desktop"]},
                "confirm": {"type": "boolean"},
            },
            "required": ["target", "confirm"],
            "additionalProperties": False,
        },
    },
    {
        "name": "run_tests",
        "description": "Startet die vorhandenen Python-Tests nach expliziter Bestätigung.",
        "inputSchema": {
            "type": "object",
            "properties": {"confirm": {"type": "boolean"}},
            "required": ["confirm"],
            "additionalProperties": False,
        },
    },
    {
        "name": "read_safepoint",
        "description": "Liest den SkyOS Master Reset Point im Projektordner docs/.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "update_safepoint",
        "description": "Haengt nach ausdruecklicher Bestaetigung einen Statusvermerk an docs/safepoint_updates.md an.",
        "inputSchema": {
            "type": "object",
            "properties": {"note": {"type": "string", "minLength": 1, "maxLength": 4000}, "confirm": {"type": "boolean"}},
            "required": ["note", "confirm"],
            "additionalProperties": False,
        },
    },
    {
        "name": "build_logs",
        "description": "Liest das zuletzt gespeicherte Build- oder Testergebnis.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "device_status",
        "description": "Fragt verbundene Android-Geraete ueber ADB lesend ab.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "github_status",
        "description": "Prueft lokale GitHub-CLI-Anmeldung und Git-Remote-Konfiguration, ohne Tokens auszugeben.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "postgres_status",
        "description": "Prueft PostgreSQL lokal, ohne DATABASE_URL oder Daten auszugeben.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "huggingface_model_metadata",
        "description": "Laedt nach expliziter Freigabe Metadaten zu einer Hugging-Face-Modell-ID.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "model_id": {"type": "string", "minLength": 1, "maxLength": 200},
                "confirm_external": {"type": "boolean"},
            },
            "required": ["model_id", "confirm_external"],
            "additionalProperties": False,
        },
    },
    {
        "name": "create_lead",
        "description": "Speichert lokale Kontaktdaten erst nach ausdruecklicher Freigabe.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "minLength": 1, "maxLength": 160},
                "email": {"type": "string", "minLength": 3, "maxLength": 320},
                "company": {"type": "string", "maxLength": 200},
                "confirm_policy": {"type": "boolean"},
            },
            "required": ["name", "email", "confirm_policy"],
            "additionalProperties": False,
        },
    },
    {
        "name": "list_leads",
        "description": "Liest lokale Lead-Kontaktdaten erst nach ausdruecklicher Freigabe.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "minimum": 1, "maximum": 100},
                "confirm_policy": {"type": "boolean"},
            },
            "required": ["confirm_policy"],
            "additionalProperties": False,
        },
    },
]


def workspace_status() -> dict[str, Any]:
    """Git-Status lesen; keine Dateien werden verändert."""
    try:
        branch = git_read("branch", "--show-current").strip()
        head = git_read("log", "-1", "--format=%h %s").strip()
        status = git_read("status", "--short").splitlines()
        return {"root": str(ROOT), "branch": branch, "head": head, "git_status": status}
    except (OSError, subprocess.SubprocessError) as error:
        return {"root": str(ROOT), "git_status_error": str(error)}


def git_read(*args: str, timeout: float = 10) -> str:
    result = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True,
        timeout=timeout, check=True,
    )
    return result.stdout


def run_checked(command: list[str], confirm: bool, timeout: int = 900) -> dict[str, Any]:
    if confirm is not True:
        return {"status": "human_gate_required", "preview": command}
    try:
        result = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True, timeout=timeout,
        )
        report = {
            "status": "completed" if result.returncode == 0 else "failed",
            "exit_code": result.returncode,
            "stdout": result.stdout[-20_000:],
            "stderr": result.stderr[-20_000:],
        }
        logs = ROOT / "logs"
        logs.mkdir(exist_ok=True)
        (logs / "last-build-or-test.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return report
    except (OSError, subprocess.SubprocessError) as error:
        return {"status": "error", "detail": str(error)}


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


def workspace_file(relative_path: str) -> Path:
    """Resolve a file path without allowing traversal or symlink escape."""
    candidate = (ROOT / relative_path).resolve(strict=True)
    if not candidate.is_relative_to(ROOT) or not candidate.is_file():
        raise ValueError("Pfad muss eine Datei innerhalb des Workspaces sein")
    if candidate.stat().st_size > 200_000:
        raise ValueError("Datei ist groesser als 200 KB")
    return candidate


def read_file(relative_path: str) -> str:
    return workspace_file(relative_path).read_text(encoding="utf-8")


def search_files(query: str, limit: int = 30) -> list[dict[str, Any]]:
    if not query.strip():
        raise ValueError("Suchtext darf nicht leer sein")
    matches: list[dict[str, Any]] = []
    for relative in list_files(500):
        path = ROOT / relative
        if path.suffix.lower() not in {".py", ".md", ".json", ".yaml", ".yml", ".toml", ".txt", ".ts", ".tsx", ".kt", ".kts"}:
            continue
        try:
            content = workspace_file(relative).read_text(encoding="utf-8")
        except (OSError, UnicodeError, ValueError):
            continue
        for line_number, line in enumerate(content.splitlines(), 1):
            if query.casefold() in line.casefold():
                matches.append({"path": relative, "line": line_number, "text": line[:500]})
                if len(matches) >= max(1, min(int(limit), 100)):
                    return matches
    return matches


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
        arguments = params.get("arguments", {})
        if not isinstance(arguments, dict):
            raise ValueError("arguments muss ein Objekt sein")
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
            return {"content": [{"type": "text", "text": json.dumps(list_files(arguments.get("limit", 200)), ensure_ascii=False)}]}
        if name == "read_file":
            return {"content": [{"type": "text", "text": read_file(str(arguments.get("path", "")))}]}
        if name == "search_files":
            results = search_files(str(arguments.get("query", "")), arguments.get("limit", 30))
            return {"content": [{"type": "text", "text": json.dumps(results, ensure_ascii=False)}]}
        if name == "git_diff":
            diff = git_read("diff", "--no-ext-diff", "--", timeout=10)
            return {"content": [{"type": "text", "text": diff[:50_000]}]}
        if name == "git_log":
            count = max(1, min(int(arguments.get("limit", 10)), 50))
            log = git_read("log", f"-{count}", "--oneline", "--decorate")
            return {"content": [{"type": "text", "text": log}]}
        if name == "run_build":
            target = arguments.get("target")
            tasks = {
                "android_debug": "assembleDebug",
                "desktop": "composeApp:compileKotlinDesktop",
            }
            if target not in tasks:
                raise ValueError("Buildziel nicht erlaubt")
            result = run_checked([str(ROOT / "gradlew.bat"), tasks[target]], arguments.get("confirm") is True)
            return {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}]}
        if name == "run_tests":
            result = run_checked([sys.executable, "-m", "unittest", "discover", "-s", "tests"], arguments.get("confirm") is True)
            return {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}]}
        if name == "read_safepoint":
            safe_point = ROOT / "docs" / "MASTER_RESET_POINT_V2.md"
            return {"content": [{"type": "text", "text": read_file(safe_point.relative_to(ROOT).as_posix())}]}
        if name == "update_safepoint":
            note = str(arguments.get("note", "")).strip()
            if not note:
                raise ValueError("Statusvermerk darf nicht leer sein")
            if len(note) > 4000:
                raise ValueError("Statusvermerk darf maximal 4000 Zeichen lang sein")
            if arguments.get("confirm") is not True:
                return {"content": [{"type": "text", "text": json.dumps({"status": "human_gate_required", "target": "docs/safepoint_updates.md", "note": note}, ensure_ascii=False)}]}
            destination = ROOT / "docs" / "safepoint_updates.md"
            with destination.open("a", encoding="utf-8", newline="\n") as stream:
                stream.write(f"\n## Status update\n\n{note}\n")
            return {"content": [{"type": "text", "text": "Statusvermerk angehaengt."}]}
        if name == "build_logs":
            log_file = ROOT / "logs" / "last-build-or-test.json"
            if not log_file.is_file():
                return {"content": [{"type": "text", "text": "Noch kein bestaetigter Build- oder Testlauf gespeichert."}]}
            return {"content": [{"type": "text", "text": log_file.read_text(encoding="utf-8")}]}
        if name == "device_status":
            try:
                result = subprocess.run(
                    ["adb", "devices", "-l"], cwd=ROOT, capture_output=True,
                    text=True, timeout=10, check=True,
                )
                status = {"available": True, "devices": result.stdout.splitlines()[1:]}
            except FileNotFoundError:
                status = {"available": False, "detail": "adb wurde im PATH nicht gefunden"}
            except subprocess.SubprocessError as error:
                status = {"available": False, "detail": str(error)}
            return {"content": [{"type": "text", "text": json.dumps(status, ensure_ascii=False)}]}
        if name == "github_status":
            remotes = git_read("remote", "-v").splitlines()
            try:
                auth = subprocess.run(
                    ["gh", "auth", "status"], cwd=ROOT, capture_output=True,
                    text=True, timeout=10,
                )
                authenticated = auth.returncode == 0
                detail = "GitHub CLI angemeldet" if authenticated else "GitHub CLI nicht angemeldet"
            except FileNotFoundError:
                authenticated = False
                detail = "GitHub CLI (gh) wurde im PATH nicht gefunden"
            except subprocess.SubprocessError:
                authenticated = False
                detail = "GitHub-CLI-Status konnte nicht gelesen werden"
            return {"content": [{"type": "text", "text": json.dumps({"authenticated": authenticated, "detail": detail, "remotes": remotes}, ensure_ascii=False)}]}
        if name == "postgres_status":
            from src.skyos.database import database_status

            return {"content": [{"type": "text", "text": json.dumps(database_status(), ensure_ascii=False)}]}
        if name == "huggingface_model_metadata":
            model_id = str(arguments.get("model_id", "")).strip()
            if arguments.get("confirm_external") is not True:
                return {
                    "content": [{"type": "text", "text": json.dumps({
                        "status": "policy_gate_required",
                        "destination": "huggingface.co",
                        "request": {"model_id": model_id, "fields": "public model metadata"},
                    }, ensure_ascii=False)}]
                }
            from src.skyos.huggingface import model_metadata

            try:
                result = model_metadata(model_id)
            except (ValueError, RuntimeError) as error:
                result = {"status": "error", "detail": str(error)}
            except Exception as error:
                result = {"status": "error", "error_type": type(error).__name__}
            return {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False)}]}
        if name == "create_lead":
            if arguments.get("confirm_policy") is not True:
                preview = {key: arguments.get(key, "") for key in ("name", "email", "company")}
                return {"content": [{"type": "text", "text": json.dumps({"status": "policy_gate_required", "destination": "local PostgreSQL", "preview": preview}, ensure_ascii=False)}]}
            from src.skyos.database import create_lead

            lead_id = create_lead(
                str(arguments.get("name", "")), str(arguments.get("email", "")),
                str(arguments.get("company", "")),
            )
            return {"content": [{"type": "text", "text": json.dumps({"status": "created", "id": lead_id})}]}
        if name == "list_leads":
            if arguments.get("confirm_policy") is not True:
                return {"content": [{"type": "text", "text": json.dumps({"status": "policy_gate_required", "data_class": "lead contact information"})}]}
            from src.skyos.database import list_leads

            rows = list_leads(arguments.get("limit", 20))
            return {"content": [{"type": "text", "text": json.dumps(rows, ensure_ascii=False)}]}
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
