from __future__ import annotations

import re


REPLACEMENTS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "[IP REMOVIDO]"),
    (re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE), "[E-MAIL REMOVIDO]"),
    (re.compile(r"<@!?\d{15,22}>"), "[USUARIO DISCORD]"),
    (re.compile(r"\b7656119\d{10}\b"), "[STEAM ID REMOVIDO]"),
    (re.compile(r"\b\d{17,20}\b"), "[IDENTIFICADOR REMOVIDO]"),
    (re.compile(r"\b(?:\d[ -]*?){13,19}\b"), "[DADO FINANCEIRO REMOVIDO]"),
)


def sanitize_for_ai(text: str) -> str:
    sanitized = text
    for pattern, replacement in REPLACEMENTS:
        sanitized = pattern.sub(replacement, sanitized)
    return " ".join(sanitized.split())[:4000]

