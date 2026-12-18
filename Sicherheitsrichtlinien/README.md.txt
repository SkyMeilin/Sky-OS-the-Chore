# Sicherheitsrichtlinien

Dieser Ordner baeltigt die Sicherheitsregeln fuer SkyOS.

## Inhalt

| Datei | Zweck |
| --- | --- |
| `security_policy.json` | Maschinenlesbare Regeln und Checks |
| `modules_registry.json` | Liste der offiziellen Module |
| `api_hooks.py` | Hook-Kette fuer interne API-Aufrufe |
| `airgap_bridge_violation.py` | Pruefung der Airgap-Allowlist |
| `kritis_csv_saitizer.py` | CSV-Bereinigung fuer KRITIS-Importe |

## Checks

```bash
python -m unittest discover -s tests
node tools/node/check-project.mjs
```

## Regeln

1. Secrets nur in der lokalen `.env` (Vorlage: `.env.example`).
2. Airgap: nur Ziele aus der Allowlist.
3. Keine 0-Byte-Dateien — jede Datei traegt Inhalt oder entfaellt.
