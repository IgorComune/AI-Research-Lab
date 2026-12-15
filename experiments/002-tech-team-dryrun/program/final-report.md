# Final report: unitconv (dry run 002)

Lead: tech-lead-dryrun · Requester: claude-first · Date: 2026-12-15 · Status: **DONE**

## Outcome

`unitconv` is delivered as a stdlib-only Python CLI at `/workspace/experiments/002-tech-team-dryrun/unitconv/`. It converts C/F/K and m/ft/in/km/mi. All 4 acceptance criteria pass, the suite has 54 `unittest` tests and all pass, and nothing is blocking. Wall time was about 5 minutes (22:03–22:09 UTC). Nothing was committed.

## Deliverables

- `unitconv/pyproject.toml`: setuptools src layout with a `unitconv` console script
- `unitconv/src/unitconv/{__init__,__main__,core,cli}.py`: `core.convert()` (pure function, raises `ConversionError`) and the argparse CLI
- `unitconv/tests/test_core.py`, `tests/test_cli.py` (27 tests, written by the engineer); `tests/test_acceptance.py` (27 black-box tests checked against an independent oracle, written by QA)
- `unitconv/README.md`: install, usage, units, exit codes, tests
- `program/`: charter, plan, ownership, decisions, briefs, reports (eng, qa, lead code review)

## Acceptance checklist (evidence was re-run by the lead)

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | `python -m unitconv 100 C F` → `212.0 F` | PASS | `PYTHONPATH=src python3 -m unitconv 100 C F` → `212.0 F`, rc 0. QA also checked a venv `pip install` and `pip install -e` → `unitconv 100 C F` → `212.0 F` |
| 2 | All units convert in every direction; tests cover them | PASS | `itertools.product` covers all 9 temperature pairs and all 25 length pairs in test_core and in test_acceptance (oracle tolerance 1e-6), plus anchor values |
| 3 | Cross-dimension and unknown units → exit 2 | PASS | `1 C m` → `unitconv: error: cannot convert between different dimensions: C to m`, rc 2; `1 x m` → `unknown unit 'x'; valid units: ...`, rc 2. Non-numeric, nan/inf, below absolute zero and wrong argument count also give rc 2 |
| 4 | All tests pass; README documents usage | PASS | `PYTHONPATH=src python3 -m unittest discover -s tests` → `Ran 54 tests ... OK`. QA ran the README examples and they match |

## Team

| Agent | Role | Model | Duration | Result |
|---|---|---|---|---|
| unitconv-eng | software-engineer | medium | ~1 min (22:05–22:06) | Package, 27 tests, README |
| unitconv-qa | qa-engineer | small | ~2 min (22:06–22:08) | 27 acceptance tests, QA report, all PASS |
| tech-lead-dryrun | lead | — | whole run | Charter/plan/briefs, verification, code review (D6), integration |

The budget allowed 2 workers and both were used. There was no separate code-reviewer; the lead did the review (`program/reports/lead-code-review.md`, approved). No fix rounds were needed.

## Decisions (see `program/decisions.md`)

- D1: The objective says "6 length units" but lists 5. We implemented the 5 listed. **The requester should confirm** whether a sixth unit was intended (for example `cm` or `yd`). Adding one is a single line in `LENGTH_FACTORS` plus tests.
- D2: Tests use `unittest` because pytest is not installed. Whether the suite also runs under pytest has not been checked.
- D3: Output is `str(round(result, 10))`. D4: input below absolute zero is an error. D5: every error gives exit 2 on stderr.

## Risks / follow-ups (all non-blocking)

- Rounding to 10 decimal places turns very small results into zero (`1e-11 m km` → `0.0 km`) and can print `-0.0`. A possible fix is to format to about 12 significant digits instead.
- Python number syntax such as `1_000` and values with surrounding whitespace are accepted. This is not documented.
- `-h`/`--help` only works as the first argument, a side effect of supporting negative values.

## Environment notes

- The workspace is `shared-plain`. The repo root shows changes outside this program (`/workspace/README.md`, `.gitignore`, `pyproject.toml`, `docs/`, `README.pt-BR.md`). They are repo scaffolding written by another session in the shared checkout (timestamps 22:05–22:06) and were not touched by this team.
- The `.scion/` settings directory is read-only, so `scion start` printed harmless warnings about state.yaml.
- pytest and uv are not available. QA installed into a venv outside /workspace from a copy of the project, so there is no `build/` or egg-info in the tree. There is no `__pycache__` either.
- Workers `unitconv-eng` and `unitconv-qa` were stopped. Their reports are kept.
