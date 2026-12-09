"""Flag address-like, email-like, and secret-like patterns in text.

A seatbelt, not a proof: pair with the human checklist. Patterns are
deliberately conservative so clean literature scans to zero findings.
"""
from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path

_PATTERNS = {
    "ipv4-address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "email-address": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "secret-assignment": re.compile(
        r"(?i)\b(?:api[_-]?key|secret|token|password|passwd)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
    "private-key-block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
}
# Documentation-safe domains never count as findings.
_SAFE = ("example.invalid", "example.com", "example.org")

@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    kind: str

def scan_text(text: str, path: str = "<text>") -> list[Finding]:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for kind, pattern in _PATTERNS.items():
            for match in pattern.finditer(line):
                if kind == "email-address" and match.group(0).rsplit("@", 1)[-1] in _SAFE:
                    continue
                findings.append(Finding(path, lineno, kind))
    return findings

def scan_tree(root: Path, suffixes=(".md", ".json", ".toml", ".txt", ".py")) -> list[Finding]:
    findings: list[Finding] = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix in suffixes and "__pycache__" not in path.parts:
            findings += scan_text(path.read_text(encoding="utf-8", errors="ignore"), str(path))
    return findings
