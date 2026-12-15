"""Validate the Scion team templates and skills in this repository.

Checks (dependency-free, Python 3.10+):
- every template has scion-agent.yaml with schema_version "1", description and agent_instructions
- forbidden fields (harness, harness_config, explicit_workspace, config_dir) are absent
- the agent_instructions file exists and is not empty
- template directory names are kebab-case
- every SKILL.md has front matter with name (matching its folder) and description
- template skill copies are identical to the canonical skills/ folder
- the tech-lead references every worker template, and every referenced template exists

Usage: python3 scripts/validate_templates.py
"""

from __future__ import annotations

import filecmp
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "scion-templates"
SKILLS = ROOT / "skills"
ORCHESTRATOR = "tech-lead"
FORBIDDEN = {"harness", "harness_config", "explicit_workspace", "config_dir"}
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_flat_yaml(text: str) -> dict[str, str]:
    """Parse top-level `key: value` pairs (enough for scion-agent.yaml here)."""
    data: dict[str, str] = {}
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#") or line.startswith((" ", "\t", "-")):
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def parse_front_matter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    block = text[4:end]
    data: dict[str, str] = {}
    current = None
    for line in block.splitlines():
        if line and not line.startswith(" "):
            key, _, value = line.partition(":")
            current = key.strip()
            data[current] = value.strip()
        elif current:
            data[current] = (data[current] + " " + line.strip()).strip()
    return data


def validate_skill(skill_dir: Path) -> list[str]:
    errors = []
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        return [f"{skill_dir}: missing SKILL.md"]
    fm = parse_front_matter(md.read_text(encoding="utf-8"))
    if fm.get("name") != skill_dir.name:
        errors.append(f"{md}: front matter name {fm.get('name')!r} != folder {skill_dir.name!r}")
    desc = fm.get("description", "").lstrip(">-| ").strip()
    if not desc:
        errors.append(f"{md}: missing description")
    return errors


def validate() -> list[str]:
    errors: list[str] = []
    templates = sorted(p for p in TEMPLATES.iterdir() if p.is_dir())
    names = {t.name for t in templates}
    if ORCHESTRATOR not in names:
        errors.append(f"missing orchestrator template {ORCHESTRATOR!r}")

    for skill in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        errors += validate_skill(skill)

    for tpl in templates:
        if not KEBAB.match(tpl.name):
            errors.append(f"{tpl.name}: directory name is not kebab-case")
        cfg_path = tpl / "scion-agent.yaml"
        if not cfg_path.is_file():
            errors.append(f"{tpl.name}: missing scion-agent.yaml")
            continue
        cfg = parse_flat_yaml(cfg_path.read_text(encoding="utf-8"))
        if cfg.get("schema_version") != "1":
            errors.append(f'{tpl.name}: schema_version must be "1"')
        if not cfg.get("description"):
            errors.append(f"{tpl.name}: missing description")
        for bad in FORBIDDEN & cfg.keys():
            errors.append(f"{tpl.name}: forbidden field {bad!r}")
        instr = tpl / cfg.get("agent_instructions", "agents.md")
        if not instr.is_file() or not instr.read_text(encoding="utf-8").strip():
            errors.append(f"{tpl.name}: agent instructions {instr.name} missing or empty")
        skills_dir = tpl / "skills"
        if skills_dir.is_dir():
            for s in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
                errors += validate_skill(s)
                canonical = SKILLS / s.name
                if canonical.is_dir():
                    cmp = filecmp.dircmp(canonical, s)
                    if cmp.diff_files or cmp.left_only or cmp.right_only:
                        errors.append(
                            f"{tpl.name}/skills/{s.name}: out of sync, run scripts/sync-skills.sh"
                        )

    lead = TEMPLATES / ORCHESTRATOR / "agents.md"
    if lead.is_file():
        text = lead.read_text(encoding="utf-8")
        referenced = set(re.findall(r"^\| `([a-z0-9-]+)` \|", text, flags=re.M))
        for worker in names - {ORCHESTRATOR}:
            if worker not in referenced:
                errors.append(f"tech-lead does not reference worker template {worker!r}")
        for ref in referenced - names:
            errors.append(f"tech-lead references unknown template {ref!r}")
    return errors


def main() -> int:
    errors = validate()
    for e in errors:
        print(f"ERROR: {e}")
    count = sum(1 for p in TEMPLATES.iterdir() if p.is_dir())
    print(f"{count} templates checked, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
