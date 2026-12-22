"""Check that NSF Project Pitch drafts stay within NSF's per-section character limits.

Limits per https://seedfund.nsf.gov/project-pitch/ (Up to N characters, spaces counted).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LIMITS = {
    "technology innovation": 3500,
    "technical objectives and challenges": 3500,
    "market opportunity": 1750,
    "company and team": 1750,
}

_HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$", re.MULTILINE)
_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)


def _normalize_heading(text: str) -> str:
    text = text.strip()
    if text[:4].lower() == "the ":
        text = text[4:]
    text = text.rstrip(".:;,! ")
    text = text.replace("&", "and")
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


def check_file(path: Path) -> list[str]:
    violations: list[str] = []
    text = path.read_text(encoding="utf-8")
    matches = list(_HEADING_RE.finditer(text))
    for i, match in enumerate(matches):
        level = len(match.group(1))
        name = _normalize_heading(match.group(2))
        if name not in LIMITS:
            continue
        body_start = match.end()
        body_end = len(text)
        for next_match in matches[i + 1 :]:
            if len(next_match.group(1)) <= level:
                body_end = next_match.start()
                break
        body = text[body_start:body_end]
        body = _COMMENT_RE.sub("", body)
        body = body.strip()
        count = len(body)
        limit = LIMITS[name]
        if count > limit:
            violations.append(f"{path}: {name}: {count}/{limit} chars")
    return violations


def main(argv: list[str]) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    pitch_files = sorted(
        p for p in repo_root.joinpath("docs", "pitches").glob("**/*.md") if p.name != "README.md"
    )
    if not pitch_files:
        print("no pitch files found")
        return 0

    violations: list[str] = []
    for path in pitch_files:
        violations.extend(check_file(path))

    for violation in violations:
        print(violation)

    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
