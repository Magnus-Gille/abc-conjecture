"""Exact controls for all three branches of the light-quadratic certificate.

Run with Python 3 and SymPy. Uses only genuine square divisors of the project
octic. The finite controls are not claims about central-band incidences.
"""

from fractions import Fraction

import sympy as sp


X, Y, W = sp.symbols("x y w")
H = X**8 - 32*X**6 + 160*X**4 - 256*X**2 + 128
H_POLY = sp.Poly(H, X, domain=sp.ZZ)
DERIVATIVE = H_POLY.diff()


def hensel_witnesses(prime):
    """Lift each of the eight distinct roots to powers 2, 3 and 4."""
    roots = [r for r in range(prime) if H_POLY.eval(r) % prime == 0]
    assert len(roots) == 8
    for root in roots:
        modulus = prime
        derivative_inverse = pow(int(DERIVATIVE.eval(root)), -1, prime)
        for exponent in range(2, 5):
            coefficient = int(H_POLY.eval(root)) // modulus
            digit = -coefficient * derivative_inverse % prime
            root += digit * modulus
            modulus *= prime
            assert H_POLY.eval(root) % modulus == 0
            c = root if root % 2 else root + modulus
            yield c, exponent


def check_incidence(c, p):
    value = int(H_POLY.eval(c))
    m, remainder = divmod(value, p**2)
    assert m > 0 and remainder == 0
    # In each case the indicated coefficient is linear, so its resultant is
    # also independently available as h evaluated at that linear root.
    equations = (
        (1, 0, X-c-p**2, 2, p),
        (1, X-c+p*(m-1), -H, 1, p),
        (X-c+m, 0, -H, 0, m),
    )
    for a, b, constant, branch, divisor in equations:
        coefficients = [sp.sympify(v) for v in (a, b, constant)]
        values = [int(v.subs(X, c)) for v in coefficients]
        assert values[0]*p**2 + values[1]*p + values[2] == 0
        # Coefficients to the right of this branch must be divisible by h.
        for coefficient in coefficients[branch+1:]:
            assert sp.rem(coefficient, H, X) == 0
        selected = coefficients[branch]
        assert sp.rem(selected, H, X) != 0
        root = -int(selected.subs(X, 0))
        resultant = int(sp.resultant(H, selected, X))
        assert resultant == int(H_POLY.eval(root)) != 0
        assert resultant % divisor == 0
        height = max(map(abs, sp.Poly(selected, X).all_coeffs()))
        assert abs(resultant) <= (8*height)**8  # K_1 = 1+7
    return m


def lowest_weight_after_blowup(curve):
    """Compute y^k coefficient modulo h(x) in G(x+y² w,y)."""
    shifted = sp.Poly(curve.subs(X, X+Y**2*W), Y)
    for k in range(shifted.degree()+1):
        coefficient = sp.rem(shifted.nth(k), H, X)
        if coefficient != 0:
            return k, sp.expand(coefficient)
    raise AssertionError("zero chart")


def main():
    assert sum(Fraction(a, 7**b) for a, b in
               [(32, 2), (160, 4), (256, 6), (128, 8)]) < 1
    assert H_POLY.is_irreducible
    # Sturm counts certify that all eight roots are real and |theta|>1.
    assert H_POLY.count_roots(-7, 7) == 8
    assert H_POLY.count_roots(-1, 1) == 0
    assert H_POLY.eval(0) == 128
    assert H_POLY.eval(1) == H_POLY.eval(-1) == 1
    for degree in (1, 2, 4, 8, 16, 33):
        norm = abs(int(sp.resultant(H, X**degree-1, X)))
        assert norm % 2 == 1 and norm < 2**(7*degree+22)
    print("Sturm, norm, endpoint and six odd-norm degree controls passed.")
    cases = repeated_cofactors = 0
    for p in (31, 97, 127, 193):
        assert sp.isprime(p)
        for c, exponent in hensel_witnesses(p):
            m = check_incidence(c, p)
            cases += 1
            if exponent == 4:
                assert m % p**2 == 0
                repeated_cofactors += 1
    print(f"{cases} octic incidences; {3*cases} resultant branches")
    print(f"{repeated_cofactors} raw-cofactor controls with p² dividing m")
    # CRT over two completely split odd primes tests divisibility by the
    # whole composite base in the first two alternatives, as well as by m.
    r31 = [c % 31**2 for c, e in hensel_witnesses(31) if e == 2]
    r97 = [c % 97**2 for c, e in hensel_witnesses(97) if e == 2]
    composite = 31*97
    inverse = pow(31**2, -1, 97**2)
    for a in r31:
        for b in r97:
            c = a + 31**2 * ((b-a)*inverse % 97**2)
            if c % 2 == 0:
                c += composite**2
            check_incidence(c, composite)
    print("64 CRT composite-base incidences; 192 more resultant cases.")
    # A multiple singular fiber can either disappear after the chart change
    # or contribute a genuine degree-one weighted initial form.
    assert lowest_weight_after_blowup(Y**3-H**2*Y-H**4) == (3, 1)
    assert lowest_weight_after_blowup(Y**3+H*Y-H**2) == (
        3, sp.expand(1+W*sp.diff(H, X)))
    print("Both singular weighted initial forms verified modulo the octic.")
    m = check_incidence(109, 31)
    print(f"Record control: h(109) = 31² × {m}.")


if __name__ == "__main__":
    main()
