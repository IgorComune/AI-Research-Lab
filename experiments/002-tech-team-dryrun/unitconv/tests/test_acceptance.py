"""Black-box acceptance tests for the unitconv CLI.

These tests run ``python -m unitconv`` in a subprocess and only inspect
stdout, stderr and the exit code. They do not import the package.

Run from the project root:
    PYTHONPATH=src python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import itertools
import math
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

UNITCONV_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = UNITCONV_ROOT / "src"

TEMP_UNITS = ("C", "F", "K")
LENGTH_UNITS = ("m", "ft", "in", "km", "mi")

# Independent reference oracle (not taken from the implementation).
_METERS_PER_UNIT = {"m": 1.0, "ft": 0.3048, "in": 0.0254, "km": 1000.0, "mi": 1609.344}


def _ref_to_kelvin(value: float, unit: str) -> float:
    if unit == "K":
        return value
    if unit == "C":
        return value + 273.15
    if unit == "F":
        return (value - 32.0) * 5.0 / 9.0 + 273.15
    raise AssertionError(unit)


def _ref_from_kelvin(kelvin: float, unit: str) -> float:
    if unit == "K":
        return kelvin
    if unit == "C":
        return kelvin - 273.15
    if unit == "F":
        return (kelvin - 273.15) * 9.0 / 5.0 + 32.0
    raise AssertionError(unit)


def ref_convert(value: float, src: str, dst: str) -> float:
    if src in TEMP_UNITS:
        return _ref_from_kelvin(_ref_to_kelvin(value, src), dst)
    return value * _METERS_PER_UNIT[src] / _METERS_PER_UNIT[dst]


def run_cli(*args: str) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(SRC_DIR)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, "-m", "unitconv", *args],
        cwd=str(UNITCONV_ROOT),
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )


class AcceptanceAC1(unittest.TestCase):
    """AC1: `python -m unitconv 100 C F` prints `212.0 F`."""

    def test_100C_to_F_exact_stdout(self):
        proc = run_cli("100", "C", "F")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(proc.stdout, "212.0 F\n")
        self.assertEqual(proc.stderr, "")


class AcceptanceAC2(unittest.TestCase):
    """AC2: every ordered pair of units converts to a finite, correct value."""

    def _check_pair(self, value: str, src: str, dst: str):
        proc = run_cli(value, src, dst)
        self.assertEqual(proc.returncode, 0, f"{value} {src} {dst}: {proc.stderr}")
        parts = proc.stdout.split()
        self.assertEqual(len(parts), 2, f"unexpected stdout {proc.stdout!r}")
        number, unit = parts
        self.assertEqual(unit, dst)
        got = float(number)
        self.assertTrue(math.isfinite(got), f"non-finite output {number!r}")
        expected = ref_convert(float(value), src, dst)
        self.assertAlmostEqual(got, expected, delta=1e-6,
                               msg=f"{value} {src} -> {dst}")

    def test_every_ordered_temperature_pair(self):
        for src, dst in itertools.product(TEMP_UNITS, repeat=2):
            with self.subTest(src=src, dst=dst):
                self._check_pair("37.5", src, dst)

    def test_every_ordered_length_pair(self):
        for src, dst in itertools.product(LENGTH_UNITS, repeat=2):
            with self.subTest(src=src, dst=dst):
                self._check_pair("2.5", src, dst)

    def test_temperature_anchors(self):
        anchors = [
            ("0", "C", "F", "32.0"),
            ("32", "F", "C", "0.0"),
            ("100", "C", "K", "373.15"),
            ("0", "K", "C", "-273.15"),
            ("0", "C", "K", "273.15"),
            ("212", "F", "K", "373.15"),
        ]
        for value, src, dst, want in anchors:
            with self.subTest(value=value, src=src, dst=dst):
                proc = run_cli(value, src, dst)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertAlmostEqual(float(proc.stdout.split()[0]),
                                       float(want), delta=1e-9)

    def test_length_anchors(self):
        anchors = [
            ("1", "mi", "ft", 5280.0),
            ("1", "km", "m", 1000.0),
            ("1", "ft", "in", 12.0),
            ("1", "in", "m", 0.0254),
            ("1", "mi", "km", 1.609344),
            ("1000", "m", "km", 1.0),
        ]
        for value, src, dst, want in anchors:
            with self.subTest(value=value, src=src, dst=dst):
                proc = run_cli(value, src, dst)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertAlmostEqual(float(proc.stdout.split()[0]), want,
                                       delta=1e-9)

    def test_identity_conversion(self):
        for unit in TEMP_UNITS + LENGTH_UNITS:
            with self.subTest(unit=unit):
                proc = run_cli("42", unit, unit)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertEqual(proc.stdout, f"42.0 {unit}\n")


class AcceptanceAC3Failures(unittest.TestCase):
    """AC3: invalid requests exit 2, write a message to stderr, nothing to stdout."""

    def assert_usage_failure(self, *args: str):
        proc = run_cli(*args)
        self.assertEqual(proc.returncode, 2,
                         f"args={args!r} rc={proc.returncode} stdout={proc.stdout!r}")
        self.assertEqual(proc.stdout, "", f"stdout should be empty for {args!r}")
        self.assertTrue(proc.stderr.strip(), f"stderr empty for {args!r}")
        self.assertIn("unitconv", proc.stderr)
        return proc

    def test_cross_dimension_temperature_to_length(self):
        proc = self.assert_usage_failure("1", "C", "m")
        self.assertIn("C", proc.stderr)
        self.assertIn("m", proc.stderr)

    def test_cross_dimension_length_to_temperature(self):
        self.assert_usage_failure("1", "m", "K")

    def test_cross_dimension_kelvin_to_km(self):
        self.assert_usage_failure("10", "K", "km")

    def test_cross_dimension_all_mixed_pairs(self):
        for t, l in itertools.product(TEMP_UNITS, LENGTH_UNITS):
            with self.subTest(src=t, dst=l):
                self.assert_usage_failure("1", t, l)
            with self.subTest(src=l, dst=t):
                self.assert_usage_failure("1", l, t)

    def test_unknown_source_unit(self):
        self.assert_usage_failure("1", "X", "m")

    def test_unknown_target_unit(self):
        self.assert_usage_failure("1", "m", "parsecs")

    def test_unknown_unit_both_sides(self):
        self.assert_usage_failure("1", "furlong", "yd")

    def test_non_numeric_value(self):
        proc = self.assert_usage_failure("abc", "C", "F")
        self.assertIn("abc", proc.stderr)

    def test_empty_string_value(self):
        self.assert_usage_failure("", "C", "F")

    def test_non_finite_values(self):
        for bad in ("nan", "inf", "-inf"):
            with self.subTest(value=bad):
                self.assert_usage_failure(bad, "C", "F")

    def test_below_absolute_zero(self):
        self.assert_usage_failure("-300", "C", "F")
        self.assert_usage_failure("-500", "F", "K")
        self.assert_usage_failure("-1", "K", "C")

    def test_wrong_arg_count_none(self):
        self.assert_usage_failure()

    def test_wrong_arg_count_one(self):
        self.assert_usage_failure("100")

    def test_wrong_arg_count_two(self):
        self.assert_usage_failure("100", "C")

    def test_wrong_arg_count_four(self):
        self.assert_usage_failure("100", "C", "F", "K")

    def test_lowercase_units_rejected(self):
        # README documents units as case-sensitive.
        self.assert_usage_failure("100", "c", "F")
        self.assert_usage_failure("1", "mi", "FT")


class AcceptanceNegativeInput(unittest.TestCase):
    def test_negative_temperature(self):
        proc = run_cli("-40", "C", "F")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(proc.stdout, "-40.0 F\n")
        self.assertEqual(proc.stderr, "")

    def test_negative_length(self):
        proc = run_cli("-1", "km", "m")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(proc.stdout, "-1000.0 m\n")

    def test_negative_scientific_notation(self):
        proc = run_cli("-1e3", "m", "km")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(proc.stdout, "-1.0 km\n")


class AcceptanceAC4Docs(unittest.TestCase):
    """AC4 (part): README usage examples behave as documented."""

    def test_readme_documents_example_output(self):
        readme = (UNITCONV_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("212.0 F", readme)
        self.assertIn("-40.0 F", readme)
        self.assertIn("5280.0 ft", readme)

    def test_readme_example_commands_match_output(self):
        readme = (UNITCONV_ROOT / "README.md").read_text(encoding="utf-8")
        pattern = re.compile(r"^\$ python -m unitconv (.+)$", re.MULTILINE)
        commands = pattern.findall(readme)
        self.assertGreaterEqual(len(commands), 3)
        for cmd in commands:
            with self.subTest(cmd=cmd):
                args = cmd.split()
                proc = run_cli(*args)
                if cmd.startswith("1 C m"):
                    # Documented error example: must fail with exit 2.
                    self.assertEqual(proc.returncode, 2, proc.stderr)
                    self.assertEqual(proc.stdout, "")
                    self.assertTrue(proc.stderr.strip())
                else:
                    self.assertEqual(proc.returncode, 0, proc.stderr)
                    self.assertTrue(proc.stdout.strip())


if __name__ == "__main__":
    unittest.main()
