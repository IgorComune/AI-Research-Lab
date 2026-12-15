"""Extract every ```mermaid block from the repository's Markdown into .mmd files.

CI renders each file with mermaid-cli so a diagram with a syntax error fails the build
instead of showing "Unable to render rich display" on GitHub.
Usage: python3 scripts/extract_mermaid.py <output-dir>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOCK = re.compile(r"```mermaid\n(.*?)```", re.S)
SKIP_DIRS = {".git", "node_modules", ".venv"}


def main(out_dir: str) -> int:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    for md in sorted(ROOT.rglob("*.md")):
        rel = md.relative_to(ROOT)
        if SKIP_DIRS.intersection(rel.parts):
            continue
        for i, block in enumerate(BLOCK.findall(md.read_text(encoding="utf-8"))):
            name = "__".join(rel.with_suffix("").parts) + f"__{i}.mmd"
            (out / name).write_text(block, encoding="utf-8")
            count += 1
    print(f"extracted {count} mermaid diagram(s) to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "build/mermaid"))
