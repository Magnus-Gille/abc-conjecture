#!/usr/bin/env python3
"""Check the octic lower cutoff and outward-enclose the cube-free W4 density."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from math import comb, isqrt

F = Fraction
ROOT_GRID = 10**8


def root_upper(value, exponent):
    left, right = 0, ROOT_GRID
    while right - left > 1:
        middle = (left + right) // 2
        if F(middle, ROOT_GRID) ** exponent < value:
            left = middle
        else:
            right = middle
    assert F(right - 1, ROOT_GRID) ** exponent < value <= F(right, ROOT_GRID) ** exponent
    return F(right, ROOT_GRID)


def running_maxima(thresholds):
    return sum(max(thresholds[j:]) for j in range(len(thresholds)))


def lower_cutoff():
    power = 4
    lower, upper = F(197, 200), F(27, 25)
    b_upper = 8 - power * lower
    mass, t = F(33, 50), F(29, 100)
    width = mass / 7
    terms = [comb(8, j) * comb(6, j - 1) * power ** (j - 1) * t**j for j in range(1, 8)]
    h = sum(terms)
    h_a = sum(term * F(8 - j, 8) for j, term in enumerate(terms, start=1))
    h_b = sum(term * F(j, 8) / t for j, term in enumerate(terms, start=1))
    ratios = (
        width**7 * h / (9 * (upper + b_upper * t) / 64) ** 8,
        width**6 * min(h_a, h_b) / ((upper + b_upper * t) / 7) ** 7,
    )
    assert min(ratios) > 1
    u, v = (upper - mass) / 8, (b_upper - mass) / 8
    weighted_degree = power * u + v
    thresholds = [u] + [
        root_upper((u * v) ** j / (weighted_degree ** (j - 1) * bound), j)
        for j in range(2, 9)
        for bound in [v if j < 8 else u + v]
    ]
    total = mass + max(6 * u, running_maxima(thresholds)) + F(8, 10**6)
    assert total < F(984, 1000)
    print("first cell at exponent 0.985:", *(float(ratio) for ratio in ratios), total)


def cube_free_density(limit=10**6):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes((limit - p * p) // p + 1)
    factors = []
    for p in range(3, limit + 1, 2):
        if sieve[p]:
            roots = (
                2 * (p % 8 in (1, 7))
                + 4 * (p % 16 in (1, 15))
                + 8 * (p % 32 in (1, 31))
            )
            if roots:
                factors.append((p**4, roots))
    endpoints = []
    for rounding in (ROUND_FLOOR, ROUND_CEILING):
        with localcontext() as context:
            context.prec = 55
            context.rounding = rounding
            value = Decimal(1)
            for power, roots in factors:
                value = value * (power - roots) / power
            endpoints.append(value)
    with localcontext() as context:
        context.prec = 55
        context.rounding = ROUND_CEILING
        tail = Decimal(14) / (3 * Decimal(limit) ** 3)
        context.rounding = ROUND_FLOOR
        lower = endpoints[0] - tail
    print("cube-free W4 density", lower, endpoints[1])


if __name__ == "__main__":
    lower_cutoff()
    cube_free_density()
