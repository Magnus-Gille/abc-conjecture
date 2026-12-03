"""Upper-rounded rational determinant exponents for the cubic upper band."""
from fractions import Fraction as F
from abc_octic_square_cubic_surface_check import root_upper


def mixed(d,k,u,v,plane_improvement=False):
    T=k*u+v
    ds=[max(u/2,min(u,v/((d-1)*(k-1))))]
    for j in range(2,d+1):
        r=j-1
        generic=root_upper((u*v)**j/(T**r*min(u,v)),j)
        finite=root_upper((u*v)**j/(T**r*v),j)
        nonlinear=root_upper((u*v)**j/(T**r*2*u),j)
        S=1/(u**r*v)
        for l in range(1,max(2,r)):
            m=10 if plane_improvement and (d,l)==(8,2) else d-l
            S+=k**l*m/(u**(r-l)*v**(l+1))
        plane=root_upper(1/S,j)
        ds.append(min(generic,max(finite,nonlinear,plane)))
    ds.append(root_upper((u*v)**d/T**(d-1),d+1))
    return sum(max(ds[j:]) for j in range(d+1))


if __name__=='__main__':
    for low,high,den in [(16010,16030,10000),(1603,1610,1000),(1610,1630,1000)]:
        peak=max((mixed(8,3,F(i+1,8*den),1-F(3*i,8*den),True),i)
                 for i in range(low,high))
        print('improved cubes',low,high,'peak cell',peak[1],peak[0],float(peak[0]))
        assert peak[0]<F('.99999')
