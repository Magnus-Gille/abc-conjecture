#!/usr/bin/env python3
"""Regression tests for the independent Codex Phase 12B scanner."""

from __future__ import annotations

import unittest

import phase12_rank_scanner_codex as scanner


EXPECTED_RECORDS = {
    (7, 0): {
        "p": 7,
        "j": 0,
        "k": 1,
        "v_p": 1,
        "chi": -1,
        "leg3": -1,
        "v2_p_minus_chi": 3,
    },
    (17, 1): {
        "p": 17,
        "j": 1,
        "k": 1,
        "v_p": 1,
        "chi": 1,
        "leg3": -1,
        "v2_p_minus_chi": 4,
    },
    (31, 2): {
        "p": 31,
        "j": 2,
        "k": 1,
        "v_p": 1,
        "chi": -1,
        "leg3": -1,
        "v2_p_minus_chi": 5,
    },
    (193, 2): {
        "p": 193,
        "j": 2,
        "k": 6,
        "v_p": 1,
        "chi": 1,
        "leg3": 1,
        "v2_p_minus_chi": 6,
    },
    (127, 4): {
        "p": 127,
        "j": 4,
        "k": 1,
        "v_p": 1,
        "chi": -1,
        "leg3": -1,
        "v2_p_minus_chi": 7,
    },
    (189_439, 7): {
        "p": 189_439,
        "j": 7,
        "k": 185,
        "v_p": 1,
        "chi": -1,
        "leg3": -1,
        "v2_p_minus_chi": 10,
    },
}


class ArithmeticTests(unittest.TestCase):
    def test_pair_ring_and_minimal_element(self) -> None:
        self.assertEqual(scanner.pair_mul((1, 1), (1, -1), 101), (3, 0))

        p = 7
        inverse_three = pow(3, -1, p)
        w = (-inverse_three % p, 2 * inverse_three % p)
        self.assertEqual(scanner.pair_pow(w, 0, p), (1, 0))
        self.assertEqual(scanner.pair_pow(w, 4, p), (p - 1, 0))
        self.assertEqual(scanner.pair_pow(w, 8, p), (1, 0))

    def test_characters_and_two_adic_depth(self) -> None:
        for (p, _), expected in EXPECTED_RECORDS.items():
            self.assertEqual(scanner.legendre(-2, p), expected["chi"])
            self.assertEqual(scanner.legendre(3, p), expected["leg3"])
            self.assertEqual(
                scanner.valuation_two(p - expected["chi"]),
                expected["v2_p_minus_chi"],
            )

        with self.assertRaisesRegex(ValueError, "zero"):
            scanner.valuation_two(0)

    def test_deterministic_64_bit_primality(self) -> None:
        for prime in (2, 3, 5, 7, 97, 2_305_843_009_213_693_951):
            self.assertTrue(scanner.is_prime_64(prime), prime)

        for composite in (
            -1,
            0,
            1,
            4,
            341,
            561,
            1_105,
            1_729,
            3_215_031_751,
            18_446_744_073_709_551_615,
        ):
            self.assertFalse(scanner.is_prime_64(composite), composite)

        with self.assertRaisesRegex(ValueError, "64-bit"):
            scanner.is_prime_64(2**64)


class LayerTests(unittest.TestCase):
    def test_known_layer_records(self) -> None:
        for (p, j), expected in EXPECTED_RECORDS.items():
            self.assertEqual(scanner.layer_record(p, j), expected)

    def test_mismatched_levels_are_rejected(self) -> None:
        for p, j in ((7, 1), (17, 0), (31, 3), (127, 3), (189_439, 6)):
            self.assertIsNone(scanner.layer_record(p, j), (p, j))

    def test_scan_200_exact_output(self) -> None:
        result = scanner.scan(200)
        self.assertEqual(
            [(record["p"], record["j"]) for record in result["records"]],
            [(7, 0), (17, 1), (31, 2), (127, 4), (193, 2)],
        )
        self.assertEqual(
            result["per_level_counts"],
            {"0": 1, "1": 1, "2": 2, "4": 1},
        )
        self.assertEqual(result["total"], 5)
        self.assertEqual(result["A_H"], {"2": 0})
        self.assertEqual(result["B_contribution"], 0.0)
        self.assertEqual(result["range"], [5, 200])
        self.assertEqual(result["schema_version"], 2)
        self.assertEqual(
            set(result),
            {
                "schema_version",
                "algorithm",
                "range",
                "records",
                "per_level_counts",
                "total",
                "A_H",
                "B_contribution",
                "diagnostics",
            },
        )


if __name__ == "__main__":
    unittest.main()
