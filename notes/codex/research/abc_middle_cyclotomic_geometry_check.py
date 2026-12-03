"""Finite exact checks for abc_middle_cyclotomic_geometry.md. Python 3."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def h(c):
    return c**8 - 32*c**6 + 160*c**4 - 256*c**2 + 128


def g(y):
    return y**4 - 224*y**2 - 1792*y - 3968


def trace_quartic(a, b):
    return a**4 - 4*a*a*b*b + 2*b**4


def F(z, b, sign):
    return (z*z-16512*b*b)**2 - 112*1792**2*b**4 - sign*1792**2*b**3*z


def derivative(z, b, sign):
    return 4*z*(z*z-16512*b*b) - sign*1792**2*b**3


def exact_quotient(a, b):
    q, remainder = divmod(a, b)
    assert remainder == 0
    return q


def verify_quartics():
    for c in range(-9, 10):
        y = c*c - 8
        assert h(c) == g(y)
        assert trace_quartic(4-2*c*c, c*c) == 2*h(c)
        assert (y*y-112)**2-g(y) == 128*(14*c*c+17)
        cos5 = 5*c**4-20*c*c+16
        cos7 = -7*c**6+56*c**4-112*c*c+64
        assert 2*(3*c*c-4)*cos5-c*(c*c-2)*c**5 == -h(c)
        assert -(c**4-12*c*c+16)*cos7-c*(3*c*c-4)*c**7 == 4*(c*c-2)*h(c)
    assert all(g(i) % 3 for i in range(3))
    # A reducible monic quartic without a linear factor has a monic quadratic factor.
    for a, b in product(range(3), repeat=2):
        residue = [-3968, -1792, -224, 0, 1]
        for j in (4, 3, 2):
            residue[j-1] -= a*residue[j]
            residue[j-2] -= b*residue[j]
        assert residue[0] % 3 or residue[1] % 3


def verify_pell():
    for A, B, k, c in product(range(1, 5), range(1, 5), range(-9, 10), range(-5, 6)):
        b, y = A*B, c*c-8
        a, t = 4*b*k, 7168*b*b
        f = (224*b-k)**2 + 15872*b*b
        q = -2*b*y*y + 224*b-k
        R = a*y*y + t*y + f
        disc = t*t - 4*a*f
        assert q*q-4*A*A*B*B*g(y) == R
        assert disc == -16*b*(k-128*b)*(k*k-320*b*k+25088*b*b)
        d, e = t-16*a, 64*a-8*t+f
        assert R == a*c**4+d*c*c+e
        assert e == (k-96*b)**2-512*b*b
        assert d*d-4*a*e == disc
        x, x0 = a*c*c, 9*a*c*c+3*d
        short_a, short_b = 27*(3*a*e-d*d), 27*(2*d**3-9*d*a*e)
        assert 729*(x**3+d*x*x+a*e*x) == x0**3+short_a*x0+short_b
        assert -4*short_a**3-27*short_b**2 == 9**6*(a*e)**2*disc


def verify_auxiliary_dimensions():
    n, N = 6000, 9000
    local = sum(min(N-j+1, 4*((n-j+1)//2)) for j in range(n))
    free = (N+1)*(N+2)//2-local
    for degree, beta in [(2, Fraction(-1, 10)), (3, Fraction(-3, 5))]:
        real = degree*sum((r-n)//(1-beta)+1 for r in range(n, N+1))
        assert free > real


def square_forms():
    # c=109, p=31 is an actual octic square. The conic parametrization below
    # supplies both signs, and odd and even primitive denominators.
    c, p = 109, 31
    y, v = c*c-8, (c*c-8)**2-112
    N = 1792*y+16512
    cofactor = exact_quotient(h(c), p*p)
    modulus = p*p
    trace = (4*pow(c*c, -1, modulus)-2) % modulus
    conjugate = ((trace*trace-2)*pow(trace, -1, modulus)) % modulus
    roots = {trace, (-trace) % modulus, conjugate, (-conjugate) % modulus}
    assert len(roots) == 4 and all(trace_quartic(z, 1) % modulus == 0 for z in roots)
    # Exhaust both factors of B^2 N to certify the smallest denominator.
    solutions = []
    for B in (1, 2, 3):
        value = B*B*N
        for e in range(1, isqrt(value)+1):
            if value % e:
                continue
            other = value//e
            r, rem = divmod(other-e, 2*p)
            if rem:
                continue
            for sign in (-1, 1):
                A, rem = divmod(B*v-sign*(e+r*p), p*p)
                if rem == 0 and gcd(A, B) == 1:
                    solutions.append((B, A, r))
    assert min(solutions) == (3, 437297, 85858)
    covered = set()
    count = 0
    for t, j, sign in product(range(1, 12), range(4), (-1, 1)):
        s = (-sign*v*t) % p + j*p
        if gcd(s, t) != 1:
            continue
        A = 2*s*t*v + sign*(s*s+N*t*t)
        B = 2*s*t*p*p
        r = p*abs(s*s-N*t*t)
        divisor = gcd(abs(A), B)
        A, B, r = A//divisor, B//divisor, exact_quotient(r, divisor)
        assert (p*A)**2 - 2*v*A*B + cofactor*B*B == r*r
        if B % p == 0:
            continue
        sign_B = 1 if B*v>A*p*p else -1
        e = abs(B*v-A*p*p)-r*p
        d = gcd(2, B)
        lam, b, E = 2//d, B//d, exact_quotient(e, d)
        assert E*(E+lam*r*p)==b*b*N and gcd(lam*r*p,b)==1
        m = exact_quotient(F(E,b,sign_B),p)
        n = exact_quotient(m+exact_quotient(r*derivative(E,b,sign_B),d),p)
        J = 2*lam*r*m-E*n
        cubic = (E*n+J)**2 + 4*lam*lam*r*r*J*E**3
        assert cubic % (b*b) == 0
        # Separate the complete prime-power factors of b supported on E.
        b1 = b
        while (part := gcd(b1, E)) > 1:
            b1 //= part
        b0 = b//b1
        assert E % b0**2 == 0 and J % b0**4 == 0
        assert gcd(b1, n*J*r*lam) == 1
        assert (p*lam*r+E) % b1**2 == 0
        assert (m+lam*r*E**3) % b1**2 == 0
        assert (n+(lam*r*E)**2) % b1**2 == 0
        assert (J+(lam*r)**2*E**3) % b1**2 == 0
        covered.add((sign_B, d))
        count += 1
    assert covered == set(product((-1, 1), (1, 2)))
    return count


def verify_parabola_coefficients():
    # The substitution has degree at most six in b, so seven evaluations
    # suffice to reconstruct it exactly for each parameter triple.
    count = 0
    for positive_c3, R, n, J in product((-1, 1), range(1, 5), range(1, 5), range(-4, 0)):
        c2, c3, c4 = -33024, positive_c3*3211264, -87015424
        u = Fraction(c2*n, 2*J)
        v = Fraction(3*c3, 2*c2)
        w = -Fraction(4*c2**3*J**2*R+c2**3*n**3-16*c2*c4*J**2*R+18*c3**2*J**2*R,
                      4*c2**3*J*R*n)
        # Coefficients of the residual cubic, in increasing order of degree.
        z = Fraction(n**3, R*J**2)
        t = Fraction(J, n)
        residual = [
            R*J*t**3*(84627647627264-686440370742378534*z+372010059848850291*z*z)
            / 732780028203917094,
            positive_c3*R*J*t**2*1568*(7710244864+1449190626456*z+170676802323*z*z)
            / 7339102499889,
            R*J*t*128*(183895679744+1862921758905*z) / 3969227961,
            positive_c3*R*J*802816*(45008+238521*z) / 79507,
        ]
        for b in range(7):
            E = u*b*b+v*b+w
            f = E**4+c2*b*b*E*E+c3*b**3*E+c4*b**4
            fp = 4*E**3+2*c2*b*b*E+c3*b**3
            actual = R*(n*(4*f-E*fp)-J*fp)-(E*n+J)**2
            assert actual == sum(coeff*b**i for i, coeff in enumerate(residual))
        assert 9*c3*c3-32*c2*c4 == 2**27*3*11*193
        count += 1
    return count


def verify_cubic_local_counts():
    count = 0
    for lam, r, n, J in product((1,2), range(1,4), range(-3,4), range(-3,4)):
        disc = 16*lam**2*r*r*J**4*(n**3-27*lam*lam*r*r*J*J)
        if not disc:
            continue
        for ell in (2,3,5,7):
            if (lam*r*n*J) % ell == 0:
                continue
            for j in (1,2):
                q = ell**(2*j)
                hits = sum(((n*z+J)**2+4*(lam*r)**2*J*z**3) % q == 0
                           for z in range(q))
                assert hits <= 6*isqrt(gcd(q, disc))
                count += 1
    return count


if __name__ == '__main__':
    verify_quartics()
    verify_pell()
    verify_auxiliary_dimensions()
    conics = square_forms()
    cubics = verify_cubic_local_counts()
    parabolas = verify_parabola_coefficients()
    print('Exact identities and elementary auxiliary dimensions passed.')
    print(f'{conics} primitive conic specializations, {cubics} local cubic counts and {parabolas} quartic branch checks passed.')
