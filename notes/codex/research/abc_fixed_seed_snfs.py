#!/usr/bin/env python3
"""CADO-NFS polynomial pair for either factor of a dyadic (1,8,9) layer.

The input cofactor is optional. The homogeneous algebraic form at (x,y)
equals the entire signed atom, so the pair remains valid after trial factors.
"""
import argparse
from math import gcd


def field_product(A, B):
    a,b=A
    c,d=B
    return a*c-2*b*d, a*d+b*c


def power_pair(n):
    v=(1,0)
    w=(1,1)
    while n:
        if n&1:
            v=field_product(v,w)
        w=field_product(w,w)
        n//=2
    return v


def add(a,b):
    return [x+y for x,y in zip(a,b)]


def scale(c,a):
    return [c*x for x in a]


def multiply(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return v


def algebraic_form(degree_half,shift,sign):
    # Real and s-coefficients of lambda^shift * (X+s)^degree_half.
    a,b=([v] for v in power_pair(shift))
    for _ in range(degree_half):
        a,b = add([0]+a,scale(-2,b+[0])), add(a+[0],[0]+b)
    return add(add(multiply(a,a),scale(2,multiply(b,b))),scale(4*sign,multiply(a,b)))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("layer",type=int)
    parser.add_argument("sign",type=int,choices=[-1,1])
    parser.add_argument("--half-degree",type=int,default=3)
    parser.add_argument("--cofactor",type=int)
    args=parser.parse_args()
    if args.layer<0 or args.half_degree<1:
        parser.error("nonnegative layer and positive half degree required")
    m=1<<args.layer
    n,shift=divmod(m,args.half_degree)
    if n==0:
        parser.error("half degree exceeds the power of lambda in this layer")
    x,y=power_pair(n)
    a,b=power_pair(m)
    signed_atom=a*a+2*b*b+4*args.sign*a*b
    f=algebraic_form(args.half_degree,shift,args.sign)
    degree=len(f)-1
    assert signed_atom==sum(c*x**i*y**(degree-i) for i,c in enumerate(f))
    target=abs(signed_atom) if args.cofactor is None else args.cofactor
    if target<=1 or signed_atom%target:
        parser.error("cofactor must divide the signed atom")
    if gcd(y,target)!=1:
        parser.error("rational polynomial has nonunit leading coefficient; inspect gcd")
    root=x*pow(y,-1,target)%target
    assert sum(c*pow(root,i,target) for i,c in enumerate(f))%target==0
    print(f"# layer {args.layer}, sign {args.sign}, algebraic degree {degree}")
    print(f"n: {target}")
    print("skew: 1.0")
    for i,c in enumerate(f):
        print(f"c{i}: {c}")
    print(f"Y1: {y}")
    print(f"Y0: {-x}")


if __name__=="__main__":
    main()
