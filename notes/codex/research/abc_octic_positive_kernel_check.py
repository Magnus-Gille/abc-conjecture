#!/usr/bin/env python3
"""Check positive prime generators and every oriented kernel up to a cutoff."""

import argparse
import gzip

from ast import literal_eval
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path


POLY = (2, 0, -16, 0, 20, 0, -8, 0, 1)
TRACES = (8, 0, 16, 0, 48, 0, 160, 0)


def mul(a, b):
    z = [0]*15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i+j] += x*y
    for i in range(14, 7, -1):
        for j in (0, 2, 4, 6):
            z[i-8+j] -= z[i]*POLY[j]
    return z[:8]


def positive_norm(g):
    power, traces, elem = [1]+[0]*7, [None], [1]
    for k in range(1, 9):
        power = mul(power, g)
        traces.append(sum(x*t for x, t in zip(power, TRACES)))
        num = sum((-1)**(i-1)*elem[k-i]*traces[i] for i in range(1, k+1))
        assert num % k == 0
        elem.append(num//k)
    # prod(T + sigma(g)) has all positive coefficients; no negative conjugate.
    assert min(elem) > 0
    return elem[-1]


def poly(coef, x, p):
    v = 0
    for a in reversed(coef):
        v = (v*x+a) % p
    return v


def sqrt_mod(a, p):
    """Tonelli-Shanks for an odd prime, called only on nonzero squares."""
    b, s = p-1, 0
    while b % 2 == 0:
        b //= 2
        s += 1
    z = 2
    while pow(z, (p-1)//2, p) == 1:
        z += 1
    x, t, c = pow(a, (b+1)//2, p), pow(a, b, p), pow(z, b, p)
    while t != 1:
        i, v = 0, t
        while v != 1 and i < s:
            v = v*v % p
            i += 1
        assert 0 < i < s
        d = pow(c, 1 << (s-i-1), p)
        x, t, c, s = x*d % p, t*d*d % p, d*d % p, i
    assert x*x % p == a % p
    return x


@lru_cache(None)
def roots(p):
    r = 0
    for _ in range(3):
        r = sqrt_mod(2+r, p)
    rs = [r]
    for _ in range(7):
        rs.append((rs[-1]**3-3*rs[-1]) % p)
    assert len(set(rs)) == 8 and all(poly(POLY, t, p) == 0 for t in rs)
    return rs


@lru_cache(None)
def theta(p):
    return tuple(2*pow(t, -1, p) % p for t in roots(p))


@lru_cache(None)
def admissible(p):
    masks = set()
    for x in range(p):
        v = [pow((x-t)%p, (p-1)//2, p) for t in theta(p)]
        mask = sum((s == p-1) << j for j,s in enumerate(v))
        masks.add(mask)
        if 0 in v:
            masks.add(mask | (1 << v.index(0)))
    return masks


def split_primes(bound):
    sieve = bytearray(b'\1')*(bound+1)
    for p in range(2, isqrt(bound)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound-p*p)//p+1)
    return [p for p in range(2, bound+1) if p%32 in (1,31) and sieve[p]]


def kernels(qs, limit, start=0, m=1, factors=()):
    if m > 1 and m%32 == 1:
        yield m, factors
    for i in range(start, len(qs)):
        q = qs[i]
        if m*q > limit:
            break
        yield from kernels(qs, limit, i+1, m*q, factors+(q,))


def verify(path, bound):
    h = lambda c: c**8-32*c**6+160*c**4-256*c*c+128
    assert h(7) == 193*12289 == 2371777
    assert all(isqrt(h(c))**2 < h(c) for c in range(7,33,2))
    generators = {}
    content = gzip.open(path, 'rt').read() if path.suffix == '.gz' else path.read_text()
    for line in content.splitlines():
        q, coeffs = line.split(' ', 1)
        q, coeffs = int(q), literal_eval(coeffs)
        assert q not in generators and len(coeffs) == 8
        assert all(type(a) is int for a in coeffs) and positive_norm(coeffs) == q
        generators[q] = coeffs
    qs = split_primes(bound)
    assert all(q in generators for q in qs)

    @lru_cache(None)
    def chars(q, p):
        return tuple(pow(poly(generators[q],t,p), (p-1)//2, p) for t in roots(p))

    def signs(factors, shifts, p):
        v = [1]*8
        for q,j in zip(factors,shifts):
            u = chars(q,p)
            v = [x*u[(i+j)%8]%p for i,x in enumerate(v)]
        return v

    def passes(factors):
        candidates = []
        for shifts in product(range(8), repeat=len(factors)):
            for p in factors:
                v = signs(factors,shifts,p)
                assert v.count(0) == 1
                t = theta(p)
                c = t[v.index(0)]
                if v != [pow((c-r)%p,(p-1)//2,p) for r in t]:
                    break
            else:
                candidates.append(shifts)
        if not candidates:
            return 'ramified', 0
        for p in aux:
            if p in factors:
                continue
            good = []
            for shifts in candidates:
                v = signs(factors, shifts, p)
                if sum((x == p-1) << i for i,x in enumerate(v)) in admissible(p):
                    good.append(shifts)
            candidates = good
            if not candidates:
                return str(p), 0
        good = []
        for shifts in candidates:
            value = [1]+[0]*7
            for q, j in zip(factors, shifts):
                g = [x%2 for x in generators[q]]
                for _ in range(j):
                    # sigma(alpha)=alpha^3-3alpha, reduced mod 2.
                    result = [0]*8
                    for t in reversed(g):
                        result = mul(result,[0,1,0,1,0,0,0,0])
                        result[0] += t
                        result = [x%2 for x in result]
                    g = result
                value = [x%2 for x in mul(value,g)]
            # Squares in F2[alpha]/(alpha^8) have no odd-power coefficient.
            # c-theta = 1+alpha^7 modulo 2 cannot be such a square.
            if any(value[i] for i in (1,3,5,7)):
                good.append(shifts)
        return ('survives',len(good)) if good else ('dyadic',0)

    aux = split_primes(1500)
    stages, left = Counter(), []
    for m, factors in sorted(kernels(qs, bound)):
        stage,n = passes(factors)
        stages[stage] += 1
        if n:
            left.append((m,n))
    print('Candidates:', sum(stages.values()), 'eliminations:', dict(stages), 'survivors:', left)
    if 193 in generators and 12289 in generators:
        assert passes((193,12289)) == ('survives',1)
        print('Positive control d(7)=193*12289: one surviving orientation')
    if bound == 2371777:
        assert sum(stages.values()) == 12358 and left == [(2371777,1)]
    if bound == 65536:
        assert sum(stages.values()) == 443 and not left


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bound', type=int, default=65536)
    parser.add_argument('--generators', type=Path, default=Path(__file__).with_name('abc_octic_positive_generators_65536.txt'))
    args = parser.parse_args()
    verify(args.generators, args.bound)
