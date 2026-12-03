"""Finite exact checks for the central octic roots and moving rational pencil."""
from fractions import Fraction
from math import comb, gcd


def g(a, e):
    return e**4 - 32*a*e**3 + 160*a*a*e*e - 256*a**3*e + 128*a**4


def g_e(a, e):
    return 4*e**3 - 96*a*e**2 + 320*a*a*e - 256*a**3


def times(x, y, d, modulus):
    u, v = x
    r, s = y
    return ((u*r+d*v*s) % modulus, (u*s+v*r) % modulus)


def power(x, n, d, modulus):
    acc = (1, 0)
    while n:
        if n & 1:
            acc = times(acc, x, d, modulus)
        x = times(x, x, d, modulus)
        n //= 2
    return acc


def legendre(a, p):
    s = pow(a % p, (p-1)//2, p)
    return -1 if s == p-1 else s


def fermat_quotient(n, p):
    return (pow(n, p-1, p*p)-1)//p


def finite_log_target(w, radicand, p):
    v = times(w, w, radicand, p)
    term = (1, 0)
    total = [0, 0]
    for j in range(1, p):
        term = times(term, v, radicand, p)
        scale = (1 if j % 2 else -1)*pow(j, -1, p)
        for i in range(2):
            total[i] = (total[i] + scale*term[i]) % p
    v_to_p = power(v, p, radicand, p)
    denominator = ((1+v_to_p[0]) % p, v_to_p[1])
    inverse = power(denominator, p*p-2, radicand, p)
    assert times(inverse, denominator, radicand, p) == (1, 0)
    value = times(total, inverse, radicand, p)
    assert value[1] == 0
    return (fermat_quotient(2, p)-value[0]) % p


primes = [31, 97, 127, 193]
roots_checked = 0
pencils_checked = 0
for p in primes:
    modulus = p*p
    first_roots = [r for r in range(p) if g(1, r*r) % p == 0]
    assert len(first_roots) == 8
    quotient_targets = []
    for r in first_roots:
        first_value = g(1, r*r)
        derivative = 2*r*g_e(1, r*r)
        j = -(first_value//p)*pow(derivative, -1, p) % p
        c = r+p*j
        assert g(1, c*c) % modulus == 0
        first_inverse = pow(c, -1, p)
        target = finite_log_target((first_inverse, first_inverse), 1-c*c, p)
        quotient_targets.append(target)
        for offset in (0, 1, p-1):
            t = (c+p*offset) % modulus
            inv = pow(t, -1, modulus)
            radicand = 1-t*t
            chi = legendre(radicand, p)
            assert chi in (-1, 1) and (p-chi) % 32 == 0
            z = (inv, inv)
            lift = g(1, t*t) % modulus == 0
            assert (power(z, 16, radicand, modulus) == (modulus-1, 0)) == lift
            assert (power(z, p-chi, radicand, modulus) == (1, 0)) == lift
            assert (fermat_quotient(t, p) == target) == lift
            roots_checked += 1
        for a in range(1, 30):
            # Nearby denominators can be used to test the algebra irrespective of size.
            for b in range(max(1, (a*c*c)//p-1), (a*c*c)//p+3):
                if gcd(a, b) != 1:
                    continue
                e = a*c*c-b*p
                assert gcd(a, e) == 1
                val = g(a, e)
                derivative = g_e(a, e)
                m, remainder = divmod(val, p)
                assert remainder == 0 and m != 0 and gcd(a, m) == 1
                k, remainder = divmod(m+b*derivative, p)
                assert remainder == 0
                assert k*val-m*b*derivative == m*m
                assert (b*e**3+m) % a == 0
                assert (k*e-3*m*b) % a == 0
                assert (k*e**4+3*m*m) % a == 0
                if a % 3 == 0:
                    assert k % 3 == 0
                    assert gcd(a//3, k//3) == 1
                pencils_checked += 1

    assert (sum(quotient_targets) - 7*fermat_quotient(2,p)) % p == 0

assert Fraction(1, 2) + 9*Fraction(1, 18) == 1
assert 4*Fraction(5, 9)-2 == Fraction(2, 9)
assert Fraction(2, 9)/Fraction(5, 9) == Fraction(2, 5) > Fraction(3, 8)
assert 9*Fraction(1, 12) == Fraction(3, 4)
assert sum(max(8-4*k, 4-(4*k)//8) for k in range(1, 7)) == 15
print(f"Verified the torus and finite-log criteria for the lift and two adjacent nonlifts in {roots_checked} tests.")
print(f"Verified the Hensel pencil, surface and divisibilities in {pencils_checked} cases.")
print("Checked the endpoint exponents and the radical-lcm constant.")

# Independently enumerate the smallest reported shell. Iterate all signed divisors
# in range, all b, and evaluate G(a, e+b*p) directly modulo p squared.
# This bypasses the C++ numerator/derivative and inverse-mod-a filters.
split_quotients = 0
lifted_numerators = 0
x, h = 256, 16
for a in range(1, h+1):
    for e in range(-h, h+1):
        if gcd(a, e) != 1:
            continue
        value = g(a, e)
        for abs_m in range(1, 578):
            p, remainder = divmod(abs(value), abs_m)
            if remainder or not (x*x < p <= 2*x*x) or p % 32 not in (1, 31):
                continue
            split_quotients += 1
            for b in range(1, 4*a+2):
                if gcd(a, b) == 1 and (e+b*p) % a == 0:
                    lifted_numerators += g(a, e+b*p) % (p*p) == 0
assert (split_quotients, lifted_numerators) == (18, 0)
print("Independently checked 18 split-class quotients and zero lifts in the X=256 shell.")

# Sign changes and an exact remainder test for the nonzero line resultant.
# The critical cubic is monic, so its quotient ring uses integral reductions.

sample_x = [Fraction(0), Fraction(6,5), Fraction(2), Fraction(4), Fraction(32)]
assert [g(1, x) > 0 for x in sample_x] == [True, False, True, False, True]
critical_cubic = [-64, 80, -24, 1]
assert all(sum(c*j**i for i, c in enumerate(critical_cubic)) % 3 for j in range(3))
line_tests = 0
for v_a in range(-3, 4):
    for v_e in range(-3, 4):
        if gcd(v_a, v_e) != 1:
            continue
        for t in (1, 2, 7):
            for m in (1, -3, 16, -31, 128):
                for k in (-19, -1, 0, 1, 7):
                    # R = k t^4 g(U) - m^2 (v_a U-v_e)^4
                    target = [k*t**4*c - m*m*comb(4,i)*v_a**i*(-v_e)**(4-i)
                              for i, c in enumerate([128, -256, 160, -32, 1])]
                    for degree in (4,3):
                        lead = target[degree]
                        for i, c in enumerate(critical_cubic):
                            target[degree-3+i] -= lead*c
                    assert any(target[:3])
                    line_tests += 1
assert Fraction(1,2) + 7*Fraction(1,14) == 1
assert Fraction(1,2) + Fraction(1,14) == Fraction(4,7)
print(f"Verified the critical cubic and {line_tests} exact resultant nonvanishing tests.")


def homogeneous_chebyshev(index, a, b):
    previous, current = 1, a
    for _ in range(1, index):
        previous, current = current, 2*a*current-b*b*previous
    return current


# Nonzero witness off the central scale exercises the positive arm of the lift.
assert g(1, 109**2) % (31**2) == 0
assert g(1, 109**2) % (31**3) != 0

small_index_cases = 0
for index in range(3, 16, 2):
    constant = 2**(index-1)
    candidates = {2, 6}
    candidates.update(b for b in range(1, constant+2, 2)
                      if (constant-1) % b == 0 or (constant+1) % b == 0)
    for b in candidates:
        value = homogeneous_chebyshev(index, 1, b)
        if value and b**index % value == 0 and b**index//value % 2:
            assert b <= 2 and abs(b**index//value) == 1
        small_index_cases += 1
print(f"Checked {small_index_cases} pairs in the small-index reciprocal Chebyshev reduction.")
