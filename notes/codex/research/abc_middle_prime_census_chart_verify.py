"""Pure-integer checks of two effective gaps in the unit rational chart."""
from fractions import Fraction
from math import isqrt


# Lists in increasing degree in x, indexed by t degree 1, 2, 3, 4.
FIRST = (
    (-3211264,1056768,-86016),
    (-3899392,1605632,-137216,-14336,1792),
    (14221312,-9977856,2408448,-168960,-17920,2688,0,-8),
    (15745024,-14221312,4988928,-802816,42240,3584,-448,0,1),
)
SECOND = (
    (-10092544,3211264,-253952),
    (-28442624,16056320,-3211264,264192,-7168),
    (125960192,-99549184,29933568,-4014080,168960,10752,-896),
    (0,15745024,-14221312,4988928,-802816,42240,3584,-448,0,1),
)


def evaluate(coefficients,x):
    value=0
    for a in reversed(coefficients):
        value=value*x+a
    return value


def quartic(x):
    return x**4-224*x*x+1792*x-3968


def derivative(x):
    return 4*x**3-448*x+1792


def determinant(matrix):
    """Bareiss elimination with exact divisions and row exchange."""
    previous=1
    sign=1
    for j in range(len(matrix)-1):
        pivot_row=next((i for i in range(j,len(matrix)) if matrix[i][j]),None)
        if pivot_row is None:
            return 0
        if pivot_row!=j:
            matrix[j],matrix[pivot_row]=matrix[pivot_row],matrix[j]
            sign=-sign
        pivot=matrix[j][j]
        for i in range(j+1,len(matrix)):
            for k in range(j+1,len(matrix)):
                value=pivot*matrix[i][k]-matrix[i][j]*matrix[j][k]
                matrix[i][k],remainder=divmod(value,previous)
                assert remainder==0
            matrix[i][j]=0
        previous=pivot
    return sign*matrix[-1][-1]


def resultant(left,right):
    n,m=len(left)-1,len(right)-1
    matrix=[]
    for coefficients,rows in ((left,m),(right,n)):
        for shift in range(rows):
            matrix.append([0]*shift+list(coefficients)+[0]*(rows-1-shift))
    return determinant(matrix)


def verify_two_readouts():
    # The readout identities have degrees <=9 in x and <=4 in t.
    for x in range(10):
        for t in range(5):
            d=quartic(x)*t
            s=quartic(x)*t*t-derivative(x)*t
            first=s*s-(16*x*x-1792)*s-64*x*d
            second=x*s*s+8*d*s+(16*x**3-3584*x+21504)*s+(64*x*x-7168)*d
            assert first==sum(evaluate(f,x)*t**j for j,f in enumerate(FIRST,1))
            assert second==sum(evaluate(f,x)*t**j for j,f in enumerate(SECOND,1))

    # The two cubics in p have x-coefficient degree at most 8 and 9.
    # Hence their resultant has degree at most 3*8+3*9=51 in x.
    for x in range(52):
        left=tuple(evaluate(f,x) for f in FIRST)
        right=tuple(evaluate(f,x) for f in SECOND)
        expected=-2**35*(961*x*x-12348*x+37044)*quartic(x)**8
        assert resultant(left,right)==expected
    discriminant=12348**2-4*961*37044
    assert isqrt(discriminant)**2<discriminant

    # C(x) is nonzero at all integer x: for x odd it is odd. For x even
    # write x=2z. At z odd C(2z)/16 is odd; for x=4w C(4w)/128 is odd.
    for x in range(256):
        value=quartic(x)
        v=0 if x%2 else 4 if x%4 else 7
        assert value%(2**(v+1))==2**v

    # For |x| <= c^(6/7)/64, c>=2^28 and p>=c^2/2, a monomial
    # ax^i/p^j has magnitude <= |a|2^j 2^(24i-56j)/64^i.
    for readout in (FIRST,SECOND):
        bound=0
        for j,polynomial in enumerate(readout,1):
            for i,a in enumerate(polynomial):
                assert 24*i<=56*j
                bound+=Fraction(abs(a)*2**j,64**i*2**(56*j-24*i))
        assert bound<1
        print(f'two-readout absolute bound < {float(bound):.9f}')


