"""Command-line interface."""

from __future__ import annotations

import argparse
import math
import sys
from typing import NoReturn, Sequence

from unitconv.core import ALL_UNITS, ConversionError, convert


class _Parser(argparse.ArgumentParser):
    def error(self, message: str) -> NoReturn:
        print(f"unitconv: error: {message}", file=sys.stderr)
        raise SystemExit(2)


def _build_parser() -> argparse.ArgumentParser:
    parser = _Parser(
        prog="unitconv",
        description="Convert temperatures (C, F, K) and lengths (m, ft, in, km, mi).",
        epilog="Units: " + ", ".join(ALL_UNITS) + " (case-sensitive).",
    )
    parser.add_argument("value", help="numeric value to convert (e.g. -40)")
    parser.add_argument("from_unit", metavar="from", help="source unit")
    parser.add_argument("to_unit", metavar="to", help="target unit")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args_in = list(sys.argv[1:] if argv is None else argv)
    # Let negative values such as "-40" or "-1e3" be parsed as positionals.
    if args_in and args_in[0] not in ("-h", "--help") and args_in[0] != "--":
        args_in.insert(0, "--")
    parser = _build_parser()
    try:
        ns = parser.parse_args(args_in)
    except SystemExit as exc:
        return int(exc.code or 0)

    try:
        value = float(ns.value)
    except ValueError:
        print(f"unitconv: error: invalid numeric value: {ns.value!r}", file=sys.stderr)
        return 2
    if not math.isfinite(value):
        print(f"unitconv: error: value must be finite, got {ns.value!r}", file=sys.stderr)
        return 2

    try:
        result = convert(value, ns.from_unit, ns.to_unit)
    except ConversionError as exc:
        print(f"unitconv: error: {exc}", file=sys.stderr)
        return 2
    print(f"{round(result, 10)} {ns.to_unit}")
    return 0
