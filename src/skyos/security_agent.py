"""Sicherheits-Agent: PII-Filterung, Secrets-Schutz, Kommando-Guard.

Reine Standardbibliothek; arbeitet deterministisch auf Text und Befehlen.
Grundlage: DSGVO Art. 25 (Privacy by Design), Secrets-Schutz und die
Sandbox-Regeln der SkyOS-Orchestrierung.
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"(?<!\w)(?:\+49[\s\-/]?|0)[1-9][0-9\s\-/]{6,}[0-9](?!\w)")
IBAN_RE = re.compile(r"\bDE\d{2}(?:\s?\d{4}){4}\s?\d{2}\b")

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("stripe-secret", re.compile(r"\bsk_(?:live|test)_[A-Za-z0-9]{10,}\b")),
    ("huggingface-token", re.compile(r"\bhf_[A-Za-z0-9]{20,}\b")),
    ("github-pat", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("gravatar-token", re.compile(r"\bGRAVATAR_API_KEY\s*=\s*(?!<)[^\s\"'#]{8,}")),
    ("env-secret-assignment", re.compile(r"\b(?:HF_TOKEN|STRIPE_SECRET_KEY|OPENAI_API_KEY|CRM_SECRET)\s*=\s*(?!<)[^\s\"'#]{8,}")),
)

REDACTIONS: tuple[tuple[str, re.Pattern[str], str], ...] = (
    ("secret", SECRET_PATTERNS[0][1], "[SECRET]"),
    ("secret", SECRET_PATTERNS[1][1], "[SECRET]"),
    ("secret", SECRET_PATTERNS[2][1], "[SECRET]"),
    ("secret", SECRET_PATTERNS[3][1], "[SECRET]"),
    ("secret", SECRET_PATTERNS[4][1], "GRAVATAR_API_KEY=[SECRET]"),
    ("secret", SECRET_PATTERNS[5][1], "[SECRET]"),
    ("pii", IBAN_RE, "[IBAN]"),
    ("pii", EMAIL_RE, "[EMAIL]"),
    ("pii", PHONE_RE, "[PHONE]"),
)

BLOCKED_COMMANDS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("destruktives-loeschen", re.compile(r"\brm\s+-[a-z]*r[a-z]*f|\brm\s+-[a-z]*f[a-z]*r\b|\bRemove-Item\b[^\n]*-Recurse|\bdel\s+/[fsq]|\brmdir\s+/s", re.IGNORECASE)),
    ("formatierung", re.compile(r"\b(?:mkfs(?:\.\w+)?|format)\s+[a-z]:", re.IGNORECASE)),
    ("system-abschalten", re.compile(r"\b(?:shutdown|reboot|halt|poweroff)\b", re.IGNORECASE)),
    ("git-geschichte", re.compile(r"\bgit\s+(?:reset\s+--hard|push\s+--force|filter-repo|clean\s+-[a-z]*f)", re.IGNORECASE)),
    ("remote-code-ausfuehrung", re.compile(r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:ba|z)?sh\b|\bInvoke-Expression\b", re.IGNORECASE)),
    ("sandbox-ausbruch", re.compile(r"(?:^|[\s/\\])\.\.(?:$|[\s/\\])")),
)


def _mask(value: str) -> str:
    if len(value) <= 6:
        return "***"
    return f"{value[:4]}…({len(value)} Zeichen)"


@dataclass
class Finding:
    category: str
    rule: str
    line: int
    excerpt: str

    def as_dict(self) -> dict[str, Any]:
        return {"category": self.category, "rule": self.rule, "line": self.line, "excerpt": self.excerpt}


@dataclass
class SecurityAgent:
    """Prueft Texte auf Secrets/PII und Befehle auf erlaubte Muster."""

    findings: list[Finding] = field(default_factory=list[Finding])

    def scan_text(self, text: str) -> list[Finding]:
        results: list[Finding] = []
        lines = text.splitlines() or [text]
        for number, line in enumerate(lines, start=1):
            for rule, pattern in SECRET_PATTERNS:
                for match in pattern.finditer(line):
                    results.append(Finding("secret", rule, number, _mask(match.group(0))))
            if IBAN_RE.search(line):
                results.append(Finding("pii", "iban", number, "[IBAN]"))
            for match in EMAIL_RE.finditer(line):
                results.append(Finding("pii", "email", number, _mask(match.group(0))))
            for match in PHONE_RE.finditer(line):
                results.append(Finding("pii", "phone", number, _mask(match.group(0))))
        self.findings.extend(results)
        return results

    def scan_file(self, path: str | Path) -> list[Finding]:
        return self.scan_text(Path(path).read_text(encoding="utf-8", errors="replace"))

    def filter_pii(self, text: str) -> str:
        result = text
        for category, pattern, replacement in REDACTIONS:
            if category == "pii":
                result = pattern.sub(replacement, result)
        return result

    def redact_all(self, text: str) -> str:
        result = text
        for _category, pattern, replacement in REDACTIONS:
            result = pattern.sub(replacement, result)
        return result

    def guard_command(self, command: str) -> dict[str, Any]:
        for rule, pattern in BLOCKED_COMMANDS:
            if pattern.search(command):
                return {"allowed": False, "rule": rule, "command": command}
        return {"allowed": True, "rule": None, "command": command}

    def audit_text(self, text: str) -> dict[str, Any]:
        findings = self.scan_text(text)
        return {"ok": not findings, "findings": [item.as_dict() for item in findings]}

    def guard(self, command: str) -> dict[str, Any]:
        return self.guard_command(command)


def scan_text(text: str) -> dict[str, Any]:
    return SecurityAgent().audit_text(text)


def guard_command(command: str) -> dict[str, Any]:
    return SecurityAgent().guard_command(command)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="SkyOS Sicherheits-Agent")
    sub = parser.add_subparsers(dest="command", required=True)

    scan_parser = sub.add_parser("scan", help="Text oder Datei auf Secrets/PII pruefen")
    scan_parser.add_argument("--file", default=None)
    scan_parser.add_argument("--text", default=None)
    scan_parser.add_argument("--json", action="store_true")

    redact_parser = sub.add_parser("redact", help="PII/Secrets im Text ersetzen")
    redact_parser.add_argument("--file", default=None)
    redact_parser.add_argument("--text", default=None)

    guard_parser = sub.add_parser("guard", help="Befehl gegen Sandbox-Regeln pruefen")
    guard_parser.add_argument("command_text")
    guard_parser.add_argument("--json", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    agent = SecurityAgent()
    if args.command == "scan":
        findings: list[dict[str, Any]]
        if args.file:
            findings = [item.as_dict() for item in agent.scan_file(args.file)]
        else:
            findings = [item.as_dict() for item in agent.scan_text(args.text or "")]
        payload: dict[str, Any] = {"ok": not findings, "findings": findings}
        if args.json:
            print(json.dumps(payload, indent=2, ensure_ascii=False))
        else:
            print("OK" if payload["ok"] else f"{len(findings)} Treffer")
            for item in findings:
                print(f"  Zeile {item['line']}: {item['category']}/{item['rule']} -> {item['excerpt']}")
        return 0 if payload["ok"] else 1
    if args.command == "redact":
        source = Path(args.file).read_text(encoding="utf-8", errors="replace") if args.file else (args.text or "")
        print(agent.redact_all(source))
        return 0
    if args.command == "guard":
        result = guard_command(args.command_text)
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print("ERLAUBT" if result["allowed"] else f"BLOCKIERT ({result['rule']})")
        return 0 if result["allowed"] else 1
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
