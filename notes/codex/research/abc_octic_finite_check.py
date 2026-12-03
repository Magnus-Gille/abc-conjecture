"""Finite local controls for h and a search for squared primes above the input."""
from argparse import ArgumentParser
from itertools import product
from math import gcd, isqrt

def h(x):
    u = x*x
    return (((u-32)*u+160)*u-256)*u+128

def dh(x):
    u=x*x
    return 8*x*((u-24)*u*u+80*u-64)

def primes(limit):
    sieve = bytearray(b'\x01')*(limit+1)
    sieve[:2] = b'\x00\x00'
    for i in range(2,isqrt(limit)+1):
        if sieve[i]:
            sieve[i*i::i] = bytes((limit-i*i)//i+1)
    return (p for p in range(2,limit+1) if sieve[p])

def sqrt_mod(a,p):
    a%=p
    if p%4==3:
        v=pow(a,(p+1)//4,p)
    else:
        d=p-1
        e=0
        while d%2==0:
            e+=1; d//=2
        n=2
        while pow(n,(p-1)//2,p)!=p-1:
            n+=1
        k=pow(n,d,p)
        v=pow(a,(d+1)//2,p)
        r=pow(a,d,p)
        while r!=1:
            j=1; u=r*r%p
            while u!=1: u=u*u%p; j+=1
            g=pow(k,1<<(e-j-1),p)
            v=v*g%p; k=g*g%p; r=r*k%p; e=j
    assert v*v%p==a
    return v

def roots(p):
    traces=[0]
    for _ in range(3):  # zeta4 -> zeta8 -> zeta16 -> zeta32
        signs=[]
        for t in traces:
            u=sqrt_mod(2+t,p)
            signs.extend((u,-u))
        traces=signs
    return sorted(2*pow(t,-1,p)%p for t in traces)

def check_prime_squares(limit):
    hits=[]
    totals=0
    for p in primes(limit):
        if p%32 not in (1,31): continue
        residues=roots(p)
        assert len(set(residues))==8
        if p<=500:
            assert residues==[t for t in range(p) if h(t)%p==0]
        for a in residues:
            assert h(a)%p==0
            c=a+p*(-(h(a)//p)*pow(dh(a),-1,p)%p)
            assert h(c)%(p*p)==0
            if c&1 and 3<=c<p: hits.append((c,p))
        totals+=1
    print("split primes",totals,"lifted roots",8*totals,"odd c<p hits",hits)

def check_local_inheritance():
    base=[31,97]
    Q=31*97
    classes={1:0,31:0,97:0,Q:0}
    probes=(2,4,8,7,9,13,16,17,31,37,97,961)
    counts={m:sum(h(a)%m==0 for a in range(m)) for m in probes}
    found=set()
    for b in range(Q*Q):
        v=h(b)
        if any(v%(p*p)==0 for p in base): continue
        d=gcd(v,Q)
        classes[d]+=1
        key=(d,b%2)
        if key in found: continue
        for m in probes:
            actual=sum((h(b+Q*Q*a)//d)%m==0 for a in range(m))
            assert actual==(counts[m] if gcd(m,Q)==1 else 0)
        found.add(key)
    expected={d:1 for d in classes}
    for d in classes:
        for p in base:
            expected[d]*=8*(p-1) if d%p==0 else p*(p-8)
    assert classes==expected
    print("q=31,97 all good residue classes, grouped by forced cofactor divisor",classes)

def check_characters():
    counts=[]
    for q in primes(5000):
        if q%32!=3 or q<200: continue
        signed=[pow(h(a)%q,(q-1)//2,q) for a in range(q)]
        assert all(v in (1,q-1) for v in signed)
        bias=2*signed.count(1)-q
        assert bias*bias<=49*q
        assert 4*max(signed.count(1),signed.count(q-1))<=3*q
        counts.append((q,bias))
    print("character bounds",len(counts),"nonsplit primes; first rows",counts[:5])
if __name__=="__main__":
    parser=ArgumentParser(); parser.add_argument("--prime-limit",type=int,default=10**6)
    args=parser.parse_args()
    check_prime_squares(args.prime_limit)
    check_characters()
    check_local_inheritance()
