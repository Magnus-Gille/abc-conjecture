#!/usr/bin/env python3
"""Replay the quadratic residue cover at all roots for three split primes."""

from fractions import Fraction


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def mul(a, b):
    return a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def scale(k, a):
    return k*a[0], k*a[1]


def div(n, d, *, nearest=False):
    v = mul(n, (d[0], -d[1]))
    norm = d[0]**2-2*d[1]**2
    ratios = [Fraction(k, norm) for k in v]
    if nearest:
        return tuple(round(k) for k in ratios)
    assert all(k.denominator == 1 for k in ratios)
    return tuple(int(k) for k in ratios)


def square(a):
    return mul(a, a)


def octic(c):
    x = c*c
    return (((x-32)*x+160)*x-256)*x+128


def sign_in_first_place(a, b):
    """The sign of a+b*sqrt(2), using only integers."""
    if b < 0:
        return -sign_in_first_place(-a, -b)
    if a >= 0:
        return int(a != 0 or b != 0)
    return 1 if 2*b*b > a*a else -1


def shortest_residue(T, prime):
    """Return s and j=T-prime*s minimizing max(|j|,|conjugate(j)|)."""
    centre = div(T, prime, nearest=True)
    best_s = centre
    best = add(T, scale(-1, mul(prime, centre)))
    norm = abs(prime[0]**2-2*prime[1]**2)
    upper = abs(prime[0])+2*abs(prime[1])
    radius = 2*upper**2//norm+2
    for u in range(centre[0]-radius,centre[0]+radius+1):
        for v in range(centre[1]-radius,centre[1]+radius+1):
            value = add(T, scale(-1, mul(prime, (u,v))))
            if sign_in_first_place(abs(value[0])-abs(best[0]),
                                   abs(value[1])-abs(best[1])) < 0:
                best_s, best = (u,v), value
    return best_s, best


def check(p):
    pi = min(((i,j) for i in range(1, 100) for j in range(1, 100)
              if abs(i*i-2*j*j) == p), key=sum)
    disc = (80, -56)
    for sign in (-1, 1):
        prime = pi[0], sign*pi[1]
        residue = -prime[0]*pow(prime[1], -1, p) % p
        root2 = (residue-p*((residue*residue-2)//p)*pow(2*residue, -1, p)) % (p*p)
        def quartic(c):
            return c**4+(-16+8*root2)*c*c+16-8*root2
        roots = [c for c in range(p) if quartic(c) % p == 0]
        assert len(roots) == 4
        for c0 in roots:
            derivative = 4*c0**3+2*(-16+8*root2)*c0
            c = (c0-p*(quartic(c0)//p)*pow(derivative, -1, p)) % (p*p)
            assert octic(c) % (p*p) == 0
            T = (c*c-8, 4)
            s, j = shortest_residue(T, prime)
            jdiff = add(square(j), scale(-1, disc))
            q = div(jdiff, prime)
            ell = div(add(scale(2,mul(disc,s)), mul(q,j)), prime)
            left = scale(2, mul(disc, mul(square(q), T)))
            right = add(mul(ell,square(jdiff)),
                        mul(mul(square(q),j), add(scale(3,disc),scale(-1,square(j)))))
            assert left == right
    print(f'p={p}: all eight oriented lifts passed')


if __name__ == '__main__':
    for p in (31, 97, 127):
        check(p)
