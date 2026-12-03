"""Finite checks of the local-class and derivative identities, using only Python 3."""

from itertools import product
from math import comb, factorial


def evaluate(coefficients, x):
    value = 0
    for coefficient in reversed(coefficients):
        value = value*x+coefficient
    return value


def exact_classes(coefficients, prime, exponent):
    """Compress all roots modulo p**e to their maximal full residue classes."""
    modulus = prime**exponent
    roots = {y for y in range(modulus) if evaluate(coefficients, y) % modulus == 0}
    pending = {(residue, modulus) for residue in roots}
    size = modulus
    while size > 1:
        parent_size = size//prime
        parents = {residue % parent_size for residue, m in pending if m == size}
        for parent in parents:
            children = {(parent+i*parent_size, size) for i in range(prime)}
            if children <= pending:
                pending.difference_update(children)
                pending.add((parent, parent_size))
        size = parent_size
    assert {y for residue, m in pending for y in range(residue, modulus, m)} == roots
    return sorted(pending)


def verify_local_classes():
    checked = 0
    for degree in range(1, 5):
        for lower in product((-2, 0, 3), repeat=degree):
            coefficients = (*lower, 1)
            for prime, exponent in ((2, 7), (3, 5), (5, 3)):
                modulus = prime**exponent
                classes = exact_classes(coefficients, prime, exponent)
                assert len(classes) <= degree
                for residue, period in classes:
                    # Coefficients of d! J(residue + period*z)/modulus.
                    for i in range(degree+1):
                        coefficient = sum(coefficients[k]*comb(k, i)*residue**(k-i)*period**i
                                          for k in range(i, degree+1))
                        assert factorial(degree)*coefficient % modulus == 0
                checked += 1
    return checked


def verify_polynomial_lift():
    h = (128, 0, -256, 0, 160, 0, -32, 0, 1)
    dh = tuple(i*a for i, a in enumerate(h) if i)
    denominator = 16384
    inverse = (0, -3440, 0, 3992, 0, -1014, 0, 33)
    # C = t - h(t)*inverse(t)/denominator, with C'(t) = h(t)*R(t)/denominator.
    numerator = (0, 456704, 0, -1391616, 0, 1702144, 0, -1012608, 0,
                 301872, 0, -41720, 0, 2070, 0, -33)
    d_numerator = tuple(i*a for i, a in enumerate(numerator) if i)
    derivative_cofactor = (3568, 0, -25480, 0, 11070, 0, -495)
    # Monic polynomial division verifies the inverse identity in Z[t]/(h).
    inverse_test = [0]*(len(dh)+len(inverse)-1)
    for i, a in enumerate(dh):
        for j, b in enumerate(inverse):
            inverse_test[i+j] += a*b
    inverse_test[0] -= denominator
    for top in range(len(inverse_test)-1, len(h)-2, -1):
        multiple = inverse_test[top]
        for i, coefficient in enumerate(h):
            inverse_test[top-len(h)+1+i] -= multiple*coefficient
    assert not any(inverse_test)
    for t in range(-65, 66):
        ht = evaluate(h, t)
        n = evaluate(numerator, t)
        assert n == denominator*t-ht*evaluate(inverse, t)
        assert evaluate(d_numerator, t) == ht*evaluate(derivative_cofactor, t)
        assert (evaluate(dh, t)*evaluate(inverse, t)-denominator) % ht == 0
        value = sum(a*n**i*denominator**(8-i) for i, a in enumerate(h))
        assert value % (ht*ht) == 0
    return len(range(-65, 66))


if __name__ == '__main__':
    print('monic polynomial/prime-power cases:', verify_local_classes())
    print('exact derivative and lifted-value specializations:', verify_polynomial_lift())
