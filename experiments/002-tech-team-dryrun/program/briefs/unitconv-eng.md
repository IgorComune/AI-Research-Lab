# Brief: unitconv-eng (software-engineer)

Program: unitconv · Lead: tech-lead-dryrun

## Task

Implement the `unitconv` Python CLI package with unit tests and README in `/workspace/experiments/002-tech-team-dryrun/unitconv/`.
`python -m unitconv <value> <from> <to>` converts temperatures (C, F, K) and lengths (m, ft, in, km, mi).

## Context

- Charter (acceptance criteria): /workspace/experiments/002-tech-team-dryrun/program/charter.md
- Decisions (binding): /workspace/experiments/002-tech-team-dryrun/program/decisions.md
- Python 3.13, **stdlib only**. pytest is NOT installed; use `unittest` (keep tests pytest-compatible). `uv` not installed.

## Spec

- Layout: `pyproject.toml` (setuptools, src layout, `requires-python >=3.10`, console script `unitconv = unitconv.cli:main`), `src/unitconv/__init__.py`, `__main__.py`, `core.py` (pure conversion API: `convert(value: float, from_unit: str, to_unit: str) -> float`, raising a `ConversionError(ValueError)`), `cli.py` (argparse, `main(argv=None) -> int`).
- Units: temperature C, F, K (via Kelvin); length m, ft (0.3048 m), in (0.0254 m), km (1000 m), mi (1609.344 m) (via meters). Symbols case-sensitive.
- Output on stdout: `f"{round(result, 10)} {to_unit}"` → `100 C F` prints `212.0 F`. Same-unit conversion allowed.
- Errors → message on stderr prefixed `unitconv: error:` and exit code 2: unknown unit (list valid units), cross-dimension (e.g. C→m), non-numeric / non-finite value (nan, inf), temperature below absolute zero, wrong argument count. Negative values must parse (e.g. `-40 C F` → `-40.0 F`); handle argparse treating `-40` as an option.
- Tests in `tests/` (`test_core.py`, `test_cli.py`): every ordered pair of the 3 temperature units and the 5 length units (incl. identity), round-trips, known values (0 C=32 F=273.15 K, -40 C=-40 F, 1 mi=5280 ft, 1 ft=12 in, 1 km=1000 m), every error case with exit code 2, CLI stdout/stderr via subprocess or main(argv) with captured streams. Do NOT create `tests/test_acceptance.py` (owned by QA).
- README.md: install (`python3 -m venv` + `pip install -e .`, or `PYTHONPATH=src`), usage examples, unit table, exit codes, how to run tests.

## Owns (may write)

- /workspace/experiments/002-tech-team-dryrun/unitconv/pyproject.toml, /workspace/experiments/002-tech-team-dryrun/unitconv/README.md, /workspace/experiments/002-tech-team-dryrun/unitconv/src/unitconv/**, /workspace/experiments/002-tech-team-dryrun/unitconv/tests/** except tests/test_acceptance.py
- /workspace/experiments/002-tech-team-dryrun/program/reports/unitconv-eng.md

## Boundaries

- Do not modify anything outside "Owns". No commits, no pushes. Do not start agents. Shared checkout: never run git commands that change state (no checkout/stash/reset/clean/add).
- Venvs/caches go outside /workspace (e.g. /tmp) or are deleted afterwards; leave no `__pycache__`/egg-info clutter if feasible.
- Time box: 12 min. If blocked longer than 5 min, report the blocker.

## Definition of done

- [ ] `cd /workspace/experiments/002-tech-team-dryrun/unitconv && PYTHONPATH=src python3 -m unitconv 100 C F` prints `212.0 F`
- [ ] `cd /workspace/experiments/002-tech-team-dryrun/unitconv && PYTHONPATH=src python3 -m unittest discover -s tests -v` passes
- [ ] README documents usage
- [ ] Report written to /workspace/experiments/002-tech-team-dryrun/program/reports/unitconv-eng.md (handoff-protocol report template, with actual command output)

## When done

Message the lead (tech-lead-dryrun): `report ready: <path> - <one-line outcome>`. Then signal task_completed.
