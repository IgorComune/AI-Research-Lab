"""Check that relative links in Markdown files point to files that exist.

External links (http, https, mailto, scion://) and pure anchors are skipped.
Usage: python3 scripts/check_links.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"```.*?```", re.S)
SKIP_PREFIXES = ("http://", "https://", "mailto:", "scion://", "#")
SKIP_DIRS = {".git", "node_modules", ".venv"}


def markdown_files() -> list[Path]:
    return [p for p in ROOT.rglob("*.md") if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts)]


def broken_links(path: Path) -> list[str]:
    text = FENCE.sub("", path.read_text(encoding="utf-8"))
    problems = []
    for target in LINK.findall(text):
        if target.startswith(SKIP_PREFIXES):
            continue
        file_part = target.split("#", 1)[0]
        if not file_part:
            continue
        resolved = (path.parent / file_part).resolve()
        if not resolved.exists():
            problems.append(f"{path.relative_to(ROOT)}: broken link -> {target}")
    return problems


def main() -> int:
    files = markdown_files()
    problems = [p for f in files for p in broken_links(f)]
    for p in problems:
        print(f"ERROR: {p}")
    print(f"{len(files)} Markdown files checked, {len(problems)} broken link(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
