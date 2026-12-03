"""Reproduce the double-interpolation identities and prime-square lift checks.

Run with Python 3 and SymPy. All polynomial and residue arithmetic is exact.
"""

from math import gcd

from sympy import Poly, QQ, isprime, symbols

x = symbols("x")


def polynomial(expr):
    return Poly(expr, x, domain=QQ)


h = polynomial(x**8 - 32*x**6 + 160*x**4 - 256*x**2 + 128)
one, zero = polynomial(1), polynomial(0)


def degree(row):
    return max(entry.degree() for entry in row)


def leading(row):
    return tuple(entry.nth(degree(row)) for entry in row)


def determinant(first, second):
    return first[0]*second[1] - first[1]*second[0]


def reduce_rows(first, second):
    while True:
        if degree(first) > degree(second):
            first, second = second, first
        u, v = leading(first), leading(second)
        if u[0]*v[1] != u[1]*v[0]:
            return first, second
        j = next(i for i, value in enumerate(u) if value)
        scale = polynomial(v[j]/u[j]*x**(degree(second)-degree(first)))
        second = tuple(t - scale*s for s, t in zip(first, second))


def interpolation(node, target):
    """Given theta=target at the nodes, enforce zero derivative there."""
    correction = (target.diff()*node.diff().invert(node)).rem(node)
    return (target - node*correction).rem(node**2)


def evaluate_mod(poly, a, b, row_degree, modulus):
    total = 0
    for (i,), coeff in poly.terms():
        num, den = map(int, coeff.as_numer_denom())
        assert gcd(den, modulus) == 1
        total += num*pow(den, -1, modulus)*pow(a, i, modulus)*pow(b, row_degree-i, modulus)
    return total % modulus


def main():
    for d in (1, 2, 3, 5):
        node = h.compose(polynomial(x**d))
        target = polynomial(x**d)
        s = interpolation(node, target)
        assert s.rem(node) == target
        assert s.diff().rem(node).is_zero
        basis = reduce_rows((node**2, zero), (s, one))
        assert tuple(degree(row) for row in basis) == (8*d, 8*d)
        assert determinant(*basis).monic() == node**2
        for g, k in basis:
            assert (g-s*k).rem(node**2).is_zero
        print(f"degree {d}: row degrees {tuple(degree(row) for row in basis)}, det degree {determinant(*basis).degree()}")

    # w=theta and a/b represents the line of generators a-b*theta.
    # Here N(a-b*theta)=p; the same interpolation rows work for all a,b.
    s = interpolation(h, polynomial(x))
    basis = reduce_rows((h**2, zero), (s, one))
    checked = 0
    for b in range(1, 9):
        for a in range(7*b, 16*b+1):
            if gcd(a, b) != 1:
                continue
            p = sum(int(k)*a**i*b**(8-i) for (i,), k in h.terms())
            if not isprime(p):
                continue
            modulus = p*p
            first_root = a*pow(b, -1, p) % p
            assert h.eval(first_root) % p == 0
            c = int((first_root-p*(h.eval(first_root)//p)*pow(int(h.diff().eval(first_root)), -1, p)) % modulus)
            assert h.eval(c) % modulus == 0
            for row in basis:
                g, k = (evaluate_mod(f, a, b, degree(row), modulus) for f in row)
                assert (g-c*k) % modulus == 0
            checked += 1
    assert checked > 10
    print(f"actual prime-square Hensel lifts verified on {checked} coprime parameters")


if __name__ == "__main__":
    main()
