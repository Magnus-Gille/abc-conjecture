"""Finite algebra certificate for an explicit near-square cofactor exclusion."""

from fractions import Fraction
from math import isqrt
import sympy as sp


def main():
    x, t = sp.symbols("x t")
    R = x**4 - 33024*x*x - 3211264*x - 87015424
    A, B, C = -33024, -3211264, -87015424
    H = -B*x**3 + 4*C*x*x - A*B*x + 2*A*C - B*B
    d, v = R*t, R*t*t + H*t

    generators = {i: sp.Poly(v**(i//2)*d**(i%2), t) for i in range(1,5)}
    divisors = {i: sp.Poly(R**((i+1)//2), x) for i in generators}

    def residuals(f):
        """Remainders characterize membership in the triangular integer basis."""
        poly = sp.Poly(f, t)
        out = []
        for i in range(4, 0, -1):
            quot, rem = sp.div(sp.Poly(poly.nth(i), x), divisors[i])
            out.extend(rem.nth(j) for j in range(divisors[i].degree()))
            poly -= generators[i] * quot.as_expr()
        return out

    monomials = [x**j*t**i for i in range(1,5) for j in range(7*i//3+1)]
    matrix = sp.Matrix([residuals(f) for f in monomials]).T
    # A rational kernel vector with denominator cleared has exact integral
    # membership because all leading divisors in the reduction are monic.
    vectors = matrix.nullspace()
    assert matrix.shape == (24,26) and len(vectors) == 2
    forms = []
    for vector in vectors:
        raw = sp.Poly(sum(a*m for a, m in zip(vector, monomials)), x, t)
        poly = raw.clear_denoms(convert=True)[1].primitive()[1]
        assert all(u == 0 for u in residuals(poly.as_expr()))
        forms.append(poly)

    resultant = sp.Poly(sp.resultant(
        forms[0].as_expr()/t, forms[1].as_expr()/t, t), x)
    factors = sp.factor_list(resultant)[1]
    assert sorted((f.degree(), k) for f, k in factors) == [(2,1),(4,8)]
    for f, _ in factors:
        if f.degree() == 4:
            assert f.monic() == sp.Poly(R, x, domain=sp.QQ)
            assert f.is_irreducible
        else:
            disc = int(f.discriminant())
            assert disc < 0 or isqrt(disc)**2 != disc

    # At c >= 2^504 each term is greatest at c=2^504 in this envelope:
    # |ell|^4 <= 2^48, |t| <= 2^19/c^2, |x| <= c^(6/7)/2^37.
    for poly in forms:
        upper = Fraction(0)
        for (i, l), value in poly.terms():
            assert 6*i <= 14*l
            exponent = 48+19*l-37*i + (504//7)*(6*i-14*l)
            upper += abs(int(value))*Fraction(2)**exponent
        assert upper < 1
        print(f"upper bound for an absolute integer readout: {float(upper):.6g}")
    print("Both readouts would vanish; their resultant admits no integer residual.")


if __name__ == "__main__":
    main()
