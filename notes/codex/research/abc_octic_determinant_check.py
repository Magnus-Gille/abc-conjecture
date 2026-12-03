"""Exact rational certificates for the weighted determinant bounds in determinant.md."""
from fractions import Fraction as F
from math import comb

SCALE = 10**8

def root_upper(q, exponent):
    left, right = 0, SCALE * 8
    while right - left > 1:
        middle = (left + right) // 2
        if middle**exponent * q.denominator < q.numerator * SCALE**exponent:
            left = middle
        else:
            right = middle
    assert (F(right, SCALE)**exponent >= q and
            F(right - 1, SCALE)**exponent < q)
    return F(right, SCALE)

def count_exponent(delta):
    return sum(max(delta[j:]) for j in range(len(delta)))

def elementary_upper(U, V):
    T = 2*U+V
    assert T <= 256*V
    delta = [V]
    for j in range(2, 10):
        pair = root_upper((U*V)**(j-1)/T**(j-2), j)
        delta.append(min(V,pair) if j<=8 else pair)
    return count_exponent(delta)

def sharpened_upper(U, V):
    T = 2*U+V
    delta = [max(V/2, T/256)]
    for j in range(2, 9):
        ji = T**(j-1)
        finite = root_upper((U*V)**j/(ji*U), j)
        fiber = root_upper(V**(j-1)*T/256, j)
        general = root_upper((U*V)**j/(ji*min(U,V)), j)
        delta.append(min(general, max(finite, fiber)))
    delta.append(root_upper((U*V)**8/T**7, 9))
    return count_exponent(delta)

def lower_band():
    d=8
    eta=F(1001,1000)
    b=F(6)
    m=F(93,100)
    t=F(41,500)
    w=m/7
    H=Ha=Hb=F(0)
    for j in range(1,8):
        term=comb(d,j)*comb(d-2,j-1)*2**(j-1)*t**j
        H+=term
        Ha+=term*F(d-j,d)
        Hb+=term*F(j,d)/t
    assert w**7*H > (9*(eta+b*t)/64)**8
    assert w**6*min(Ha,Hb)>((eta+b*t)/7)**7
    U=(eta-m)/8
    V=(b-m)/8
    delta=[U]
    for j in range(2,9):
        D=V if j<8 else U+V
        delta.append(root_upper((U*V)**j/((2*U+V)**(j-1)*D),j))
    tau=F(1,10**6)
    total=m+max(6*U, count_exponent(delta))+8*tau
    assert total < F(9998,10000)
    print('lower band, exact upper bound',total,float(total))

if __name__=='__main__':
    elementary=elementary_upper(F(7,16),F(11,80))
    assert elementary < F(989,1000)
    print('elementary upper band', elementary, float(elementary))
    # Flatten the moving exponent into fixed weights in each 0.001-wide cell.
    best=(F(0),0)
    for i in range(3200,3500):
        U=F(i+1,8000)
        V=1-F(i,4000)
        best=max(best,(sharpened_upper(U,V),i))
    assert best[0]<F(998,1000)
    print('sharpened upper band, worst cell',best[1],best[0],float(best[0]))
    tail = elementary_upper(F(1,2),F(1,8))
    assert tail < F(93,100)
    print('all square divisors above X^(7/2)', tail, float(tail))
    lower_band()
