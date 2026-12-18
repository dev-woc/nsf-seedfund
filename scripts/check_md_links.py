"""Check that inline Markdown links/images in docs (and the root README) resolve to real files."""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_CODE_FENCE_RE = re.compile(r"^(```|~~~)")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def _strip_code_fences(text: str) -> str:
    lines = text.splitlines(keepends=True)
    out = []
    in_fence = False
    for line in lines:
        if _CODE_FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "".join(out)


def _clean_target(target: str) -> str:
    target = target.strip()
    # Drop an optional "title" (or 'title') after the URL.
    match = re.match(r"""^(\S+)(\s+["'].*["'])?$""", target)
    if match:
        target = match.group(1)
    # Drop a #fragment.
    target = target.split("#", 1)[0]
    return urllib.parse.unquote(target)


def check_file(path: Path, repo_root: Path) -> list[str]:
    violations: list[str] = []
    text = _strip_code_fences(path.read_text(encoding="utf-8"))

    for match in _LINK_RE.finditer(text):
        target = _clean_target(match.group(1))
        if not target:
            continue
        if target.startswith("#"):
            continue
        if _SCHEME_RE.match(target):
            continue

        resolved = (path.parent / target).resolve()
        try:
            resolved.relative_to(repo_root.resolve())
        except ValueError:
            violations.append(f"{path}: link climbs above repo root: {match.group(1)}")
            continue

        if not resolved.exists():
            violations.append(f"{path}: broken link: {match.group(1)}")

    return violations


def main(argv: list[str]) -> int:
    repo_root = Path(__file__).resolve().parent.parent

    files = sorted(repo_root.joinpath("docs").glob("**/*.md"))
    readme = repo_root / "README.md"
    if readme.exists():
        files.append(readme)

    violations: list[str] = []
    for path in files:
        violations.extend(check_file(path, repo_root))

    for violation in violations:
        print(violation)

    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
