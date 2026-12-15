# QA report: unitconv (unitconv-qa, qa-engineer)

Program: unitconv · Lead: tech-lead-dryrun · Status: DONE · Outcome: all 4 acceptance criteria PASS, 0 blocking defects, 4 non-blocking findings.

Product under test: `/workspace/experiments/002-tech-team-dryrun/unitconv/` (not modified by QA).
Acceptance tests added: `/workspace/experiments/002-tech-team-dryrun/unitconv/tests/test_acceptance.py` (27 tests, black-box via `subprocess`, stdlib `unittest`).

## Acceptance criteria

| Criterion | Check | PASS/FAIL | Evidence |
|---|---|---|---|
| AC1: `python -m unitconv 100 C F` prints `212.0 F` | `AcceptanceAC1.test_100C_to_F_exact_stdout` asserts rc 0, stdout exactly `"212.0 F\n"`, empty stderr. Manual run confirmed. | **PASS** | `PYTHONPATH=src python3 -m unitconv 100 C F` → `212.0 F`, rc=0. Also `unitconv 100 C F` from a venv install → `212.0 F`, rc=0. |
| AC2: all length units and the 3 temperature units convert in every direction; tests cover every ordered pair | `AcceptanceAC2.test_every_ordered_temperature_pair` (9 ordered pairs incl. identity) and `test_every_ordered_length_pair` (25 ordered pairs incl. identity), each compared to an independent reference oracle (own formulas in the test, tolerance 1e-6), plus anchor tests (0 C→F=32, 32 F→C=0, 100 C→K=373.15, 0 K→C=-273.15, 212 F→K=373.15, 1 mi→ft=5280, 1 km→m=1000, 1 ft→in=12, 1 in→m=0.0254, 1 mi→km=1.609344, 1000 m→km=1) and identity conversions. | **PASS** | `Ran 54 tests in 2.960s — OK` (27 acceptance tests + the 27 engineer tests). Manual: `0 C F`→`32.0 F`; `1 mi ft`→`5280.0 ft`; `3 mi in`→`190080.0 in`; `1e5 K F`→`179540.33 F` (hand-checked: (100000−273.15)×1.8+32). |
| AC3: cross-dimension (e.g. `C`→`m`) and unknown units fail with exit 2 and a clear message on stderr | Cross-dimension in both directions for all 3×5 temperature/length pairs; unknown source, target and both; lower-case `c`/`FT` rejected; non-numeric `abc` and `""`; `nan`, `inf`, `-inf`; below absolute zero; wrong arg count (0, 1, 2, 4). Each asserts rc 2, empty stdout, non-empty stderr containing `unitconv`. | **PASS** | `unitconv 1 C m` → `unitconv: error: cannot convert between different dimensions: C to m`, rc=2. `100 c F` → `unitconv: error: unknown unit 'c'; valid units: C, F, K, m, ft, in, km, mi`, rc=2. `abc C F` → `invalid numeric value: 'abc'`. `1 m ft extra` → `unrecognized arguments: extra`, rc=2. `100 C` → `the following arguments are required: from, to`, rc=2. Full unittest run: all 27 acceptance tests OK. |
| AC4: all tests pass; README documents usage | (a) Full suite run. (b) README examples executed: `-40 C F`→`-40.0 F`, `1 mi ft`→`5280.0 ft`, `1 C m`→ the documented error, rc 2. Test `AcceptanceAC4Docs` checks the README `$ python -m unitconv` lines run with the documented outcome. (c) README install steps: `pip install` into a fresh venv. | **PASS** (with the caveat that pytest compatibility is unverified, see N3) | (a) `cd unitconv && PYTHONPATH=src python3 -m unittest discover -s tests -v` → `Ran 54 tests in 2.960s` / `OK`. (b) Output above matches README text exactly. (c) `pip install <copy of unitconv>` → `Successfully installed unitconv-0.1.0`; `unitconv 100 C F` → `212.0 F`, rc=0. `pip install -e <copy>` (the README's command) → `Successfully installed unitconv-0.1.0`; `unitconv 100 C F` → `212.0 F`. |

Overall: **all four criteria PASS.**

## Commands run (exact)

1. `cd unitconv && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m unittest discover -s tests -v` → 54 tests, OK.
2. `PYTHONPATH=src python3 -m unitconv 100 C F` → `212.0 F` rc=0.
3. Venv install (throwaway, outside /workspace): `python3 -m venv <scratchpad>/uc-venv && <venv>/bin/pip install <scratchpad>/uc-src` → `Successfully installed unitconv-0.1.0`; `<venv>/bin/unitconv 100 C F` → `212.0 F`; `<venv>/bin/python -m unitconv 100 C F` → `212.0 F`.
4. Editable install, README command form: `<venv-e>/bin/pip install -e <scratchpad>/uc-src` → `Successfully installed unitconv-0.1.0`; `unitconv 100 C F` → `212.0 F`.
5. Exploratory runs (rc in parentheses):
   - `1e3 km mi` → `621.3711922373 mi` (0)
   - `nan C F` → `unitconv: error: value must be finite, got 'nan'` (2)
   - `inf m ft` → `value must be finite, got 'inf'` (2)
   - `-500 C K` → `temperature -500.0 C is below absolute zero` (2)
   - `-273.15 C K` → `0.0 K` (0); `-459.67 F K` → `0.0 K` (0)
   - `100 c F` → unknown unit 'c' (2); `1 mi FT` → unknown unit 'FT' (2)
   - `0 C F` → `32.0 F`; `-0 C C` → `0.0 C`; `1 K K` → `1.0 K`
   - `1e308 km m` → `result is out of range` (2)
   - `1e400 m m` → `value must be finite, got '1e400'` (2)
   - `100 C F --` → `unrecognized arguments: --` (2)
   - `0x10 m m` → `invalid numeric value: '0x10'` (2)
   - `1_000 m km` → `1.0 km` (0)  (Python float accepts underscores)
   - `--help` and `-h` → usage text, rc 0
   - `-0.0000000000001 km m` → `-1e-10 m` (0)
   - `1e-11 m km` → `0.0 km` (0) — see N1
6. Environment hygiene: `__pycache__` directories created by my first test run were deleted; the tree now contains only `README.md`, `pyproject.toml`, `src/`, `tests/`. Verified with `find . -name __pycache__` → 0 after the final run.

## Defects

No blocking defects.

| ID | Severity | Title | Repro | Expected | Actual |
|---|---|---|---|---|---|
| N1 | minor (non-blocking) | Fixed 10-decimal rounding erases tiny results | `unitconv 1e-11 m km` | Value close to `1e-14`, or a notation that keeps significance | `0.0 km` (the true value is 1e-14 km). `round(result, 10)` drops significance for magnitudes below 1e-10. Larger values are fine. |
| N2 | minor (non-blocking) | Input accepts Python-only number syntax not in the docs | `unitconv 1_000 m km` → `1.0 km`; `unitconv " 100 " C F` → `212.0 F` | Either documented as accepted or rejected | Accepted silently. Harmless, but the README does not say so. |
| N3 | minor (non-blocking) | README claim "tests are also pytest-compatible" is unverified | — | Verified if pytest runs the suite | pytest is not installed in this container (`ModuleNotFoundError: No module named 'pytest'`), so the claim was not checked. |
| N4 | cosmetic (non-blocking) | Tiny negative results print with a sign-only zero | `unitconv -0.0000000000001 km m` → `-1e-10 m`; `-1e-11 m km` → `-0.0 km` | `0.0`, or `-0.0` consistently | `-0.0 km` appears for values that round to zero. Same root cause as N1. Engineer report already flagged this. |

## Notes on method and deviations

- Acceptance tests use only the CLI's stdout, stderr and exit code. They use an independent oracle for conversion values, not the package's own `convert` function.
- Brief said to install into `/tmp/uc-venv`. I followed the intent (throwaway venv outside `/workspace`) but used the session scratchpad directory, and installed from a copy of the project. That keeps `build/` and `*.egg-info` out of the product tree. The in-tree `pip install` would have written those files into `unitconv/`.
- No product code, README, or other tests were changed. No git commands were run. No commits.
- The 54-test count includes the 27 engineer tests (`test_core.py`, `test_cli.py`), which I ran but did not review in depth.
