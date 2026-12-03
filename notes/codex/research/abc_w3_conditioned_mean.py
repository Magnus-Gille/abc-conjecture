"""Certified increase in mean log W3 when conditioning on later survival.

Uses the rational interval primitives from abc_w3_log_moments.py. The depth
infinity entry conditions on no later failure in the full profinite model.
"""

import argparse
from fractions import Fraction

from abc_w3_log_moments import (
    ONE, ZERO, add, decimal_string, integral_log_power, log_integer, mul, neg, primes_through,
    rational, scale,
)


def interval_for_progression(first, step):
    logarithm = log_integer(first)
    integral = integral_log_power(4, 1, first, logarithm)
    return add(scale(logarithm, 1, first**4), scale(integral, 1, step))


def infinite_prime_bound(cutoff):
    """Upper bound sum_{p>cutoff} r_infinity(p) log(p)/p^4."""
    q = 8
    estimate = ZERO
    while q <= cutoff+1:
        for shift in (-1,1):
            multiplier = max(1,(cutoff-shift)//q+1)
            first = q*multiplier+shift
            assert first > cutoff
            estimate = add(estimate, scale(interval_for_progression(first,q), q//4))
        q *= 2
    k = q.bit_length()-1
    ratio = Fraction(1,8)
    slope = Fraction(14,15)
    high = Fraction(8,q**3)*((slope*(k+1)+1)/(1-ratio) + slope*ratio/(1-ratio)**2)
    return add(estimate,rational(ONE,high))[1]


def conditioned_shift(cutoff, depths):
    shifts = [ZERO]*len(depths)
    for p in primes_through(cutoff):
        if p == 2 or p%32 not in (1,31):
            continue
        # All eligible later primes are also eligible at both old layers.
        nearest = p-1 if p%4 == 1 else p+1
        valuation = (nearest & -nearest).bit_length()-1
        lp = log_integer(p)
        for i,depth in enumerate(depths):
            maximum = valuation-1 if depth is None else min(valuation-1,depth)
            extra = 2**maximum-8
            if extra:
                coeff = Fraction(6*extra,p*(p-1)*(p*p-extra))
                shifts[i] = add(shifts[i],rational(lp,coeff))
    infinity = 18*infinite_prime_bound(cutoff)
    for depth,(lo,hi) in zip(depths,shifts,strict=True):
        tail = infinity
        if depth is not None:
            integral = integral_log_power(4,1,cutoff,log_integer(cutoff))
            tail = min(tail,scale(integral,18*(2**depth-8))[1])
        yield depth,lo,hi+tail


def old_layer_covariance(cutoff):
    magnitude = ZERO
    for p in primes_through(cutoff):
        if p%16 in (1,15):
            logarithm = log_integer(p)
            term = scale(mul(logarithm,logarithm),8,p*p*(p-1)**2)
            magnitude = add(magnitude,term)
    tail = scale(integral_log_power(4,2,cutoff,log_integer(cutoff)),32)[1]
    return neg((magnitude[0],magnitude[1]+tail))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prime-limit',type=int,default=1000000)
    args = parser.parse_args()
    if args.prime_limit < 16:
        parser.error('require prime limit >=16')
    for depth,lo,hi in conditioned_shift(args.prime_limit,(4,5,None)):
        label = 'infinity' if depth is None else str(depth)
        print(f'depth {label}: [{decimal_string(lo,20)}, {decimal_string(hi,20,True)}]')
    lo,hi = old_layer_covariance(args.prime_limit)
    print(f'quadratic/quartic covariance: [{decimal_string(lo,20)}, {decimal_string(hi,20,True)}]')


if __name__ == '__main__':
    main()
