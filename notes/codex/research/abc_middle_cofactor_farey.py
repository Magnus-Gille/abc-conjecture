"""Enumerate odd seeds for a specified raw cofactor, with exact integer arithmetic."""

from argparse import ArgumentParser
from fractions import Fraction
from math import gcd, isqrt


def octic(c):
    u = c * c
    return (((u - 32) * u + 160) * u - 256) * u + 128


def farey_neighbor(value, order, direction):
    """Immediate left (-1) or right (+1) neighbor, also above the unit interval."""
    a, b = value.numerator, value.denominator
    if b == 1:
        denominator = order
    else:
        residue = (-direction * pow(a, -1, b)) % b
        denominator = order - (order - residue) % b
    numerator = (a * denominator + direction) // b
    return Fraction(numerator, denominator)


def farey_interval(low, high, order):
    """All reduced fractions of denominator at most order in the closed interval."""
    center = ((low + high) / 2).limit_denominator(order)
    if not low <= center <= high:
        return
    yield center
    for direction in (-1, 1):
        previous = center
        value = farey_neighbor(previous, order, direction)
        while low <= value <= high:
            yield value
            # Consecutive Farey fractions have cross determinant of absolute value 1.
            n = (order + previous.denominator) // value.denominator
            previous, value = value, Fraction(
                n * value.numerator - previous.numerator,
                n * value.denominator - previous.denominator,
            )


def candidates(cofactor, x, p):
    """Return all (c,y) with x<c<=2x odd, p<=y<=2p, h(c)=cofactor*y*y.

    y can be composite. Testing the returned y for primality is a separate step.
    """
    if cofactor < 1 or x < 32 or p < 1:
        raise ValueError("the cofactor and P must be positive, and X must be at least 32")
    order = 2 * p
    precision = order * order
    low = Fraction(isqrt(cofactor * precision**2), precision)
    high = low + Fraction(1, precision) + Fraction(960, x * x * p)
    found = []
    tested = 0
    for candidate in farey_interval(low, high, order):
        tested += 1
        numerator, y = candidate.numerator, candidate.denominator
        if y < p:
            continue
        v = isqrt(numerator + 112)
        if v * v != numerator + 112:
            continue
        c = isqrt(v + 8)
        if c * c == v + 8 and x < c <= 2 * x and c % 2:
            if octic(c) == cofactor * y * y:
                found.append((c, y))
    return sorted(found), tested


def self_test():
    for order in range(1, 46):
        for start in range(11):
            a = Fraction(200 + 17 * start, 71)
            b = a + Fraction(start + 1, 49)
            expected = {
                Fraction(n, d)
                for d in range(1, order + 1)
                for n in range(-(-a.numerator * d // a.denominator),
                               b.numerator * d // b.denominator + 1)
            }
            actual = list(farey_interval(a, b, order))
            assert len(actual) == len(set(actual)) and expected == set(actual)
    assert all(octic(z) % ell for ell in (47, 113) for z in range(ell))
    tests = 0
    for x in (32, 54, 75, 96, 128, 180, 307):
        seeds = list(range(x + 1 + x % 2, 2 * x + 1, 2))
        for c in seeds:
            t = c**4 - 16*c*c - 48
            h = octic(c)
            assert gcd(t, h) == 1 and t*t - h == 1792*c*c + 2176
            for y in (1, 31, 97):
                if h % (y * y):
                    continue
                m, p = h // (y*y), max(1, y - 2)
                expected = []
                for other in seeds:
                    n, rem = divmod(octic(other), m)
                    root = isqrt(n)
                    if rem == 0 and root*root == n and p <= root <= 2*p:
                        expected.append((other, root))
                actual, _ = candidates(m, x, p)
                assert actual == expected
                tests += 1
    x = 10**40
    p = x*x
    m = x**4 + 1
    actual, tested = candidates(m, x, p)
    assert not actual and tested <= 3842
    print(f"495 Farey intervals and {tests} witnessed cofactor cells matched exhaustive checks.")
    print(f"X=10^40, P=X^2, m=X^4+1: {tested} reduced fractions examined, {len(actual)} hits.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("cell", type=int, nargs="*", metavar="INTEGER",
                        help="raw cofactor m, shell parameter X and denominator parameter P")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif len(args.cell) == 3:
        matches, checked = candidates(*args.cell)
        print(f"{checked} reduced fractions examined; {len(matches)} matches")
        for c, y in matches:
            print(c, y)
    else:
        parser.error("supply m X P or --self-test")
