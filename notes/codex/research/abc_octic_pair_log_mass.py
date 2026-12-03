"""Directed rational certificates for the first-prime and prime-pair log-mass bounds."""
from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    @staticmethod
    def point(v):
        return Interval(F(v),F(v))

    def __add__(self,other):
        other=as_interval(other)
        return Interval(self.lo+other.lo,self.hi+other.hi)

    __radd__=__add__

    def __sub__(self,other):
        other=as_interval(other)
        return Interval(self.lo-other.hi,self.hi-other.lo)

    def __rsub__(self,other):
        return as_interval(other)-self

    def __mul__(self,other):
        other=as_interval(other)
        a,b=self.lo,self.hi
        c,d=other.lo,other.hi
        edges=(a*c,a*d,b*c,b*d)
        return Interval(min(edges),max(edges))

    __rmul__=__mul__

    def __truediv__(self,other):
        other=as_interval(other)
        assert other.lo>0
        return self*Interval(1/other.hi,1/other.lo)


def as_interval(v):
    return v if isinstance(v,Interval) else Interval.point(v)


def log_bound(r):
    """Integer-grid enclosure from 50 positive terms of 2 atanh((r-1)/(r+1))."""
    assert r>=1
    t=(r-1)/(r+1)
    terms=50
    low=2*sum(t**(2*i+1)/(2*i+1) for i in range(terms))
    high=low+2*t**(2*terms+1)/((2*terms+1)*(1-t*t))
    scale=10**18
    return Interval(F(low*scale//1,scale),F(-(-high*scale//1),scale))


def trunc_weight(a,b,cap):
    if b<=cap:
        return as_interval(b-a)
    if a>=cap:
        return cap*log_bound(b/a)
    return cap-a+cap*log_bound(b/cap)


def moments(edges,cap,features):
    half=F(1,2)
    l0=log_bound(half/cap)
    mu=cap*(1+l0)
    var=cap**2*(half+l0)
    A=[log_bound(b/a) for a,b in zip(edges,edges[1:])]
    means=[trunc_weight(a,b,cap)/L for a,b,L in zip(edges,edges[1:],A)]
    ew=as_interval(0)
    cov=as_interval(0)
    quadratic=as_interval(0)
    first=[as_interval(0) for _ in A]
    for i,j,co in features:
        assert i<=j and co>=0 and edges[i+1]+edges[j+1]<=half
        mass=A[i]*A[j]/(1+(i==j))
        em=co*mass
        ew+=em
        cov+=em*(means[i]+means[j])
        quadratic+=co*em
        first[i]+=em
        first[j]+=em
    varW=quadratic+sum(f*f/a for f,a in zip(first,A))
    return mu-ew,var-2*cov+varW,ew,cov,varW


def certify(label,beta,z,edges,cap,terms):
    mu,var,ew,cov,vw=moments(edges,cap,terms)
    # A bad fraction z satisfying the moment inequality must have nonpositive
    # square discrepancy or nonpositive left side. All bounds below use rationals.
    left=beta*z-1+(1-z)*mu
    gap=left*left-z*(1-z)*var
    # D(z) = left(z)^2 - z(1-z)v has positive second derivative.
    # A positive derivative here excludes every larger bad proportion.
    derivative=2*(beta-mu)*left-(1-2*z)*var
    assert mu.hi<beta and left.lo>0 and gap.lo>0 and derivative.lo>0
    assert mu.hi-mu.lo<F(1,10**14) and var.hi-var.lo<F(1,10**14)
    print(f"{label} beta={beta} good>{1-z}={float(1-z):.10f} "
          f"rank>{(1-z)/4}={float((1-z)/4):.10f}")
    print(f"  mean={float(mu.lo):.12f} variance={float(var.lo):.12f} "
          f"meanW={float(ew.lo):.12f} cov(U,W)={float(cov.lo):.12f} "
          f"varW={float(vw.lo):.12f} certified squared gap>{float(gap.lo):.12g}")
    return gap


def main():
    beta=F(169,100)
    n=F
    certify('previous cap',beta,n(5621371,10**7),[],n(57,250),[])
    certify('one pair',beta,n(55985,10**5),[n(1,10),n(1,5),n(3,10)],n(11,50),
            [(0,1,n(3,40))])
    edges=[n(i,20) for i in range(1,10)]
    raw=[(0,3,13),(0,4,25),(0,5,38),(0,6,55),(1,2,19),(1,3,47),
         (1,4,59),(1,5,72),(2,2,51),(2,3,78),(2,4,91),(3,3,106)]
    certify('twelve pairs',beta,n(55798,10**5),edges,n(9,40),
            [(i,j,n(v,1000)) for i,j,v in raw])
    certify('primary 3',n(649,200),n(23692,100000),[],n(1,2),[])
    certify('primary 5',n(21827,10000),n(4001,10000),[],n(1,2),[])
    certify('primary >=7',n(8),n(7942,100000),[],n(1,2),[])


if __name__=='__main__':
    main()
