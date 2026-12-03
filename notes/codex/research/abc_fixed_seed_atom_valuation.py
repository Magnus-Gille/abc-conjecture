"""Finite exact replay of the 3-adic identity driving the multiplicity proof."""
from argparse import ArgumentParser


def mul(z,w,modulus):
    a,b=z
    c,d=w
    return ((a*c+2*b*d)%modulus,(a*d+b*c)%modulus)


def power8(z,modulus):
    for _ in range(3):
        z=mul(z,z,modulus)
    return z


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("last",type=int,nargs="?",default=12)
    last=parser.parse_args().last
    if last<0:
        parser.error("nonnegative last layer required")
    a,b=1,1
    for j in range(last+1):
        m=1<<j
        bound=3**m
        modulus=3*bound
        for sign in (-1,1):
            alpha=(a+2*sign*b,b)
            alpha_bar=(a+2*sign*b,-b)
            # epsilon=1+u and epsilon^-1=-1+u.
            eps=(sign,1)
            X=power8(alpha,modulus)
            Y=mul(power8(eps,modulus),power8(alpha_bar,modulus),modulus)
            diff=tuple((x-y)%modulus for x,y in zip(X,Y))
            assert all(x%bound==0 for x in diff) and any(diff)
            assert ((a+2*sign*b)**2-2*b*b)%3!=0
        a,b=a*a-2*b*b,2*a*b
    print(f"valuation exactly 2^j in both factors at j=0,...,{last}")


if __name__=="__main__":
    main()
