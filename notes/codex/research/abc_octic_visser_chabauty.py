#!/usr/bin/env python3
"""Exact certificate arithmetic for the Visser genus-two quotient; needs SymPy."""

from fractions import Fraction
from math import gcd
from sympy import Poly, QQ, symbols

s = symbols("s")


def polynomial(value):
    return Poly(value, s, domain=QQ)


curve = polynomial(2 * (s + 2) * (s**4 - 4 * s**2 + 2))
one, zero = polynomial(1), polynomial(0)


def extended_gcd(left, right):
    if right.is_zero:
        return one.mul_ground(1 / left.LC()), zero, left.monic()
    return left.gcdex(right)


def add_divisors(first, second):
    """Cantor addition on z²=curve(s), using z=v mod u."""
    a, b = first
    c, d = second
    l, h, e = extended_gcd(a, c)
    r, t, g = extended_gcd(e, b + d)
    u = (a * c).exquo(g * g)
    v = (r * l * a * d + r * h * c * b + t * (b * d + curve)).exquo(g) % u
    while u.degree() > 2:
        u = (curve - v * v).exquo(u).monic()
        v = (-v) % u
    assert ((curve - v * v) % u).is_zero
    return u, v


def reduce_rational(value, modulus):
    value = Fraction(value)
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def reduced_coefficients(poly, modulus):
    return [reduce_rational(c, modulus) for c in poly.all_coeffs()]


def verify():
    abscissa = symbols("x")
    t8 = 128 * abscissa**8 - 256 * abscissa**6 + 160 * abscissa**4 - 32 * abscissa**2 + 1
    assert (curve.as_expr().subs(s, 4 * abscissa**2 - 2) - 16 * abscissa**2 * t8).expand() == 0
    w = s + 1
    visser = 2 * (w + 1) * (w**4 - 4 * w**3 + 2 * w**2 + 4 * w - 1)
    assert polynomial(visser) == curve
    assert int(curve.diff().eval(-2)) == 4
    affine3 = {(a, b) for a in range(3) for b in range(3) if (curve.eval(a) - b * b) % 3 == 0}
    assert affine3 == {(1, 0), (2, 1), (2, 2)}

    p = polynomial(s - 2), polynomial(4)
    branch = polynomial(s + 2), zero
    divisor = add_divisors(p, branch)
    assert divisor == (polynomial(s**2 - 4), polynomial(s + 2))
    for _ in range(10):
        divisor = add_divisors(divisor, p)
    u, v = divisor
    data81 = [reduced_coefficients(poly, 81) for poly in divisor]
    assert data81 == [[1, 27, 5], [7, 53]]
    lifts27 = [(a, reduce_rational(v.eval(a), 27)) for a in range(27) if reduce_rational(u.eval(a), 27) == 0]
    assert lifts27 == [(7, 21), (20, 4)]

    # Terms in tiny integrals whose omitted terms vanish at the stated modulus.
    z_branch, dx_p = lifts27[0][1], lifts27[1][0] - 2
    l0 = reduce_rational(Fraction(z_branch, 4), 9)
    branch_term = reduce_rational(Fraction(z_branch ** 3, 3 * 4**2), 27)
    p_term = reduce_rational(Fraction(dx_p, 2), 27)
    assert (l0, branch_term, p_term) == (3, 9, 9)
    scaled_slope = ((branch_term + p_term) // 9) * pow(l0 // 3, -1, 3) % 3
    assert all((a * a - scaled_slope) % 3 != 0 for a in range(3))

    # Sharpness of the j >= 3 odd-valuation assertion in the manuscript.
    a, b = 233930115, 10478411804
    c, d0 = a + b, a - b
    assert gcd(a, b) == 1 and c == 10712341919 and c % 2 == 1
    d1 = c**2 - 2 * d0**2
    d2 = c**4 - 2 * d1**2
    assert d2 == -(70259696347563139199**2)

    # Candidate coordinates in Visser's four rows, independently substituted.
    for twist, points in [(1, [(-2, 0), (2, 4)]), (-1, [(-2, 0)]),
                          (2, [(-2, 0), (0, 4)]), (-2, [(-2, 0), (-1, 2)])]:
        assert all(b * b == twist * curve.eval(a) for a, b in points)
        print("twist", twist, "affine points, up to sign", points)
    print("D+10P mod 81", data81, "support mod 27", lifts27)
    print("L0 mod 9", l0, "(L1+2L0) mod 27", branch_term + p_term,
          "(lambda+2)/3 mod 3", scaled_slope)


if __name__ == "__main__":
    verify()
