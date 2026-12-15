#!/usr/bin/env python3
"""Compute the sum of all primes below 1,000,000,000 (a large number, ~2.47e16)
and report how long the computation took.

The number is large enough to be interesting but small enough to fit easily
in a 64-bit integer. The sieve at this size is a heavy computation
(several seconds in C++ and ~45s in pure Python on a typical machine).
"""

import time

LIMIT = 1_000_000_000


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
    start = time.perf_counter()
    result = sum_primes(LIMIT)
    elapsed = time.perf_counter() - start

    print("Language: Python")
    print(f"Sum of primes below {LIMIT}: {result}")
    print(f"Time: {elapsed:.6f} seconds")


if __name__ == "__main__":
    main()
