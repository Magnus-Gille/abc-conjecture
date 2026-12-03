"""Exact small checks accompanying abc_central_prime_generator_slices.md."""

from fractions import Fraction
from math import comb
from random import Random
import sympy as sp


def generic_intersection(n):
    """Eliminate z between two hyperplanes on one split-coordinate sample."""
    t = sp.symbols("t")
    nodes = list(range(n))
    alpha = [3 * i**3 + 2 * i + 1 for i in nodes]
    fixed = sp.Poly(sp.prod((t - a) ** 2 for a in nodes), t)
    factors = [fixed.exquo(sp.Poly((t - a) ** 2, t)) for a in nodes]
    rng = Random(n)

    def linear_form():
        coefficients = [rng.randrange(1, 200) for _ in nodes]
        a = sum(k * f for k, f in zip(coefficients, factors))
        b = sum(k * v * f for k, v, f in zip(coefficients, alpha, factors))
        return a, b

    a, b = linear_form()
    c, d = linear_form()
    moving = (a * d - b * c).exquo(fixed)
    assert moving.degree() == 2 * n - 4
    assert moving.gcd(fixed).degree() == 0
    assert moving.gcd(moving.diff()).degree() == 0
    print(f"n={n}: eliminated degree {(a*d-b*c).degree()}, distinct moving roots {moving.degree()}")


def weight_statistics(limit, step_i, step_j):
    """Count i,j>=0 below an integer weight limit, and sum their weights."""
    count = total = 0
    for j in range(limit // step_j + 1):
        weight_j = j * step_j
        width = (limit - weight_j) // step_i + 1
        count += width
        total += width * weight_j + step_i * width * (width - 1) // 2
    return count, total


def certificate(n, degree, tau):
    surface_degree = 2 * (n - 2)
    mu = comb(degree + 3, 3) - comb(degree + 3 - surface_degree, 3)
    step_i, step_j = tau.numerator, 4 * tau.denominator
    left, right = 0, 1
    while weight_statistics(right, step_i, step_j)[0] < mu:
        right *= 2
    while right - left > 1:
        mid = (right + left) // 2
        if weight_statistics(mid, step_i, step_j)[0] < mu:
            left = mid
        else:
            right = mid
    count, total = weight_statistics(left, step_i, step_j)
    first_weights = Fraction(total + (mu - count) * right, tau.denominator)
    surplus = first_weights - 2 * degree * mu
    assert surplus > 0
    print(f"n={n}: tau={tau}, d={degree}, mu={mu}, S-2*d*mu={surplus}")


if __name__ == "__main__":
    for n, tau in ((4, Fraction(113, 200)), (8, Fraction(19, 100))):
        generic_intersection(n)
        certificate(n, 10000, tau)
