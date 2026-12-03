"""Exact rational upper bounds for the octic all-power core box."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import reduce
from math import gcd, prod
from pathlib import Path
from decimal import Decimal, getcontext

SCALE = 10**8


def upper_root(x, n):
    lo, hi = 0, SCALE
    assert 0 < x <= 1
    while hi - lo > 1:
        k = (lo + hi) // 2
        if k**n * x.denominator >= x.numerator * SCALE**n:
            hi = k
        else:
            lo = k
    assert (hi-1)**n * x.denominator < x.numerator * SCALE**n <= hi**n * x.denominator
    return Fraction(hi, SCALE)


def bounds(e, beta=Fraction(21,20)):
    u = Fraction(1,e)
    v = beta / 8
    total = e*u+v
    assert total <= e**8*v
    ds = [v]
    for j in range(2,10):
        mixed = upper_root((u*v)**(j-1)/total**(j-2), j)
        ds.append(min(v,mixed) if j<=8 else mixed)
    return [max(ds[i:]) for i in range(9)]


def covariance_endpoint():
    # A fixed cap suffices: use 228/1000 as a near optimizer.
    getcontext().prec = 48
    q = Decimal("0.228")
    l = (Decimal("0.5")/q).ln()
    m, v = q*(1+l), q*q*(Decimal("0.5")+l)
    a,b = Decimal("0.55"),Decimal("0.59")
    for _ in range(128):
        z = (a+b)/2
        discrepancy = Decimal("1.69")*z - (1-(1-z)*m+(z*(1-z)*v).sqrt())
        if discrepancy < 0:
            a = z
        else:
            b = z
    # Also evaluate the limiting optimized bound directly.
    c,d = Decimal("0.55"),Decimal("0.59")
    for _ in range(128):
        z = (c+d)/2
        discrepancy = Decimal("1.69")*z-1+(1-z)/4*(Decimal("0.5")-z/(1-z)).exp()
        if discrepancy < 0:
            c = z
        else:
            d = z
    print(f"fixed-cap covariance upper root: {b:.12f}; optimized: {d:.12f}")


def verify_ledger(path):
    from abc_middle_prime_census import octic, read_rows
    from abc_second_hensel_ledger import X, check_ledger_hash

    check_ledger_hash(path)
    indices = (2, 3, 5, 7)
    small_core = {e: 0 for e in indices}
    universal = simple = total = 0
    large_owners = {}
    for c, factors in read_rows(path):
        assert c == X+1+2*total
        assert prod(q**v for q, v in factors) == octic(c)
        large = [(q,v) for q,v in factors if q > 4*X]
        universal += reduce(gcd, (v for _,v in large), 0) == 1
        simple += any(v == 1 for _,v in large)
        for q, _ in large:
            large_owners[q] = large_owners.get(q, 0)+1
        for e in indices:
            core = prod(q**(v%e) for q,v in factors)
            small_core[e] += core**20 <= X**21
        total += 1
    assert total == X//2
    assert max(large_owners.values()) <= 4
    print("complete shell, gcd-one witnesses, valuation-one witnesses, max prime multiplicity:",
          total, universal, simple, max(large_owners.values()))
    print("small-core counts by e:", small_core)


def main():
    for e in (2,3,5,7):
        upper = bounds(e)
        print(f"e={e}, envelope numerators over 10^8:", [int(t*SCALE) for t in upper])
        print("sum numerator:", sum(int(t*SCALE) for t in upper))
        assert sum(upper) < Fraction(97,100)
    for e in (5,7):
        upper = bounds(e, Fraction(169,100))
        assert sum(upper) < 1
        print(f"beta=1.69, e={e}, sum numerator:", sum(int(t*SCALE) for t in upper))
    covariance_endpoint()
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--ledger", type=Path, help="also verify the complete dyadic-18 factor ledger")
    args = cli.parse_args()
    if args.ledger is not None:
        verify_ledger(args.ledger)


if __name__ == "__main__":
    main()
