#!/usr/bin/env python3
"""Small standard-library-only calculator used by the Lemon Toolkit test."""

import json
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print("error: expected exactly two positive integers", file=sys.stderr)
        return 2

    try:
        first = int(sys.argv[1], 10)
        second = int(sys.argv[2], 10)
    except ValueError:
        print("error: arguments must be integers", file=sys.stderr)
        return 2

    if first <= 0 or second <= 0:
        print("error: arguments must be positive", file=sys.stderr)
        return 2

    result = {
        "sum": first + second,
        "difference": first - second,
        "product": first * second,
        "average": (first + second) / 2,
    }
    print(json.dumps(result, separators=(",", ":"), allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
