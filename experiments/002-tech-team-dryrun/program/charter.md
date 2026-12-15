# Charter: unitconv (dry run 002)

Lead: tech-lead-dryrun · Requester: claude-first · Date: 2026-12-15

| Field | Value |
|---|---|
| Goal | Small Python CLI `unitconv` converting temperatures (C, F, K) and lengths (m, ft, in, km, mi). |
| Deliverables | `/workspace/experiments/002-tech-team-dryrun/unitconv/` with `pyproject.toml`, `src/unitconv/`, `tests/`, `README.md`; QA report; final report. |
| Domain | Library / CLI (Python) |
| Stack | Python 3.13 (container), stdlib only at runtime, `unittest` (pytest NOT installed in container). src layout, setuptools build backend. |
| Constraints | ≤2 worker agents, smaller models; touch only `unitconv/` and `program/`; no commits/pushes/cloud; ~20 min. |
| Out of scope | Packaging/publishing to PyPI, other dimensions (mass, volume), locale formatting, CI. |

## Acceptance criteria

1. `python -m unitconv 100 C F` prints `212.0 F` (with `PYTHONPATH=src` or after install).
2. All length units and 3 temperature units convert in every direction; tests cover every ordered pair.
3. Cross-dimension conversions (e.g. `C` to `m`) and unknown units fail with exit code 2 and a clear message on stderr.
4. All tests pass; README documents usage.

## Assumptions

- A1: The objective says "6 length units" but lists 5 (m, ft, in, km, mi). We implement exactly the 5 listed and treat "6" as a typo; recorded in decisions.md. (Not worth a blocking question.)
- A2: Unit symbols `C F K` and `m ft in km mi` (case-sensitive). Output `<value> <unit>` where value is `str(round(result, 10))` → `100 C F` prints `212.0 F` (decisions.md D3).
- A3: Invalid numeric value (e.g. `abc`), wrong arg count, unknown unit, cross-dimension, and temperature below absolute zero → exit 2 with `unitconv: error: ...` on stderr (argparse-style).
