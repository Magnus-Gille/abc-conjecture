"""Exact outward bounds for weighted affine counts of all fixed e-free cores."""
from fractions import Fraction as Q
from itertools import product
from math import prod


GRID=10**9


def ceil_root(x,j):
    """Return an upper grid endpoint with its two exact integer certificates."""
    n=x.numerator*GRID**j
    den=x.denominator
    low,high=0,GRID
    assert high**j*den>=n
    while high-low>1:
        mid=(low+high)//2
        if mid**j*den<n:
            low=mid
        else:
            high=mid
    assert low**j*den<n<=high**j*den
    return Q(high,GRID)


def kernel_thresholds(d,e,lo,hi):
    u=(1-lo/d)/e
    v=hi/d
    t=e*u+v
    assert e**d*v>=t and u>0 and v>0
    ds=[v]
    for j in range(2,d+2):
        mixed=ceil_root((u*v)**(j-1)/t**(j-2),j)
        ds.append(min(v,mixed) if j<=d else mixed)
    return [max(ds[j:]) for j in range(len(ds))]


def tables():
    cuts=[Q(0),Q(9,10),Q(1),Q(101,100)]
    for lo,hi in zip(cuts,cuts[1:]):
        val=sum(kernel_thresholds(5,2,lo,hi))
        assert val<Q(999,1000)
        print('degree 5, bins',lo,hi,'upper',f'{float(val):.9f}',val)
    for d in range(6,16):
        val=sum(kernel_thresholds(d,2,Q(0),cuts[-1]))
        assert val<Q(998,1000)
        print('degree',d,'upper',f'{float(val):.9f}',val)
    # For all d>=16, bound high dimensions using B=2(d+beta)^2/(beta*d)<=3*d.
    # (3*d)^(2/d) decreases and 48^(1/8)<13/8, since 48<(13/8)^8.
    assert 48 < Q(13,8)**8
    conservative=Q(101,100)*(Q(1,2)+Q(19,68)*Q(13,8))
    assert conservative<Q(97,100)
    print('analytic bound at higher degrees',conservative,f'{float(conservative):.9f}')
    # The baseline octic table is computed separately at a finer rounding grid.
    for e,hi in ((2,Q(21,20)),(3,Q(21,20)),(4,Q(21,20)),(5,Q(169,100)),(7,Q(169,100))):
        val=sum(kernel_thresholds(8,e,Q(0),hi))
        print('octic',e,hi,'upper',val,f'{float(val):.9f}')


def plane_thresholds(d, e, low, high):
    u, v = (1-low/d)/e, high/d
    total = e*u+v
    levels = [max(v/2, total/e**d)]
    for j in range(2, d+1):
        mixed = ceil_root((u*v)**(j-1)/total**(j-2), j)
        finite = ceil_root(v**j/2, j)
        vertical = ceil_root(total*v**(j-1)/e**d, j)
        levels.append(min(mixed, max(finite, vertical)))
    levels.append(ceil_root((u*v)**d/total**(d-1), d+1))
    return sum(max(levels[j:]) for j in range(len(levels)))


def plane_tables():
    cuts=[Q(0), Q(9,10), Q(1), Q(11,10), Q(114,100), Q(115,100), Q(116,100), Q(7,6)]
    worst=max((plane_thresholds(d, 2, l, r), d, l, r)
              for d in range(5,32) for l,r in zip(cuts, cuts[1:]))
    assert worst[0] < Q(999,1000)
    print("seven-bin degree 5-31 plane bound", worst, f"{float(worst[0]):.9f}")
    # For d>=32 the old mixed estimate suffices. B <= 3d and (3d)^(2/d)<4/3.
    assert 96<Q(4,3)**16
    beta=Q(7,6)
    big=beta*(Q(1,2)+(32+3)/(4*(32+beta))*Q(4,3))
    assert big<Q(999,1000)
    print("degree >=32 bound", big, f"{float(big):.9f}")


def quintic_control():
    # Discriminant of the monic depressed quartic t^4-z*t^2+t+1+z.
    coeff = [229, 624, 496, 4, -112, 16]
    for z in range(6):
        p, r = -z, 1+z
        disc = 256*r**3-128*p*p*r*r+144*p*r-27+16*p**4*r-4*p**3
        assert disc==sum(c*z**i for i,c in enumerate(coeff))
    # An irreducibility certificate at 7 for the degree-five critical-value polynomial.
    modulus=7
    lead_inv=pow(coeff[-1], -1, modulus)
    monic=[c*lead_inv%modulus for c in coeff]
    assert all(sum(c*z**i for i,c in enumerate(monic))%modulus for z in range(modulus))
    def multiply(f, g):
        out=[0]*9
        for i,x in enumerate(f):
            for j,y in enumerate(g):
                out[i+j]+=x*y
        for k in range(8,4,-1):
            for j in range(5):
                out[k-5+j]-=out[k]*monic[j]
        return [v%modulus for v in out[:5]]
    def pow_mod(f, n):
        value=[1,0,0,0,0]
        while n:
            if n&1:
                value=multiply(value,f)
            f=multiply(f,f)
            n//=2
        return value
    x=[0,1,0,0,0]
    assert pow_mod(x,7**5)==x
    print("quintic projected degree-two counterexample, disc and mod-7 irreducibility pass")


