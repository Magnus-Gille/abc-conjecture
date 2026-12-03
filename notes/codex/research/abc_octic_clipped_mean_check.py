"""Directed enclosures for E log K in abc_octic_clipped_distribution.md on the unrestricted t progression."""
from decimal import Decimal as D, ROUND_CEILING, ROUND_FLOOR, localcontext
from math import isqrt

def bounds(full,limit=10**6):
    sieve=bytearray([1])*(limit+1)
    sieve[:2]=bytes(2)
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((limit-p*p)//p+1)
    with localcontext() as ctx:
        ctx.prec=55
        lower=upper=D(0)
        for p in range(3,limit+1,2):
            if not sieve[p]:
                continue
            b=8*(p%32 in (1,31))
            if full:
                b+=4*(p%16 in (1,15))+2*(p%8 in (1,7))
            if not b:
                continue
            # ln() rounds to nearest at the context precision: one outward ULP on each side.
            z=D(p).ln()
            den=p**3*(p-1)
            ctx.rounding=ROUND_FLOOR
            lower+=b*z.next_minus()/den
            ctx.rounding=ROUND_CEILING
            upper+=b*z.next_plus()/den
        ctx.rounding=ROUND_CEILING
        tail=(14 if full else 8)*D(limit)/(limit-1)*(D(limit).ln().next_plus()/3+D(1)/9)/limit**3
        return lower,upper+tail

if __name__=='__main__':
    for full in (False,True):
        lo,hi=bounds(full)
        print('layer product' if full else 'octic',lo,hi)
