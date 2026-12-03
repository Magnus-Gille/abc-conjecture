"""Exact algebra and exponent checks for the near-square cofactor estimate (SymPy)."""

from fractions import Fraction as F
from math import isqrt

import sympy as sp


def upper_sqrt(f):
    scale = 10**12
    a = f.numerator * scale**2
    b = f.denominator
    return F(isqrt(a // b) + 1, scale)


def bound(kappa, tau, order):
    lam = max(2*tau, 2*kappa - 2)
    beta = lam + tau
    v = beta * order + kappa - tau
    delta2 = upper_sqrt(kappa * v / (v + 2*order*kappa))
    next_v = beta * (order + 2) + kappa - tau
    return beta + delta2 + max(next_v / order, delta2)


def main():
    j, u, q, t, ell = sp.symbols("j u q t ell")
    A, B, C = -33024, -3211264, -87015424
    D = 1792*u + 2176
    T = u*u - 16*u - 48
    g = u**4 - 32*u**3 + 160*u*u - 256*u + 128
    R = j**4 + A*q*q*j*j + B*q**3*j + C*q**4
    H = -B*j**3 + 4*C*q*j*j - A*B*q*q*j + (2*A*C - B*B)*q**3
    L = 2*C*q

    def zero(expr):
        assert sp.expand(expr) == 0

    zero(T*T - g - D)
    zero(R.subs(j, q*T) - q**4*g*(u**4-32*u**3+160*u*u+3328*u-28544))
    zero(2*j*H - L*R.diff(j) + 2*B*R)
    zero(R - 1792**2*q**3*(q*T-j).subs(u, (j*j/q**2-2176)/1792))

    # Symbolic division using the monic quartic at q=1; homogeneity and the
    # ell exponent are checked with symbolic coefficients again in degree 4.
    def reduce(n, r, h, check_bidegree=False):
        dv = r*t
        vv = r*t*t + ell*h*t
        poly = sp.Poly(vv, t)**(n//2)
        for k in range(n-1, 0, -1):
            divisor = sp.Poly(r**((k+1)//2), j)
            coef = sp.Poly(poly.nth(k), j)
            quot, _ = sp.div(coef, divisor)
            poly -= sp.Poly(quot.as_expr()*vv**(k//2)*dv**(k%2), t)
        zero(poly.nth(n)-r**(n//2))
        for k in range(1, n):
            f = sp.Poly(poly.nth(k), j, q, ell)
            if f.is_zero:
                continue
            assert f.degree(j) <= 4*((k+1)//2) - 1
            for (ij, iq, ie), _ in f.terms():
                assert ie == n-k
                if check_bidegree:
                    assert ij + iq == n + k
        return poly

    reduce(4, R, H, True)
    for n in (2, 6, 8, 10):
        reduce(n, R.subs(q, 1), H.subs(q, 1))

    for kappa, tau, target in (
        (F(8, 7), F(0), F(9999,10000)),
        (F(1), F(2, 21), F(994,1000)),
    ):
        result = bound(kappa, tau, 10000)
        assert result < target
        print(f"kappa={kappa}, tau={tau}, n=10000: exponent <= {float(result):.10f}")
    simple = F(3,40)+2*upper_sqrt(F(21,101))
    assert simple < F(989,1000)
    print(f"degree-five surface, q <= X^(1/40): exponent <= {float(simple):.10f}")
    print("All symbolic identities and finite readout checks passed.")


if __name__ == "__main__":
    main()
