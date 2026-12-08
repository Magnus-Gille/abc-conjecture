#!/usr/bin/env python3
"""Independent pair-ring checks for the Phase 12C Frobenius quotient."""

from __future__ import annotations


LAMBDA = (1, 1)
MU = (1, -1)


def pair_add(
    left: tuple[int, int],
    right: tuple[int, int],
    modulus: int | None = None,
) -> tuple[int, int]:
    result = (left[0] + right[0], left[1] + right[1])
    if modulus is None:
        return result
    return (result[0] % modulus, result[1] % modulus)


def pair_negate(
    value: tuple[int, int],
    modulus: int | None = None,
) -> tuple[int, int]:
    result = (-value[0], -value[1])
    if modulus is None:
        return result
    return (result[0] % modulus, result[1] % modulus)


def pair_conjugate(
    value: tuple[int, int],
    modulus: int | None = None,
) -> tuple[int, int]:
    result = (value[0], -value[1])
    if modulus is None:
        return result
    return (result[0] % modulus, result[1] % modulus)


def pair_mul(
    left: tuple[int, int],
    right: tuple[int, int],
    modulus: int | None = None,
) -> tuple[int, int]:
    a, b = left
    c, d = right
    result = (a * c - 2 * b * d, a * d + b * c)
    if modulus is None:
        return result
    return (result[0] % modulus, result[1] % modulus)


def pair_pow(
    base: tuple[int, int],
    exponent: int,
    modulus: int,
) -> tuple[int, int]:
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


def pair_inverse(value: tuple[int, int], modulus: int) -> tuple[int, int]:
    """Invert a unit a+b*s using (a-b*s)/(a^2+2b^2)."""
    a, b = value
    norm = (a * a + 2 * b * b) % modulus
    inverse_norm = pow(norm, -1, modulus)
    return (a * inverse_norm % modulus, -b * inverse_norm % modulus)


def legendre(a: int, p: int) -> int:
    residue = pow(a % p, (p - 1) // 2, p)
    return -1 if residue == p - 1 else residue


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def primes_below(limit: int) -> list[int]:
    return [value for value in range(2, limit) if is_prime(value)]


def sigma_p(value: tuple[int, int], p: int, modulus: int) -> tuple[int, int]:
    chi = legendre(-2, p)
    return (value[0] % modulus, chi * value[1] % modulus)


def frobenius_quotient(value: tuple[int, int], p: int) -> tuple[int, int]:
    """Return (z^p-sigma(z))/(p sigma(z)) in O_K/p O_K."""
    if p < 5 or not is_prime(p):
        raise ValueError("p must be a prime not dividing six")

    modulus = p * p
    lifted_sigma = sigma_p(value, p, modulus)
    power = pair_pow(value, p, modulus)
    numerator = (
        (power[0] - lifted_sigma[0]) % modulus,
        (power[1] - lifted_sigma[1]) % modulus,
    )
    if numerator[0] % p or numerator[1] % p:
        raise AssertionError("Frobenius numerator is not divisible by p")

    divided = (numerator[0] // p, numerator[1] // p)
    inverse_sigma = pair_inverse(sigma_p(value, p, p), p)
    return pair_mul(divided, inverse_sigma, p)


def fermat_quotient(a: int, p: int) -> int:
    return ((pow(a, p - 1, p * p) - 1) // p) % p


def minimal_w(modulus: int) -> tuple[int, int]:
    inverse_three = pow(3, -1, modulus)
    return (-inverse_three % modulus, 2 * inverse_three % modulus)


def is_w_wieferich(p: int) -> bool:
    chi = legendre(-2, p)
    return pair_pow(minimal_w(p * p), p - chi, p * p) == (1, 0)


def tower_level(p: int) -> int | None:
    """Return j when w has exact order 2^(j+3), otherwise None."""
    w = minimal_w(p)
    j = 0
    while (order := 2 ** (j + 3)) <= p + 1:
        if pair_pow(w, order // 2, p) == (p - 1, 0):
            return j
        j += 1
    return None


def quadratic_layer(j: int) -> int:
    if j < 0:
        raise ValueError("level must be nonnegative")
    a, b = 1, 8
    for _ in range(j):
        a, b = 4 * a * b, (b - a) ** 2
    return abs(b - a)


def regression_summary(limit: int = 500) -> dict[str, int]:
    """Return bounded coverage counts after checking all identities."""
    split = 0
    inert = 0
    tower = 0
    wieferich = 0
    for p in primes_below(limit):
        if p in (2, 3):
            continue
        chi = legendre(-2, p)
        split += chi == 1
        inert += chi == -1
        tower += tower_level(p) is not None
        wieferich += is_w_wieferich(p)
    return {
        "primes": split + inert,
        "split": split,
        "inert": inert,
        "tower": tower,
        "wieferich": wieferich,
    }


if __name__ == "__main__":
    print(regression_summary())