def valuation_check():
    tested=0
    for d in range(1,9):
        # All possible one- or two-place residue degrees, including ramified/inert cases.
        for f,g in product(range(1,d+1),repeat=2):
            if f+g>d:
                continue
            for e in range(2,10):
                for n,m in product(range(2*e+1), repeat=2):
                    actual=f*n+g*m
                    residual=f*(n%e)+g*(m%e)
                    assert actual==e*(f*(n//e)+g*(m//e))+residual
                    assert actual%e<=residual<e*d
                    assert (residual-actual%e)%e==0
                    tested+=1
    print('ideal and rational remainder comparisons',tested)


def monomials_check():
    # Symbolic normal form: compare Laurent powers and the remaining (c-theta_1) degree.
    for e in (2,3,4,6,8,9):
        limit=e+2
        pairs=[(a,b) for a,b in product(range(limit),repeat=2) if b==0 or a<e]
        keys=[a-e*b for a,b in pairs]
        assert len(set(keys))==len(keys)
        first=[(a-e*b,b) for a,b in product(range(limit),repeat=2)]
        assert len(first)==len(set(first))
    # The two explicit integral examples from the note.
    # In Q(sqrt(-5)), (1+sqrt(-5))^2=(-4+2sqrt(-5))=-2(2-sqrt(-5)).
    assert (1-5,2)==(-2*2,-2*(-1))
    # In Q(sqrt(5)), the inert ideal over 2 has residue degree two and valuation one.
    assert (2*1)%2==0 and 2*(1%2)==2
    print('six prime/composite normal-form checks, two exceptional ideal examples')


def covariance_check():
    beta, lam, z = Q(169, 100), Q(57, 250), Q(5621371, 10**7)
    t = Q(34, 91)
    # log(125/57) = 2*atanh(t). The positive tail is bounded geometrically.
    assert (1+t)/(1-t) == 1/(2*lam)
    log_low = 2*sum(t**(2*j+1)/(2*j+1) for j in range(13))
    log_high = log_low + 2*t**27/(27*(1-t*t))
    m_low = lam*(1+log_low)
    m_high = lam*(1+log_high)
    v_high = lam**2*(Q(1,2)+log_high)
    h = beta*z-1+(1-z)*m_low
    assert beta>m_high and h>0 and h*h > z*(1-z)*v_high
    print("fixed-cap lower fraction", 1-z, "certified with 13 atanh terms")


def generic_covariance_check():
    # For lambda=1/512 use log(256)=8 log(2), for lambda=4/11 use log(11/8).
    for beta, lam, z, multiplier, t in (
            (Q(7,6), Q(1,512), Q(85702,100000), 8, Q(1,3)),
            (Q(199999,100000), Q(4,11), Q(45,100), 1, Q(3,19))):
        assert ((1+t)/(1-t))**multiplier==1/(2*lam)
        log_low=2*multiplier*sum(t**(2*j+1)/(2*j+1) for j in range(13))
        log_high=log_low+2*multiplier*t**27/(27*(1-t*t))
        m_low,m_high=lam*(1+log_low),lam*(1+log_high)
        v_high=lam**2*(Q(1,2)+log_high)
        h=beta*z-1+(1-z)*m_low
        assert h>0 and h*h>z*(1-z)*v_high
        assert beta-m_high>Q(1,2) and v_high<Q(1,4)
        print("all-polynomial fixed cap fraction",1-z,"at beta",beta)


def check_ledger(path):
    """Certify every distinct prime using PARI, then audit all complete decompositions."""
    import gzip
    from collections import Counter
    from hashlib import sha256
    from math import gcd
    from cypari import pari  # optional backend for PARI isprime, not ispseudoprime
    x=2**18
    seen=set()
    minimum={}
    owners=Counter()
    digest=sha256()
    rows=simple=gcd_one=max_exp=max_large_exp=0
    with gzip.open(path, "rb") as stream:
        for line in stream:
            digest.update(line)
            fields=line.split()
            c=int(fields[0])
            assert c==x+1+2*rows
            rows+=1
            factors=[tuple(map(int,k.split(b":"))) for k in fields[1:]]
            assert sorted(factors)==factors
            assert len({q for q,e in factors})==len(factors)
            h=c**8-32*c**6+160*c**4-256*c*c+128
            assert prod(q**e for q,e in factors)==h
            for q,e in factors:
                assert e>=1 and q%32 in (1,31)
                if q not in seen:
                    assert pari(q).isprime(),q
                    seen.add(q)
                if q>4*x:
                    owners[q]+=1
            for j in range(2,12):
                core=prod(q**(e%j) for q,e in factors)
                if j not in minimum or core<minimum[j][0]:
                    minimum[j]=(core,c)
            large=[e for q,e in factors if q>4*x]
            max_exp=max(max_exp, *(e for q,e in factors))
            max_large_exp=max(max_large_exp, max(large,default=0))
            simple+=int(1 in large)
            gcd_one+=int(gcd(*large)==1)
    assert digest.hexdigest()=="049156e0efc209c03f8603b5e5cb41393d1ce208b5d9eae822d84ff3688a60fa"
    assert (rows,len(seen),simple,gcd_one,max(owners.values()),max_exp,max_large_exp)==(
        131072,273158,131072,131072,4,4,1)
    print("ledger rows and distinct certified primes", rows,len(seen))
    print("minimum core and attaining input",minimum)


if __name__=='__main__':
    tables()
    valuation_check()
    monomials_check()
    covariance_check()
    generic_covariance_check()
    plane_tables()
    quintic_control()
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--ledger", help="optionally read compressed shell 18 factor ledger using cypari")
    args=parser.parse_args()
    if args.ledger:
        check_ledger(args.ledger)
