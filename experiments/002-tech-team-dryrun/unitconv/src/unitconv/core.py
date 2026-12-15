"""Pure conversion API."""

from __future__ import annotations

import math

TEMPERATURE_UNITS = ("C", "F", "K")

# Meters per unit.
LENGTH_FACTORS = {
    "m": 1.0,
    "ft": 0.3048,
    "in": 0.0254,
    "km": 1000.0,
    "mi": 1609.344,
}
LENGTH_UNITS = tuple(LENGTH_FACTORS)
ALL_UNITS = TEMPERATURE_UNITS + LENGTH_UNITS

# Tolerance for float noise when checking absolute zero (in kelvin).
_ABS_ZERO_EPS = 1e-9


class ConversionError(ValueError):
    """Raised for any invalid conversion request."""


def _to_kelvin(value: float, unit: str) -> float:
    if unit == "K":
        return value
    if unit == "C":
        return value + 273.15
    return (value - 32.0) * 5.0 / 9.0 + 273.15  # F


def _from_kelvin(kelvin: float, unit: str) -> float:
    if unit == "K":
        return kelvin
    if unit == "C":
        return kelvin - 273.15
    return (kelvin - 273.15) * 9.0 / 5.0 + 32.0  # F


def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert ``value`` from ``from_unit`` to ``to_unit``.

    Raises ConversionError for unknown units, cross-dimension conversions,
    non-finite values, temperatures below absolute zero, or overflow.
    """
    for unit in (from_unit, to_unit):
        if unit not in ALL_UNITS:
            raise ConversionError(
                f"unknown unit {unit!r}; valid units: {', '.join(ALL_UNITS)}"
            )
    try:
        value = float(value)
    except (TypeError, ValueError):
        raise ConversionError(f"invalid numeric value: {value!r}") from None
    if not math.isfinite(value):
        raise ConversionError(f"value must be finite, got {value!r}")

    if from_unit in TEMPERATURE_UNITS and to_unit in TEMPERATURE_UNITS:
        kelvin = _to_kelvin(value, from_unit)
        if kelvin < -_ABS_ZERO_EPS:
            raise ConversionError(
                f"temperature {value} {from_unit} is below absolute zero"
            )
        result = _from_kelvin(max(kelvin, 0.0), to_unit)
    elif from_unit in LENGTH_FACTORS and to_unit in LENGTH_FACTORS:
        result = value * LENGTH_FACTORS[from_unit] / LENGTH_FACTORS[to_unit]
    else:
        raise ConversionError(
            f"cannot convert between different dimensions: {from_unit} to {to_unit}"
        )
    if not math.isfinite(result):
        raise ConversionError("result is out of range")
    return result
