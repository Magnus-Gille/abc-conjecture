"""Exact finite Kummer density bounds, plus a prime-by-prime Pell-orbit cross-check."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb,isqrt,prod,lcm
from abc_isolated_octic_pell_orbit import plus_roots,order
from abc_octic_positive_kernel_check import roots,split_primes,sqrt_mod


def finite_bound(bound=499,odd_level=2,two_level=7):
    primes=[n for n in range(3,bound+1,2) if all(n%d for d in range(3,isqrt(n)+1,2))]
    powers=[]
    dyadic=[]
    for r in range(1,5):
        moment=prod(1-F(p*(p**r-1),(p-1)*(p**(r+2)-1))*(1-F(1,p**((r+2)*odd_level))) for p in primes)
        powers.append(moment)
        def conditional(k):
            u=2**(r+1)
            return (1+F(u-2,u**k))/(u-1)
        mean=sum(F(1,2**(k-3))*conditional(k) for k in range(4,two_level))
        mean+=F(1,2**(two_level-4))*conditional(two_level)
        dyadic.append(mean)
    dyadic[-1]=2*dyadic[-1]-F(1,16)
    pos=1+sum((-1)**r*comb(4,r)*dyadic[r-1]*powers[r-1] for r in range(1,5))
    neg=1+sum((-1)**r*comb(4,r)*powers[r-1] for r in range(1,5))
    return pos,neg


def small_model():
    hist=Counter()
    for bits in product(range(4),repeat=4):
        m=4 if sum(bits)%2==0 else 2
        hist[sum(b%m==0 for b in bits)]+=1
    pos=F(5,6)*F(hist[0],256)+F(1,6)*sum(F(n,256)*F(2,3)**j for j,n in hist.items())
    neg=F(1,6)*F(2,3)**4
    assert (pos,neg)==(F(14459,62208),F(8,243))
    print('fourth powers and cubes, exact exclusion',pos,neg,(pos+neg)/2)


def actual_primes(bound):
    counts=Counter()
    for p in split_primes(bound):
        roots=plus_roots(p)
        reachable=any(pow(a,lcm(order(e,p),2),p)==1 for ((a,e),_) in roots.values())
        cls=1 if p%32==1 else -1
        counts[cls,reachable]+=1
    for cls in (1,-1):
        print('class',cls,'all',counts[cls,False]+counts[cls,True],'unreachable',counts[cls,False])


def exceptional_square_primes(bound):
    # Each root of 2 mod p defines one of the two embeddings of the Pell unit.
    exceptional={}
    split=0
    for p in split_primes(bound):
        split+=1
        m=p*p
        r=sqrt_mod(2,p)
        lift=(r-(r*r-2)//p*pow(2*r,-1,p)*p)%m
        assert (lift*lift-2)%m==0
        if pow(3+2*lift,p-1,m)!=1:
            continue
        x=roots(p)[0]
        f=x**8-8*x**6+20*x**4-16*x*x+2
        df=8*x**7-48*x**5+80*x**3-32*x
        ar=[(x-f//p*pow(df,-1,p)*p)%m]
        for j in range(7):
            ar.append((ar[-1]**3-3*ar[-1])%m)
        units=[(2+ar[(i+6)%8])*pow(ar[i],-1,m)%m for i in range(4)]
        quotients=[(pow(z,p-1,m)-1)//p for z in units]
        assert all(quotients)
        assert all(pow(a,lcm(order(e,p),2),p)==1 for ((a,e),_) in plus_roots(p).values())
        c,y=1,0
        for n in range(1,p+1):
            c,y=(3*c+4*y)%m,(2*c+3*y)%m
            t=c*c%m
            h=((((t-32)*t+160)*t-256)*t+128)%m
            if h%p==0:
                break
        else:
            raise AssertionError('first-power orbit was not reached')
        assert (n,h//p)=={31:(1,24),1546463:(47928,990272)}[p]
        exceptional[p]=quotients
    assert exceptional=={31:[26,24,9,29],1546463:[1263781,1206887,55577,898618]}
    print('split primes checked for ordinary lifting',split,'exceptions',exceptional)


if __name__=='__main__':
    small_model()
    pos,neg=finite_bound()
    assert (pos+neg)/2>F(238,1000)
    print('finite 499/2/7 bound',float(pos),float(neg),float((pos+neg)/2))
    actual_primes(100000)
    exceptional_square_primes(2000000)
