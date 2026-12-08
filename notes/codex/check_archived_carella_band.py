"""Verify a finished Carella band archive without its original executable."""

import argparse
from collections import Counter
import hashlib
import json
from math import log, prod
from pathlib import Path

from mpmath import iv
from sympy import factorint, primerange

from check_high_fifth_core_scan import verify_prime
from run_carella_smooth_blocks import Spec, validate_block


def verified_radical(n):
    factors = {int(q): int(e) for q, e in factorint(n).items()}
    if prod(q**e for q, e in factors.items()) != n:
        raise ValueError(f"incomplete factorization of {n}")
    for q in factors:
        verify_prime(q)
    return prod(factors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("summary", type=Path)
    args = parser.parse_args()
    iv.dps = 80
    manifest = json.loads((args.archive / "manifest.json").read_bytes())
    summary = json.loads(args.summary.read_bytes())
    if any(summary.get(k) != v for k, v in manifest.items()):
        raise ValueError("manifest and summary disagree")
    spec = Spec(manifest["cap"], manifest["ceiling"], manifest["omega"],
                manifest["prefix_length"], tuple(primerange(2, manifest["cap"] + 1)),
                manifest["exclusive_lower"])
    spec.check_global_cutoffs()
    expected = {spec.filename(i) for i in range(spec.block_count)}
    present = {p.name for p in args.archive.glob("*.tsv.gz")}
    if present != expected or summary["block_count"] != len(expected):
        raise ValueError("wrong archive coverage")
    if not summary["complete"] or summary["missing_count"] or summary["missing_inclusive_ranges"]:
        raise ValueError("incomplete summary")
    totals = Counter()
    hits = {}
    for i in range(spec.block_count):
        counts, rows = validate_block(args.archive / spec.filename(i), spec, i)
        if rows.keys() & hits.keys():
            raise ValueError("duplicate hit across blocks")
        totals.update(counts)
        hits.update(rows)
    if dict(totals) != summary["counters"]:
        raise ValueError("summary counters disagree")
    digest = hashlib.sha256()
    eligible = []
    failures = {"smoothness": 0, "omega": 0, "both": 0}
    for row, radical, verdict in (value for _, value in sorted(hits.items())):
        digest.update((",".join(map(str, row)) + "\n").encode("ascii"))
        p, c, largest, omega = row
        verify_prime(p)
        if verified_radical(c) != radical:
            raise ValueError(f"incorrect radical at {p}")
        if verdict != "eligible":
            failures[verdict] += 1
            continue
        gap = c - p**5
        gap_radical = verified_radical(gap)
        eligible.append(dict(p=p, c=c, gap=gap, largest_prime=largest, omega=omega, radical=radical))
        print(p, largest, omega, f"{log(c)/log(p*radical*gap_radical):.9f}", sep="\t")
    if (digest.hexdigest() != summary["sorted_primitive_candidates_sha256"]
            or eligible != summary["carella_hits"] or failures != summary["rejected"]):
        raise ValueError("candidate digest or list disagrees with the summary")
    print(f"{len(expected)} blocks, {totals['cores_scanned']} cores, {len(eligible)} eligible hits")


if __name__ == "__main__":
    main()
