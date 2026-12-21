"""SkyOS HTTP-App (Standardbibliothek, ohne externe Abhaengigkeiten).

Endpunkte:
    GET  /                     Service-Info
    GET  /health               Health-Check
    GET  /status               Manifest, Komponenten, WORM-Status, Fortschritt
    GET  /api/components       Verfuegbarkeit der Kernkomponenten
    GET  /api/progress         12 Aktionskarten (SQLite)
    GET  /api/worm/verify      Integritaet der Hash-Kette
    GET  /api/worm/entries     letzte Ledger-Eintraege (neueste zuerst)
    GET  /api/seal             Dokument-Versiegelung pruefen
    POST /api/worm/entries     Eintrag anhaengen (append-only)

Start:
    python app.py --host 127.0.0.1 --port 8080
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from skyos.progress_tracker import ProgressTracker  # noqa: E402
from skyos.seal import verify_seal  # noqa: E402
from skyos.worm_ledger import append_event, ledger_path, read_entries, verify_chain  # noqa: E402
MANIFEST_PATH = ROOT / "skyos_manifest.json"
EVENT_TYPE_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,79}$")

COMPONENT_FILES: dict[str, str] = {
    "system-orchestrator": "src/skyos/orchestrator.py",
    "worm-ledger": "src/skyos/worm_ledger.py",
    "sed-security-agent": "src/skyos/security_agent.py",
    "progress-tracker": "src/skyos/progress_tracker.py",
    "bos-container-planner": "src/skyos/bos_container.py",
    "four-stage-lab": "src/skyos/labor_prinzip.py",
    "agent-bridge": "src/skyos_agent_bridge.py",
    "skyos-mcp-gateway": "src/MCP/mcp_server.py",
    "legacy-mcp-router": "src/MCP/mcp_router.py",
    "knowledge-base": "docs/ALLGEMEINE_WISSENSDATENBANK_PASCAL.md",
}


def _manifest() -> dict[str, Any]:
    try:
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"name": "SkyOS", "version": "unbekannt"}


def component_status() -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for name, relative in COMPONENT_FILES.items():
        path = ROOT / relative
        result.append({"name": name, "path": relative, "present": path.exists(), "bytes": path.stat().st_size if path.exists() else 0})
    return result


def status_payload(ledger: str | Path | None = None, db: str | Path | None = None) -> dict[str, Any]:
    manifest = _manifest()
    chain = verify_chain(ledger)
    try:
        progress = ProgressTracker(db).summary()
        progress_summary: dict[str, Any] = {
            "count": progress["count"],
            "average_percent": progress["average_percent"],
            "status_counts": progress["status_counts"],
        }
    except Exception as error:  # noqa: BLE001 - Status darf nicht abstuerzen
        progress_summary = {"error": str(error)}
    seal = verify_seal(ledger=ledger)
    return {
        "service": "SkyOS",
        "name": manifest.get("name", "SkyOS"),
        "version": manifest.get("version", "unbekannt"),
        "platforms": manifest.get("platforms", []),
        "status": "ok" if chain["valid"] else "degraded",
        "ledger": {"path": str(ledger_path(ledger)), **chain},
        "seal": {"valid": seal.get("valid", False), "reason": seal.get("reason", "")},
        "progress": progress_summary,
        "components": component_status(),
    }


class SkyOSHandler(BaseHTTPRequestHandler):
    server_version = "SkyOS/0.1"

    @property
    def ledger(self) -> str | None:
        return getattr(self.server, "ledger_path", None)

    @property
    def database(self) -> str | None:
        return getattr(self.server, "db_path", None)

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        if os.getenv("SKYOS_HTTP_LOG", "").strip():
            super().log_message(format, *args)

    def _send_json(self, payload: Any, status: int = HTTPStatus.OK) -> None:
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(int(status))
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)

        if path in ("/", "/health", "/status"):
            self._send_json(status_payload(self.ledger, self.database))
            return
        if path == "/api/components":
            self._send_json({"components": component_status()})
            return
        if path == "/api/progress":
            self._send_json(ProgressTracker(self.database).summary())
            return
        if path == "/api/worm/verify":
            self._send_json(verify_chain(self.ledger))
            return
        if path == "/api/worm/entries":
            try:
                limit = max(1, min(1000, int(query.get("limit", ["100"])[0])))
            except ValueError:
                limit = 100
            entries = read_entries(self.ledger, limit=limit)
            self._send_json({"path": str(ledger_path(self.ledger)), "count": len(entries), "entries": list(reversed(entries))})
            return
        if path == "/api/seal":
            self._send_json(verify_seal(ledger=self.ledger))
            return
        self._send_json({"error": "nicht gefunden", "path": path}, status=HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path != "/api/worm/entries":
            self._send_json({"error": "nicht gefunden"}, status=HTTPStatus.NOT_FOUND)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > 65536:
            self._send_json({"error": "ungueltige Content-Length"}, status=HTTPStatus.BAD_REQUEST)
            return
        try:
            body = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json({"error": "ungueltiges JSON"}, status=HTTPStatus.BAD_REQUEST)
            return
        if not isinstance(body, dict):
            self._send_json({"error": "JSON-Objekt erwartet"}, status=HTTPStatus.BAD_REQUEST)
            return
        event_type = body.get("event_type", "")
        payload = body.get("payload", {})
        actor = body.get("actor", "api")
        if not isinstance(event_type, str) or not EVENT_TYPE_RE.match(event_type):
            self._send_json({"error": "event_type ungueltig"}, status=HTTPStatus.BAD_REQUEST)
            return
        if not isinstance(payload, dict) or not isinstance(actor, str):
            self._send_json({"error": "payload/actor ungueltig"}, status=HTTPStatus.BAD_REQUEST)
            return
        entry = append_event(event_type, payload, actor=actor[:80], path=self.ledger)
        self._send_json(entry, status=HTTPStatus.CREATED)


def create_server(
    host: str = "127.0.0.1",
    port: int = 8080,
    ledger: str | Path | None = None,
    db: str | Path | None = None,
) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer((host, port), SkyOSHandler)
    server.ledger_path = str(ledger) if ledger is not None else None
    server.db_path = str(db) if db is not None else None
    return server


def _env_port() -> int:
    raw = os.getenv("BACKEND_PORT", "").strip()
    try:
        return int(raw) if raw else 8080
    except ValueError:
        return 8080


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="SkyOS HTTP-App")
    parser.add_argument("--host", default=os.getenv("SKYOS_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=_env_port())
    parser.add_argument("--ledger", default=None)
    parser.add_argument("--db", default=None)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    server = create_server(args.host, args.port, args.ledger, args.db)
    address = f"http://{args.host}:{args.port}"
    print(f"SkyOS-App laeuft auf {address} (Ledger: {ledger_path(args.ledger)})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
