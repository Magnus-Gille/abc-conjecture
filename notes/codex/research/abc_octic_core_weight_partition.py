"""Interval-arithmetic replay for the size-partitioned power-core determinant bound."""
import argparse
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path

GRID = 10**12
MESH = Q(1,10**6)
FIRST = Q(1,128)
HERE = Path(__file__).resolve().parent


def enclosing_root(power,n):
    """Integer floor and ceiling enclosing the exact rational power**(1/n)."""
    num,den = power.numerator*GRID**n,power.denominator
    lo,hi = 0,GRID
    while den*hi**n < num:
        hi *= 2
    while hi-lo>1:
        mid=(lo+hi)//2
        if den*mid**n<=num:
            lo=mid
        else:
            hi=mid
    high = lo if den*lo**n==num else hi
    assert den*lo**n<=num<=den*high**n and high-lo<=1
    return lo,high


def envelope(u,v,t):
    lo,hi=enclosing_root(v,1)
    lows,highs=[lo],[hi]
    for j in range(2,10):
        power=(u*v)**(j-1)/t**(j-2)
        if j<=8:
            power=min(power,v**j)
        lo,hi=enclosing_root(power,j)
        lows.append(lo)
        highs.append(hi)
    return sum(max(lows[j:]) for j in range(9)),sum(max(highs[j:]) for j in range(9))


def partition(e,beta):
    """First fixed cap and a monotone upper bound for all remaining mesh cells."""
    vmax=beta/8
    assert FIRST<vmax<Q(1,2)
    assert e**8*FIRST>=1+FIRST
    first=envelope(Q(1,e),FIRST,1+FIRST)
    # For 0<v<=vmax the product of upper weights is bounded by the value
    # at vmax, since v(1-v+mesh) is increasing below 1/2. All T>=1.
    larger=envelope((1-vmax+MESH)/e,vmax,Q(1))
    return max(first[1],larger[1])


def limiting(e,beta):
    v=beta/8
    return envelope((1-v)/e,v,Q(1))


def diagnostics():
    for e in (2,3,5,7):
        prior=envelope(Q(1,e),Q(21,160),1+Q(21,160))
        higher=envelope(Q(1,e),Q(169,800),1+Q(169,800))
        new=partition(e,Q(21,20))
        print(f"e={e} old beta1.05 [{prior[0]},{prior[1]}] over 10^12 "
              f"old beta1.69 [{higher[0]},{higher[1]}] new beta1.05 upper {new}")
        lo,hi=1000000,3999999
        while hi-lo>1:
            mid=(hi+lo)//2
            lower,upper=limiting(e,Q(mid,10**6))
            assert lower>GRID or upper<GRID
            if upper<GRID:
                lo=mid
            else:
                hi=mid
        print(f"  limiting beta bracket ({lo/10**6:.6f},{hi/10**6:.6f})")
        for cutoff in (Q(11185,10000),Q(169,100)):
            bound=partition(e,cutoff)
            print(f"  partition beta={float(cutoff):.4f} normalized upper={bound/GRID:.12f}")
    fifth=partition(5,Q(21827,10000))
    assert fifth<GRID
    print(f"fifth primary beta=2.1827 normalized upper={fifth/GRID:.12f}")
    cutoff=Q(11185,10000)
    assert partition(2,cutoff)<GRID
    fraction=1-1/cutoff
    print(f"all e simple common cutoff={cutoff}, exact Markov fraction={fraction}, "
          f"rank coefficient={fraction/4}")


def ledger(path,x,stripes=False):
    from abc_middle_prime_census import flint_isprime, read_rows, verify_row
    cert=flint_isprime()
    indices=(2,3,4,5,6,7)
    lows={e:None for e in indices}
    beta_counts={e:Counter() for e in indices}
    large_profile=Counter()
    owners=Counter()
    mean_small=Decimal(0)
    thresholds=(Q(21,20),Q(11185,10000),Q(169,100))
    if stripes:
        seeds=[x+32768*j+2*i+1 for j in range(32) for i in range(64)]
    else:
        seeds=range(x+1,2*x,2)
    with localcontext() as ctx:
        ctx.prec=32
        lnx=Decimal(x).ln()
        for (c,row),expected in zip(read_rows(path),seeds,strict=True):
            assert c==expected
            verify_row(c,row,cert)
            value=prod(q**v for q,v in row)
            smallprod=prod(q**v for q,v in row if q<=4*x)
            mean_small+=Decimal(smallprod).ln()/lnx
            large=[(q,v) for q,v in row if q>4*x]
            common=gcd(*(v for q,v in large))
            has_one=any(v==1 for q,v in large)
            large_profile[common,has_one]+=1
            owners.update(q for q,v in large)
            for e in indices:
                Qe=prod(q**(v//e) for q,v in row)
                re=prod(q**(v%e) for q,v in row)
                assert value==re*Qe**e
                if lows[e] is None or re<lows[e][0]:
                    lows[e]=(re,c)
                # Every tested threshold lies below 2. Compare the remaining
                # integral powers exactly when the inexpensive cap permits it.
                if re<=x*x:
                    for beta in thresholds:
                        beta_counts[e][beta]+=re**beta.denominator<=x**beta.numerator
        print(f"shell={x.bit_length()-1} {'stripes' if stripes else 'complete'} N={len(seeds)} "
              f"large profile gcd/has_one={dict(large_profile)} max owners={max(owners.values())} "
              f"mean small log(X) mass={mean_small/len(seeds):.8f}")
        for e in indices:
            re,c=lows[e]
            print(f"  e={e} minimum core={re} at c={c} exponent={Decimal(re).ln()/lnx:.8f} "
                  f"counts below three cutoffs={[beta_counts[e][b] for b in thresholds]}")


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ledgers',action='store_true',help='also FLINT-check archived 18 and dispersed 20')
    parser.add_argument('--shell17',type=Path,help='optional complete 17 factor rows from the earlier census')
    args=parser.parse_args()
    diagnostics()
    if args.shell17:
        ledger(args.shell17,1<<17)
    if args.ledgers:
        ledger(HERE/'abc_middle_prime_shell_18.rows.gz',1<<18)
        ledger(HERE/'abc_central_trace_seed_stripes.txt.gz',1<<20,True)
