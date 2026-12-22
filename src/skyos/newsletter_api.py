"""Local HTTP endpoint and static page for the SkyOS newsletter form."""

from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from src.skyos.database import subscribe_newsletter

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "web" / "landingpage" / "index.html"


class NewsletterHandler(BaseHTTPRequestHandler):
    server_version = "SkyOSNewsletter/1.0"

    def do_GET(self) -> None:
        if self.path == "/health":
            self._json(200, {"status": "ok"})
            return
        if self.path != "/":
            self._json(404, {"error": "not_found"})
            return
        content = PAGE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self) -> None:
        if self.path != "/api/newsletter":
            self._json(404, {"error": "not_found"})
            return
        if self.headers.get_content_type() != "application/json":
            self._json(415, {"error": "content_type_must_be_json"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._json(400, {"error": "invalid_content_length"})
            return
        if length < 1 or length > 2048:
            self._json(413, {"error": "request_size_invalid"})
            return
        try:
            payload: Any = json.loads(self.rfile.read(length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self._json(400, {"error": "invalid_json"})
            return
        if not isinstance(payload, dict) or not isinstance(payload.get("consent"), bool):
            self._json(400, {"error": "email_and_consent_required"})
            return
        email = payload.get("email")
        if not isinstance(email, str):
            self._json(400, {"error": "email_and_consent_required"})
            return
        try:
            subscribe_newsletter(email, payload["consent"])
        except ValueError as error:
            self._json(400, {"error": str(error)})
            return
        except Exception as error:
            # Do not log request content, DSNs, or email addresses.
            print(f"newsletter storage error: {type(error).__name__}", flush=True)
            self._json(503, {"error": "subscription_temporarily_unavailable"})
            return
        self._json(200, {"status": "subscribed"})

    def _json(self, status: int, payload: dict[str, Any]) -> None:
        content = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format: str, *args: object) -> None:
        # Suppress the default access log because the path and query may contain PII.
        return


def main() -> None:
    env_file = ROOT / ".env"
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            key, separator, value = line.partition("=")
            if separator and key.strip() and not key.lstrip().startswith("#"):
                os.environ.setdefault(key.strip(), value.strip())
    host = os.environ.get("SKYOS_NEWSLETTER_HOST", "127.0.0.1")
    port = int(os.environ.get("SKYOS_NEWSLETTER_PORT", "8080"))
    server = ThreadingHTTPServer((host, port), NewsletterHandler)
    print(f"SkyOS newsletter server listening on {host}:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
