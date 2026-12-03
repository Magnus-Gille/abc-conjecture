"""Directed bounds on the exact limiting W3 tail for the consecutive starts.

Uses the external-product enclosure independently reproduced by the adjacent
abc_consecutive_deeper_check.py. This program sums the individual masses
below each cutoff. No finite seed census or asymptotic approximation is used.
"""
from argparse import ArgumentParser
from array import array
from fractions import Fraction
from math import isqrt


D_LOW = Fraction("0.920842937590626824108579688")
D_HIGH = Fraction("0.920842937590626824108582414")
SCALE = 10**45


def least_primes(limit):
    primes = array("I", [0]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if primes[p] == 0:
            for n in range(p * p, limit + 1, p):
                if primes[n] == 0:
                    primes[n] = p
    return primes


def roots(p):
    return 2 * (p % 8 in (1, 7)) + 4 * (p % 16 in (1, 15))


def decimal_bound(r, digits, *, upward=False):
    scaled, rem = divmod(r.numerator * 10**digits, r.denominator)
    scaled += bool(rem) and upward
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def tail_table(cutoffs):
    top = max(cutoffs)
    spf = least_primes(top)
    masses = [0] * top
    masses[1] = SCALE
    lower_sum = 0
    number_of_terms = 0
    # Each mass divided by D is multiplicative. A recurrence step multiplies
    # by at most 1/2, so the floor error is <2 integer units per positive term.
    for n in range(1, top):
        if n > 1:
            p = spf[n] or n
            parent = n // p
            if parent % p == 0:
                masses[n] = masses[parent] // p
            else:
                r = roots(p)
                masses[n] = masses[parent] * r * (p - 1) // (p * (p*p - r))
        lower_sum += masses[n]
        # Count all terms in the error, including any rounded down to zero.
        number_of_terms += 1
        if n + 1 in cutoffs:
            lo = max(Fraction(0), 1 - D_HIGH * (lower_sum + 2 * number_of_terms) / SCALE)
            hi = min(Fraction(1), 1 - D_LOW * lower_sum / SCALE)
            print(n + 1, decimal_bound(lo, 22), decimal_bound(hi, 22, upward=True))


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("cutoffs", type=int, nargs="*", default=[10, 100, 1000, 10000, 100000, 1000000])
    args = cli.parse_args()
    if min(args.cutoffs) < 2:
        cli.error("cutoffs must be at least two")
    tail_table(set(args.cutoffs))
