"""Pell orbit tests at all degree-one quartic primes up to an adjustable cutoff."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd,isqrt,lcm
from abc_octic_positive_kernel_check import split_primes,sqrt_mod,theta


def f(x):
    return x**4+8*x**3+4*x*x-16*x+4


def prime_factors(n):
    q=2
    while q*q<=n:
        if n%q==0:
            yield q
            while n%q==0:
                n//=q
        q+=1
    if n>1:
        yield n


def order(z,p):
    m=p-1
    for q in prime_factors(m):
        while m%q==0 and pow(z,m//q,p)==1:
            m//=q
    return m


def plus_roots(p):
    found={}
    for c in theta(p):
        x=sqrt_mod(2*(c*c-1)%p,p)
        if f(x)%p:
            x=(-x)%p
        assert f(x)%p==0
        r=(2-4*x*pow(2-x*x,-1,p))%p
        assert r*r%p==2
        t=x*pow(r,-1,p)%p
        assert (c*c-t*t)%p==1
        eta=(c+t)%p
        found.setdefault(x,[]).append((eta,(1+r)**2%p))
    assert len(found)==4
    return found


def direct_orbit(p):
    c,y=1,0
    hit=set()
    while True:
        if f(2*y)%p==0:
            hit.add(2*y%p)
        c,y=(3*c+4*y)%p,(2*c+3*y)%p
        if (c,y)==(1,0):
            return hit


def tables(bound):
    totals=Counter()
    for p in split_primes(bound):
        roots=plus_roots(p)
        admissible=set()
        for x,pairs in roots.items():
            (a,e),(b,ee)=pairs
            assert (a*b)%p==p-1 and e==ee
            is_in=pow(a,lcm(order(e,p),2),p)==1
            if is_in:
                admissible.add(x)
        if p<=3000:
            assert direct_orbit(p)==admissible
        cls=1 if p%32==1 else -1
        totals[cls,'row']+=len(roots)
        totals[cls,'admissible']+=len(admissible)
    for cls in (1,-1):
        print(cls,'mod 32, rows',totals[cls,'row'],
              'reachable',totals[cls,'admissible'])


def constants():
    # One finite sieve measures the 16th powers in +1 mod 32 and cubes when possible.
    plus=sum(Fraction(1,gcd(2*a,16)) for a in range(16))/16
    assert plus==Fraction(43,128)
    survival=(1+plus)/2 * Fraction(8,9)/16
    assert 1-survival==Fraction(493,512)
    conditional=Fraction(1,3)+Fraction(2,3)*Fraction(1,448)
    assert conditional==Fraction(75,224)
    assert (1+conditional)/2==Fraction(299,448)
    p=223; x=98; c=41
    r=(2-4*x*pow(2-x*x,-1,p))%p
    assert r==15 and r*r%p==2 and f(x)%p==0
    assert (2*c*c-x*x-2)%p==0
    eta=(c+x*pow(r,-1,p))%p
    assert eta==107 and pow(eta,74,p)==39
    print('finite sieve exponent',1-survival,'2-primary +1 factor',conditional)


if __name__=='__main__':
    args=ArgumentParser(description=__doc__)
    args.add_argument('--prime-limit',type=int,default=100000)
    bound=args.parse_args().prime_limit
    constants()
    tables(bound)
