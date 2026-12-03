#!/usr/bin/env python3
"""Exact finite checks of cyclotomic atom compression and layer content."""

from functools import cache
from itertools import combinations
from math import gcd, prod

from sympy import Poly, cyclotomic_poly, divisors, factorint


@cache
def cyclotomic_coefficients(index):
    polynomial = Poly(cyclotomic_poly(index))
    return tuple(int(polynomial.nth(i)) for i in range(polynomial.degree() + 1))


def lucas(index, difference, total):
    previous, current = 0, 1
    for _ in range(index):
        previous, current = current, 2 * difference * current - total**2 * previous
    return previous


def atom(index, a, b):
    coefficients = cyclotomic_coefficients(index)
    half_degree = (len(coefficients) - 1) // 2
    total, difference = a + b, b - a
    powers = [2, 2 * difference]
    for _ in range(2, half_degree + 1):
        powers.append(2 * difference * powers[-1] - total**2 * powers[-2])
    return sum(
        coefficients[i] * total**i * powers[half_degree - i]
        for i in range(half_degree)
    ) + coefficients[half_degree] * total**half_degree


def transfer(order, a, b):
    total, difference = a + b, b - a
    previous, current = 1, difference
    for _ in range(1, order):
        previous, current = current, 2 * difference * current - total**2 * previous
    new_total = total**order
    return (new_total - current) // 2, (new_total + current) // 2


def admissible(d, a, b):
    return gcd(a, b) == 1 and (a + b) % 2 == 1 and all(
        a % p == 0 and lucas(p, b - a, a + b) % (p * p) != 0
        for p in factorint(d)
        if p > 2
    )


def strip_degree_primes(value, degree):
    for p in factorint(2 * degree):
        while value % p == 0:
            value //= p
    return value


def main():
    checks = 0
    layers = 0
    degrees = (2, 3, 4, 5, 6, 8, 9, 10, 12, 15)
    for degree in degrees:
        # This gives v_3(U_3)=1 when 3 divides degree.
        base = 2 * prod(p for p in factorint(degree) if p > 2)
        if degree % 3 == 0:
            base *= 3
        for a, b in ((base, 1), (2 * base, 1), (base, 11)):
            assert admissible(degree, a, b)
            for depth in range(3):
                indices = [
                    k for k in divisors(2 * degree ** (depth + 1))
                    if (2 * degree**depth) % k
                ]
                atom_values = []
                stripped_values = []
                for index in indices:
                    primes = tuple(factorint(index))
                    core = 4 if primes == (2,) else prod(primes)
                    power = index // core
                    value = atom(index, a, b)
                    assert value == atom(core, *transfer(power, a, b))
                    assert value != 0
                    atom_values.append(value)
                    stripped_values.append(strip_degree_primes(abs(value), degree))
                    checks += 1
                expected = lucas(degree ** (depth + 1), b - a, a + b)
                previous = lucas(degree**depth, b - a, a + b)
                assert previous * prod(atom_values) == expected
                assert prod(stripped_values) * degree == abs(prod(atom_values))
                assert all(gcd(x, y) == 1 for x, y in combinations(stripped_values, 2))
                layers += 1
    print(f"{checks} signed atom identities and {layers} normalized coprime layers verified")


if __name__ == "__main__":
    main()
