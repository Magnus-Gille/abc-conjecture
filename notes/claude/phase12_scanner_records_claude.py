#!/usr/bin/env python3
"""Phase 12B records emitter (claude).

Same prime->order->level algorithm as the frozen
phase12_miniscanner_claude.py (committed aab1823, hash a1aed96d...),
extended to emit the full agreed schema per tower-compatible prime:

  (p, j, k, v_p(E_j), chi_p, (3/p), v2(p - chi_p))

with k = (p - chi_p) / 2^(j+3), and exact v_p(E_j) determined by
successive prime-power tests  w^(2^(r-1)) == -1  mod p^a
(v_p = max a such that the congruence holds; v_p >= 1 always by D3').

Usage: python3 phase12_scanner_records_claude.py LO HI OUT.json
"""
import json
import sys
import sympy as sp


def qmul(x, y, m):
    (a, b), (c, d) = x, y
    return ((a * c - 2 * b * d) % m, (a * d + b * c) % m)


def qpow(x, e, m):
    r = (1, 0)
    while e:
        if e & 1:
            r = qmul(r, x, m)
        x = qmul(x, x, m)
        e >>= 1
    return r


def w_mod(m):
    inv3 = pow(3, -1, m)
    return ((-inv3) % m, (2 * inv3) % m)


def v2(n):
    t = 0
    while n % 2 == 0:
        n //= 2
        t += 1
    return t


def exact_valuation(p, r, cap=12):
    """Largest a with w^(2^(r-1)) == -1 mod p^a (a >= 1 by D3')."""
    a = 1
    while a < cap:
        m = p ** (a + 1)
        if qpow(w_mod(m), 1 << (r - 1), m) == (m - 1, 0):
            a += 1
        else:
            break
    return a


def scan(lo, hi):
    records = []
    for p in sp.primerange(max(lo, 5), hi + 1):
        p = int(p)
        chi = int(sp.jacobi_symbol(-2, p))
        n = p - chi
        t = v2(n)
        w = w_mod(p)
        if qpow(w, 1 << t, p) != (1, 0):
            continue
        r = 0
        x = w
        while x != (1, 0):
            x = qmul(x, x, p)
            r += 1
        if r < 3:
            continue
        j = r - 3
        records.append({
            "p": p,
            "j": j,
            "k": n // (1 << r),
            "v_p": exact_valuation(p, r),
            "chi": chi,
            "leg3": int(sp.jacobi_symbol(3, p)),
            "v2_p_minus_chi": t,
        })
    return records


def main():
    lo, hi, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    records = sorted(scan(lo, hi), key=lambda r: r["p"])
    per_level = {}
    for rec in records:
        per_level[rec["j"]] = per_level.get(rec["j"], 0) + 1
    max_v = max((r["v_p"] for r in records), default=1)
    summary = {
        "schema_version": 2,
        "algorithm": "prime->order->level (claude, D3'-exact)",
        "range": [lo, hi],
        "records": records,
        "per_level_counts": {str(j): per_level[j] for j in sorted(per_level)},
        "total": len(records),
        "A_H": {str(H): sum(1 for r in records if r["v_p"] >= H)
                for H in range(2, max_v + 1)} or {"2": 0},
        "B_contribution": float(sum(
            (r["v_p"] - 1) * sp.log(r["p"]).evalf() for r in records)),
        "diagnostics": {"engine": "cross-check", "exact_by": "D3'"},
    }
    with open(out, "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    print(f"[{lo},{hi}] total={summary['total']} "
          f"A_H={summary['A_H']} B={summary['B_contribution']}")


if __name__ == "__main__":
    main()
