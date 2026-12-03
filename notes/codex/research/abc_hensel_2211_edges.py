"""Finite field certificates and rational determinant bounds for the 2211 edge."""

from fractions import Fraction
from math import comb, factorial
from argparse import ArgumentParser

P = 257


def layer(n, dim=4):
    if dim == 1:
        return [(n,)]
    return [(i,) + tail for i in range(n + 1) for tail in layer(n - i, dim - 1)]


def echelon(rows):
    a = [r[:] for r in rows]
    pivots = []
    for j in range(len(a[0])):
        at = len(pivots)
        k = next((k for k in range(at, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[k], a[at] = a[at], a[k]
        inv = pow(a[at][j], -1, P)
        a[at][j:] = [(x * inv) % P for x in a[at][j:]]
        for k in range(at + 1, len(a)):
            q = a[k][j]
            if q:
                a[k][j:] = [(x - q * y) % P for x, y in zip(a[k][j:], a[at][j:])]
        pivots.append(j)
        if len(pivots) == len(a):
            break
    return a, pivots


def top_basis(d, t, arrangement, weights=(2, 2, 1, 1)):
    columns = [m for j in range(d % 2, d + 1, 2) for m in layer(j)]
    orders = [m for j in range(t) for m in layer(j) if sum(a * b for a, b in zip(m, weights)) < t]
    zeta = next(r for r in range(2, P) if pow(r, 16, P) == P - 1)
    rows = []
    for k in (1, 3, 5, 7):
        point = [2 * pow((pow(zeta, k*j, P) + pow(zeta, -k*j, P)) % P, -1, P) % P for j in arrangement]
        for v in orders:
            row = []
            for m in columns:
                coeff = 1
                for n, b, x in zip(m, v, point):
                    if b > n:
                        coeff = 0
                        break
                    coeff = coeff * comb(n, b) * pow(x, n-b, P) % P
                row.append(coeff)
            rows.append(row)
    reduced, pivots = echelon(rows)
    assert len(pivots) == len(rows)
    top = layer(d)
    basis = []
    for free in set(range(len(columns))) - set(pivots):
        vector = [0] * len(columns)
        vector[free] = 1
        for i in reversed(range(len(pivots))):
            j = pivots[i]
            vector[j] = -sum(x * y for x, y in zip(vector[j+1:], reduced[i][j+1:])) % P
        basis.append(dict(zip(top, vector[-len(top):])))
    return len(rows), len(columns), basis


def restrict_hyperplane(form, coef=(1, 2, 3)):
    result = {}
    for (a, b, c, e), coeff in form.items():
        for v in layer(e, 3):
            factor = factorial(e)
            for i in v:
                factor //= factorial(i)
            for x, i in zip(coef, v):
                factor *= x**i
            m = (a+v[0], b+v[1], c+v[2])
            result[m] = (result.get(m, 0) + coeff * factor) % P
    return result


def macaulay(forms, degree, target, dim):
    columns = {m: j for j, m in enumerate(layer(target, dim))}
    rows = []
    for form in forms:
        for shift in layer(target-degree, dim):
            row = [0] * len(columns)
            for v, coeff in form.items():
                m = tuple(a + b for a, b in zip(v, shift))
                row[columns[m]] = coeff
            rows.append(row)
    return len(echelon(rows)[1])


def exponent_bound(lo, hi, d=5, t=4):
    b = d - t*lo
    deltas = [hi / 5]
    for j, share in zip(range(2, 6), (48, 65, 74, 79)):
        v = Fraction(share, 100) / b
        u = (1 - b*v) / hi
        hill = (6-j) * ((u + d*v)**j - (d*v)**j)
        thousandths = next(k for k in range(1, 1000) if Fraction(k, 1000)**j * hill > 1)
        deltas.append(Fraction(thousandths, 1000))
    return sum(max(deltas[i:]) for i in range(5))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--prime", choices=(97, 193, 257), default=257, type=int)
    P = parser.parse_args().prime
    for arrangement in ((1, 3, 5, 7), (1, 5, 3, 7), (1, 7, 3, 5)):
        r, c, basis = top_basis(5, 4, arrangement)
        assert (r, c, len(basis), macaulay(basis, 5, 8, 4)) == (64, 80, 16, 165)
        r, c, basis = top_basis(6, 5, arrangement)
        coefficients = (1, 2, 4) if (P, arrangement[1]) == (193, 7) else (1, 2, 3)
        restricted = [restrict_hyperplane(f, coefficients) for f in basis]
        assert (r, c, len(basis), macaulay(restricted, 6, 8, 3)) == (120, 130, 10, 45)
        print(f"second={arrangement[1]}: degree 5 rank 165, degree 6 hyperplane rank 45")
    cells = [(Fraction(i, 1000), Fraction(i+1, 1000)) for i in range(1137,1250)]
    worst = max((exponent_bound(lo, hi), lo, hi) for lo, hi in cells)
    print("worst envelope and cell", *worst)
    assert worst[0] < Fraction(999, 1000)

    r, c, basis = top_basis(4, 3, (1, 3, 5, 7), (3, 1, 1, 1))
    assert (r, c, len(basis), macaulay(basis, 4, 9, 4)) == (40, 46, 6, 220)
    cells = [(Fraction(i, 1000), min(Fraction(i+1, 1000), Fraction(4, 3))) for i in range(1222, 1334)]
    worst = max((exponent_bound(lo, hi, d=4, t=3), lo, hi) for lo, hi in cells)
    print("3111 worst envelope and cell", *worst)
    assert worst[0] < Fraction(995, 1000)
