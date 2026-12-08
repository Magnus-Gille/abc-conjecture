"""Enumerate primitive Pythagorean triples and count those with rad(xyz) <= z²."""

import argparse
from array import array
from math import gcd, isqrt, log


def radicals(limit):
    values = array("I", [1]) * (limit + 1)
    for p in range(2, limit + 1):
        if values[p] == 1:
            for multiple in range(p, limit + 1, p):
                values[multiple] *= p
    return values


def triples(limit):
    for m in range(2, isqrt(limit) + 1):
        stop = min(m - 1, isqrt(limit - m * m))
        for n in range(1 + m % 2, stop + 1, 2):
            if gcd(m, n) == 1:
                x, y = sorted((2 * m * n, m * m - n * n))
                yield x, y, m * m + n * n


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=10**7)
    args = parser.parse_args()
    if not 5 <= args.limit <= 2**32 - 1:
        parser.error("limit must be between 5 and 2^32-1")

    # Verify Euclid parametrization against direct squares on its small domain.
    small = min(args.limit, 1000)
    expected = set()
    for z in range(2, small + 1):
        for x in range(1, isqrt(z * z // 2) + 1):
            y = isqrt(z * z - x * x)
            if x * x + y * y == z * z and gcd(x, y) == 1:
                expected.add((x, y, z))
    assert set(triples(small)) == expected

    rad = radicals(args.limit)
    total = count = 0
    best = None
    for x, y, z in triples(args.limit):
        total += 1
        radical = rad[x] * rad[y] * rad[z]
        if radical <= z * z:
            count += 1
            entry = (2 * log(z) / log(radical), x, y, z, radical)
            if best is None or entry > best:
                best = entry
    print("triples", total, "hits", count, "directly checked", len(expected))
    print("largest observed quality and roots", best)


if __name__ == "__main__":
    main()
