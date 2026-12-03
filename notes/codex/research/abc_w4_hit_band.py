"""Exact bounds for the widened lower band in the W4 hit comparison."""
from fractions import Fraction as F
from math import comb


SCALE = 10**8


def root_upper(value, degree):
    lo, hi = 0, SCALE
    while hi-lo > 1:
        middle = (lo+hi)//2
        if middle**degree*value.denominator < value.numerator*SCALE**degree:
            lo = middle
        else:
            hi = middle
    assert F(lo,SCALE)**degree < value <= F(hi,SCALE)**degree
    return F(hi,SCALE)


def certificate(eta,b):
    m = F(93,100)
    t = F(41,500)
    w = m/7
    terms = [comb(8,j)*comb(6,j-1)*2**(j-1)*t**j for j in range(1,8)]
    H = sum(terms)
    Ha = sum(term*F(8-j,8) for j,term in enumerate(terms,1))
    Hb = sum(term*F(j,8)/t for j,term in enumerate(terms,1))
    first = w**7*H/(9*(eta+b*t)/64)**8
    second = w**6*min(Ha,Hb)/((eta+b*t)/7)**7
    U,V = (eta-m)/8,(b-m)/8
    T = 2*U+V
    delta = [U] + [root_upper((U*V)**j/(T**(j-1)*(V if j<8 else U+V)),j)
                   for j in range(2,9)]
    exponent = m+max(6*U,sum(max(delta[i:]) for i in range(8)))+F(8,10**6)
    assert first > 1 and second > 1
    return first,second,exponent


if __name__ == '__main__':
    b = F(301,50)
    for eta,claimed in [(F(1),F(9988,10000)),(F(1001,1000),F(9998,10000))]:
        first,second,exponent = certificate(eta,b)
        assert exponent < claimed
        print(f'eta_+={eta} b_+={b}')
        print('determinant ratios >',first.numerator*10**6//first.denominator,
              second.numerator*10**6//second.denominator,'(units 1e-6)')
        print('upper box exponent',exponent,'with analytic target',claimed)


def single_cut(degree,m,t):
    eta = F(1)
    lower_prime_exponent = F(199,200)
    b = degree-2*lower_prime_exponent
    H = sum(comb(degree,j)*comb(degree-2,j-1)*2**(j-1)*t**j
            for j in range(1,degree))
    ratio = (m/(degree-1))**(degree-1)*H/((degree+1)*(eta+b*t)/degree**2)**degree
    exponent = m+(F(degree)-F(1,2))*((eta-m)/degree+F(1,10**6))
    assert ratio > 1 and 0 < m < min(lower_prime_exponent,b)
    return ratio,exponent


if __name__ == '__main__':
    for degree,m,t,target in [(4,F(19,25),F(2,5),F(9701,10000)),
                              (8,F(4617,5000),F(1677,25000),F(3981,4000))]:
        ratio,exponent = single_cut(degree,m,t)
        assert exponent < target
        print(f'single cut degree {degree}, first ratio above',ratio.numerator*10**6//ratio.denominator,
              '(units 1e-6), box exponent',exponent,'with target',target)
