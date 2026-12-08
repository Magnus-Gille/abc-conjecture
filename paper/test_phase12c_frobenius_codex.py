#!/usr/bin/env python3
"""Independent Codex regressions for the Phase 12C quotient."""

from __future__ import annotations

import unittest

import check_phase12c_frobenius_codex as fq


class FrobeniusQuotientTests(unittest.TestCase):
    def test_all_primes_below_500(self) -> None:
        split_count = 0
        inert_count = 0
        tower_primes: list[tuple[int, int]] = []

        for p in fq.primes_below(500):
            if p in (2, 3):
                continue

            chi = fq.legendre(-2, p)
            split_count += chi == 1
            inert_count += chi == -1

            f_lambda = fq.frobenius_quotient(fq.LAMBDA, p)
            f_mu = fq.frobenius_quotient(fq.MU, p)
            q_three = fq.fermat_quotient(3, p)

            self.assertEqual(f_mu, fq.pair_conjugate(f_lambda, p), p)
            self.assertEqual(
                fq.pair_add(f_lambda, f_mu, p),
                (q_three, 0),
                p,
            )
            self.assertEqual(
                fq.frobenius_quotient((3, 0), p),
                (q_three, 0),
                p,
            )

            quotient_condition = f_lambda == f_mu
            trace_free_condition = f_lambda[1] == 0
            direct_wieferich = fq.is_w_wieferich(p)
            self.assertEqual(quotient_condition, trace_free_condition, p)
            self.assertEqual(quotient_condition, direct_wieferich, p)

            if quotient_condition:
                half_q = q_three * pow(2, -1, p) % p
                self.assertEqual(f_lambda, (half_q, 0), p)
                self.assertEqual(f_mu, (half_q, 0), p)

            level = fq.tower_level(p)
            if level is not None:
                tower_primes.append((p, level))
                layer = fq.quadratic_layer(level)
                self.assertEqual(layer % p, 0, (p, level))
                self.assertEqual(layer % (p * p) == 0, direct_wieferich)

        self.assertGreater(split_count, 0)
        self.assertGreater(inert_count, 0)
        self.assertEqual(
            tower_primes,
            [(7, 0), (17, 1), (31, 2), (127, 4), (193, 2), (257, 5)],
        )

    def test_product_and_inverse_rules(self) -> None:
        for p in (5, 7, 11, 13, 17, 19):
            f_lambda = fq.frobenius_quotient(fq.LAMBDA, p)
            f_mu = fq.frobenius_quotient(fq.MU, p)
            self.assertEqual(
                fq.frobenius_quotient(fq.pair_mul(fq.LAMBDA, fq.MU), p),
                fq.pair_add(f_lambda, f_mu, p),
            )
            inverse_lambda = fq.pair_inverse(fq.LAMBDA, p * p)
            self.assertEqual(
                fq.frobenius_quotient(inverse_lambda, p),
                fq.pair_negate(f_lambda, p),
            )

    def test_exceptional_primes_are_rejected(self) -> None:
        for p in (2, 3):
            with self.assertRaisesRegex(ValueError, "p must"):
                fq.frobenius_quotient(fq.LAMBDA, p)


if __name__ == "__main__":
    unittest.main()
