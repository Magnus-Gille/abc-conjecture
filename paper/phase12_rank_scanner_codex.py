#!/usr/bin/env python3
"""Independent level-first scanner for the canonical quadratic tower.

The scanner enumerates the two forced residue classes at each level,
tests primality, and then applies the exact-order criterion from Phase 12A.
It uses only the Python standard library and is deterministic below 2^64.
"""

from __future__ import annotations

import argparse
import json
import math
from typing import Any


MILLER_RABIN_BASES = (
    2,
    325,
    9_375,
    28_178,
    450_775,
    9_780_504,
    1_795_265_022,
)

SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def pair_mul(
    left: tuple[int, int],
    right: tuple[int, int],
    modulus: int,
) -> tuple[int, int]:
    """Multiply a+b*s and c+d*s modulo s^2+2 and ``modulus``."""
    if modulus <= 1:
        raise ValueError("modulus must exceed one")
    a, b = left
    c, d = right
    return (
        (a * c - 2 * b * d) % modulus,
        (a * d + b * c) % modulus,
    )


def pair_pow(
    base: tuple[int, int],
    exponent: int,
    modulus: int,
) -> tuple[int, int]:
    """Exponentiate in (Z/modulus Z)[s]/(s^2+2)."""
    if exponent < 0:
        raise ValueError("exponent must be nonnegative")

    result = (1, 0)
    factor = (base[0] % modulus, base[1] % modulus)
    remaining = exponent
    while remaining:
        if remaining & 1:
            result = pair_mul(result, factor, modulus)
        factor = pair_mul(factor, factor, modulus)
        remaining //= 2
    return result


def legendre(a: int, p: int) -> int:
    """Return the Legendre symbol (a/p) for an odd prime p."""
    residue = pow(a % p, (p - 1) // 2, p)
    if residue == p - 1:
        return -1
    return residue


def valuation_two(n: int) -> int:
    """Return v_2(n) for a nonzero integer."""
    if n == 0:
        raise ValueError("the 2-adic valuation of zero is infinite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def is_prime_64(n: int) -> bool:
    """Deterministically test primality for signed inputs below 2^64."""
    if n >= 2**64:
        raise ValueError("deterministic primality is restricted to 64-bit inputs")
    if n < 2:
        return False

    for prime in SMALL_PRIMES:
        if n % prime == 0:
            return n == prime

    odd_part = n - 1
    two_depth = valuation_two(odd_part)
    odd_part >>= two_depth

    for base in MILLER_RABIN_BASES:
        reduced_base = base % n
        if reduced_base == 0:
            continue
        witness = pow(reduced_base, odd_part, n)
        if witness in (1, n - 1):
            continue

        for _ in range(two_depth - 1):
            witness = witness * witness % n
            if witness == n - 1:
                break
        else:
            return False

    return True


def minimal_w(modulus: int) -> tuple[int, int]:
    """Return w=(-1+2s)/3 in the quadratic pair ring."""
    inverse_three = pow(3, -1, modulus)
    return (-inverse_three % modulus, 2 * inverse_three % modulus)


def _layer_record_for_prime(p: int, j: int) -> dict[str, int] | None:
    """Apply the exact level and valuation tests to a known prime."""
    if p in (2, 3) or j < 0:
        return None

    modulus_order = 2 ** (j + 3)
    half_order = modulus_order // 2
    chi = legendre(-2, p)

    if (p - chi) % modulus_order:
        return None

    if pair_pow(minimal_w(p), half_order, p) != (p - 1, 0):
        return None

    valuation = 1
    prime_power = p * p
    while pair_pow(
        minimal_w(prime_power),
        half_order,
        prime_power,
    ) == (prime_power - 1, 0):
        valuation += 1
        prime_power *= p

    return {
        "p": p,
        "j": j,
        "k": (p - chi) // modulus_order,
        "valuation": valuation,
        "chi": chi,
        "three_symbol": legendre(3, p),
        "two_depth": valuation_two(p - chi),
    }


def layer_record(p: int, j: int) -> dict[str, int] | None:
    """Return the canonical record if prime ``p`` belongs to level ``j``."""
    if not is_prime_64(p):
        return None
    return _layer_record_for_prime(p, j)


def scan(limit: int, lower: int = 5) -> dict[str, Any]:
    """Scan the inclusive interval ``lower <= p <= limit``.

    Levels and their forced residue classes are enumerated first.  The
    output contains no timing data, so identical arithmetic results have
    byte-for-byte stable canonical JSON serialization.
    """
    if lower < 5:
        raise ValueError("lower must be at least five")
    if limit < lower:
        raise ValueError("limit must be at least lower")
    if limit >= 2**64:
        raise ValueError("limit must fit below 2^64")

    primality_cache: dict[int, bool] = {}
    records: list[dict[str, int]] = []
    seen_layer_primes: set[int] = set()
    candidate_visits = 0

    j = 0
    while (modulus_order := 2 ** (j + 3)) <= limit + 1:
        maximum_multiplier = (limit + 1) // modulus_order
        for multiplier in range(1, maximum_multiplier + 1):
            for candidate in (
                multiplier * modulus_order - 1,
                multiplier * modulus_order + 1,
            ):
                if candidate < lower or candidate > limit:
                    continue

                candidate_visits += 1
                prime = primality_cache.get(candidate)
                if prime is None:
                    prime = is_prime_64(candidate)
                    primality_cache[candidate] = prime
                if not prime:
                    continue

                record = _layer_record_for_prime(candidate, j)
                if record is None:
                    continue
                if candidate in seen_layer_primes:
                    raise AssertionError(
                        f"exact-order filter assigned {candidate} twice"
                    )
                seen_layer_primes.add(candidate)
                records.append(record)
        j += 1

    records.sort(key=lambda record: (record["p"], record["j"]))

    per_level: dict[str, list[int]] = {}
    for record in records:
        per_level.setdefault(str(record["j"]), []).append(record["p"])

    maximum_valuation = max(
        2,
        max((record["valuation"] for record in records), default=1),
    )
    a_h = {
        str(depth): sum(
            record["valuation"] >= depth for record in records
        )
        for depth in range(2, maximum_valuation + 1)
    }
    depth_hits = [
        record for record in records if record["valuation"] >= 2
    ]
    weighted_defect = math.fsum(
        (record["valuation"] - 1) * math.log(record["p"])
        for record in records
    )

    return {
        "schema_version": 1,
        "algorithm": "level-first-residue-v1",
        "lower": lower,
        "limit": limit,
        "candidate_visits": candidate_visits,
        "distinct_candidates_tested": len(primality_cache),
        "prime_candidates": sum(primality_cache.values()),
        "record_count": len(records),
        "records": records,
        "per_level": per_level,
        "per_level_counts": {
            level: len(primes) for level, primes in per_level.items()
        },
        "depth_hits": depth_hits,
        "A_H": a_h,
        "B": weighted_defect,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scan exact pure-dyadic ranks for the quadratic tower."
    )
    parser.add_argument("--limit", type=int, required=True)
    parser.add_argument("--lower", type=int, default=5)
    parser.add_argument(
        "--compact",
        action="store_true",
        help="emit one-line canonical JSON",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = scan(args.limit, args.lower)
    if args.compact:
        print(json.dumps(result, sort_keys=True, separators=(",", ":")))
    else:
        print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
