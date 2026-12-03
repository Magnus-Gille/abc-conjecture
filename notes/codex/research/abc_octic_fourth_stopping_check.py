"""Global fixed-left stopping certificate. Exact upper-rounded fourth-power cells."""
from fractions import Fraction as F
from abc_octic_square_cubic_surface_check import root_upper

def capped(d,k,U,V,pair=True):
    T=k*U+V
    ds=[U]
    for j in range(2,d+1):
        if pair:
            q=(U*V)**j/(T**(j-1)*min(U,V))
        else:
            q=(U*V)**(j-1)/T**(j-2)
        ds.append(root_upper(q,j))
    ds.append(root_upper((U*V)**d/T**(d-1),d+1))
    return sum(min(U,max(ds[j:])) for j in range(d+1))

def octic_fourth():
    d=8
    k=4
    peak=max((capped(d,k,F(i+1,8000),1-F(i,2000)),i) for i in range(800,2000))
    assert peak[0]<F('.929')
    print('octic 4th, peak cell',peak[1],peak[0],float(peak[0]))

if __name__=='__main__':
    octic_fourth()
