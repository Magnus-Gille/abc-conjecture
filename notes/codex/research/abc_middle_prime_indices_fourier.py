#!/usr/bin/env python3
"""Finite exact checks for (9), the coset expansion and the ternary norm."""

from itertools import product
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def minpoly(r):
    return r**4 - 4 * r**2 + 2


def roots(p):
    """The four Hensel lifts for the quartic base field."""
    lifted = []
    for r in range(p):
        if minpoly(r) % p == 0:
            digit = -(minpoly(r) // p) * pow(4 * r**3 - 8 * r, -1, p) % p
            u = r + p * digit
            assert minpoly(u) % (p * p) == 0
            lifted.append(u)
    assert len(lifted) == 4
    return lifted


def norm(n, a, b, d):
    # First norm to Q(sqrt(2)), then to Q.
    rational = n*n + 2*b*b - 2*a*a - 4*d*d - 4*a*d
    radical = 2*n*b - a*a - 2*d*d - 4*a*d
    return rational*rational - 2*radical*radical


def fourier_test(p, u, lo, hi):
    q = p * p
    # An exact finite-field Fourier transform with denominator invertible.
    k = (10_000_000 + q - 1) // q
    while not prime(k*q + 1):
        k += 1
    field = k*q + 1
    base = 2
    while pow(base, k*p, field) == 1:
        base += 1
    zeta = pow(base, k, field)
    values = [1]
    for _ in range(1, q):
        values.append(values[-1] * zeta % field)
    assert values[p] != 1 and values[-1] * zeta % field == 1
    js = range(1-u, u)
    seeds = [c for c in range(lo, hi+1) if c % 2]
    gauss = [sum(values[k*c*c % q] for c in seeds) % field for k in range(q)]
    # u D_u is the transform of j -> u-|j|.
    kernel = [sum((u-abs(j)) * values[k*j % q] for j in js) % field for k in range(q)]
    hits = []
    total = 0
    for r in roots(p):
        s = (r*r-2) % q
        alpha = 4 * pow(r+2, -1, q) % q
        assert (8+4*s-4*r-2*r*s-alpha) % q == 0
        transverse = [(a*r+b*s+d*r*s, (u-abs(a))*(u-abs(b))*(u-abs(d)))
                      for a, b, d in product(js, repeat=3)]
        direct = sum(weight for c in seeds for w, weight in transverse
                     if (c*c-alpha+w) % q == 0)
        fourier = sum(values[-k*alpha % q] * gauss[k] * kernel[k*r % q]
                      * kernel[k*s % q] * kernel[k*r*s % q] for k in range(q))
        assert fourier % field == q*direct % field
        # All p ways of grouping the transverse transform, even nonzero cosets.
        for t in range(p):
            left = sum(kernel[k*r % q]*kernel[k*s % q]*kernel[k*r*s % q]
                       for k in range(t, q, p))
            right = p * sum(weight*values[t*w % q] for w, weight in transverse if w % p == 0)
            assert (left-right) % field == 0
        hits += [c for c in seeds if (c*c-alpha) % q == 0]
        total += direct
    return total, sorted(hits)


def check_norms():
    p = 31
    q = p*p
    r_list = roots(p)
    for coords in product(range(-3, 4), repeat=4):
        n, a, b, d = coords
        reduction = prod(n+a*r+b*(r*r-2)+d*r*(r*r-2) for r in r_list)
        assert (reduction-norm(*coords)) % q == 0


def trace_census(u):
    # In the band only split primes can admit a degree-one prime ideal.
    primes = [p for p in range(u**3+1, 2*u**3+1) if p%16 in (1, 15) and prime(p)]
    roots_mod_p = {p: [r%p for r in roots(p)] for p in primes}
    pairs = 0
    for a, b, d in product(range(-u, u+1), repeat=3):
        v = norm(0, a, b, d)
        if not v:
            assert a == b == d == 0
            continue
        for p in primes:
            if v % p == 0:
                count = sum((a*r+b*(r*r-2)+d*r*(r*r-2))%p == 0 for r in roots_mod_p[p])
                assert count > 0
                pairs += count
    return pairs


if __name__ == '__main__':
    check_norms()
    print('Norm identities checked:', 7**4)
    for p, u, lo, hi in [(31, 3, 79, 159), (97, 4, 1021, 1081)]:
        total, hits = fourier_test(p, u, lo, hi)
        print(f'p={p}, U={u}, integer-weighted total={total}, zero-perturbation hits={hits}')
    for u in (4, 6, 8, 12, 16):
        print(f'U={u}, ternary norm/prime-ideal pairs={trace_census(u)}')
