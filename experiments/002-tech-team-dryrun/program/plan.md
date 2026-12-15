# Plan: unitconv

Pattern: pipeline (build → QA), lead does code review and integration.

| Agent | Role (template) | Model | Owns | Status |
|---|---|---|---|---|
| unitconv-eng | software-engineer | medium | package, unit tests, README | done 22:06, verified by lead |
| unitconv-qa | qa-engineer | small | tests/test_acceptance.py, QA report | done 22:08, verified by lead |

## Phases

1. Build (unitconv-eng) → report.
2. Lead verifies (runs tests, CLI), reviews code.
3. QA (unitconv-qa) against acceptance criteria → report. Max 2 fix rounds.
4. Lead integrates, runs full gate, writes final-report.md, messages claude-first.

## Acceptance checklist

- [x] 1. `python -m unitconv 100 C F` → `212.0 F`
- [x] 2. all temp/length pairs convert; tests cover them
- [x] 3. cross-dimension + unknown units → exit 2
- [x] 4. all tests pass; README documents usage
