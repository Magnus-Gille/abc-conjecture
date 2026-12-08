#!/usr/bin/env python3
"""Exact audit of Pell indices and side-specific prime orders for neighbors."""
from collections import Counter
from functools import cache
from math import isqrt, prod


LIMIT = 50_000
TRIAL_LIMIT = 2_000_000


def smallest_factor_table(limit):
    table = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if table[p] == p:
            for multiple in range(p * p, limit + 1, p):
                if table[multiple] == multiple:
                    table[multiple] = p
    return table


SMALLEST = smallest_factor_table(LIMIT + 1)


@cache
def factor(n):
    original = n
    powers = Counter()
    if n < len(SMALLEST):
        while n > 1:
            p = SMALLEST[n]
            powers[p] += 1
            n //= p
    else:
        candidate = 2
        while candidate * candidate <= n:
            if candidate > TRIAL_LIMIT:
                raise ArithmeticError(f"uncertified factorization of {original}: residual {n}")
            while n % candidate == 0:
                powers[candidate] += 1
                n //= candidate
            candidate = 3 if candidate == 2 else candidate + 2
        if n > 1:
            powers[n] += 1
    assert prod(p**v for p, v in powers.items()) == original
    return powers


def squarefree_kernel(powers):
    return prod(p for p, v in powers.items() if v % 2)


@cache
def fundamental(d):
    root = isqrt(d)
    assert root * root < d
    m, denominator, a = 0, 1, root
    x_prev, x = 0, 1
    y_prev, y = 1, 0
    while True:
        x_prev, x = x, a * x + x_prev
        y_prev, y = y, a * y + y_prev
        if x * x - d * y * y == 1:
            return x, y
        m = a * denominator - m
        denominator = (d - m * m) // denominator
        a = (root + m) // denominator


def pell_mul(first, second, d, modulus=None):
    x1, y1 = first
    x2, y2 = second
    x = x1 * x2 + d * y1 * y2
    y = x1 * y2 + x2 * y1
    return (x, y) if modulus is None else (x % modulus, y % modulus)


def pell_pow(base, exponent, d, modulus=None):
    product = (1, 0)
    while exponent:
        if exponent & 1:
            product = pell_mul(product, base, d, modulus)
        base = pell_mul(base, base, d, modulus)
        exponent >>= 1
    return product


def exact_order(unit, d, q, m):
    return (pell_pow(unit, m, d, q) == (1, 0)
            and all(pell_pow(unit, m // p, d, q) != (1, 0) for p in factor(m)))


def divisors(n):
    return sorted({value for k in range(1, isqrt(n) + 1) if n % k == 0
                   for value in (k, n // k)})


def index_of(b, d, unit):
    n, pell = 1, unit
    target_x = 2 * b + 1
    while pell[0] < target_x:
        n += 1
        pell = pell_mul(pell, unit, d)
    assert pell[0] == target_x, (b, d, unit, n, pell)
    root = isqrt(b * (b + 1) // d)
    assert root * root * d == b * (b + 1)
    assert pell == (target_x, 2 * root)
    return n


def check(b):
    minus, plus = factor(b), factor(b + 1)
    assert minus.keys().isdisjoint(plus.keys())
    cores = squarefree_kernel(minus), squarefree_kernel(plus)
    d = prod(cores)
    unit = fundamental(d)
    n = index_of(b, d, unit)
    prime_by_order = {}
    six_missing = False
    for m in divisors(2 * n):
        if m < 5:
            continue
        side = minus if n % m == 0 else plus
        candidates = tuple(q for q in side if (2 * d) % q
                           and exact_order(unit, d, q, m))
        if m == 6:
            six = 2 * unit[0] - 1
            while six % 3 == 0:
                six //= 3
            six_missing = not candidates
            assert six_missing == (six == 1), (b, d, unit, n, candidates)
            continue
        assert candidates, (b, d, unit, n, m, side)
        q = min(candidates)
        symbol = 1 if pow(d, (q - 1) // 2, q) == 1 else -1
        assert (q - symbol) % m == 0
        assert q >= (2 * m - 1 if m % 2 else m - 1)
        assert side[q] % 2 == 0
        assert q not in prime_by_order.values()
        prime_by_order[m] = q
    for i, side in enumerate((minus, plus)):
        orders = [m for m in prime_by_order if (n % m != 0) == bool(i)]
        radical = prod(side)
        assert radical % (cores[i] * prod(prime_by_order[m] for m in orders)) == 0
        assert radical >= cores[i] * prod(m - 1 for m in orders)
    radical = prod(minus) * prod(plus)
    assert radical % (d * prod(prime_by_order.values())) == 0
    assert radical >= d * prod(m - 1 for m in prime_by_order)
    assert n <= max(6, max(minus, default=1) + 1)
    assert 2 * n <= max(6, max(plus) + 1)
    if n % 2 == 0:
        assert b + 1 == pell_pow(unit, n // 2, d)[0] ** 2
    all_odd = all(v % 2 for powers in (minus, plus) for v in powers.values())
    if all_odd:
        assert n == 1, (b, d, unit, n, minus, plus)
    return n, d, unit, prime_by_order, six_missing, all_odd


def main():
    indices, order_witnesses = Counter(), Counter()
    exceptions = []
    odd_count = 0
    for b in range(1, LIMIT + 1):
        n, d, unit, witnessed, six_missing, all_odd = check(b)
        indices[n] += 1
        order_witnesses.update(witnessed.keys())
        odd_count += all_odd
        if six_missing:
            exceptions.append((b, d, unit, n))
    print(f"neighbors checked: {LIMIT}")
    print(f"index histogram: {dict(sorted(indices.items()))}")
    print(f"prime-order witnesses: {order_witnesses.total()}, {dict(sorted(order_witnesses.items()))}")
    print(f"odd valuations throughout: {odd_count}, all at index one")
    print(f"order-six failures: {len(exceptions)}, {exceptions}")
    for d, n in ((2, 12), (2, 15), (2, 18), (2, 20), (2, 24), (2, 30), (3, 12), (5, 12), (6, 15)):
        x, y = pell_pow(fundamental(d), n, d)
        assert x % 2 == 1 and y % 2 == 0
        b = (x - 1) // 2
        actual_n, actual_d, unit, witnessed, six_missing, all_odd = check(b)
        assert (actual_n, actual_d) == (n, d)
        print(f"selected D={d}, n={n}, b={b}: {witnessed}, lacks order six: {six_missing}")
    assert exceptions[0] == (242, 6, (5, 2), 3)
    print(f"first order-six failure factorization: {dict(factor(242))}, {dict(factor(243))}")


if __name__ == "__main__":
    main()
