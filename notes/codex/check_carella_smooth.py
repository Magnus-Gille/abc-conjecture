"""Check a finished --smooth TSV and apply Carella v3 Corollary 4.1 at x=p^5."""

import hashlib
import json
import math
import sys
from pathlib import Path

from mpmath import iv
from sympy import isprime, nextprime, primerange


def cutoffs(p):
    log_x = 5 * iv.ln(p)
    log_log_x = iv.ln(log_x)
    return log_x / (7 * log_log_x), log_log_x + 3 * iv.sqrt(log_log_x)


def at_most(left, right):
    if left <= right:
        return True
    if left > right:
        return False
    raise ArithmeticError(f"insufficient precision for {left} <= {right}")


def check(path):
    iv.dps = 50
    lines = path.read_text().splitlines()
    mode, cap, ceiling = lines[0].split("\t")
    cap, ceiling = int(cap), int(ceiling)
    if mode != "smooth_bounds" or lines[1] != "columns\tm\tp\ta\tc\tradical\tmax_prime\tomega":
        raise ValueError("missing smooth-scan header")
    primes = tuple(map(int, primerange(2, cap + 1)))
    # x/log x increases above e, and 5 log 2 > e.
    if not cutoffs(ceiling)[0] < iv.ln(int(nextprime(cap))):
        raise ValueError("coarse cap omits potentially eligible primes")
    raw = []
    eligible = []
    counters = {}
    failures = {"smoothness": 0, "omega": 0, "both": 0}
    for line in lines[2:]:
        tag, *fields = line.split("\t")
        if tag != "hit":
            if tag in counters or len(fields) != 1:
                raise ValueError(f"invalid counter {tag}")
            counters[tag] = int(fields[0])
            continue
        m, p, a, c, radical, largest, omega = map(int, fields)
        if not (2 <= p <= ceiling and isprime(p) and m * a**5 == c
                and p**5 < c <= p**5 + p**3 and math.gcd(c, p) == 1):
            raise ValueError(f"invalid fifth-power hit at {p}, {c}")
        remaining = c
        core = 1
        factors = []
        for q in primes:
            if remaining % q:
                continue
            exponent = 0
            while remaining % q == 0:
                remaining //= q
                exponent += 1
            factors.append(q)
            core *= q ** (exponent % 5)
        if (remaining != 1 or core != m or math.prod(factors) != radical
                or max(factors) != largest or len(factors) != omega):
            raise ValueError(f"factorization mismatch at {p}, {c}")
        raw.append((p, c, largest, omega))
        log_y, z = cutoffs(p)
        smooth = at_most(iv.ln(largest), log_y)
        few_primes = at_most(iv.mpf(omega), z)
        if smooth and few_primes:
            eligible.append({"p": p, "c": c, "gap": c - p**5, "largest_prime": largest,
                             "omega": omega, "radical": radical})
        else:
            reason = "both" if not (smooth or few_primes) else "omega" if smooth else "smoothness"
            failures[reason] += 1
    expected = ["cores_scanned", "proxy_lower_convergents", "proxy_exact_windows",
                "proxy_smooth_windows", "hits"]
    if (list(counters) != expected or lines[-1] != f"hits\t{len(raw)}"
            or len({(p, c) for p, c, _, _ in raw}) != len(raw)):
        raise ValueError("incomplete scan or duplicate rows")
    digest = hashlib.sha256()
    for row in sorted(raw):
        digest.update((",".join(map(str, row)) + "\n").encode("ascii"))
    return {"ceiling": ceiling, "coarse_cap": cap, "counters": counters,
            "sorted_primitive_candidates_sha256": digest.hexdigest(), "rejected": failures,
            "carella_hits": sorted(eligible, key=lambda v: (v["p"], v["c"]))}


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1])), indent=2))
