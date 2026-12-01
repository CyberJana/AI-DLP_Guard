"""Small rule-based detector; results are not identity validation."""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Finding:
    category: str
    start: int
    end: int
    masked: str
    validation: str


RULES = (
    ("email", re.compile(r"(?<![\w.+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}(?![\w.-])", re.I | re.ASCII), "format"),
    ("pan", re.compile(r"(?<![A-Z0-9])[A-Z]{5}[0-9]{4}[A-Z](?![A-Z0-9])", re.ASCII), "format"),
    ("ifsc", re.compile(r"(?<![A-Z0-9])[A-Z]{4}0[A-Z0-9]{6}(?![A-Z0-9])", re.ASCII), "format"),
)
CARD = re.compile(r"(?<![A-Z0-9])(?:[0-9][ -]?){12,18}[0-9](?![A-Z0-9])", re.I | re.ASCII)


def luhn_valid(number: str) -> bool:
    digits = [int(c) for c in number if c.isascii() and c.isdigit()]
    if not 13 <= len(digits) <= 19 or len(set(digits)) == 1:
        return False
    total = 0
    for index, digit in enumerate(reversed(digits)):
        if index % 2:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0


def scan(text: str) -> list[Finding]:
    findings = []
    for category, pattern, validation in RULES:
        for match in pattern.finditer(text):
            findings.append(Finding(category, match.start(), match.end(), "[REDACTED]", validation))
    for match in CARD.finditer(text):
        if luhn_valid(match.group()):
            findings.append(Finding("payment_card", match.start(), match.end(), "[REDACTED]", "luhn"))
    return sorted(findings, key=lambda finding: (finding.start, finding.end, finding.category))
