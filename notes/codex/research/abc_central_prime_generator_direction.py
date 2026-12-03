#!/usr/bin/env python3
"""Check two rational generator directions, Taylor divisibility, and actual lifts.

Requires SymPy. The finite computations illustrate the all-order proof in the note.
"""

from math import comb, lcm

import sympy as sp


c, t = sp.symbols('c t')
sqrt2 = sp.sqrt(2)


def poly(expr):
    return sp.Poly(expr, c, extension=sqrt2)


def conjugate(expr):
    return sp.expand(expr.xreplace({sqrt2: -sqrt2}))


def interpolate(value, rho, sigma):
    expr = value.as_expr()
    opposite = conjugate(expr)
    slope = sp.expand(sp.radsimp((expr - opposite)/(rho - sigma)))
    intercept = sp.expand(expr - slope*rho)
    assert sqrt2 not in slope.free_symbols and not slope.has(sqrt2)
    assert not intercept.has(sqrt2)
    return poly(intercept), poly(slope)


def q_power_coeff(power, degree, delta):
    # [(z)^degree] (z^2 + delta*z)^power
    if not power <= degree <= 2*power:
        return 0
    return comb(power, degree-power)*delta**(2*power-degree)


def taylor(jets, degree, rho, sigma):
    answer = poly(0)
    for power, (intercept, slope) in enumerate(jets):
        answer += (intercept + slope*rho)*q_power_coeff(power, degree, rho-sigma)
        answer += slope*q_power_coeff(power, degree-1, rho-sigma)
    return answer


def polynomial(m, rho):
    sigma = conjugate(rho)
    q = sp.expand((t-rho)*(t-sigma))
    f = poly(c**4+(-16+8*sqrt2)*c**2+16-8*sqrt2)
    jets = [interpolate(f**(m//2), rho, sigma)]
    for j in range(1, m):
        numerator = taylor(jets, j, rho, sigma)
        value = (numerator*(-1/(rho-sigma)**j)).rem(f**((m-j+1)//2))
        jets.append(interpolate(value, rho, sigma))
    for j in range(m):
        assert taylor(jets, j, rho, sigma).rem(f**((m-j+1)//2)).is_zero
    expr = sum(q**j*(a.as_expr()+b.as_expr()*t) for j, (a, b) in enumerate(jets))
    result = sp.Poly(expr, c, t, domain=sp.QQ)
    assert result.total_degree() == 2*m+1
    assert result.degree(c) == 2*m and result.degree(t) <= 2*m-1
    assert result.coeff_monomial(c**(2*m)) == 1
    target = sp.simplify(-16*m*sqrt2/(rho-sigma)**3)
    assert result.coeff_monomial(c**(2*m-2)*t**3) == target
    return result


def hensel(value, derivative, root, prime):
    assert value(root) % prime == 0
    return (root-prime*(value(root)//prime)*pow(derivative(root), -1, prime)) % prime**2


def actual_lifts(polynomial, basis, prime):
    m = polynomial.degree(c)//2
    (a, b), (u, v) = basis
    found = [(R, S) for R in range(1, 150) for S in range(1, 150)
             if abs((a*R+u*S)**2-2*(b*R+v*S)**2) == prime]
    R, S = min(found, key=lambda pair: sum(pair))
    root = -(a*R+u*S)*pow(b*R+v*S, -1, prime) % prime
    rs = hensel(lambda s: s*s-2, lambda s: 2*s, root, prime)
    def f(x):
        return x**4+(-16+8*rs)*x**2+16-8*rs
    def df(x):
        return 4*x**3+2*(-16+8*rs)*x
    roots = [r for r in range(prime) if f(r) % prime == 0]
    assert len(roots) == 4
    den = lcm(*(int(value.q) for value in polynomial.coeffs()))
    terms = [(i, j, int(den*coeff)) for (i, j), coeff in polynomial.terms()]
    for r in roots:
        x = hensel(f, df, r, prime)
        numerator = sum(v*x**i*R**j*S**(2*m-j) for i, j, v in terms)
        assert numerator % prime**m == 0
    return len(roots)


def main():
    for basis, rho in [(((1, 0), (0, 1)), -sqrt2), (((1, 1), (1, 0)), 1-sqrt2)]:
        for m in (2, 4, 6, 8):
            chart = polynomial(m, rho)
            count = sum(actual_lifts(chart, basis, prime) for prime in (31, 97, 127))
            print(f'rho={rho}, m={m}, terms={len(chart.terms())}, lifts checked={count}')


if __name__ == '__main__':
    main()
