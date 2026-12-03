"""Finite exact checks for the W4 octic twist note. Python 3 standard library."""
from fractions import Fraction
from itertools import product
from math import isqrt, prod


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])


def scale(a, k):
    return trim([k * x for x in a])


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return trim(c)


def power(a, n):
    b = [1]
    for _ in range(n):
        b = mul(b, a)
    return b


def deriv(a):
    return trim([i * a[i] for i in range(1, len(a))] or [0])


def value(a, x):
    acc = 0
    for coefficient in reversed(a):
        acc = acc*x + coefficient
    return acc


def sylvester_resultant(a, b):
    # Fixed degrees are allowed even when the leading coefficient vanishes
    # after specializing a parameter.
    n, m = len(a) - 1, len(b) - 1
    matrix = []
    for poly, rows in ((a, m), (b, n)):
        for i in range(rows):
            matrix.append([0]*i + list(reversed(poly)) + [0]*(rows-1-i))
    sign, previous = 1, 1
    order = len(matrix)
    for k in range(order-1):
        pivot_row = next((r for r in range(k, order) if matrix[r][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            matrix[k], matrix[pivot_row] = matrix[pivot_row], matrix[k]
            sign *= -1
        pivot = matrix[k][k]
        for i in range(k+1, order):
            for j in range(k+1, order):
                numerator = matrix[i][j]*pivot - matrix[i][k]*matrix[k][j]
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                matrix[i][j] = quotient
        previous = pivot
    return sign*matrix[-1][-1]


def monic_remainder_mod_3(f, g):
    r = trim([c % 3 for c in f])
    while r != [0] and len(r) >= len(g):
        term = [0]*(len(r)-len(g)) + [r[-1]]
        r = trim([c % 3 for c in add(r, scale(mul(g, term), -1))])
    return r


def homogenized(f, a, b):
    n = len(f)-1
    return sum(c*a**i*b**(n-i) for i, c in enumerate(f))


g = [128, -256, 160, -32, 1]
h = [128, 0, -256, 0, 160, 0, -32, 0, 1]
dg = deriv(g)
H = add(scale(power(dg, 2), 3), scale(mul(g, deriv(dg)), -4))
G = add(mul(dg, H), scale(mul(g, deriv(H)), -1))
assert scale(power(G, 2), 3) == add(add(power(H, 3), scale(mul(power(g, 2), H), -122880)),
                                    scale(power(g, 3), 14680064))
assert add(H, scale(g, -256)) == scale(mul([0, 0, 1], power([-2, 1], 2)), 1536)
assert sylvester_resultant(g, deriv(g)) == 2**29
print("Elliptic quotient identities and discriminant verified coefficient by coefficient.")

# A nonintegral witness, with a square divisor 31^2 and no other square divisor.
u, y = 109**2, 31
D = 1151 * 13249 * 1355999
assert D*y*y == value(g, u)
for prime in (1151, 13249, 1355999):
    assert all(prime % d for d in range(2, 1 + isqrt(prime)))
x = Fraction(8*u**2*(u-2)**2, y*y)
point_y = Fraction(value(G, u), 1536 * y**3)
assert point_y**2 == x**3 + 4*D*x*x + 2*D*D*x
assert x.denominator == y*y
x_translated = 2*D*D/x
assert x_translated == Fraction(D*y, 2*u*(u-2))**2
assert x_translated.denominator == (2*u*(u-2))**2
print("c=109: squarefree kernel, elliptic point and both exact denominators verified.")

quartics = []
for k, a0, disc in [(-6, 1, 2**17), (-2, -1, 2**11), (2, -1, 2**11)]:
    for s in (-1, 1):
        f = [a0, 4*s, k, -4*s, 1]
        quartics.append(f)
        assert sylvester_resultant(f, deriv(f)) == disc
        for degree in (1, 2):
            for coeff in product(range(3), repeat=degree):
                divisor = list(coeff) + [1]
                assert monic_remainder_mod_3(f, divisor) != [0]
for w in range(-32, 33):
    lhs = sylvester_resultant(h, [a*w**i for i, a in enumerate(h)])
    rhs = 2**56 * (w-1)**8 * (w+1)**8 * prod(value(f, w)**2 for f in quartics)
    assert lhs == rhs
print("Six ratio quartics are irreducible modulo 3 with the claimed discriminants.")
print("65 resultant evaluations certify the polynomial identity of degree at most 64.")
assert value(h, 109) % 31**2 == value(h, 141) % 31**2 == 0
targets = [homogenized(f, 141, 109) for f in quartics]
assert [k for k in targets if k % 31**2 == 0] == [-389016644]
print("c=109, c'=141, p=31: one specific ratio quartic is divisible by 31^2.")

# A moving monic quartic P_t taking squares at the eight zeros of h.
Q = [-48, 0, -16, 0, 1]
assert add(power(Q, 2), scale(h, -1)) == [2176, 0, 1792]
for j in range(1, 11):
    t = Fraction(j, 2)
    A = -16 + 1792/t**2
    B = -48 + t**2/4 + 2176/t**2
    assert scale([B, 0, A, 0, 1], t**2) == add(power(add(Q, [t**2/2]), 2), scale(h, -1))
    assert 4*t*t*B == t**4-192*t*t+8704
    assert t**4*(A*A-4*B) == -(t*t-128)*(t**4-320*t*t+25088)
for q in ([8704, 0, -192, 0, 1], mul([-128, 0, 1], [25088, 0, -320, 0, 1])):
    assert sylvester_resultant(q, deriv(q)) != 0
print("Quartic square pencil and both nonsquare radicands verified.")

# Valuation checks for the simple-prime-mass divisibility and the exact exceptional exponent.
for exponent in range(2, 40):
    kernel_exp = exponent % 2
    assert 3*kernel_exp <= exponent
    assert (2 + 3*kernel_exp <= exponent) == (exponent != 3)
assert Fraction(4)*(1-Fraction(10, 13)) == Fraction(12, 13)
assert Fraction(2)*(1-Fraction(5, 9)) == Fraction(8, 9)
assert (8-2*Fraction(17, 10))/5+Fraction(1, 20) == Fraction(97, 100)
assert (8-2*Fraction(23, 10))/4+Fraction(1, 10) == Fraction(19, 20)
assert (8-3*Fraction(33, 20))/2 == Fraction(61, 40)
print("Power exponents and the exceptional valuation three verified.")
