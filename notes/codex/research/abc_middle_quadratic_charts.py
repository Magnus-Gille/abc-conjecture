"""Reproduce the exact exponents and the polynomial division in the quadratic charts.

Run with Python 3 and SymPy. The larger numerical parameter m specifies the degree
in the proof. Only the small polynomial examples are expanded by this checker.
"""
from fractions import Fraction
from math import isqrt
from sympy import Poly, Rational, symbols


def sqrt_upper(value, digits=12):
    scale = 10**digits
    floor = isqrt(value.numerator * scale**2 // value.denominator)
    upper = Fraction(floor + 1, scale)
    assert (upper - Fraction(1, scale))**2 <= value <= upper**2
    return upper


def exponent(kappa, coefficient_height, m):
    tau = max(kappa - 1, coefficient_height)
    weight = 2*m*tau + kappa
    next_weight = 2*(m+2)*tau + kappa
    surface = sqrt_upper(kappa*weight / (2*m + weight))
    curve = next_weight/m
    return surface + max(surface, curve) + 2*coefficient_height


def product(a, b):
    zero = a[0]*0
    values = [zero for _ in range(len(a) + len(b) - 1)]
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            values[i+j] += ai*bj
    return values


def readout(A, B, m):
    z = symbols("z")
    C = Poly(z**4 - 224*A**2*z**2 + 1792*A**3*z - 3968*A**4, z, domain="ZZ")
    zero, one = C*0, C*0 + 1
    d = [zero, C]
    s = [zero, -B*C.diff(), C]
    generators = [[one], d]
    for index in range(2, m+1):
        generators.append(product(generators[index-2], s))
    current = generators[m].copy()
    for index in range(m-1, 0, -1):
        leading = C**((index+1)//2)
        assert generators[index][-1] == leading
        quotient, remainder = current[index].div(leading, auto=False)
        for k, coefficient in enumerate(generators[index]):
            current[k] -= quotient*coefficient
        assert current[index] == remainder
    assert current[0].is_zero
    assert current[m] == C**(m//2)
    assert current[m-1] == -(m//2)*B*C.diff()*C**(m//2-1)
    assert all(f.degree() < 4*((k+1)//2) for k, f in enumerate(current[1:m], 1))
    return C, current


def octic(c):
    return c**8 - 32*c**6 + 160*c**4 - 256*c**2 + 128


def check_polynomials():
    examples = []
    for prime in (31, 97):
        roots = [c for c in range(1, 2*prime**2, 2) if octic(c) % prime**2 == 0]
        assert len(roots) == 8
        examples.extend((prime, c) for c in roots)
    for A, B in ((1, 1), (3, 2), (4, 7)):
        for m in (2, 4, 6, 8):
            C, coefficients = readout(A, B, m)
            for p, c in examples:
                x = B*p - A*c*c + 8*A
                assert int(C.eval(x-B*p)) == A**4*octic(c)
                assert int((C - B*p*C.diff()).eval(x)) % p**2 == 0
                numerator = sum(int(f.eval(x))*p**(m-i) for i, f in enumerate(coefficients))
                assert numerator % p**m == 0
    print("Three slopes, four readout orders and 16 distinct lifted roots passed.")



def quadratic_readout(u, v, b, m):
    """Lift and reduce the binary forms for the quadratic-irrational chart."""
    Y, p = symbols("Y p")
    g = Y**4 - 32*Y**3 + 160*Y**2 - 256*Y + 128
    K = Y**2 + u*Y*p + v*p**2

    def element(n, i):
        j = max(0, (m-i+1)//2)
        a = n-i-4*j
        assert a >= 0
        return Poly(p**i*g**j*Y**a, Y, p)

    def homogeneous_at_one(form, n):
        return Poly(sum(coefficient*Y**a for (a,i),coefficient in form.terms()
                        if a+i==n),Y)

    top = Poly(K**(m-1)*(Y**2-(m-1)*u*Y*p+b*p**2), Y, p)
    N = Poly(0, Y, p)
    for (a, i), coefficient in top.terms():
        assert i != 1
        N += coefficient*element(2*m, i)
    minpoly = Poly(K.subs(p,1), Y)
    for n in range(2*m-1,m+1,-1):
        rem = homogeneous_at_one(N,n).rem(minpoly**(n-m-1))
        for (a,), coefficient in rem.terms():
            N -= coefficient*element(n,n-a)
    assert Poly(N.as_expr().subs(p,0)-g**(m//2),Y).is_zero
    assert (homogeneous_at_one(N,2*m)-homogeneous_at_one(top,2*m)).is_zero
    for n in range(m+2,2*m+1):
        assert homogeneous_at_one(N,n).rem(minpoly**(n-m-1)).is_zero
    for i in range(m):
        coeff = Poly(sum(value*Y**a for (a,j),value in N.terms() if j==i),Y)
        assert coeff.rem(Poly(g,Y)**((m-i+1)//2)).is_zero
    return N


def check_quadratic():
    inputs = [(p,c) for p in (31,97) for c in range(1,2*p*p,2)
              if octic(c) % (p*p)==0]
    for u,v in ((-1,-1),(1,-3)):
        for b in (0,1):
            for m in (2,4,6):
                N = quadratic_readout(u,v,b,m)
                for p,c in inputs:
                    num = sum(int(k)*(c*c)**a*p**i for (a,i),k in N.terms())
                    assert num % p**m==0
    for m in (2,4,6):
        N = quadratic_readout(Rational(-4,3), Rational(-2,3), 1, m)
        integer_form = 3**(2*m)*N
        assert all(coefficient.is_Integer for coefficient in integer_form.coeffs())
        for p,c in inputs:
            value = sum(int(k)*(c*c)**a*p**i for (a,i),k in integer_form.terms())
            assert value % p**m==0
    print("Three quadratic slopes including a nonmonic form and 16 lifts passed.")


def mixed_bound(beta, m):
    """Finite determinant bound from the nested real jet conditions."""
    a = 1 - beta
    length = m*m + m + 1
    codimension = [0]
    for j in range(1, 2*m+1):
        count = (j*a.denominator + a.numerator - 1) // a.numerator
        codimension.append(codimension[-1] + count)
    weights = rank = 0
    for w in range(-m, m+1):
        new_rank = max(0, length - codimension[m-w])
        weights += (new_rank-rank)*w
        rank = new_rank
    assert rank == length
    full_weight = 2*weights + Fraction(length,2)
    remaining = 2*length
    degree = valuation = 0
    while remaining:
        multiplicity = min(remaining, degree+1)
        valuation += degree*multiplicity
        remaining -= multiplicity
        degree += 1
    top = max(Fraction(0), full_weight/valuation)
    return 2*(top + max(top, Fraction(1,8)))


def bounded_strip_upper(m):
    # The beta=0 multiplicative rank refinement, at finite readout degree.
    length = m*m + m + 1
    rank = weights = 0
    for w in range(-m, m+1):
        t = min(m//2, max(0, -m-3*w))
        suborder = m - 2*t
        gap = max(0, suborder-(w+t))
        count = gap*(gap+1)//2
        new_rank = max(rank, suborder*(suborder+1)+1-count)
        weights += (new_rank-rank)*w
        rank = new_rank
    assert rank == length
    full_weight = 2*weights + Fraction(length,2)
    remaining = 2*length
    degree = valuation = 0
    while remaining:
        multiplicity = min(remaining, degree+1)
        valuation += degree*multiplicity
        remaining -= multiplicity
        degree += 1
    top = full_weight/valuation
    return 2*(top + max(top, Fraction(1,8)))


if __name__ == "__main__":
    sharp = bounded_strip_upper(25000)
    assert sharp < Fraction(".3335")
    print(f"bounded real strip, refined exponent <= {float(sharp):.12f}")
    for beta, target in (("-0.125",".251"),("0",".336"),(".25",".551"),(".49",".981")):
        result = mixed_bound(Fraction(beta), 25000)
        assert result < Fraction(target), (beta,result)
        print(f"arbitrary real slope, beta={beta}, exponent <= {float(result):.12f}")
    check_quadratic()
    check_polynomials()
    for kappa, eta, m, target in (
        ("1", "0", 2000, ".032"),
        ("1.10", "0", 500, ".637"),
        ("1.24", "0", 5000, ".981"),
        ("1.13", ".13", 5000, ".982"),
    ):
        result = exponent(Fraction(kappa), Fraction(eta), m)
        assert result < Fraction(target), (kappa, eta, m, result)
        print(f"kappa={kappa}, eta={eta}, m={m}, exponent <= {float(result):.12f}")
