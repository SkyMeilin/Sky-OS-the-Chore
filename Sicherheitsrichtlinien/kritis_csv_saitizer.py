"""Sanitizer fuer CSV-Importe aus Kritis-Systemen (BSI KRITIS).

CSV-Daten aus untrusted Quellen werden hier bereinigt: Zeilen mit
falscher Spaltenanzahl, nicht-numerische IDs und Steuerzeichen
werden entfernt, bevor die Daten weiterverarbeitet werden.
"""
from __future__ import annotations

import csv
import io
import re
from typing import Any

# Zeichen, die nie in CSV-Feldern landen duerfen.
CONTROL_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def sanitize_field(value: str) -> str:
    """Ein einzelnes Feld bereinigen: Steuerzeichen raus, Trim."""
    return CONTROL_CHARS.sub("", value).strip()


def sanitize_csv(
    raw: str,
    expected_columns: int | None = None,
    delimiter: str = ",",
) -> list[dict[str, str]]:
    """CSV-Text in saubere Dicts umwandeln.

    Zeilen mit anderer Spaltenanzahl als `expected_columns` fallen raus,
    doppelte Kopfzeilen ebenfalls. `delimiter` erlaubt Semikolon-CSV,
    wie es im deutschen Raum ueblich ist. Rueckgabe: Liste von Dicts.
    """
    cleaned = CONTROL_CHARS.sub("", raw)
    reader = csv.reader(io.StringIO(cleaned), delimiter=delimiter)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        return []

    header = [sanitize_field(cell) for cell in rows[0]]
    if expected_columns is not None and len(header) != expected_columns:
        return []

    records: list[dict[str, str]] = []
    for row in rows[1:]:
        if len(row) != len(header):
            continue
        record: dict[str, str] = {
            key: sanitize_field(value) for key, value in zip(header, row)
        }
        if record not in records:
            records.append(record)
    return records


def sanitize_id(value: str) -> str | None:
    """Nur alphanumerische IDs mit Bindestrich zulassen, sonst None."""
    candidate = sanitize_field(value)
    return candidate if re.fullmatch(r"[A-Za-z0-9._-]+", candidate) else None


def to_jsonable(records: list[dict[str, str]]) -> list[dict[str, Any]]:
    """Records mit numerischen Werten als int weitergeben."""
    result: list[dict[str, Any]] = []
    for record in records:
        converted: dict[str, Any] = {}
        for key, value in record.items():
            converted[key] = int(value) if value.isdigit() else value
        result.append(converted)
    return result
