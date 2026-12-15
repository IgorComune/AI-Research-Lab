import contextlib
import io
import os
import subprocess
import sys
import unittest
from pathlib import Path

from unitconv.cli import main

SRC = str(Path(__file__).resolve().parents[1] / "src")


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(list(argv))
    return code, out.getvalue(), err.getvalue()


class TestMain(unittest.TestCase):
    def test_success(self):
        self.assertEqual(run("100", "C", "F"), (0, "212.0 F\n", ""))
        self.assertEqual(run("0", "C", "K"), (0, "273.15 K\n", ""))
        self.assertEqual(run("1", "mi", "ft"), (0, "5280.0 ft\n", ""))
        self.assertEqual(run("1", "ft", "in"), (0, "12.0 in\n", ""))
        self.assertEqual(run("1", "km", "m"), (0, "1000.0 m\n", ""))

    def test_identity(self):
        self.assertEqual(run("5", "m", "m"), (0, "5.0 m\n", ""))
        self.assertEqual(run("5", "K", "K"), (0, "5.0 K\n", ""))

    def test_negative_values(self):
        self.assertEqual(run("-40", "C", "F"), (0, "-40.0 F\n", ""))
        self.assertEqual(run("-1e3", "m", "km"), (0, "-1.0 km\n", ""))
        self.assertEqual(run("-0.5", "km", "m"), (0, "-500.0 m\n", ""))

    def assert_error(self, *argv, contains=None):
        code, out, err = run(*argv)
        self.assertEqual(code, 2, (out, err))
        self.assertEqual(out, "")
        self.assertTrue(err.startswith("unitconv: error:"), err)
        if contains:
            self.assertIn(contains, err)

    def test_unknown_unit(self):
        self.assert_error("1", "X", "m", contains="valid units")
        self.assert_error("1", "m", "yd", contains="valid units")
        self.assert_error("1", "c", "f", contains="valid units")

    def test_cross_dimension(self):
        self.assert_error("1", "C", "m", contains="dimension")
        self.assert_error("1", "mi", "K", contains="dimension")

    def test_bad_values(self):
        self.assert_error("abc", "C", "F", contains="numeric")
        self.assert_error("nan", "C", "F", contains="finite")
        self.assert_error("inf", "m", "ft", contains="finite")
        self.assert_error("-inf", "m", "ft", contains="finite")

    def test_below_absolute_zero(self):
        self.assert_error("-300", "C", "K", contains="absolute zero")
        self.assert_error("-1", "K", "C", contains="absolute zero")

    def test_wrong_arg_count(self):
        self.assert_error()
        self.assert_error("1")
        self.assert_error("1", "C")
        self.assert_error("1", "C", "F", "extra")

    def test_help_exits_zero(self):
        code, out, _ = run("--help")
        self.assertEqual(code, 0)
        self.assertIn("usage:", out)


class TestSubprocess(unittest.TestCase):
    def _run(self, *argv):
        env = dict(os.environ, PYTHONPATH=SRC)
        return subprocess.run(
            [sys.executable, "-m", "unitconv", *argv],
            capture_output=True, text=True, env=env,
        )

    def test_module_success(self):
        p = self._run("100", "C", "F")
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, "212.0 F\n", ""))

    def test_module_negative(self):
        p = self._run("-40", "C", "F")
        self.assertEqual((p.returncode, p.stdout), (0, "-40.0 F\n"))

    def test_module_error(self):
        p = self._run("1", "C", "m")
        self.assertEqual(p.returncode, 2)
        self.assertEqual(p.stdout, "")
        self.assertTrue(p.stderr.startswith("unitconv: error:"))


if __name__ == "__main__":
    unittest.main()
