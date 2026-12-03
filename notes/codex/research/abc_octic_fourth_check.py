"""Finite rational coverage certificate for the octic fourth-power-free sieve."""
from fractions import Fraction as F
from math import comb
from abc_octic_determinant_check import count_exponent, root_upper

def paired_lower_cell(lower=F(1)):
    k=4
    m=F(66,100)
    t=F(29,100)
    w=m/7
    eta=F(108,100)
    b=8-4*lower
    H=Ha=Hb=F(0)
    for j in range(1,8):
        term=comb(8,j)*comb(6,j-1)*k**(j-1)*t**j
        H+=term
        Ha+=term*F(8-j,8)
        Hb+=term*F(j,8)/t
    ratios=(w**7*H/(9*(eta+b*t)/64)**8,
            w**6*min(Ha,Hb)/((eta+b*t)/7)**7)
    assert min(ratios)>1
    U=(eta-m)/8
    V=(b-m)/8
    delta=[U]
    for j in range(2,9):
        D=V if j<8 else U+V
        delta.append(root_upper((U*V)**j/((k*U+V)**(j-1)*D),j))
    tau=F(1,10**6)
    exponent=m+max(6*U,count_exponent(delta))+8*tau
    assert exponent<F(99,100)
    return ratios,exponent

def show_paired(lower):
    ratios,exponent=paired_lower_cell(lower)
    print('first-cell lower endpoint',lower,'ratios',*(float(q) for q in ratios),'upper exponent',exponent,float(exponent))

def global_cells():
    cuts=[F(s) for s in ('1.08','1.09','1.115','1.15','1.2','1.3','1.5','2')]
    for lo,hi in zip(cuts,cuts[1:]):
        U=hi/8
        V=1-lo/2
        T=4*U+V
        delta=[U]
        for j in range(2,9):
            delta.append(root_upper((U*V)**j/(T**(j-1)*min(U,V)),j))
        delta.append(root_upper((U*V)**8/T**7,9))
        exponent=count_exponent(delta)
        assert exponent<F(999,1000)
        print('global cell',lo,hi,'upper exponent',exponent,float(exponent))
def euler_enclosure():
    from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
    from math import isqrt
    limit=10**6
    primes=bytearray([1])*(limit+1)
    primes[:2]=bytes(2)
    for p in range(2,isqrt(limit)+1):
        if primes[p]:
            primes[p*p::p]=bytes((limit-p*p)//p+1)
    factors=[p**4 for p in range(3,limit+1,2) if primes[p] and p%32 in (1,31)]
    endpoints=[]
    for mode in (ROUND_FLOOR,ROUND_CEILING):
        with localcontext() as ctx:
            ctx.prec=52
            ctx.rounding=mode
            value=Decimal(1)
            for power in factors:
                value=value*(power-8)/power
            endpoints.append(value)
    with localcontext() as ctx:
        ctx.prec=52
        ctx.rounding=ROUND_CEILING
        tail=Decimal(8)/(3*Decimal(limit)**3)
        ctx.rounding=ROUND_FLOOR
        lower=endpoints[0]-tail
    assert lower>Decimal('0.9999911979853285565')
    assert endpoints[1]<Decimal('0.9999911979853285593')
    print('full Euler product lower',lower,'upper',endpoints[1])

if __name__=='__main__':
    show_paired(F(1))
    show_paired(F(999,1000))
    show_paired(F(197,200))
    global_cells()
    euler_enclosure()
