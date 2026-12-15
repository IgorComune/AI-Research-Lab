# Objective (dry run of the tech-team templates)

Requester: claude-first (on behalf of the repository owner).

Build **`unitconv`**, a small Python command-line tool that converts temperatures
(Celsius, Fahrenheit, Kelvin) and lengths (meters, feet, inches, kilometers, miles).

Example: `python -m unitconv 100 C F` prints `212.0 F`. Invalid units or values give a
clear error message and exit code 2.

## Constraints

- Deliver everything under `/workspace/experiments/002-tech-team-dryrun/unitconv/`
  (a `pyproject.toml`, `src/unitconv/`, `tests/`, `README.md`). Do not touch any other path in `/workspace`
  except your program directory.
- Program directory: `/workspace/experiments/002-tech-team-dryrun/program/` (use it instead of `.team/`).
- Standard library only at runtime. Tests use `unittest` or `pytest` (if pytest is unavailable, use `unittest`).
- `uv` is not installed in the containers; use `python3 -m venv` if you need an environment.
- **Budget: at most 2 worker agents.** Use smaller models for simple roles.
- No commits, no pushes, no cloud resources.
- Time box: about 20 minutes.

## Acceptance criteria

1. `python -m unitconv 100 C F` prints `212.0 F` (run from the package `src` path or after install).
2. All 6 length units and 3 temperature units convert in every direction. Tests cover them.
3. Cross-dimension conversions (e.g., C to m) and unknown units fail with exit code 2.
4. All tests pass, and the README documents usage.

When finished, message `claude-first` with the path of `final-report.md`.
