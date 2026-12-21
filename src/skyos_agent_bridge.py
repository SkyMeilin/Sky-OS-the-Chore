#!/usr/bin/env python3
"""SkyOS Agent Bridge - Self-Test fuer MCP-Server und -Router (stdio).

CI-Aufruf: ``python src/skyos_agent_bridge.py`` (Exit 0 = alle Checks OK).

Der Test startet ``src/MCP/mcp-server.py`` als Subprozess und fuehrt einen
JSON-RPC-2.0-Handshake durch: initialize, tools/list, ping, project_info.
Zusaetzlich wird geprueft, dass ``src/MCP/mcp_router.py`` syntaktisch ladbar ist.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MCP = ROOT / "src" / "MCP"
SERVER = MCP / "mcp-server.py"
ROUTER = MCP / "mcp_router.py"


class MCPStdioClient:
    def __init__(self, script: Path, timeout: float = 15.0) -> None:
        self.script = script
        self.timeout = timeout
        self._process: subprocess.Popen[str] | None = None
        self._next_id = 0

    def __enter__(self) -> "MCPStdioClient":
        self._process = subprocess.Popen(
            [sys.executable, str(self.script)],
            cwd=str(ROOT),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )
        return self

    def __exit__(self, *_exc: object) -> None:
        if self._process is None:
            return
        try:
            if self._process.stdin:
                self._process.stdin.close()
            self._process.wait(timeout=5)
        except (OSError, subprocess.TimeoutExpired):
            self._process.kill()
        finally:
            for stream in (self._process.stdin, self._process.stdout, self._process.stderr):
                if stream is not None:
                    try:
                        stream.close()
                    except OSError:
                        pass
            self._process = None

    def request(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        if self._process is None or self._process.stdin is None or self._process.stdout is None:
            raise RuntimeError("Client ist nicht gestartet")
        self._next_id += 1
        payload = {"jsonrpc": "2.0", "id": self._next_id, "method": method, "params": params or {}}
        self._process.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
        self._process.stdin.flush()
        line = self._process.stdout.readline()
        if not line:
            stderr = self._process.stderr.read() if self._process.stderr else ""
            raise RuntimeError(f"Keine Antwort auf {method}: {stderr.strip()}")
        return json.loads(line)


def run_self_test() -> tuple[bool, list[str]]:
    log: list[str] = []
    checks: list[tuple[str, bool]] = []

    if not SERVER.exists():
        return False, [f"FEHLT: {SERVER}"]
    if not ROUTER.exists():
        return False, [f"FEHLT: {ROUTER}"]

    with MCPStdioClient(SERVER) as client:
        init = client.request("initialize", {"clientInfo": {"name": "skyos-agent-bridge", "version": "0.1.0"}})
        checks.append(("mcp.initialize", init.get("result", {}).get("serverInfo", {}).get("name") == "skyos"))

        tools = client.request("tools/list")
        tool_names = {tool.get("name") for tool in tools.get("result", {}).get("tools", [])}
        checks.append(("mcp.tools/list", {"ping", "project_info"} <= tool_names))

        ping = client.request("tools/call", {"name": "ping"})
        ping_text = ping.get("result", {}).get("content", [{}])[0].get("text")
        checks.append(("mcp.tools/call.ping", ping_text == "pong"))

        info = client.request("tools/call", {"name": "project_info"})
        info_text = str(info.get("result", {}).get("content", [{}])[0].get("text", ""))
        checks.append(("mcp.tools/call.project_info", info_text.startswith("SkyOS")))

    router_source = ROUTER.read_text(encoding="utf-8")
    try:
        compile(router_source, str(ROUTER), "exec")
        checks.append(("mcp.router.syntax", True))
    except SyntaxError:
        checks.append(("mcp.router.syntax", False))

    for name, passed in checks:
        log.append(f"[{'OK' if passed else 'FEHLT'}] {name}")
    return all(passed for _, passed in checks), log


def main() -> int:
    ok, lines = run_self_test()
    for line in lines:
        print(line)
    print("Agent Bridge Self-Test: " + ("OK" if ok else "FEHLGESCHLAGEN"))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
