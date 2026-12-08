"""Certify high-core census tables and compare every shared search domain."""

import argparse
from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt, prod
from pathlib import Path

from mpmath import iv
from sympy import factorint, nextprime

from check_carella_smooth import at_most, cutoffs


@lru_cache(None)
def verify_prime(p):
    """Verify a recursively factored Lucas certificate."""
    if p == 2:
        return
    if p < 2 or p % 2 == 0:
        raise ValueError(f"nonprime {p}")
    factors = factorint(p - 1)
    if prod(int(q)**e for q, e in factors.items()) != p - 1:
        raise ValueError(f"incomplete factorization of {p}-1")
    for q in factors:
        verify_prime(int(q))
    for a in range(2, 10000):
        if pow(a, p - 1, p) == 1 and all(
            gcd(pow(a, (p - 1) // int(q), p) - 1, p) == 1 for q in factors
        ):
            return
    raise ValueError(f"no Lucas witness found for {p}")


def split(x, allowed):
    factors = {}
    for p in allowed:
        if x == 1:
            break
        while x % p == 0:
            x //= p
            factors[p] = factors.get(p, 0) + 1
    if x != 1:
        raise ValueError(f"factor outside permitted alphabet: {x}")
    return factors


def parse(path):
    headers, rows = {}, []
    counters = (
        "cores_scanned", "lower_convergents_in_band", "remainder_pass",
        "cf_reduced_exact_windows", "nonprimitive_core_windows",
        "primitive_exact_windows", "probable_prime_exact_windows", "coarse_hits",
    )
    lines = path.read_text().splitlines()
    for line in lines:
        key, *fields = line.split("\t")
        if key == "hit":
            rows.append(tuple(map(int, fields)))
        else:
            if key in headers:
                raise ValueError(f"duplicate field {key} in {path}")
            headers[key] = fields
    if [line.split("\t", 1)[0] for line in lines[-len(counters):]] != list(counters):
        raise ValueError(f"missing or misplaced counters in {path}")
    if headers["columns"] != ["m", "p", "t", "c", "rad", "maxp", "omega"]:
        raise ValueError(f"unexpected columns in {path}")
    if headers["primality"] != ["GMP probable prime reps=40; independently certify hits"]:
        raise ValueError(f"unexpected primality header in {path}")
    cn = {key: int(headers[key][0]) for key in counters}
    if any(len(headers[key]) != 1 or value < 0 for key, value in cn.items()):
        raise ValueError(f"invalid counter format in {path}")
    if cn["cf_reduced_exact_windows"] - cn["nonprimitive_core_windows"] != cn["primitive_exact_windows"]:
        raise ValueError(f"invalid primitive counter in {path}")
    if not (cn["lower_convergents_in_band"] >= cn["remainder_pass"]
            >= cn["cf_reduced_exact_windows"] >= cn["primitive_exact_windows"]
            >= cn["probable_prime_exact_windows"] >= cn["coarse_hits"]):
        raise ValueError(f"inconsistent counters in {path}")
    if not len(rows) == len(set(rows)) == cn["coarse_hits"]:
        raise ValueError(f"duplicate or missing hits in {path}")
    return headers, rows, cn


@dataclass
class Batch:
    path: Path
    lower: int
    upper: int
    core_cap: int
    coarse_cap: int
    support_cap: int
    rows: dict

    def includes(self, row, support):
        _, p, _, _, _, maxp, _ = row
        return (self.lower < p <= self.upper and maxp <= self.coarse_cap
                and len(support) <= self.support_cap and max(support) <= self.core_cap)


def verify(path, primes):
    headers, rows, counters = parse(path)
    lower, upper = map(int, headers["bounds_exclusive_inclusive"])
    core_cap, = map(int, headers["core_prime_cap"])
    coarse_cap, = map(int, headers["coarse_prime_cap"])
    alphabet = [p for p in primes if p <= core_cap]
    cap_set = {
        (2, 10**30): 5000,
        (3, 10**24): 1117,
        (4, 10**18): 257,
    }
    if lower != 10**12 or not 2 <= core_cap <= coarse_cap <= 5000:
        raise ValueError(f"unsupported bounds in {path}")
    if "core_support_cap" in headers:
        support_cap, = map(int, headers["core_support_cap"])
        if cap_set.get((support_cap, upper)) != core_cap or coarse_cap != core_cap:
            raise ValueError(f"unsupported sparse scan configuration in {path}")
    else:
        support_cap = len(alphabet)
        if core_cap > 37 or upper != 10**30 or coarse_cap != 5000:
            raise ValueError(f"unsupported dense scan configuration in {path}")
    if counters["cores_scanned"] != sum(comb(len(alphabet), i)*4**i for i in range(1, support_cap+1)):
        raise ValueError(f"wrong number of cores in {path}")
    # The cutoff increases with p because T/log(T) increases for T=5 log(p)>e.
    log_y, _ = cutoffs(upper)
    if not log_y < iv.ln(int(nextprime(coarse_cap))):
        raise ValueError(f"unsafe prime cap in {path}")
    if coarse_cap in (257, 1117) and not iv.ln(coarse_cap) <= log_y:
        raise ValueError(f"sparse prime cap is not minimal in {path}")

    allowed = [p for p in primes if p <= coarse_cap]
    batch = Batch(path, lower, upper, core_cap, coarse_cap, support_cap, {})
    outcomes = Counter()
    by_support = Counter()
    print("batch", path, sep="\t")
    for row in rows:
        m, p, t, c, rad, maxp, omega = row
        if not (lower < p <= upper and m > 1 and t > 0 and c == m*t**5
                and p**5 < c <= p**5 + p**3 and gcd(p,c) == 1):
            raise ValueError(f"invalid fifth-power window {p} in {path}")
        core, whole = split(m, alphabet), split(c, allowed)
        if (core != {q: e % 5 for q, e in whole.items() if e % 5}
                or (prod(whole), max(whole), len(whole)) != (rad, maxp, omega)
                or not batch.includes(row, core)):
            raise ValueError(f"incorrect factorization or support metadata at {p}")
        batch.rows[row] = core
        verify_prime(p)
        log_y, omega_cap = cutoffs(p)
        smooth = at_most(iv.ln(maxp), log_y)
        few = at_most(iv.mpf(omega), omega_cap)
        outcomes[smooth, few] += 1
        by_support[len(core), smooth and few] += 1
        if smooth and few:
            gap = c - p**5
            gap_factors = factorint(gap)
            if prod(q**e for q, e in gap_factors.items()) != gap:
                raise ValueError("incomplete factorization of gap")
            for q in gap_factors:
                verify_prime(int(q))
            total_radical = rad * p * prod(gap_factors)
            print("eligible", p, c, gap, total_radical, sep="\t")
            print("quality", iv.ln(c) / iv.ln(int(total_radical)))
    print("cutoffs (smoothness, omega)", sorted(outcomes.items()))
    print("support_counts (size, eligible)", sorted(by_support.items()))
    all_p = [row[1] for row in rows]
    if all_p:
        print("verified", len(rows), "distinct hit primes", len(set(all_p)),
              "min", min(all_p), "max", max(all_p), sep="\t")
    else:
        print("verified", 0, "distinct hit primes", 0, sep="\t")
    return batch


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()
    paths = args.paths or [Path(__file__).with_name("high-fifth-core-37.tsv")]
    iv.dps = 80
    primes = [p for p in range(2, 5001) if all(p % d for d in range(2, isqrt(p)+1))]
    batches = [verify(path, primes) for path in paths]
    for a, b in combinations(batches, 2):
        a_overlap = {row for row, support in a.rows.items() if b.includes(row, support)}
        b_overlap = {row for row, support in b.rows.items() if a.includes(row, support)}
        if a_overlap != b_overlap:
            raise ValueError(f"overlap mismatch between {a.path} and {b.path}")
        print("overlap", a.path.name, b.path.name, len(a_overlap), sep="\t")


if __name__ == "__main__":
    main()
