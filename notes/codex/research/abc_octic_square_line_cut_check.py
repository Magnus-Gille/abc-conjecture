"""One real determinant, integral slices, and exact rational box checks."""
from fractions import Fraction as F
from math import comb

def rectangle(lo,hi,m,t):
    b=8-2*lo
    H=sum(comb(8,j)*comb(6,j-1)*2**(j-1)*t**j for j in range(1,8))
    ratio=(m/7)**7*H/(F(9,64)*(hi+b*t))**8
    tau=F(1,10**6)
    exponent=m+F(15,2)*((hi-m)/8+tau)
    assert ratio>1 and 0<m<min(lo,b)
    assert exponent<F('.99998')
    print(lo,hi,'first cut ratio',float(ratio),'count exponent',exponent,float(exponent))

if __name__=='__main__':
    rectangle(F('.99'), F('1.0045'), F('.93'), F('.068'))
    rectangle(F('1.002'), F('1.0048'), F('.9275'), F('.068'))
