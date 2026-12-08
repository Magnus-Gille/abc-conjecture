#!/usr/bin/env python3
"""Tests for the deterministic Phase 12B interval combiner."""

from __future__ import annotations

import math
import unittest

import combine_phase12_rank_scans as combine


def old_record(p: int, j: int, valuation: int = 1) -> dict[str, int]:
    chi = -1 if p == 7 else 1
    return {
        "p": p,
        "j": j,
        "k": (p - chi) // (2 ** (j + 3)),
        "valuation": valuation,
        "chi": chi,
        "three_symbol": -1,
        "two_depth": j + 3,
    }


def new_record(p: int, j: int, valuation: int = 1) -> dict[str, int]:
    chi = -1 if p == 7 else 1
    return {
        "p": p,
        "j": j,
        "k": (p - chi) // (2 ** (j + 3)),
        "v_p": valuation,
        "chi": chi,
        "leg3": -1,
        "v2_p_minus_chi": j + 3,
    }


class NormalizationTests(unittest.TestCase):
    def test_old_codex_schema_maps_to_canonical_record(self) -> None:
        document = {
            "schema_version": 1,
            "lower": 5,
            "limit": 10,
            "records": [old_record(7, 0)],
            "record_count": 1,
        }
        normalized = combine.normalize_scan(document)
        self.assertEqual(normalized["range"], [5, 10])
        self.assertEqual(normalized["records"], [new_record(7, 0)])
        self.assertEqual(normalized["total"], 1)

    def test_canonical_schema_is_semantically_preserved(self) -> None:
        document = {
            "schema_version": 2,
            "range": [10, 20],
            "records": [new_record(17, 1, 2)],
            "total": 1,
        }
        normalized = combine.normalize_scan(document)
        self.assertEqual(normalized["records"], document["records"])


class CombinationTests(unittest.TestCase):
    def test_contiguous_composite_seam_combines_exactly(self) -> None:
        sources = [
            combine.SourceScan(
                path="first.json",
                sha256="a" * 64,
                document={
                    "schema_version": 1,
                    "lower": 5,
                    "limit": 10,
                    "records": [old_record(7, 0)],
                    "record_count": 1,
                },
            ),
            combine.SourceScan(
                path="second.json",
                sha256="b" * 64,
                document={
                    "schema_version": 2,
                    "range": [10, 20],
                    "records": [new_record(17, 1, 2)],
                    "total": 1,
                },
            ),
        ]
        result = combine.combine_scans(sources)
        self.assertEqual(result["range"], [5, 20])
        self.assertEqual(result["total"], 2)
        self.assertEqual([record["p"] for record in result["records"]], [7, 17])
        self.assertEqual(result["per_level_counts"], {"0": 1, "1": 1})
        self.assertEqual(result["A_H"], {"2": 1})
        self.assertEqual(result["B_contribution"], math.log(17))
        self.assertEqual(
            result["diagnostics"]["seams"],
            [{"endpoint": 10, "endpoint_is_prime": False}],
        )

    def test_noncontiguous_ranges_are_rejected(self) -> None:
        sources = [
            combine.SourceScan("a", "a" * 64, {"range": [5, 10], "records": []}),
            combine.SourceScan("b", "b" * 64, {"range": [11, 20], "records": []}),
        ]
        with self.assertRaisesRegex(ValueError, "contiguous"):
            combine.combine_scans(sources)

    def test_integral_weighted_defect_has_canonical_integer_type(self) -> None:
        result = combine.combine_scans(
            [
                combine.SourceScan(
                    "only.json",
                    "a" * 64,
                    {"range": [5, 10], "records": [new_record(7, 0)]},
                )
            ]
        )
        self.assertEqual(result["B_contribution"], 0)
        self.assertIs(type(result["B_contribution"]), int)

    def test_duplicate_prime_is_rejected(self) -> None:
        sources = [
            combine.SourceScan(
                "a",
                "a" * 64,
                {
                    "range": [5, 10],
                    "records": [new_record(7, 0), new_record(7, 0)],
                },
            )
        ]
        with self.assertRaisesRegex(ValueError, "duplicate prime"):
            combine.combine_scans(sources)


if __name__ == "__main__":
    unittest.main()
