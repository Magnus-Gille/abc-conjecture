#!/usr/bin/env python3
"""Find every small oriented residue on the pre-existing shell-18 factor ledger."""

from math import isqrt

from abc_unrestricted_small_moduli_check import first_pairs


def representatives(c, p, bound):
    z = c*c
    # f(c)=A+8*(c^2-1)*sqrt(2) determines the chosen embedding.
    root = -(z*z-16*z+16)*pow(8*(z-1), -1, p) % p
    assert root*root % p == 2
    target = (z-8+4*root) % p
    v_limit = isqrt(bound*bound//2)
    u_residue = (target+v_limit*root) % p
    for v in range(-v_limit,v_limit+1):
        u = u_residue if u_residue <= p//2 else u_residue-p
        if abs(u) <= bound and 2*v*v <= (bound-abs(u))**2:
            yield u, v
        u_residue -= root
        if u_residue < 0:
            u_residue += p


def main():
    pairs = first_pairs()
    assert len(pairs) == 7113
    for bound in (512,4096):
        matches = [(c,p,j,h%(p*p)==0) for c,p,h,_ in pairs
                   for j in representatives(c,p,bound)]
        print(f'width={bound}, first-power pairs={len(pairs)}, representatives={len(matches)}')
        for match in matches:
            print(match)


if __name__ == '__main__':
    main()
