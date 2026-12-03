#!/usr/bin/env python3
"""Replay the three prime factors of E9 using Pocklington and elliptic curves.

Each PARI row is [N,t,s,A,[x,y]], with q=(N+1-t)/s equal to the next
proved prime. For any prime divisor p of N, the affine point Q=[s](x,y)
stays finite on a nonsingular reduction, and [q]Q is infinity. Thus q
divides #E(F_p). Hasse contradicts p<=sqrt(N) when q>(N^(1/4)+1)^2.
All nonzero denominators are inverted modulo N; failure to invert rejects.
"""
from argparse import ArgumentParser
import json
from math import gcd,isqrt
from pathlib import Path
import runpy


def add(P,Q,a,n):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y=P
    u,v=Q
    if x==u:
        if (y+v)%n==0:
            return None
        if y!=v:
            raise ValueError("inconsistent point reductions")
        slope=(3*x*x+a)*pow(2*y,-1,n)%n
    else:
        slope=(v-y)*pow(u-x,-1,n)%n
    X=(slope*slope-x-u)%n
    return X,(slope*(x-X)-y)%n


def multiply(k,P,a,n):
    Q=None
    while k:
        if k&1:
            Q=add(Q,P,a,n)
        k//=2
        if k:
            P=add(P,P,a,n)
    return Q


def verify_chain(rows,root,leaves):
    current=root
    for N,t,s,a,xy in rows:
        if N!=current or gcd(N,6)!=1 or s<=0:
            raise ValueError("bad chain index")
        q,remainder=divmod(N+1-t,s)
        # This integer-only threshold is slightly stronger than Hasse requires.
        if remainder or q>=N or q<=(isqrt(isqrt(N))+2)**2:
            raise ValueError("failed Hasse threshold")
        x,y=(z%N for z in xy)
        b=(y*y-x**3-a*x)%N
        if gcd(4*a**3+27*b*b,N)!=1:
            raise ValueError("bad reduction")
        Q=multiply(s,(x,y),a,N)
        if Q is None or multiply(q,Q,a,N) is not None:
            raise ValueError("failed elliptic order certificate")
        current=q
    if current not in leaves:
        raise ValueError("unproved last prime")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("elliptic_bundle",type=Path)
    parser.add_argument("leaf_bundle",type=Path)
    parser.add_argument("--verifier",type=Path,
                        default=Path(__file__).resolve().parents[1]/"pocklington_certificate.py")
    args=parser.parse_args()
    leaf_bundle=json.loads(args.leaf_bundle.read_text())
    if not runpy.run_path(str(args.verifier))["verify_bundle"](leaf_bundle):
        raise ValueError("rejected Pocklington leaves")
    leaves=set(map(int,leaf_bundle["roots"]))
    small=270337
    if small not in leaves:
        raise ValueError("unproved small layer factor")
    a,b,c,d=1,1,9,-7
    for _ in range(9):
        a,b=a*a-2*b*b,2*a*b
        c,d=c*c,c*c-2*d*d
    B=a*a+2*b*b
    minus,plus=abs(B-4*a*b),abs(B+4*a*b)
    other,remainder=divmod(plus,small)
    if remainder or minus*plus!=abs(d) or gcd(minus,plus)!=1 or other%small==0:
        raise ValueError("incomplete or repeated layer factors")
    chains=json.loads(args.elliptic_bundle.read_text())
    if set(chains)!={str(minus),str(other)}:
        raise ValueError("elliptic roots disagree with remaining factors")
    for p in (minus,other):
        verify_chain(chains[str(p)],p,leaves)
        print(len(str(p)),"digit proved prime;",len(chains[str(p)]),"elliptic rows")
    print("squarefree E9 certified,",len(str(abs(d))),"digits and three distinct prime factors")


if __name__=="__main__":
    main()
