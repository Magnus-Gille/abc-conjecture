#!/usr/bin/env python3
"""Upward integer certificates for the generic-line cofactor bound."""

from fractions import Fraction as Q
from abc_octic_all_power_cores_check import upper_root


def envelope(e, u, v, projection_degree=2):
    total = e*u+v
    # The right block is fixed or generically finite over its image.
    deltas = [max(v/projection_degree, total/e**8)]
    for j in range(2, 9):
        pair = upper_root((u*v)**(j-1)/total**(j-2), j)
        # In a finite projection the product of image degree and covering
        # degree is at least two unless the observed subset is subpower.
        finite = upper_root(v**j/projection_degree, j)
        vertical = upper_root(total*v**(j-1)/e**8, j)
        deltas.append(min(pair, max(finite, vertical)))
    deltas.append(upper_root((u*v)**8/total**7, 9))
    return sum(max(deltas[i:]) for i in range(9))


def certificate(e, beta, denominator=8000, projection_degree=2):
    vmax = beta/8
    # v_true=log_X(core)/8 in cells (left,right]; the first includes 0.
    edges = [Q(i,denominator) for i in range(1, int(vmax*denominator)+1)]
    if not edges or edges[-1] < vmax:
        edges.append(vmax)
    left, peak = Q(0), Q(0)
    for right in edges:
        peak = max(peak, envelope(e, (1-left)/e, right, projection_degree))
        left = right
    return peak


if __name__ == '__main__':
    for e, beta in ((2,Q(121,100)),(2,Q(1218,1000)),(3,Q(171,100)),(5,Q(266,100))):
        peak=certificate(e,beta)
        assert peak < 1
        print(f'e={e}, beta={beta}, worst upper bound={float(peak):.8f}')

    for e, beta, degree in ((2, Q(129,100), 3), (3, Q(7,4), 3), (5, Q(311,100), 4)):
        peak = certificate(e, beta, projection_degree=degree)
        assert peak < 1
        print(f'e={e}, minimum projection degree={degree}, beta={beta}, upper bound={float(peak):.8f}')
