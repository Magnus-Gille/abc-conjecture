"""Reproduce the numeric spot checks in abc_transfer_recent_literature.md with the Python standard library."""

from argparse import ArgumentParser
from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt, lcm


def prime_sieve(limit):
    is_prime = bytearray(b'\x01') * (limit + 1)
    is_prime[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if is_prime[p]:
            begin = p * p
            is_prime[begin::p] = b'\x00' * ((limit - begin) // p + 1)
    return [p for p, keep in enumerate(is_prime) if keep]


def mul_matrix(a, b, mod):
    return ((a[0]*b[0]+a[1]*b[2]) % mod, (a[0]*b[1]+a[1]*b[3]) % mod,
            (a[2]*b[0]+a[3]*b[2]) % mod, (a[2]*b[1]+a[3]*b[3]) % mod)


def lucas_u(m, mod):
    base, result = (2, -9, 1, 0), (1, 0, 0, 1)
    while m:
        if m % 2:
            result = mul_matrix(result, base, mod)
        base = mul_matrix(base, base, mod)
        m //= 2
    return result[2]


def lucas_v(m, mod):
    # Re((1+2 sqrt(-2))^m), independently of the companion-matrix routine.
    a, b, x, y = 1, 2, 1, 0
    while m:
        if m % 2:
            x, y = (x*a-2*y*b) % mod, (x*b+y*a) % mod
        a, b = (a*a-2*b*b) % mod, 2*a*b % mod
        m //= 2
    return 2*x % mod


def truncated_valuation(value, p, depth):
    for e in range(depth):
        if value % p:
            return e
        value //= p
    return depth


def check_wall(primes, depth=3):
    repeated = []
    checked = 0
    for p in primes:
        if p in (2, 3):
            continue
        modulus = p**depth
        chi = 1 if p % 8 in (1, 3) else -1
        direct = truncated_valuation(lucas_u(p-chi, modulus), p, depth)
        trace = (lucas_v(p, modulus)-2*pow(3, p-1, modulus)) % modulus
        indirect = truncated_valuation(trace, p, depth)
        assert direct >= 1 and direct == indirect, p
        if direct >= 2:
            repeated.append((p, direct, trace))
        checked += 1
    return checked, repeated


def mean_tail(primes, bound, threshold=5):
    with localcontext() as ctx:
        ctx.prec = 48
        partial = sum(8*Decimal(p).ln()/(p**threshold*(p-1))
                      for p in primes if p % 32 in (1, 31))
        # Replace primes beyond the cutoff by all integers, then integrate.
        B = Decimal(bound)
        tail = 8*B/(B-1)*(B.ln()/threshold+Decimal(1)/threshold**2)/B**threshold
        return partial, tail


def octic(c):
    u = c * c
    return (((u-32)*u+160)*u-256)*u+128


def check_parity_matrix(limit=4096):
    rows = [0] * (limit + 1)
    columns = 0
    pair_tests = 0
    for p in prime_sieve(limit):
        if p % 32 not in (1, 31):
            continue
        roots = [t for t in range(p) if octic(2*t+1) % p == 0]
        assert len(roots) == 8
        for t in roots:
            other = p-1-t
            if t < other:
                assert octic(2*t+1) % p**2 or octic(2*other+1) % p**2
                pair_tests += 1
        if p**10 <= limit**9:
            continue
        support = 0
        for base in roots:
            for t in range(base, limit+1, p):
                value = abs(octic(2*t+1))
                exponent = 0
                while value % p == 0:
                    value //= p
                    exponent += 1
                if exponent % 2:
                    rows[t] |= 1 << columns
                    support += 1
        assert support >= 4
        columns += 1

    basis = {}
    for value in rows:
        while value:
            pivot = value.bit_length()-1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    assert 8*len(basis) >= columns
    return limit, pair_tests, columns, len(basis)


def check_mersenne():
    moduli = [6, 20, 21, 110]
    period = lcm(*moduli)
    assert pow(2, 110, 121) == 1
    union = sum(any(n % k == 0 for k in moduli) for n in range(period))
    return period, union, Fraction(union, period)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--bound', type=int, default=1000000)
    args = parser.parse_args()
    if args.bound < 3:
        parser.error('the bound must be at least three')
    primes = prime_sieve(args.bound)
    print('primes, Wall matches and repeats (p, min(v,3), trace mod p^3):',
          len(primes), check_wall(primes))
    print('octic log-excess partial sum and analytic tail bound:', *mean_tail(primes, args.bound))
    print('fourth-power candidate mean and analytic tail bound:', *mean_tail(primes, args.bound, 3))
    print('octic limit, complementary root pairs, parity columns and rank:', *check_parity_matrix())
    print('Mersenne period, count and density of four progressions:', *check_mersenne())
