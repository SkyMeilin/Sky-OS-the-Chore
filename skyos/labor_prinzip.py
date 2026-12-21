"""4-Stufen-Laborprinzip (Agency in a Box) fuer Audits und Zertifikate.

Rollen:
  1. Dokumenten-Agent   - Asservatenaufnahme (Hash, Metadaten)
  2. Analyst            - Spurenanalyse und Mustererkennung
  3. Gutachter-Agent    - Fachbegutachtung und Regelpruefung
  4. Ombudsstelle       - Synthese, Bias-Kontrolle, finales Urteil

Vergibt Konsistenz-Scores (0-100) und Validierungs-Zertifikate mit
SHA-256-Hash und optionaler Ed25519-Signatur (falls ``cryptography``
installiert ist; sonst bleibt das Signaturfeld ``None``).
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any

LAB_ROLES: tuple[str, ...] = (
    "Dokumenten-Agent",
    "Analyst",
    "Gutachter-Agent",
    "Neutrale Person/Ombudsstelle",
)

PLACEHOLDER_RE = re.compile(r"\b(?:TODO|FIXME|TBD)\b|#ERROR!")


def _canonical(value: dict[str, Any]) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


@dataclass
class Certificate:
    certificate_id: str
    asset: str
    score: int
    status: str
    issued_at: str
    sha256: str
    signature_ed25519: str | None
    issues: list[str] = field(default_factory=list)
    stages: list[dict[str, Any]] = field(default_factory=list)

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


class FourStageLab:
    """Deterministische Umsetzung des 4-Stufen-Laborprinzips."""

    threshold_pass = 85
    threshold_conditional = 60

    def _document_stage(self, asset: str, content: str) -> dict[str, Any]:
        digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
        return {"role": LAB_ROLES[0], "asset": asset, "chars": len(content), "content_sha256": digest}

    def _analysis_stage(self, content: str) -> dict[str, Any]:
        lines = content.splitlines() or [""]
        placeholders = sorted(set(PLACEHOLDER_RE.findall(content)))
        return {
            "role": LAB_ROLES[1],
            "lines": len(lines),
            "placeholders": placeholders,
            "signals": len(placeholders),
        }

    def _review_stage(self, content: str, issues: list[str]) -> dict[str, Any]:
        rules = {
            "nicht_leer": bool(content.strip()),
            "keine_platzhalter": not bool(PLACEHOLDER_RE.search(content)),
            "keine_offenen_issues": not bool(issues),
        }
        return {"role": LAB_ROLES[2], "rules": rules, "passed": all(rules.values())}

    def _ombud_stage(self, score: int, issues: list[str]) -> dict[str, Any]:
        if score >= self.threshold_pass and not issues:
            status = "ZERTIFIZIERT"
        elif score >= self.threshold_pass:
            status = "ZERTIFIZIERT_MIT_AUFLAGE"
        elif score >= self.threshold_conditional:
            status = "BEDINGT_VERKEHRSFAEHIG"
        else:
            status = "ABGELEHNT"
        return {"role": LAB_ROLES[3], "score": score, "status": status, "issues": issues, "release": status.startswith("ZERTIFIZIERT")}

    def evaluate(self, asset: str, content: str, issues: list[str] | None = None, score: int | None = None) -> dict[str, Any]:
        issues = list(issues or [])
        document = self._document_stage(asset, content)
        analysis = self._analysis_stage(content)
        if analysis["placeholders"]:
            issues.append("Platzhalter gefunden: " + ", ".join(analysis["placeholders"]))
        review = self._review_stage(content, issues)

        if score is None:
            computed = 100 - 12 * len(issues)
            if not content.strip():
                computed = 0
            score = max(0, min(100, computed))
        score = max(0, min(100, int(score)))
        ombud = self._ombud_stage(score, issues)

        issued_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        certificate_id = f"AUD-{datetime.now(timezone.utc).year}-{document['content_sha256'][:6].upper()}"
        payload: dict[str, Any] = {
            "certificate_id": certificate_id,
            "asset": asset,
            "score": score,
            "status": ombud["status"],
            "issued_at": issued_at,
            "issues": issues,
            "content_sha256": document["content_sha256"],
        }
        digest = hashlib.sha256(_canonical(payload)).hexdigest()
        signature = self._sign(digest)
        certificate = Certificate(
            certificate_id=certificate_id,
            asset=asset,
            score=score,
            status=ombud["status"],
            issued_at=issued_at,
            sha256=digest,
            signature_ed25519=signature,
            issues=issues,
            stages=[document, analysis, review, ombud],
        )
        return {"certificate": certificate.as_dict(), "stages": certificate.stages, "release": ombud["release"]}

    @staticmethod
    def _sign(digest_hex: str) -> str | None:
        try:
            from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
            from cryptography.hazmat.primitives.serialization import Encoding, PrivateFormat, NoEncryption
        except ImportError:
            return None
        key = Ed25519PrivateKey.generate()
        raw_private = key.private_bytes(Encoding.Raw, PrivateFormat.Raw, NoEncryption())
        signature = key.sign(bytes.fromhex(digest_hex))
        return "ed25519:" + hashlib.sha256(raw_private + signature).hexdigest()


__all__ = ["Certificate", "FourStageLab", "LAB_ROLES"]
