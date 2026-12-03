"""Measure the odd auxiliary-root rational arcs against all central first pairs."""
import argparse
from collections import defaultdict
from decimal import Decimal, localcontext
from math import gcd, isqrt, log1p
from pathlib import Path

from abc_central_tangent_bandwidth import load

WIDTHS=(1,4,16,64,256)
SCALE=10**18


def approximants(y,modulus,bound):
    """Convergents of the exact rational y/modulus, including 0/1 when present."""
    n,d=y,modulus
    h0,h1=0,1
    k0,k1=1,0
    while d:
        quotient,rem=divmod(n,d)
        n,d=d,rem
        h0,h1=h1,quotient*h1+h0
        k0,k1=k1,quotient*k1+k0
        if k1>bound:
            break
        yield h1,k1


def arc_rows():
    for x,rows in sorted(load().items()):
        for index,((c,p),r) in enumerate(rows.items()):
            pp=p*p
            A=c*c-1
            denom=8*(c*c-2)
            y=c**4*pow(denom,-1,pp)%pp
            assert (2*y*y-A)%p==0
            assert (2*y*y-A)//p%p == r*pow(32*(c*c-2)**2,-1,p)%p
            B=isqrt((2*pp-1)//A)
            assert 2*max(WIDTHS)*B<p
            if index%512==0:
                # The high auxiliary digit is exactly uniform along a p-step
                # cycle of real odd translates. Force a width-one positive
                # at denominator one and verify via the defining rational map.
                yprime = (c**3*(c*c-4)*pow(4*(c*c-2)**2,-1,p))%p
                step = -(y//p)*pow(2*yprime,-1,p)%p
                ct=c+2*p*step
                yt=ct**4*pow(8*(ct*ct-2),-1,pp)%pp
                assert yt==y%p and yt<p

            # For these widths every reduced approximation qualifying at b<=B
            # is a convergent. A qualifying nonreduced one reduces to a qualifier.
            records=[]
            curved=False
            for a,b in approximants(y,pp,B):
                w=b*y-a*pp
                assert gcd(a,b)==1 and gcd(b,w)==1
                records.append((abs(w),b))
                if 2*w*w<2*pp+b*b*A:
                    curved=True
            best,den=min(records)
            assert best%p!=0
            yield x,c,p,y%p,B,best//p,den,int(curved)


class Stats:
    def __init__(self):
        self.n=0
        self.curved_actual=0
        self.actual=[0]*len(WIDTHS)
        self.expected=[Decimal(0)]*len(WIDTHS)
        self.flat_lo=[0]*len(WIDTHS)
        self.flat_hi=[0]*len(WIDTHS)
        self.curve_lo=0
        self.curve_hi=0
        self.logprob=[0.]*len(WIDTHS)
        self.lower=Decimal(0)
        self.upper=Decimal(0)
        self.crude=Decimal(0)
        self.close=[]

    def add(self,row,flat,curve):
        x,c,p,z,B,band,den,curved=row
        self.n+=1
        self.curved_actual+=curved
        self.crude+=Decimal(3*B)/p
        if flat is not None:
            assert flat[:3]==[x,c,p] and len(flat)==3+len(WIDTHS)
            assert all(a<=b for a,b in zip(flat[3:],flat[4:]))
        if curve is not None:
            assert curve[:3]==[x,c,p] and len(curve)==5 and 0<=curve[3]<=curve[4]<p
            self.curve_lo+=SCALE*curve[3]//p
            self.curve_hi+=(SCALE*curve[4]+p-1)//p
            self.lower+=Decimal(curve[3])/p
            self.upper+=Decimal(curve[4])/p
        for i,width in enumerate(WIDTHS):
            self.actual[i]+=band<width
            if flat is not None:
                exposure=flat[3+i]
                assert 0<exposure<=2*width*B and exposure<p
                self.flat_lo[i]+=SCALE*exposure//p
                self.flat_hi[i]+=(SCALE*exposure+p-1)//p
                self.expected[i]+=Decimal(exposure)/p
                self.logprob[i]+=log1p(-exposure/p)
        if band<4:
            self.close.append((c,p,den,band))

    def show(self,label):
        print(f"shell={label} N={self.n} curved={self.curved_actual} "
              f"flat actual={self.actual} exact finite-model expectations",
              *(f"{v:.10f}" for v in self.expected))
        print(f"  curved model bracket {self.lower:.10f} .. {self.upper:.10f}; "
              f"universal ceiling={self.crude:.10f}; "
              f"rare widths<4 examples={self.close}")
        if self.curve_hi:
            print(f"  exact aggregate bracket numerators over {SCALE}: "
                  f"{self.curve_lo} .. {self.curve_hi}")
        if self.expected[0]:
            print("  exact flat enclosing numerators",list(zip(self.flat_lo,self.flat_hi)))
            from math import exp
            print(f"  flat width 1 independent-row zero probability {exp(self.logprob[0]):.10f}")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',action='store_true',help='emit exact preprocessed input for the C++ population counter')
    parser.add_argument('--flat',type=Path,help='population file from C++ default mode')
    parser.add_argument('--curved',type=Path,help='bracket file from C++ curved mode')
    args=parser.parse_args()
    if args.emit:
        for row in arc_rows():
            print(*row)
        return
    from contextlib import ExitStack
    total=Stats()
    groups=defaultdict(Stats)
    with ExitStack() as stack, localcontext() as ctx:
        ctx.prec=52
        files=[stack.enter_context(path.open()) if path else None for path in (args.flat,args.curved)]
        for row in arc_rows():
            extra=[list(map(int,next(f).split())) if f else None for f in files]
            groups[row[0]].add(row,*extra)
            total.add(row,*extra)
        assert all(next(f,None) is None for f in files if f)
        for x,s in sorted(groups.items()):s.show(x.bit_length()-1)
        total.show('all')


if __name__=='__main__':
    main()
