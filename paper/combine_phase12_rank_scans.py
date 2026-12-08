#!/usr/bin/env python3
"""Normalize and combine contiguous Phase 12B rank-scan intervals."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from phase12_rank_scanner_codex import is_prime_64, valuation_two


RECORD_KEYS = (
    "p",
    "j",
    "k",
    "v_p",
    "chi",
    "leg3",
    "v2_p_minus_chi",
)


@dataclass(frozen=True)
class SourceScan:
    path: str
    sha256: str
    document: dict[str, Any]


def _canonical_record(record: dict[str, Any]) -> dict[str, int]:
    aliases = {
        "p": "p",
        "j": "j",
        "k": "k",
        "v_p": "v_p" if "v_p" in record else "valuation",
        "chi": "chi",
        "leg3": "leg3" if "leg3" in record else "three_symbol",
        "v2_p_minus_chi": (
            "v2_p_minus_chi"
            if "v2_p_minus_chi" in record
            else "two_depth"
        ),
    }
    try:
        canonical = {
            target: record[source] for target, source in aliases.items()
        }
    except KeyError as error:
        raise ValueError(f"record is missing field {error.args[0]}") from error

    if not all(type(value) is int for value in canonical.values()):
        raise ValueError("all canonical record fields must be integers")

    p = canonical["p"]
    j = canonical["j"]
    chi = canonical["chi"]
    leg3 = canonical["leg3"]
    modulus_order = 2 ** (j + 3) if j >= 0 else 0

    if p < 5 or not is_prime_64(p):
        raise ValueError(f"record p={p} is not an allowed prime")
    if j < 0 or canonical["v_p"] < 1:
        raise ValueError(f"record p={p} has invalid level or valuation")
    if chi not in (-1, 1) or leg3 not in (-1, 1):
        raise ValueError(f"record p={p} has invalid character value")
    if (p - chi) % modulus_order:
        raise ValueError(f"record p={p} violates the order modulus")
    if canonical["k"] != (p - chi) // modulus_order:
        raise ValueError(f"record p={p} has inconsistent cofactor k")
    if canonical["v2_p_minus_chi"] != valuation_two(p - chi):
        raise ValueError(f"record p={p} has inconsistent two-adic depth")
    if leg3 == -1 and canonical["v2_p_minus_chi"] != j + 3:
        raise ValueError(f"record p={p} violates the exact character stratum")
    if leg3 == 1 and canonical["v2_p_minus_chi"] < j + 4:
        raise ValueError(f"record p={p} violates the surplus character stratum")

    return canonical


def normalize_scan(document: dict[str, Any]) -> dict[str, Any]:
    """Map a frozen v1 or canonical v2 interval to semantic v2 data."""
    if "range" in document:
        interval = list(document["range"])
    elif "lower" in document and "limit" in document:
        interval = [document["lower"], document["limit"]]
    else:
        raise ValueError("scan has no range or lower/limit fields")

    if (
        len(interval) != 2
        or not all(type(value) is int for value in interval)
        or interval[0] > interval[1]
    ):
        raise ValueError("scan range must be two increasing integers")

    raw_records = document.get("records")
    if not isinstance(raw_records, list):
        raise ValueError("scan records must be a list")
    records = sorted(
        (_canonical_record(record) for record in raw_records),
        key=lambda record: (record["p"], record["j"]),
    )

    primes = [record["p"] for record in records]
    if len(set(primes)) != len(primes):
        raise ValueError("scan contains a duplicate prime")
    if any(not interval[0] <= p <= interval[1] for p in primes):
        raise ValueError("scan record lies outside its declared range")

    declared_total = document.get("total", document.get("record_count"))
    if declared_total is not None and declared_total != len(records):
        raise ValueError("scan total disagrees with its record list")

    per_level_counts: dict[str, int] = {}
    for record in records:
        level = str(record["j"])
        per_level_counts[level] = per_level_counts.get(level, 0) + 1
    per_level_counts = dict(
        sorted(per_level_counts.items(), key=lambda item: int(item[0]))
    )

    declared_counts = document.get("per_level_counts")
    if declared_counts is not None and declared_counts != per_level_counts:
        raise ValueError("scan per-level counts disagree with its records")

    return {
        "schema_version": document.get("schema_version"),
        "range": interval,
        "records": records,
        "per_level_counts": per_level_counts,
        "total": len(records),
    }


def combine_scans(sources: list[SourceScan]) -> dict[str, Any]:
    """Combine inclusive intervals that meet at composite endpoints."""
    if not sources:
        raise ValueError("at least one source scan is required")

    normalized = sorted(
        ((source, normalize_scan(source.document)) for source in sources),
        key=lambda item: item[1]["range"],
    )

    seams: list[dict[str, int | bool]] = []
    for (_, previous), (_, current) in zip(normalized, normalized[1:]):
        endpoint = previous["range"][1]
        if endpoint != current["range"][0]:
            raise ValueError("scan ranges are not contiguous at one seam")
        endpoint_is_prime = is_prime_64(endpoint)
        if endpoint_is_prime:
            raise ValueError("inclusive seam endpoint must be composite")
        seams.append(
            {"endpoint": endpoint, "endpoint_is_prime": endpoint_is_prime}
        )

    records: list[dict[str, int]] = []
    seen_primes: set[int] = set()
    for _, scan in normalized:
        for record in scan["records"]:
            if record["p"] in seen_primes:
                raise ValueError(f"duplicate prime {record['p']} across scans")
            seen_primes.add(record["p"])
            records.append(record)
    records.sort(key=lambda record: (record["p"], record["j"]))

    per_level_counts: dict[str, int] = {}
    for record in records:
        level = str(record["j"])
        per_level_counts[level] = per_level_counts.get(level, 0) + 1
    per_level_counts = dict(
        sorted(per_level_counts.items(), key=lambda item: int(item[0]))
    )

    maximum_valuation = max(
        2,
        max((record["v_p"] for record in records), default=1),
    )
    a_h = {
        str(depth): sum(record["v_p"] >= depth for record in records)
        for depth in range(2, maximum_valuation + 1)
    }
    weighted_defect = math.fsum(
        (record["v_p"] - 1) * math.log(record["p"])
        for record in records
    )
    canonical_weighted_defect: int | float = weighted_defect
    if weighted_defect.is_integer():
        canonical_weighted_defect = int(weighted_defect)

    interval_provenance = []
    for source, scan in normalized:
        interval_provenance.append(
            {
                "path": source.path,
                "sha256": source.sha256,
                "schema_version": scan["schema_version"],
                "range": scan["range"],
                "total": scan["total"],
            }
        )

    return {
        "schema_version": 2,
        "algorithm": "combined-verified-intervals-v1",
        "range": [
            normalized[0][1]["range"][0],
            normalized[-1][1]["range"][1],
        ],
        "records": records,
        "per_level_counts": per_level_counts,
        "total": len(records),
        "A_H": a_h,
        "B_contribution": canonical_weighted_defect,
        "diagnostics": {
            "intervals": interval_provenance,
            "seams": seams,
            "inclusive_seam_note": (
                "All shared inclusive endpoints are composite, so no prime "
                "can be double-counted at an interval join."
            ),
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Combine contiguous Phase 12B rank-scan JSON files."
    )
    parser.add_argument("files", nargs="+")
    parser.add_argument("--compact", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    sources: list[SourceScan] = []
    for filename in args.files:
        path = Path(filename)
        payload = path.read_bytes()
        sources.append(
            SourceScan(
                path=filename,
                sha256=hashlib.sha256(payload).hexdigest(),
                document=json.loads(payload),
            )
        )

    result = combine_scans(sources)
    if args.compact:
        print(json.dumps(result, sort_keys=True, separators=(",", ":")))
    else:
        print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
