"""Finite two-dimensional cofactor projection check; run beside determinant_check.py."""
from fractions import Fraction as F
from abc_octic_determinant_check import count_exponent, root_upper

def surface_bound(U,V):
    T=2*U+V
    delta=[max(V/2,T/256)]
    for j in range(2,9):
        general=root_upper((U*V)**j/(T**(j-1)*min(U,V)),j)
        finite=root_upper((U*V)**j/(T**(j-1)*U),j)
        if j==2:
            finite=min(finite,root_upper(V**2/3,2))
        fiber=root_upper(V**(j-1)*T/256,j)
        delta.append(min(general,max(finite,fiber)))
    delta.append(root_upper((U*V)**8/T**7,9))
    return count_exponent(delta)

if __name__=='__main__':
    peak=max((surface_bound(F(i+1,8000),1-F(i,4000)),i) for i in range(3175,3200))
    assert peak[0]<F('.999')
    print('square-surface peak cell',peak[1],peak[0],float(peak[0]))
