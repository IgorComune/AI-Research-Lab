# Code review (lead, tech-lead-dryrun) — per decision D6

Scope: src/unitconv/{core,cli,__main__}.py, pyproject.toml, README.md, tests/.
Verdict: __approve, no blocking findings.__

Non-blocking:

- N1: finite/numeric check duplicated in cli.py and core.py (harmless; core stays safe for library use).
- N2: `-h`/`--help` recognised only as first argument (because `--` is prepended to allow negative values). Acceptable; documented behaviour of `unitconv -h`.
- N3: `-0 m ft` prints `-0.0 ft` (float sign); cosmetic.
- N4: README states exit code 0 for `--help`; correct.
Positive: pure core API with ConversionError(ValueError), every ordered pair via itertools.product for both dimensions, absolute-zero tolerance, overflow guard, console script wired.
