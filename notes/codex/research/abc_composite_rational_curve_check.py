"""Finite tests for rational-curve composite bases and p-adic progression compression."""
from fractions import Fraction
from itertools import product
from math import factorial


def evaluate(coefficients, argument):
    out = 0
    for coefficient in reversed(coefficients):
        out = argument*out+coefficient
    return out


def compressed_classes(residues, prime, modulus):
    # Sibling classes represent their common parent exactly when all are present.
    count = 0
    current = set(residues)
    while modulus > 1:
        next_modulus = modulus//prime
        parents = {x % next_modulus for x in current}
        full = {p for p in parents if all(p+i*next_modulus in current for i in range(prime))}
        count += len(current)-prime*len(full)
        current, modulus = full, next_modulus
    return count+len(current)


def check_compression():
    cases = 0
    for degree in range(1, 5):
        for coefficients in product(range(-2,3), repeat=degree+1):
            if coefficients[-1] == 0:
                continue
            for prime, modulus in ((2,8),(2,16),(3,9),(3,27),(5,25)):
                roots = [x for x in range(modulus) if evaluate(coefficients,x)%modulus == 0]
                assert compressed_classes(roots, prime, modulus) <= degree
                cases += 1
    print(cases, "prime-power tests with bounded-degree polynomials")


def check_derivative():
    cases, composite = 0, 0
    for e in (2,3,4,5):
        # C=J^e, Q=J, M=1 and f=x. The integer-valued J has rational coefficients.
        for z in range(3, 500):
            q = z*(z-1)//2
            c_prime = e*q**(e-1)*Fraction(2*z-1,2)
            cleared = factorial(2*e)*c_prime
            assert cleared.denominator == 1 and cleared.numerator % q**(e-1) == 0
            cases += 1
            composite += any(q % n == 0 for n in range(2, 1+int(q**0.5)))
    print(cases, "derivative tests,", composite, "with composite bases")


def check_repeated_poles():
    # Norms in Z[sqrt(2)]. For norm-one u+v*s, dividing by its
    # conjugate is exactly squaring it, giving integral values on the charts.
    def multiply(left, right):
        a,b = left
        c,d = right
        return a*c+2*b*d, a*d+b*c

    t = (1,0)
    count = 0
    for _ in range(12):
        t = multiply(t,(3,2))
        u,v = t
        assert u*u-2*v*v == 1
        torus = multiply(t,t)
        value = (2,1)
        for k in range(1,9):
            value = multiply(value,torus)
            c,q = value
            assert c*c-2 == 2*q*q
            assert q < c < 2*q
            # The numerator pair represents (2+s)*(u+s*v)^(2*k).
            # Its U derivative is 2*k times the same power with one factor removed.
            previous_power = multiply(value, (u,-v))
            a_derivative = 2*k*previous_power[0]
            denominator_derivative = 2*k*u  # (u^2-2v^2)^k=1 at this point
            wronskian, remainder = divmod(a_derivative-c*denominator_derivative, v)
            assert remainder == 0 and wronskian == -4*k*q
            count += 1
    print(count, "two-pole points on the fixed irreducible quadratic, in chart degrees 2 through 16")


if __name__ == "__main__":
    check_compression()
    check_derivative()
    check_repeated_poles()
