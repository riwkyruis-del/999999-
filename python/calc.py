#!/usr/bin/env python3
"""Compute the sum of all primes below LIMIT (a large number, ~6.4e15 for
the default limit) and report how long the computation took.

LIMIT defaults to 500,000,000 and can be overridden with a command-line
argument:  python calc.py 100000000

The number is large enough to be interesting but small enough to fit easily
in a 64-bit integer. The sieve at this size is a meaningfully heavy
computation (several seconds in C++, ~20s in pure Python).
"""

import sys
import time

DEFAULT_LIMIT = 500_000_000
MAX_LIMIT = 2_000_000_000


def parse_limit(argv: list[str]) -> int:
    if len(argv) <= 1:
        return DEFAULT_LIMIT
    try:
        limit = int(argv[1])
    except ValueError:
        raise SystemExit(f"limit must be an integer, got {argv[1]!r}")
    if not 1 <= limit <= MAX_LIMIT:
        raise SystemExit(f"limit must be between 1 and {MAX_LIMIT}, got {limit}")
    return limit


def sum_primes(limit: int) -> int:
    """Return the sum of every prime number below `limit` using a sieve."""
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    i = 2
    while i * i <= limit:
        if is_prime[i]:
            # Zero out every multiple of i, starting at i*i.
            is_prime[i * i : limit + 1 : i] = b"\x00" * ((limit - i * i) // i + 1)
        i += 1
    total = 0
    for n in range(2, limit + 1):
        if is_prime[n]:
            total += n
    return total


def main() -> None:
    limit = parse_limit(sys.argv)

    start = time.perf_counter()
    result = sum_primes(limit)
    elapsed = time.perf_counter() - start

    print("Language: Python")
    print(f"Sum of primes below {limit}: {result}")
    print(f"Time: {elapsed:.6f} seconds")


if __name__ == "__main__":
    main()
