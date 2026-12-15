# unitconv

Small stdlib-only Python CLI that converts temperatures and lengths.

## Install

```sh
python3 -m venv /tmp/unitconv-venv && . /tmp/unitconv-venv/bin/activate
pip install -e .
unitconv 100 C F
```

Or without installing, from this directory:

```sh
PYTHONPATH=src python3 -m unitconv 100 C F
```

## Usage

```text
python -m unitconv <value> <from> <to>
```

```console
$ python -m unitconv 100 C F
212.0 F
$ python -m unitconv -40 C F
-40.0 F
$ python -m unitconv 1 mi ft
5280.0 ft
$ python -m unitconv 1 C m
unitconv: error: cannot convert between different dimensions: C to m
```

Output is `<value> <to_unit>`, with the value rounded to 10 decimal places.
Converting a unit to itself is allowed.

## Units (case-sensitive)

| Dimension   | Symbol | Meaning                     |
|-------------|--------|-----------------------------|
| Temperature | `C`    | degrees Celsius             |
|             | `F`    | degrees Fahrenheit          |
|             | `K`    | kelvin                      |
| Length      | `m`    | meter                       |
|             | `ft`   | foot (0.3048 m)             |
|             | `in`   | inch (0.0254 m)             |
|             | `km`   | kilometer (1000 m)          |
|             | `mi`   | mile (1609.344 m)           |

## Exit codes

| Code | Meaning |
|------|---------|
| 0 | success (also `--help`) |
| 2 | any error: unknown unit, cross-dimension conversion, non-numeric or non-finite value (`nan`, `inf`), temperature below absolute zero, result out of range, wrong argument count |

Errors are printed to stderr as `unitconv: error: <message>`.

## Library use

```python
from unitconv import convert, ConversionError
convert(100, "C", "F")  # 212.0
```

## Tests

```sh
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

The tests are also pytest-compatible (`pytest` with `pythonpath = src` or after `pip install -e .`).
