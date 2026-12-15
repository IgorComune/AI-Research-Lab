#!/usr/bin/env bash
# Copy the canonical skills in skills/ into each template's skills/ directory.
# Scion loads skills from a template's own skills/ folder, so each template
# carries a copy. Edit skills/ only, then run this script.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS="$ROOT/skills"
TEMPLATES="$ROOT/scion-templates"

WORKER_SKILLS="handoff-protocol engineering-standards language-playbooks"
LEAD_SKILLS="team-assembly team-operations $WORKER_SKILLS"

for tpl in "$TEMPLATES"/*/; do
  name="$(basename "$tpl")"
  if [[ "$name" == "tech-lead" ]]; then wanted="$LEAD_SKILLS"; else wanted="$WORKER_SKILLS"; fi
  rm -rf "$tpl/skills"
  mkdir -p "$tpl/skills"
  for s in $wanted; do
    cp -R "$SKILLS/$s" "$tpl/skills/$s"
  done
  echo "$name: $wanted"
done
