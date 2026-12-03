"""Finite cube-divisor range checks. Run beside determinant_check.py."""
from fractions import Fraction as F
from math import comb
from abc_octic_determinant_check import count_exponent, root_upper

def lower_band(lo,m,t):
    k=3
    eta=F('1.02')
    b=8-k*lo
    w=m/7
    H=Ha=Hb=F(0)
    for j in range(1,8):
        term=comb(8,j)*comb(6,j-1)*k**(j-1)*t**j
        H+=term
        Ha+=term*F(8-j,8)
        Hb+=term*j/(8*t)
    ratios=(w**7*H/(9*(eta+b*t)/64)**8,w**6*min(Ha,Hb)/((eta+b*t)/7)**7)
    assert min(ratios)>1
    U=(eta-m)/8
    V=(b-m)/8
    T=k*U+V
    delta=[U]
    for j in range(2,9):
        D=V if j<8 else U+V
        delta.append(root_upper((U*V)**j/(T**(j-1)*D),j))
    exponent=m+max(6*U,count_exponent(delta))+F(8,10**6)
    assert exponent<F('.9992')
    print('cube lower band',lo,eta,'ratios',*(float(x) for x in ratios),'upper exponent',exponent,float(exponent))

def upper_band():
    k=3
    cuts=[F(s) for s in ('1.84','1.846','1.866','1.91','2','2.1','2.3')]+[F(8,3)]
    for lo,hi in zip(cuts,cuts[1:]):
        U=hi/8
        V=1-k*lo/8
        T=k*U+V
        delta=[max(U/2,min(U,V/14))]
        for j in range(2,9):
            delta.append(root_upper((U*V)**j/(T**(j-1)*min(U,V)),j))
        delta.append(root_upper((U*V)**8/T**7,9))
        exponent=count_exponent(delta)
        assert exponent<F('.996')
        print('cube upper band',lo,hi,'upper exponent',exponent,float(exponent))

if __name__=='__main__':
    lower_band(F(1),F('.795'),F('.134'))
    lower_band(F(49,50),F(1589,2000),F(17,125))
    upper_band()
