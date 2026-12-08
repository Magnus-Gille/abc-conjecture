"""Optimize the weighted prime cover and compare all exponents with exact fractions."""
from fractions import Fraction as Q
import argparse
import json
from math import isqrt
from pathlib import Path

cmd = argparse.ArgumentParser(description=__doc__)
cmd.add_argument("envelope", type=Path)
cmd.add_argument("lambda_values", nargs="*", default=["0", ".1", ".25", ".5", ".65", ".7", ".75", ".8", ".85", ".9", ".95", ".99", "1"])
args = cmd.parse_args()
hull = [tuple(map(Q, part)) for part in json.loads(args.envelope.read_text())]


def nth_prime(rank):
    primes = []
    for n in range(2, 10**9):
        if all(n % p for p in primes if p <= isqrt(n)):
            primes.append(n)
            if len(primes) == rank:
                return n
    raise OverflowError("comparison limit exceeded")


def primes_at_most(end):
    composite = bytearray(end+1)
    for n in range(2, end+1):
        if not composite[n]:
            yield n
            if n <= isqrt(end):
                composite[n*n:end+1:n] = b'\1' * ((end-n*n)//n+1)


def prime_bound(k, budget, primes):
    weight = sum(max(0, k+1-p) for p in primes if p <= k)
    return (3+(4*weight-1)*budget)/(k+6*weight)


def best_prime_cover(budget):
    if budget == 0:
        return None, Q(0)
    k0 = -(-9//budget)
    reference = prime_bound(k0, budget, primes_at_most(k0))
    gain = 2*budget/3-reference
    assert gain > 0
    # After K reaches 2*p_N there are at least N primes at most K/2.
    # Their weights alone force the possible gain to be < budget/N.
    rank = int(budget/gain) + 1
    cap = 2*nth_prime(rank)
    primes = tuple(primes_at_most(cap+1))
    subtotal = count = 0
    options = []
    for p in primes:
        if p >= 3:
            k = p-1
            G = p*count-subtotal
            options.append(((3+(4*G-1)*budget)/(k+6*G), k))
        count += 1
        subtotal += p
    value, k = min(options)
    assert value <= reference
    return k, value


li_grid = [(Q(".7"),Q(109,250)),(Q(".75"),Q(35,76)),(Q(".8"),Q(59,120)),
           (Q(".85"),Q(267,520)),(Q(".9"),Q(71,130))]
print("lambda\tbaseline\tprime_cover\tK\tdual\tverified_min\tLi_reported_grid")
for x in map(Q,args.lambda_values):
    assert 0 <= x <= 1
    k, pc = best_prime_cover(x)
    dual = max(m*x+b for a,z,m,b in hull)
    baseline = min(2*x/3, Q(113,200))
    theorem12 = (23*x+3)/40
    combined = min(pc,dual,baseline,theorem12)
    assert not 0<x<1 or combined<baseline
    li = min([q for cap,q in li_grid if x<=cap],default=None)
    def fmt(val):
        return "-" if val is None else f"{float(val):.9f}"
    print(*[fmt(x),fmt(baseline),fmt(pc),k if k is not None else "-",fmt(dual),fmt(combined),fmt(li)],sep="\t")
