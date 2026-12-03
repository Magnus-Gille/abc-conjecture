"""Independent checks of the power-of-two exponent sieve and giant hit."""
import argparse
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
import subprocess


def primes_through(limit):
    flags = bytearray(b'\x01')*(limit+1)
    flags[:2] = b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if flags[p]]


def layer_values(c):
    u = c*c
    return u-2,(u-4)**2-8,(((u-32)*u+160)*u-256)*u+128


def square_mask(m,p):
    p2 = p*p
    c = pow(2,m+1,p2)-1
    return sum(1<<j for j,value in enumerate(layer_values(c)) if value%p2 == 0)


def brute_classes(p):
    p2 = p*p
    period = 1
    current = 2%p2
    while current != 1:
        period += 1
        current = 2*current%p2
    power = 2
    result = set()
    for m in range(period):
        for j,value in enumerate(layer_values(power-1),1):
            if value%p2 == 0:
                result.add((j,m,period))
        power = 2*power%p2
    return result


def check_small(binary,limit):
    vertices = {}
    classes = defaultdict(set)
    text = subprocess.check_output([binary,str(limit),'dump'],text=True)
    for row in text.splitlines():
        cells = row.split()
        if cells[0] == 'seed':
            m,fixed,moving = map(int,cells[1:])
            vertices[m] = fixed,moving
        if cells[0] == 'class':
            p,j,m,period = map(int,cells[1:])
            classes[p].add((j,m,period))
    primes = primes_through(limit)
    for m in range(1,limit+1):
        fixed = moving = 0
        for p in primes:
            if p==2:
                continue
            mask = square_mask(m,p)
            fixed |= mask
            if p <= m:
                moving |= mask
        assert vertices[m] == (fixed,moving),m
    for p in primes:
        if p > 2 and (p<=101 or p in (1093,3511)):
            assert classes[p] == brute_classes(p),p
    print(f'independent direct-residue comparison through {limit} passed')
    relevant = [(p,sorted(c)) for p,c in classes.items() if c and p<=limit]
    for p,pc in relevant:
        rp = pc[0][2]
        for q,qc in relevant:
            if p>=q:
                continue
            rq = qc[0][2]
            d = gcd(rp,rq)
            if d==1:
                continue
            joint = sum((a-b)%d == 0 for _,a,_ in pc for _,b,_ in qc)
            actual = Fraction(joint,lcm(rp,rq))
            independent = Fraction(len(pc)*len(qc),rp*rq)
            if actual != independent:
                print(f'exponent dependence example p={p} q={q}: joint={actual} product={independent}')
                return


def factor_integer(n):
    result = []
    for p in primes_through(isqrt(n)):
        exponent = 0
        while n%p == 0:
            n //= p
            exponent += 1
        if exponent:
            result.append((p,exponent))
    if n > 1:
        result.append((n,1))
    return result


def check_witness(m,limit,margin_denominator):
    factors = factor_integer(m)
    excess = prod(p**e for p,e in factors if p>2 and pow(2,m,p)==1)
    for p,e in factor_integer(excess):
        assert pow(2,m,p**(e+1))==1
    # c < 2^(m+1), K >= 2^floor(log2 K), so K^(a+1)>c^16.
    a = margin_denominator
    assert (excess.bit_length()-1)*(a+1) > 16*(m+1)
    for p in primes_through(limit):
        if p%8 in (1,7):
            assert square_mask(m,p)==0,(m,p)
    print(f'm={m} factorization={factors} K={excess}: Q4>1+1/{a}; no layer prime square p<={limit}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('binary')
    parser.add_argument('--small',type=int,default=1200)
    parser.add_argument('--m',type=int,default=957906)
    parser.add_argument('--limit',type=int,default=1000000)
    parser.add_argument('--margin-denominator',type=int,default=1000000)
    args = parser.parse_args()
    check_small(args.binary,args.small)
    check_witness(args.m,args.limit,args.margin_denominator)
