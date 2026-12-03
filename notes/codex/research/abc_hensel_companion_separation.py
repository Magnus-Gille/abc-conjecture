"""Reproduce the conjugate identities and the integer exclusions."""
from itertools import combinations
from math import isqrt

import sympy as sp

from abc_middle_first_occurrence_check import H, evaluate, primes_up_to


def cubic(k, x, y):
    if k == 3:
        return x**3 + (3*x*x - 4)*y
    if k == 5:
        return x**3 - 4*x*x*y + x*y*y - 4*x + 4*y
    if k == 7:
        return x**3 + 4*x*x*y + x*y*y - 8*x - 8*y
    raise ValueError(k)


def verify_field():
    x = sp.symbols("x")
    h = evaluate(H, x)
    roots = {}
    for k in (3, 5, 7):
        a, b = sp.fraction(sp.cancel(sp.chebyshevt(k, 1/x)))
        y = sp.rem(b * sp.invert(a, h, x), h, x)
        assert sp.rem(cubic(k, x, y), h, x) == 0
        assert sp.rem(evaluate(H, y), h, x) == 0
        roots[k] = y
    assert sp.rem(roots[5]*(x + roots[3]) - 4, h, x) == 0


def verify_integer_zeros():
    found = {3: set(), 5: set(), 7: set()}
    for x in range(1, 56):
        denominator = 4 - 3*x*x
        if x**3 % denominator == 0:
            found[3].add((x, x**3 // denominator))
        for k, b, d in ((5, 4 - 4*x*x, x**3 - 4*x),
                         (7, 4*x*x - 8, x**3 - 8*x)):
            disc = b*b - 4*x*d
            s = isqrt(disc)
            if s*s == disc:
                for signed in {s, -s}:
                    if (signed-b) % (2*x) == 0:
                        found[k].add((x, (signed-b) // (2*x)))
    assert found == {3: {(1, 1), (2, -1)}, 5: {(2, 0), (2, 6)}, 7: set()}


def verify_modular(limit=2000):
    derivative = tuple(i*a for i, a in enumerate(H) if i)
    levels = pair_checks = triple_checks = 0
    for p in primes_up_to(limit):
        if p % 32 not in (1, 31):
            continue
        roots = [r for r in range(p) if evaluate(H, r) % p == 0]
        M = p
        for _ in range(4):
            assert len(roots) == 8
            pairs = sorted({min(r, M-r) for r in roots})
            assert len(pairs) == 4
            for x, y in combinations(pairs, 2):
                values = [cubic(k, x, sign*y) for k in (3, 5, 7) for sign in (-1, 1)]
                assert any(v != 0 and v % M == 0 for v in values)
                pair_checks += 1
            for triple in combinations(pairs, 3):
                ok = False
                for z in triple:
                    x, y = (v for v in triple if v != z)
                    ok |= any((z*(a*x+b*y)-4) % M == 0
                              for a in (-1, 1) for b in (-1, 1))
                assert ok
                triple_checks += 1
            u, v, w, t = pairs
            if M != 223:
                assert M-4 <= min(2*v*w, 2*u*t)
            for i, root in enumerate(roots):
                value = evaluate(H, root)
                assert value % M == 0
                digit = -(value//M) * pow(evaluate(derivative, root), -1, p) % p
                roots[i] = root + M*digit
            M *= p
            levels += 1
    print(f"{levels} prime powers, {pair_checks} cubic pairs, {triple_checks} reciprocal triples.")


if __name__ == "__main__":
    verify_field()
    verify_integer_zeros()
    verify_modular()
