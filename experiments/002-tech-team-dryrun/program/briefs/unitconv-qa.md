# Brief: unitconv-qa (qa-engineer)

Program: unitconv · Lead: tech-lead-dryrun

## Task

Independently verify the `unitconv` CLI in `/workspace/experiments/002-tech-team-dryrun/unitconv/` against the 4 acceptance criteria and write a black-box acceptance test file plus a QA report with pass/fail per criterion.

## Context

- Charter (acceptance criteria): /workspace/experiments/002-tech-team-dryrun/program/charter.md
- Decisions: /workspace/experiments/002-tech-team-dryrun/program/decisions.md
- Engineer report: /workspace/experiments/002-tech-team-dryrun/program/reports/unitconv-eng.md
- Python 3.13, stdlib only, pytest NOT installed → use `unittest`.

## Work

1. Write `/workspace/experiments/002-tech-team-dryrun/unitconv/tests/test_acceptance.py`: black-box tests that run `python -m unitconv` via `subprocess` (`sys.executable`, `env PYTHONPATH=<U>/src`), covering: AC1 exact stdout `212.0 F`; AC2 every ordered pair of C/F/K and m/ft/in/km/mi gives a finite number and the expected value for a few anchors; AC3 cross-dimension (C→m, m→K, etc.), unknown units, non-numeric value, wrong arg count → exit code 2 and non-empty stderr, empty stdout; negative input (`-40 C F` → `-40.0 F`).
2. Run the full suite: `cd /workspace/experiments/002-tech-team-dryrun/unitconv && PYTHONPATH=src python3 -m unittest discover -s tests -v`.
3. Try installing in a throwaway venv outside /workspace (`python3 -m venv /tmp/uc-venv && /tmp/uc-venv/bin/pip install /workspace/experiments/002-tech-team-dryrun/unitconv` — if offline/no build backend, record it and skip) and run `unitconv 100 C F`.
4. Check README documents usage that actually works (run its examples).
5. Exploratory: edge cases (e.g. `1e3 km mi`, `nan`, `inf`, `-500 C K`, lower-case units). Record findings; do not fix product code.

## Owns (may write)

- /workspace/experiments/002-tech-team-dryrun/unitconv/tests/test_acceptance.py
- /workspace/experiments/002-tech-team-dryrun/program/reports/unitconv-qa.md

## Boundaries

- Do not modify product code, other tests or README — report defects instead. No commits. Do not start agents. No state-changing git commands.
- Time box: 10 min.

## Definition of done

- [ ] test_acceptance.py exists and runs
- [ ] Report at /workspace/experiments/002-tech-team-dryrun/program/reports/unitconv-qa.md: table of AC1-AC4 with PASS/FAIL + evidence (commands + output), defects list with severity (blocking/non-blocking).

## When done

Message the lead (tech-lead-dryrun): `report ready: <path> - <one-line outcome>`. Then signal task_completed.
