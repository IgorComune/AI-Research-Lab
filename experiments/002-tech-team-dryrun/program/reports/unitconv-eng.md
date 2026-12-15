# Report: unitconv-eng (software-engineer)

Program: unitconv · Lead: tech-lead-dryrun · Status: DONE

## Summary

Implemented the `unitconv` package (core, cli, `__main__`), tests and README. All DoD items pass.

## Files changed (all under /workspace/experiments/002-tech-team-dryrun/unitconv/)

- pyproject.toml, README.md
- src/unitconv/{__init__,__main__,core,cli}.py
- tests/test_core.py, tests/test_cli.py

## Build / run

- `cd unitconv && PYTHONPATH=src python3 -m unitconv 100 C F`
- `PYTHONPATH=src python3 -m unittest discover -s tests -v`

## Results (actual)

- `PYTHONPATH=src python3 -m unitconv 100 C F` → `212.0 F` (rc 0)
- `-40 C F` → `-40.0 F`; `1 C m` → `unitconv: error: cannot convert between different dimensions: C to m` (rc 2)
- unittest: `Ran 27 tests in 0.079s — OK`
- Quality gate: no linters installed/required by brief; stdlib only. Not run: pytest (not installed), pip install -e (not tried; no venv created). No `__pycache__`/egg-info left (PYTHONDONTWRITEBYTECODE=1 used).

## Design notes / deviations

- Negative values: main() prepends `--` to argv so `-40`, `-1e3` parse as positionals (`-h/--help` still works when first).
- Custom ArgumentParser.error prints only `unitconv: error: <msg>` (no usage line), exit 2.
- Absolute-zero check uses 1e-9 K tolerance for float noise (so -273.15 C and -459.67 F are accepted); overflow to inf (e.g. 1e308 km→m) is an error, exit 2.
- Output uses `str(round(result, 10))` per D3; tiny float noise e.g. `-0.0` possible for results rounding to zero (not special-cased).
- Wrong arg count / unknown unit etc. all exit 2 per D5. Did not create tests/test_acceptance.py.
