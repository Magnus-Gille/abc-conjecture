"""Finite samples for the generic elementary and degree-16 estimates in higher.md."""
from fractions import Fraction as F
from abc_octic_determinant_check import count_exponent, root_upper

def elementary_samples():
    for d,k in [(8,4),(16,8),(32,16),(64,32),(128,50),(256,84)]:
        value=2*root_upper(F(1,4*k),2)
        for j in range(3,d+2):
            value+=root_upper(F(1,(4*k)**(j-1)),j)
        if d>=32:
            assert value<1
        print('sufficient bound B sample',d,k,value,float(value))

def degree_sixteen():
    d=16
    k=8
    cuts=[F(9,10)+F(11*j,500) for j in range(51)]
    peak=(F(0),None)
    for lo,hi in zip(cuts,cuts[1:]):
        U=hi/d
        V=1-k*lo/d
        T=k*U+V
        delta=[U]
        for j in range(2,d+1):
            delta.append(root_upper((U*V)**j/(T**(j-1)*min(U,V)),j))
        delta.append(root_upper((U*V)**d/T**(d-1),d+1))
        value=count_exponent(delta)
        peak=max(peak,(value,lo))
    assert peak[0]<F('.965')
    print('degree 16, eighth-power cells',peak[1],peak[0],float(peak[0]))

if __name__=='__main__':
    elementary_samples()
    degree_sixteen()
