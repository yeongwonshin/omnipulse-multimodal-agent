import re
from dataclasses import dataclass

PII_PATTERNS = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("phone", re.compile(r"\b01[016789]-?\d{3,4}-?\d{4}\b")),
    ("rrn", re.compile(r"\b\d{6}-?[1-4]\d{6}\b")),
]


@dataclass
class MaskingResult:
    text: str
    pii_types: list[str]


def mask_pii(text: str) -> MaskingResult:
    found: list[str] = []
    masked = text or ""
    for pii_type, pattern in PII_PATTERNS:
        if pattern.search(masked):
            found.append(pii_type)
            masked = pattern.sub(f"[{pii_type.upper()}_MASKED]", masked)
    return MaskingResult(text=masked, pii_types=found)
