"""Exact checks for the Wronskian note and double pencil interpolation."""

from math import gcd
import sympy as sp

x, t = sp.symbols("x t")
octic = sp.Poly(x**8 - 32*x**6 + 160*x**4 - 256*x**2 + 128, x, domain=sp.QQ)


def mod_h(expression):
    return sp.rem(sp.Poly(expression, x, domain=sp.QQ), octic).as_expr()


def rational_interpolant(lam, target, degree):
    powers = [sp.Integer(1)]
    for _ in range(degree):
        powers.append(mod_h(powers[-1] * lam))
    columns = powers + [mod_h(-target * a) for a in powers]
    matrix = sp.Matrix(8, len(columns), lambda i, j: columns[j].coeff(x, i))
    ker = matrix.nullspace()
    if not ker:
        return None
    vec = ker[0]
    lhs = sum(vec[i]*t**i for i in range(degree + 1))
    rhs = sum(vec[i+degree+1]*t**i for i in range(degree + 1))
    lhs, rhs = sp.fraction(sp.cancel(lhs / rhs))
    assert mod_h((lhs.subs(t, lam) - target * rhs.subs(t, lam)).expand()) == 0
    assert mod_h(rhs.subs(t, lam).expand()) != 0
    return lhs, rhs


def check_pencil():
    lam = x**5 + x**3 + x**2 + x + 1
    f = sp.Poly(sp.resultant(octic.as_expr(), t-lam, x), t)
    assert f.degree() == 8 and f.is_irreducible
    assert rational_interpolant(lam, x, 3) is None
    p, q = rational_interpolant(lam, x, 4)
    slope = mod_h((p.diff(t).subs(t, lam) - x*q.diff(t).subs(t, lam)).expand())
    fprime = mod_h(f.diff().as_expr().subs(t, lam).expand())
    assert slope != 0
    inverse = sp.invert(sp.Poly(fprime, x, domain=sp.QQ), octic).as_expr()
    eta = mod_h(-slope * inverse)
    num, den = rational_interpolant(lam, eta, 4)
    assert mod_h((slope*den.subs(t, lam) + fprime*num.subs(t, lam)).expand()) == 0
    print("actual octic pencil: primitive lambda; degree <=3 impossible; first and second degree-4 identities exact")


def check_ramified_points():
    # This separate toy has a quadratic h, and tests the projective rather than affine derivative.
    a, b = sp.symbols("a b")
    u = a*a + a*b + b*b
    v = a*a - 2*b*b
    w = sp.expand(u.diff(a)*v.diff(b) - u.diff(b)*v.diff(a))
    pnum = a*a + 6*a*b + 2*b*b
    assert sp.expand(w + 2*pnum) == 0
    assert sp.expand(8*u**2 - 4*u*v - 3*v**2 - pnum**2) == 0
    for at in ({a:3, b:2}, {a:17, b:12}):
        c = (u/v).subs(at)
        prime = (pnum/v).subs(at)
        assert sp.isprime(prime) and (8*c*c - 4*c - 3) % prime**2 == 0
        assert w.subs(at) % prime == 0
        print(f"quadratic test: c={c}, prime={prime}, W={w.subs(at)}, h(c)=p^2")


def check_nonlinear_generator_curve():
    # Primitive vectors on an actual conic of generator directions in the octic.
    generator = t*t + t*x + x*x + x
    norm = sp.Poly(sp.resultant(octic.as_expr(), generator, x), t)
    assert norm.degree() == 16 and norm.is_irreducible
    value = sp.lambdify(x, octic.as_expr(), "math")
    derivative = sp.lambdify(x, octic.diff().as_expr(), "math")
    primes = central = 0
    for a in range(1, 21):
        for b in range(1, 21):
            if gcd(a, b) != 1:
                continue
            prime = abs(sum(int(k)*a**i*b**(16-i) for (i,), k in norm.terms()))
            if prime < 100 or not sp.isprime(prime):
                continue
            reduced_h = sp.Poly(octic.as_expr(), x, modulus=prime)
            reduced_gen = sp.Poly(a*a + a*b*x + b*b*(x*x + x), x, modulus=prime)
            oriented = reduced_h.gcd(reduced_gen).monic()
            assert oriented.degree() == 1
            root = -int(oriented.TC()) % prime
            digit = -(value(root) // prime) * pow(derivative(root), -1, prime)
            lifted = (root + digit*prime) % prime**2
            assert value(lifted) % prime**2 == 0
            primes += 1
            central += int(prime <= 4*lifted**2 and lifted**2 <= 4*prime)
    assert (primes, central) == (23, 0)
    print(f"octic rational conic: {primes} oriented prime norms >=100; {central} lifts in sqrt(p)/2 <= c <= 2 sqrt(p)")


if __name__ == "__main__":
    check_pencil()
    check_ramified_points()
    check_nonlinear_generator_curve()
