#!/usr/bin/env python3
"""Independent Phase 12D check of report equation (8.3).

The reference value uses the defining Lucas recurrence linearly modulo
``p^2``.  This intentionally differs from the fast-doubling engine in the
pre-frozen Claude implementation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from typing import TypedDict


class HarmonicRow(TypedDict):
    p: int
    chi: int
    lucas: int
    harmonic: int


def is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def primes_below(limit: int) -> list[int]:
    """Return primes below ``limit`` using a bounded Eratosthenes sieve."""
    if limit <= 2:
        return []
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for prime in range(2, int((limit - 1) ** 0.5) + 1):
        if sieve[prime]:
            start = prime * prime
            count = (limit - 1 - start) // prime + 1
            sieve[start:limit:prime] = b"\x00" * count
    return [value for value, keep in enumerate(sieve) if keep]


def character_minus_two(p: int) -> int:
    """Return the Legendre symbol (-2/p) for an odd prime p."""
    residue = pow(p - 2, (p - 1) // 2, p)
    if residue == 1:
        return 1
    if residue == p - 1:
        return -1
    raise ValueError("p must be an odd prime not dividing two")


def validate_prime(p: int) -> None:
    if p < 5 or not is_prime(p):
        raise ValueError("p must be a prime not dividing six")


def fermat_quotient_two(p: int) -> int:
    validate_prime(p)
    return ((pow(2, p - 1, p * p) - 1) // p) % p


def lucas_quotient(p: int) -> int:
    """Compute U_(p-chi)(2,3)/p modulo p by linear recurrence."""
    validate_prime(p)
    chi = character_minus_two(p)
    index = p - chi
    modulus = p * p
    previous, current = 0, 1
    for _ in range(index):
        previous, current = current, (2 * current - 3 * previous) % modulus
    if previous % p:
        raise AssertionError("Lucas numerator is not divisible by p")
    return previous // p % p


def split_harmonic_quotient(p: int) -> int:
    """The chi=+1 branch of report (8.3)."""
    total = fermat_quotient_two(p) * pow(6, -1, p) % p
    harmonic = 0
    power = 1
    for denominator in range(1, p - 1):
        harmonic = (harmonic + pow(denominator, -1, p)) % p
        if denominator % 2 == 1:
            total = (total + power * harmonic) % p
            power = power * -2 % p
    return total


def inert_harmonic_quotient(p: int) -> int:
    """The chi=-1 branch of report (8.3)."""
    total = -fermat_quotient_two(p) * pow(2, -1, p)
    power = -2 % p
    for r in range(1, (p - 3) // 2 + 1):
        denominator = (2 * r) * (2 * r + 1) % p
        total -= power * pow(denominator, -1, p)
        power = power * -2 % p
    return total % p


def harmonic_quotient(p: int) -> int:
    validate_prime(p)
    if character_minus_two(p) == 1:
        return split_harmonic_quotient(p)
    return inert_harmonic_quotient(p)


def harmonic_vector(limit: int) -> list[HarmonicRow]:
    rows: list[HarmonicRow] = []
    for p in primes_below(limit):
        if p in (2, 3):
            continue
        lucas = lucas_quotient(p)
        formula = harmonic_quotient(p)
        rows.append(
            {
                "p": p,
                "chi": character_minus_two(p),
                "lucas": lucas,
                "harmonic": formula,
            }
        )
    return rows


def canonical_vector_bytes(rows: list[HarmonicRow]) -> bytes:
    return (json.dumps(rows, separators=(",", ":"), sort_keys=True) + "\n").encode()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=5000)
    parser.add_argument("--json", type=str)
    args = parser.parse_args()

    rows = harmonic_vector(args.limit)
    mismatches = [row for row in rows if row["lucas"] != row["harmonic"]]
    encoded = canonical_vector_bytes(rows)
    if args.json:
        with open(args.json, "wb") as output:
            output.write(encoded)
    print(
        json.dumps(
            {
                "limit_exclusive": args.limit,
                "primes": len(rows),
                "split": sum(row["chi"] == 1 for row in rows),
                "inert": sum(row["chi"] == -1 for row in rows),
                "zeroes": [row["p"] for row in rows if row["lucas"] == 0],
                "mismatches": len(mismatches),
                "vector_sha256": hashlib.sha256(encoded).hexdigest(),
            },
            sort_keys=True,
        )
    )
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

