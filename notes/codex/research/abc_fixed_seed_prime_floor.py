"""Finite progression certificate for least prime factors of the (1,8,9) layers."""
import argparse
from math import gcd, isqrt

def primes(bound):
    sieve = bytearray([1]) * (bound + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound-p*p)//p + 1)
    return [p for p in range(bound+1) if sieve[p]]

def divisors(n):
    small = [d for d in range(1, isqrt(n)+1) if n%d == 0]
    return sorted(set(small) | {n//d for d in small})

def main(period, prime_bound, ceiling):
    if period % 2:
        raise ValueError("use an even period")
    full = (1 << period)-1
    even = full // 3
    odd = full ^ even
    heights = [(h, sign) for h in range(2,ceiling)
               for sign in (-1,1) if h%6 in (0,1,5)]
    # For even h we require 6|h. For odd h we require h=(-1)^k sign mod 3.
    possible = {(h,s): (full if h%2 == 0 else even if (h-s)%3 == 0 else odd)
                for h,s in heights}
    periods = divisors(period)
    masks = {}
    used = 0
    for p in primes(prime_bound):
        if p == 2 or pow(2,period,p) != 1:
            continue
        common = gcd(p-1,period)
        order = next(d for d in periods if common%d == 0 and pow(2,d,p) == 1)
        if order not in masks:
            masks[order] = full // ((1<<order)-1)
        wanted = {(-s*pow(h,-1,p))%p for h,s in heights if h%p}
        residues = {}
        x = 1
        for r in range(order):
            if x in wanted:
                residues[x] = r
            x = 2*x % p
        assert x == 1
        if not residues:
            continue
        used += 1
        for h,s in heights:
            if h%p:
                r = residues.get((-s*pow(h,-1,p))%p)
                if r is not None:
                    possible[h,s] &= full ^ (masks[order]<<r)
    print("period",period,"prime cutoff",prime_bound,"primes used",used)
    candidates = 0
    for h in range(2,ceiling+1):
        if h in {5,6,7,10,16,24,32,64,ceiling}:
            good = period-candidates.bit_count()
            print("floor",h,"good residues",good,"/",period,"density >=",good/period)
        candidates |= possible.get((h,1),0) | possible.get((h,-1),0)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--period", type=int, default=720720)
    parser.add_argument("--prime-bound", type=int, default=50000)
    parser.add_argument("--ceiling", type=int, default=64)
    args = parser.parse_args()
    main(args.period, args.prime_bound,args.ceiling)
