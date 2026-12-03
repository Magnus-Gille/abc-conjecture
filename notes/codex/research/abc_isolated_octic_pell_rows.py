"""Exact integer checks for the Pell specialization of the consecutive octic."""
from math import gcd,isqrt


def quartic(u):
    return (((u-32)*u+160)*u-256)*u+128


def pell_factors(y):
    common = (2*y*y+1)**2
    delta = 8*y*(2*y*y-1)
    return common+delta, common-delta


def gaussian_power(y,n):
    # Return real and imaginary coefficients in the basis (1, sqrt(-2)).
    a,b = 1,y
    for _ in range(n):
        a,b = a*a-2*b*b,2*a*b
    return a,b


def main():
    squares = []
    for r in range(-1999,2000):
        v = r*r-16*r-48
        assert v*v-quartic(r)==1792*r+2176
        if quartic(r)>=0 and isqrt(quartic(r))**2==quartic(r):
            squares.append((r,isqrt(quartic(r))))
    assert squares==[(1,1),(2,4)]
    for y in range(-100,101):
        a,b = pell_factors(y)
        assert a*b==quartic(1+2*y*y) and gcd(a,b)==1
        for j in range(3,8):
            real,_ = gaussian_power(y,j)
            _,imag = gaussian_power(y,j-1)
            common = (1+2*y*y)**(2**(j-2))
            assert (common+2*imag)*(common-2*imag)==real
            assert gcd(common+2*imag,common-2*imag)==1
    x,y=1,0
    for n in range(1,33):
        x,y=3*x+4*y,2*x+3*y
        assert x*x-2*y*y==1 and x%2==1
        a,b=pell_factors(y)
        assert quartic(x*x)==a*b
    print("Integer square tests:",squares)
    print("201 integral factor pairs, five fixed depths, 32 Pell inputs verified.")


if __name__=="__main__":
    main()
