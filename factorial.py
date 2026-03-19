#!/usr/bin/env python3
import argparse
import sys


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("factorial is undefined for negative integers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Calculate the factorial of a non-negative integer.")
    parser.add_argument("number", type=int, help="Non-negative integer to calculate factorial for")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        print(factorial(args.number))
        return 0
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
