"""Exact octic square cells adjoining the previous 3.175 endpoint."""
from fractions import Fraction as F

def root_upper(q,j):
    scale=10**8
    lo,hi=0,8*scale
    while hi-lo>1:
        m=(lo+hi)//2
        if m**j*q.denominator<scale**j*q.numerator:
            lo=m
        else:
            hi=m
    assert (F(lo,scale)**j<q<=F(hi,scale)**j)
    return F(hi,scale)

def bound(u,v):
    t=2*u+v
    ds=[max(v/2,t/256)]
    for j in range(2,9):
        general=root_upper((u*v)**j/(t**(j-1)*min(u,v)),j)
        finite=root_upper((u*v)**j/(t**(j-1)*u),j)
        if j==2:
            finite=min(finite,v/2)
        fiber=root_upper(t*v**(j-1)/256,j)
        ds.append(min(general,max(finite,fiber)))
    ds.append(root_upper((u*v)**8/t**7,9))
    return sum(max(ds[j:]) for j in range(9))

if __name__=='__main__':
    peak=max((bound(F(i+1,8000),1-F(i,4000)),i) for i in range(3155,3175))
    assert peak[0]<F('.9999')
    print(peak[1],peak[0],float(peak[0]))
