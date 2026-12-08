#!/usr/bin/env python3
"""Independent Codex regression checks for the Phase 12A deep-tail map."""

from __future__ import annotations

import math
import unittest


E7_FACTORS = (
    189_439,
    750_692_351,
    9_825_841_153,
    298_196_593_663,
    991_245_449_894_911,
    6_726_631_000_961_507_661_177_857,
    28_434_404_151_626_641_091_139_435_909_034_910_237_447_173_121,
)

E7_ROWS = (
    (189_439, 1023, -1, -1, 10),
    (750_692_351, 1023, -1, 1, 11),
    (9_825_841_153, 1, 1, 1, 12),
    (298_196_593_663, 1023, -1, -1, 10),
    (991_245_449_894_911, 1023, -1, -1, 10),
    (6_726_631_000_961_507_661_177_857, 1, 1, -1, 10),
    (
        28_434_404_151_626_641_091_139_435_909_034_910_237_447_173_121,
        1,
        1,
        -1,
        10,
    ),
)


def pair_mul(
    left: tuple[int, int],
    right: tuple[int, int],
    modulus: int | None = None,
) -> tuple[int, int]:
    """Multiply a+b*s and c+d*s with s^2=-2."""
    a, b = left
    c, d = right
    product = (a * c - 2 * b * d, a * d + b * c)
    if modulus is None:
        return product
    return (product[0] % modulus, product[1] % modulus)


def pair_pow(
    base: tuple[int, int],
    exponent: int,
    modulus: int | None = None,
) -> tuple[int, int]:
    if exponent < 0:
        raise ValueError("exponent must be nonnegative")

    result = (1, 0)
    factor = base
    remaining = exponent
    while remaining:
        if remaining & 1:
            result = pair_mul(result, factor, modulus)
        factor = pair_mul(factor, factor, modulus)
        remaining //= 2
    return result


def lucas_v(n: int) -> int:
    """Return V_n(2,3), with V_0=2 and V_1=2."""
    if n < 0:
        raise ValueError("index must be nonnegative")
    if n == 0:
        return 2

    previous, current = 2, 2
    for _ in range(2, n + 1):
        previous, current = current, 2 * current - 3 * previous
    return current


def quadratic_layers(last_j: int) -> list[int]:
    """Return |b_j-a_j| from the seed (a_0,b_0)=(1,8)."""
    if last_j < 0:
        return []

    a, b = 1, 8
    layers: list[int] = []
    for _ in range(last_j + 1):
        layers.append(abs(b - a))
        a, b = 4 * a * b, (b - a) ** 2
    return layers


def legendre(a: int, p: int) -> int:
    residue = pow(a % p, (p - 1) // 2, p)
    if residue == p - 1:
        return -1
    return residue


def valuation_two(n: int) -> int:
    if n == 0:
        raise ValueError("the 2-adic valuation of zero is infinite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def possible_level_count(x: int) -> int:
    """Count j>=0 with M_j=2^(j+3)<=x+1."""
    quotient = (x + 1) // 8
    return quotient.bit_length()


def residue_candidate_count(x: int, modulus: int) -> int:
    """Count positive integers 2<=n<=x in the classes +/-1 mod modulus."""
    if x < 2:
        return 0
    plus_one = max(0, (x - 1) // modulus)
    minus_one = (x + 1) // modulus
    return plus_one + minus_one


def summed_level_envelope(x: int, h: int) -> float:
    """Sum the exact elementary levelwise upper envelopes."""
    if h < 2:
        raise ValueError("h must be at least two")

    total = 0.0
    for j in range(possible_level_count(x)):
        modulus = 2 ** (j + 3)
        candidate_bound = residue_candidate_count(x, modulus)
        size_bound = math.floor(
            modulus * math.log(3) / (4 * h * math.log(modulus - 1))
        )
        total += min(candidate_bound, size_bound)
    return total


class MinimalDescentTests(unittest.TestCase):
    def test_quartic_descent_identities(self) -> None:
        lam = (1, 1)
        mu = (1, -1)
        self.assertEqual(pair_mul(lam, mu), (3, 0))
        self.assertEqual(pair_pow(lam, 4), (-7, -4))
        self.assertEqual(pair_pow(mu, 4), (-7, 4))

    def test_layer_formula_through_j12(self) -> None:
        layers = quadratic_layers(12)
        for j, layer in enumerate(layers):
            n_j = 2 ** (j + 2)
            m_j = 2 ** (j + 3)
            self.assertEqual(layer, abs(lucas_v(n_j)) // 2)
            self.assertLessEqual(layer, 3 ** (m_j // 4))
            self.assertEqual(layer % 2, 1)
            self.assertNotEqual(layer % 3, 0)

        for left in range(len(layers)):
            for right in range(left):
                self.assertEqual(math.gcd(layers[left], layers[right]), 1)

    def test_complete_e7_table_and_exact_order(self) -> None:
        e7 = quadratic_layers(7)[7]
        self.assertEqual(math.prod(E7_FACTORS), e7)

        n_j = 2**9
        m_j = 2**10
        for p, residue, chi, eta, two_depth in E7_ROWS:
            self.assertEqual(p % m_j, residue)
            self.assertEqual(legendre(-2, p), chi)
            self.assertEqual(legendre(3, p), eta)
            self.assertEqual(valuation_two(p - chi), two_depth)

            inverse_three = pow(3, -1, p)
            w = (-inverse_three % p, 2 * inverse_three % p)
            self.assertEqual(pair_pow(w, n_j, p), (p - 1, 0))
            self.assertEqual(pair_pow(w, m_j, p), (1, 0))


class CountingEnvelopeTests(unittest.TestCase):
    def test_finite_level_cutoff_and_residue_counts(self) -> None:
        for x in range(2, 513):
            expected_levels = sum(
                1 for j in range(20) if 2 ** (j + 3) <= x + 1
            )
            self.assertEqual(possible_level_count(x), expected_levels)

            for j in range(expected_levels):
                modulus = 2 ** (j + 3)
                brute = sum(
                    1
                    for value in range(2, x + 1)
                    if value % modulus in (1, modulus - 1)
                )
                self.assertEqual(residue_candidate_count(x, modulus), brute)

    def test_summed_envelope_has_claimed_scale_on_grid(self) -> None:
        worst_ratio = 0.0
        for power in range(6, 21):
            x = 2**power
            maximum_h = max(2, math.floor(x / math.log(x)))
            probes = {
                2,
                3,
                5,
                10,
                max(2, math.isqrt(maximum_h)),
                max(2, maximum_h // 2),
                maximum_h,
            }
            for h in probes:
                if h > maximum_h:
                    continue
                scale = math.sqrt(x / (h * math.log(x))) + math.log(x)
                worst_ratio = max(worst_ratio, summed_level_envelope(x, h) / scale)

        self.assertLess(worst_ratio, 10.0)


if __name__ == "__main__":
    unittest.main()
