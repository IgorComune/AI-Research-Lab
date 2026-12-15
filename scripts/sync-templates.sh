#!/usr/bin/env bash
# Publish every template in scion-templates/ to the Scion Hub (project scope).
# Run from inside a Scion project. Usage: bash scripts/sync-templates.sh [template...]
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
bash "$ROOT/scripts/sync-skills.sh" >/dev/null
names=("$@")
if [[ ${#names[@]} -eq 0 ]]; then
  for d in "$ROOT"/scion-templates/*/; do names+=("$(basename "$d")"); done
fi
for n in "${names[@]}"; do
  echo "==> syncing $n"
  scion templates sync "$ROOT/scion-templates/$n" --name "$n" --non-interactive
done