def verify_single_readout():
    # D0=7(x−6)^2−4 and 4C−xC′=−64D0. Both identities below have
    # degree <=6, so exact evaluation at seven points suffices.
    constant=2**9*31**2
    for x in range(7):
        d0=7*(x-6)**2-4
        c=quartic(x)
        assert 4*c-x*derivative(x)==-64*d0
        assert (138572-25725*x)*x*c+(3675*x**4+24304*x**3-661752*x*x+2217824*x+1984)*d0==constant
    found=set()
    for a in range(10):
        for b in range(3):
            for sign in (-1,1):
                d0=sign*2**a*31**b
                value,r=divmod(d0+4,7)
                if r or value<0:
                    continue
                z=isqrt(value)
                if z*z==value:
                    found.update((6-z,6+z))
    assert found=={0,6,12}
    for x in found:
        p,r=divmod(x*quartic(x),64*(7*(x-6)**2-4))
        assert p<=0 or r!=0
    for height_log,scale in ((10,16),(20,4)):
        # For c>=2^height_log, |x|<=c^(4/5)/scale and p>=c^2/2:
        # use 4|x C(x)|/c^4+2|4C(x)-x C'(x)|/c^2.
        bound=0
        for j,polynomial in ((2,(0,3968,1792,224,0,1)),(1,(15872,5376,448))):
            for i,a in enumerate(polynomial):
                power=height_log*(10*j-4*i)//5
                assert power>=0 and 5*power==height_log*(10*j-4*i)
                bound+=Fraction(a*2**j,scale**i*2**power)
        assert bound<1
        print(f'single-readout for c>=2^{height_log}, scale {scale}: bound < {float(bound):.9f}')


# Entries are (d degree, s degree, x coefficients in increasing degree).
SIX_READOUTS = (
    ((1,0,(40632320,1835008,1146880,57344,-5120)),
     (1,1,(179200,8960,-1280)),
     (1,2,(-60,)),
     (0,1,(-159645696,18448384,-2867200,430080,14336,-1280)),
     (0,2,(-430080,53760,1344,-240)),
     (0,3,(-28,-5))),
    ((1,0,(-403570688,109297664,39911424,372736,-178176)),
     (1,1,(6236160,58240,-44544)),
     (1,2,(-2088,)),
     (0,1,(-128909312,-357662720,-42979328,14966784,93184,-44544)),
     (0,2,(-11416832,1870848,8736,-8352)),
     (0,3,(-182,-174))),
)


def as_readout_polynomial(terms):
    from collections import Counter

    def multiply(left,right):
        output=Counter()
        for (i,j),a in left.items():
            for (k,l),b in right.items():
                output[i+k,j+l]+=a*b
        return output

    d={(i,1):a for i,a in enumerate((-3968,1792,-224,0,1))}
    s=d.copy()
    s={(i,j+1):a for (i,j),a in s.items()}
    s.update({(i,1):a for i,a in enumerate((-1792,448,0,-4))})
    output=Counter()
    for i,j,coefficients in terms:
        factor={(k,0):a for k,a in enumerate(coefficients)}
        for _ in range(i):
            factor=multiply(factor,d)
        for _ in range(j):
            factor=multiply(factor,s)
        output.update(factor)
    return {degrees:a for degrees,a in output.items() if a}


def verify_six_readouts():
    polys=[as_readout_polynomial(terms) for terms in SIX_READOUTS]
    for terms in SIX_READOUTS:
        for i,j,coefficients in terms:
            for k,a in enumerate(coefficients):
                assert a*2**(4*(i+j)+k)%2**13==0
    # For even x, C(x) and C'(x) are 0 modulo 16. The exact divisions
    # in d and s use odd p, so these two values are also 0 modulo 16.
    for x in range(0,16,2):
        assert quartic(x)%16==derivative(x)%16==0

    def specialize(poly,x):
        return tuple(sum(a*x**i for (i,j),a in poly.items() if j==l) for l in range(1,7))

    quartic_factor=(642982412864,-1084925427544,423682657923,-61452884304,3024568512)
    # The two cubics of the earlier check become quintics, with
    # x-degree <=13, so 131 values suffice for resultant interpolation.
    for x in range(131):
        left=specialize(polys[1],x)
        right=specialize(polys[0],x)
        expected=77348507801096910291144927169284621777137303552*quartic(x)**18*evaluate(quartic_factor,x)
        assert resultant(left,right)==expected
    assert all(evaluate(quartic_factor,x)%5 for x in range(5))

    for poly in polys:
        # For c>=2^40 and |x|<=c^(9/10)/256, bound the absolute
        # readout normalised by 2^13. At every monomial 9i−20j<0.
        asymptotic=0
        finite_linear=0
        for (i,j),a in poly.items():
            assert 0<j<=6 and i<=13 and 9*i<20*j
            asymptotic+=Fraction(abs(a)*2**j,256**i*2**(4*(20*j-9*i)))
            # For 2^20 <= c <= 2^120 use |x|<=c/4096 and take the
            # extremum of c^(i−2j) at the appropriate endpoint.
            exponent=(120 if i>2*j else 20)*(i-2*j)
            term=Fraction(abs(a)*2**(j+max(0,exponent)),4096**i*2**max(0,-exponent))
            finite_linear+=term
        for name,value in [('6th-order asymptotic',asymptotic),('6th-order finite linear',finite_linear)]:
            assert value<2**13
            print(f'{name} normalised bound < {float(value/2**13):.9f}')


if __name__=='__main__':
    verify_single_readout()
    verify_two_readouts()
    verify_six_readouts()
    print('effective unit-chart identities and bounds verified')
