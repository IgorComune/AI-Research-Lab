import itertools
import math
import unittest

from unitconv.core import (
    LENGTH_UNITS,
    TEMPERATURE_UNITS,
    ConversionError,
    convert,
)

# value in each temperature unit equal to 100 C
TEMP_100C = {"C": 100.0, "F": 212.0, "K": 373.15}
# 1 km expressed in each length unit
LEN_1KM = {"m": 1000.0, "ft": 1000 / 0.3048, "in": 1000 / 0.0254,
           "km": 1.0, "mi": 1000 / 1609.344}


class TestTemperature(unittest.TestCase):
    def test_every_ordered_pair(self):
        for a, b in itertools.product(TEMPERATURE_UNITS, repeat=2):
            with self.subTest(a=a, b=b):
                self.assertAlmostEqual(
                    convert(TEMP_100C[a], a, b), TEMP_100C[b], places=9
                )

    def test_known_values(self):
        self.assertAlmostEqual(convert(0, "C", "F"), 32.0)
        self.assertAlmostEqual(convert(0, "C", "K"), 273.15)
        self.assertAlmostEqual(convert(-40, "C", "F"), -40.0)
        self.assertAlmostEqual(convert(-40, "F", "C"), -40.0)
        self.assertAlmostEqual(convert(32, "F", "C"), 0.0)

    def test_round_trips(self):
        for a, b in itertools.permutations(TEMPERATURE_UNITS, 2):
            for v in (0.0, 36.6, 100.0, 1234.5):
                with self.subTest(a=a, b=b, v=v):
                    self.assertAlmostEqual(
                        convert(convert(v, a, b), b, a), v, places=7
                    )

    def test_absolute_zero_allowed(self):
        self.assertAlmostEqual(convert(0, "K", "C"), -273.15)
        self.assertAlmostEqual(convert(-273.15, "C", "K"), 0.0)
        self.assertAlmostEqual(convert(-459.67, "F", "K"), 0.0, places=6)

    def test_below_absolute_zero(self):
        for v, u in ((-0.01, "K"), (-273.16, "C"), (-459.68, "F")):
            with self.subTest(v=v, u=u), self.assertRaises(ConversionError):
                convert(v, u, "K")


class TestLength(unittest.TestCase):
    def test_every_ordered_pair(self):
        for a, b in itertools.product(LENGTH_UNITS, repeat=2):
            with self.subTest(a=a, b=b):
                self.assertAlmostEqual(
                    convert(LEN_1KM[a], a, b), LEN_1KM[b], places=7
                )

    def test_known_values(self):
        self.assertAlmostEqual(convert(1, "mi", "ft"), 5280.0, places=7)
        self.assertAlmostEqual(convert(1, "ft", "in"), 12.0, places=9)
        self.assertAlmostEqual(convert(1, "km", "m"), 1000.0)
        self.assertAlmostEqual(convert(1, "in", "m"), 0.0254)

    def test_round_trips(self):
        for a, b in itertools.permutations(LENGTH_UNITS, 2):
            with self.subTest(a=a, b=b):
                self.assertAlmostEqual(
                    convert(convert(3.5, a, b), b, a), 3.5, places=9
                )

    def test_negative_length(self):
        self.assertAlmostEqual(convert(-1, "km", "m"), -1000.0)


class TestErrors(unittest.TestCase):
    def test_unknown_unit(self):
        for args in ((1, "X", "m"), (1, "m", "yd"), (1, "c", "f"), (1, "FT", "m")):
            with self.subTest(args=args), self.assertRaises(ConversionError) as cm:
                convert(*args)
            self.assertIn("valid units", str(cm.exception))

    def test_cross_dimension(self):
        for a, b in ((("C", "m")), ("m", "K"), ("mi", "F")):
            with self.subTest(a=a, b=b), self.assertRaises(ConversionError):
                convert(1, a, b)

    def test_non_finite(self):
        for v in (math.nan, math.inf, -math.inf):
            with self.subTest(v=v), self.assertRaises(ConversionError):
                convert(v, "m", "ft")

    def test_non_numeric(self):
        with self.assertRaises(ConversionError):
            convert("abc", "m", "ft")  # type: ignore[arg-type]

    def test_overflow(self):
        with self.assertRaises(ConversionError):
            convert(1e308, "km", "m")

    def test_is_value_error(self):
        self.assertTrue(issubclass(ConversionError, ValueError))


if __name__ == "__main__":
    unittest.main()
