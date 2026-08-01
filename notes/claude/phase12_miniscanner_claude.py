#!/usr/bin/env python3
"""Mini rank-first scanner (claude, independent) — report §9.2 algorithm.

For every prime p <= X, p not dividing 6:
  1. chi = (-2/p); t = v2(p - chi)
  2. pure-dyadic-order filter: w^(2^t) == 1 in (Z/p)[s]/(s^2+2)
  3. exact r with ord(w) = 2^r (by successive squaring from w)
  4. tower level j = r - 3 (discard r < 3)
  5. Wieferich depth test: w^(2^(r-1)) == -1 in (Z/p^2)[s]/(s^2+2)
     (equivalent to p^2 | E_j)
Outputs per-level candidate counts, any depth hits, and comparison with
the candidate bound 2(x/M_j + 1) and the size bound (log3/4)M_j/(H log M_j).
"""
import sympy as sp
from math import log, sqrt

X = 10**6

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

per_level = {}      # j -> count of pure-dyadic-rank primes (candidates)
depth_hits = []     # (p, j) with p^2 | E_j
checked = 0

for p in sp.primerange(5, X + 1):
    checked += 1
    chi = int(sp.jacobi_symbol(-2, p))
    n = int(p) - chi
    p = int(p)
    t = (n & -n).bit_length() - 1          # v2(p - chi)
    w = w_mod(p)
    if qpow(w, 1 << t, p) != (1, 0):
        continue                            # order has an odd part: discard
    # exact dyadic order 2^r: square up from w
    r = 0
    x = w
    while x != (1, 0):
        x = qmul(x, x, p)
        r += 1
    if r < 3:
        continue
    j = r - 3
    per_level[j] = per_level.get(j, 0) + 1
    # depth test mod p^2: w^(2^(r-1)) == -1
    p2 = p * p
    if qpow(w_mod(p2), 1 << (r - 1), p2) == (p2 - 1, 0):
        depth_hits.append((p, j))

print(f"primes checked (5..{X}): {checked}")
print("pure-dyadic-rank candidates by level j:")
tot = 0
for j in sorted(per_level):
    M = 1 << (j + 3)
    cand_bound = 2 * (X / M + 1)
    print(f"  j={j:2d}  M_j=2^{j+3}={M:>9}  found={per_level[j]:6d}  "
          f"candidate-bound={cand_bound:10.1f}")
    tot += per_level[j]
print(f"total tower-compatible primes <= {X}: {tot}")
print(f"empirical A-like total vs sqrt(x/log x) = {sqrt(X/log(X)):.1f}")
print(f"depth hits (p^2 | E_j): {depth_hits if depth_hits else 'NONE'}")
