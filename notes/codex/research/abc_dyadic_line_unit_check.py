"""Enumerate the rational abc identities on the consecutive-seed octic support.

Enumerates homogeneous, coprime monomials in seven irreducible forms. Integer
evaluations at 17 distinct points prove polynomial dependence up to degree 16.
"""
from functools import lru_cache
from itertools import product
from math import gcd, prod


DEGREES = (1, 1, 1, 1, 2, 4, 8)
FULL = (1 << len(DEGREES)) - 1
OCTIC = 1 << (len(DEGREES) - 1)
NAMES = ("X", "Z", "X-Z", "X+Z", "G1", "G2", "G3")


def basis(x):
    quadratic = x*x - 2
    quartic = 2*quadratic**2 - x**4
    return (x, 1, x-1, x+1, quadratic, quartic, 2*quartic**2 - x**8)


EVALUATIONS = tuple(basis(x) for x in range(2, 19))


def exponents(mask, degree, i=0):
    if i == len(DEGREES):
        if degree == 0:
            yield ()
        return
    weight = DEGREES[i]
    permitted = range(1, degree // weight + 1) if mask & (1 << i) else (0,)
    for power in permitted:
        for rest in exponents(mask, degree-power*weight, i+1):
            yield (power,) + rest


@lru_cache(maxsize=None)
def forms(mask, degree):
    return [(e, tuple(prod(x**k for x, k in zip(row, e)) for row in EVALUATIONS))
            for e in exponents(mask, degree)]


def nonempty_submasks(mask):
    subset = mask
    while subset:
        yield subset
        subset = (subset-1) & mask


def partitions(degree):
    # The octic lies in the first fibre. Interchanging the other two is redundant.
    for first in range(OCTIC, FULL):
        for second in nonempty_submasks(FULL ^ first):
            for third in nonempty_submasks(FULL ^ (first | second)):
                if second >= third:
                    continue
                support = first | second | third
                points = sum(w for i, w in enumerate(DEGREES) if support & (1 << i))
                if points >= degree + 2:  # necessary by Riemann–Hurwitz
                    yield first, second, third


def relation(first, second, third):
    for i in range(1, len(first)):
        c = first[0]*second[i] - second[0]*first[i]
        if c:
            a = second[0]*third[i] - third[0]*second[i]
            b = third[0]*first[i] - first[0]*third[i]
            if a*b and all(a*x+b*y+c*z == 0 for x, y, z in zip(first, second, third)):
                scale = gcd(a, gcd(b, c)) * (1 if a > 0 else -1)
                return a // scale, b // scale, c // scale
            return None
    raise AssertionError("disjoint nonempty supports would be proportional")


def format_term(coefficient, powers):
    factors = [f"({name})^{k}" for name, k in zip(NAMES, powers) if k]
    return " ".join((f"{coefficient:+d}", *factors))


def main():
    total = 0
    for degree in range(8, 17):
        tested = 0
        solutions = []
        for masks in partitions(degree):
            choices = (forms(mask, degree) for mask in masks)
            for triple in product(*choices):
                tested += 1
                coeff = relation(*(row[1] for row in triple))
                if coeff:
                    solutions.append(" ".join(format_term(v, row[0])
                                              for v, row in zip(coeff, triple)))
        expected = 3 if degree == 8 else 2 if degree == 16 else 0
        assert len(solutions) == expected
        print(f"degree {degree:2d}   tested {tested:5d}   identities {len(solutions)}")
        for text in solutions:
            print("  ", text, "= 0")
        total += tested
    print(f"tested {total} triples of forms")


def next_layer_full_support():
    """Check all full-support degree-32 charts at the following layer."""
    weights = (*DEGREES, 16)
    full_mask = (1 << len(weights)) - 1
    modulus = 1_000_000_007

    def extended_basis(x):
        row = basis(x)
        return (*row, 2*row[-1]**2 - x**16)

    def powers(mask, degree, i=0):
        if i == len(weights):
            if degree == 0:
                yield ()
            return
        w = weights[i]
        permitted = range(1, degree // w + 1) if mask & (1 << i) else (0,)
        for k in permitted:
            for tail in powers(mask, degree - k*w, i+1):
                yield (k,) + tail

    @lru_cache(maxsize=None)
    def candidates(mask):
        samples = [extended_basis(x) for x in (2, 3, 5)]
        return [(e, tuple(prod(pow(x, k, modulus) for x, k in zip(row, e)) % modulus
                          for row in samples)) for e in powers(mask, 32)]

    @lru_cache(maxsize=None)
    def exact(e):
        return tuple(prod(x**k for x, k in zip(extended_basis(z), e)) for z in range(2, 35))

    tested = found = 0
    for first in range(1 << (len(weights)-1), full_mask):
        rest = full_mask ^ first
        for second in nonempty_submasks(rest):
            third = rest ^ second
            if second >= third:
                continue
            for (ea, a), (eb, b), (ec, c) in product(
                    candidates(first), candidates(second), candidates(third)):
                tested += 1
                determinant = (a[0]*(b[1]*c[2]-b[2]*c[1])
                               - a[1]*(b[0]*c[2]-b[2]*c[0])
                               + a[2]*(b[0]*c[1]-b[1]*c[0]))
                if determinant % modulus == 0 and relation(exact(ea), exact(eb), exact(ec)):
                    found += 1
                    print(ea, eb, ec)
    assert (tested, found) == (3_160_258, 2)
    print(f"next layer, full support: tested {tested} triples and found {found} identities")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--next-full", action="store_true",
                        help="also check degree 32 at the next layer with full support")
    options = parser.parse_args()
    main()
    if options.next_full:
        next_layer_full_support()
