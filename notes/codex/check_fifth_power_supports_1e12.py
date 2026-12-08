"""Verify every radical-census block against independent squarefree support counts."""

import csv
import hashlib
import sys
from math import gcd, prod
from pathlib import Path

from sympy import factorint, isprime


HERE = Path(__file__).resolve().parent
CEILING = 10**12


def table(stream):
    return list(csv.reader(stream, delimiter="\t"))


def saved_table(path):
    with path.open() as stream:
        return table(stream)


def main():
    counts = table(sys.stdin)
    assert counts[0] == ["first", "last", "squarefree_supports", "cores_scanned"]
    expected = {}
    last = 0
    for fields in counts[1:]:
        low, high, supports, cores = map(int, fields)
        assert low == last + 1 and low <= high
        expected[low, high] = supports, cores
        last = high
    assert last**7 <= CEILING**5 < (last + 1)**7
    assert len(expected) == 754
    assert sum(s for s, _ in expected.values()) == 226610571
    assert sum(n for _, n in expected.values()) == 51720165108

    seen = set()
    results = {}
    for path in sorted((HERE / "near-fifth-support-1e12").glob("*.tsv")):
        rows = saved_table(path)
        assert rows[0][0] == "support_bounds"
        low, high, ceiling = map(int, rows[0][1:])
        bounds = low, high
        assert ceiling == CEILING and bounds in expected and bounds not in seen
        assert path.name == f"{low:09d}-{high:09d}.tsv"
        seen.add(bounds)
        assert rows[1] == ["columns", "m", "p", "a", "c", "radical"]
        hit_rows = [tuple(map(int, row[1:])) for row in rows if row[0] == "hit"]
        prefix = "" if high <= 10**6 else "proxy_"
        counters = rows[2 + len(hit_rows):]
        assert [row[0] for row in counters] == [
            "squarefree_supports_gt_1", "fifth_power_free_m_gt_1", "cores_scanned",
            prefix + "lower_convergents", prefix + "in_window", prefix + "prime_in_window", "hits",
        ]
        totals = [int(value) for _, value in counters]
        supports, cores = expected[bounds]
        assert totals[:3] == [supports, cores, cores] and totals[-1] == len(hit_rows)
        assert all(x >= y for x, y in zip(totals[3:], totals[4:]))
        for row in hit_rows:
            m, p, t, c, radical = row
            assert 2 <= p <= CEILING and isprime(p) and gcd(p, c) == 1
            assert m >= 2 and t >= 1 and c == m * t**5 and 0 < c-p**5 <= p**3
            assert radical**7 <= p**5 and (p, c) not in results
            m_factors = factorint(m)
            assert all(1 <= e <= 4 for e in m_factors.values())
            assert low <= prod(m_factors) <= high
            assert prod(set(m_factors) | set(factorint(t))) == radical
            results[p, c] = row

    if seen != set(expected):
        raise ValueError(f"complete blocks: {len(seen)} of {len(expected)}")
    known = {tuple(map(int, row[1:])) for row in saved_table(HERE / "near-fifth-complete-1e7.tsv")
             if row[0] == "hit"}
    assert {row for (p, _), row in results.items() if p <= 10**7} == known
    body = "".join("\t".join(map(str, results[key])) + "\n" for key in sorted(results))
    digest = hashlib.sha256(body.encode("ascii")).hexdigest()
    print(f"{len(seen)} blocks, {len(results)} pairs, SHA-256 {digest}", file=sys.stderr)
    print("m\tp\tt\tc\tradical")
    print(body, end="")


if __name__ == "__main__":
    main()
