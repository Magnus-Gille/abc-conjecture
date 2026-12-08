#!/usr/bin/env python3
"""Independent tests for the Phase 12D harmonic formula."""

from __future__ import annotations

import unittest

import check_phase12d_harmonic_codex as harmonic


class HarmonicFormulaTests(unittest.TestCase):
    def test_known_small_lucas_quotients(self) -> None:
        expected = {5: 3, 7: 1, 11: 9, 13: 8, 17: 10}
        self.assertEqual(
            {p: harmonic.lucas_quotient(p) for p in expected},
            expected,
        )

    def test_formula_matches_linear_recurrence_below_500(self) -> None:
        rows = harmonic.harmonic_vector(500)
        self.assertEqual(len(rows), 93)
        self.assertEqual({row["chi"] for row in rows}, {-1, 1})
        for row in rows:
            self.assertEqual(row["harmonic"], row["lucas"], row["p"])

    def test_known_wieferich_and_tower_rows(self) -> None:
        self.assertEqual(harmonic.lucas_quotient(65519), 0)
        self.assertEqual(harmonic.harmonic_quotient(65519), 0)
        for p in (7, 17, 31, 127, 193, 257):
            self.assertNotEqual(harmonic.lucas_quotient(p), 0, p)
            self.assertEqual(
                harmonic.harmonic_quotient(p),
                harmonic.lucas_quotient(p),
                p,
            )

    def test_invalid_inputs_are_rejected(self) -> None:
        for value in (2, 3, 4, 9):
            with self.assertRaises(ValueError):
                harmonic.lucas_quotient(value)
            with self.assertRaises(ValueError):
                harmonic.harmonic_quotient(value)


if __name__ == "__main__":
    unittest.main()

