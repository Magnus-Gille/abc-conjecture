"""Finite certificates for the odd consecutive-seed octic cofactor descent.

Python 3, standard library. The optional sibling C++ verifier checks that the
odd-place table is exhaustive to the proved Weil cutoff.
"""
from fractions import Fraction
from math import gcd, isqrt


MASK_TABLE = {
    7: (2, 3), 17: (4, 9), 31: (8, 37), 47: (4, 15), 97: (8, 88),
    127: (8, 107), 191: (8, 140), 193: (8, 146), 223: (8, 147),
    257: (8, 175), 353: (8, 195), 383: (8, 217), 449: (8, 227),
    479: (8, 214), 577: (8, 233), 607: (8, 232), 641: (8, 247),
    673: (8, 238), 769: (8, 246), 863: (8, 246), 929: (8, 252),
    991: (8, 251), 1087: (8, 251), 1151: (8, 252), 1153: (8, 250),
    1217: (8, 255), 1249: (8, 255), 1279: (8, 255), 1439: (8, 255),
    1601: (8, 255), 1823: (8, 255), 3583: (8, 255),
}


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def quartic(u):
    return u**4 - 32*u**3 + 160*u*u - 256*u + 128


def h(c):
    return quartic(c*c)


def psi(a):
    return a**8 - 8*a**6 + 20*a**4 - 16*a*a + 2


def masks_at(p, g):
    squares = {i*i % p for i in range(p)}
    if g == 8:
        a = next(i for i in range(p) if psi(i) % p == 0)
        roots = []
        for _ in range(8):
            roots.append(2*pow(a, -1, p) % p)
            a = (a**3-3*a) % p
        assert len(set(roots)) == 8 and all(h(r) % p == 0 for r in roots)
        def factors(c):
            return [c-r for r in roots]
    elif g == 4:
        roots = [u for u in range(p) if quartic(u) % p == 0]
        assert len(roots) == 4
        def factors(c):
            return [c*c-r for r in roots]
    else:
        root2 = next(i for i in range(p) if i*i % p == 2)
        def factors(c):
            a, b = c**4-16*c*c+16, 8*(c*c-1)
            return [a-b*root2, a+b*root2]
    masks = set()
    for c in range(p):
        values = [v % p for v in factors(c)]
        mask = sum((v not in squares) << j for j, v in enumerate(values))
        zero = sum((v == 0) << j for j, v in enumerate(values))
        assert zero.bit_count() <= 1
        masks.update((mask, mask | zero))
    return masks


# Arithmetic in (Z/8)[a]/(Psi(a)). All vectors are ordered by ascending powers.
ONE = (1, 0, 0, 0, 0, 0, 0, 0)
ALPHA = (0, 1, 0, 0, 0, 0, 0, 0)
DEPTHS = (1, 3, 5, 7, 9, 11, 13, 15, 16)


def add(a, b):
    return tuple((x+y) % 8 for x, y in zip(a, b))


def mul(a, b):
    coeff = [0]*15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coeff[i+j] += x*y
    for i in range(14, 7, -1):
        coeff[i-8] -= 2*coeff[i]
        coeff[i-4] -= 20*coeff[i]
    return tuple(x % 8 for x in coeff[:8])


def power(a, n):
    result = ONE
    while n:
        if n & 1:
            result = mul(result, a)
        a = mul(a, a)
        n >>= 1
    return result


def sigma(a):
    beta = (0, 5, 0, 1, 0, 0, 0, 0)  # a -> a^3 - 3a
    result = (0,)*8
    for t in reversed(a):
        result = add(mul(result, beta), (t, 0, 0, 0, 0, 0, 0, 0))
    return result


def valuation(a):
    return min([24] + [8*((x & -x).bit_length()-1)+i
                       for i, x in enumerate(a) if x])


UNITS = {j: add(ONE, power(ALPHA, j)) for j in range(1, 17)}


def dyadic_mask(u):
    assert u[0] & 1
    mask = 0
    for j in range(1, 17):
        depth = valuation(add(u, (7, 0, 0, 0, 0, 0, 0, 0)))
        assert depth >= j
        if depth > j:
            continue
        if j in DEPTHS:
            mask |= 1 << DEPTHS.index(j)
            u = mul(u, UNITS[j])
        else:
            u = mul(u, power(UNITS[j//2], 2))
    return mask


def dyadic_data():
    columns = [dyadic_mask(sigma(UNITS[j])) for j in DEPTHS]
    assert columns == [55, 446, 76, 504, 48, 224, 192, 128, 256]
    norm_residues, relative_real = [], []
    for j in DEPTHS:
        u, value, relative = UNITS[j], ONE, ONE
        for k in range(8):
            value = mul(value, u)
            if k % 2 == 0:
                relative = mul(relative, u)
            u = sigma(u)
        assert value[1:] == (0,)*7
        norm_residues.append(value[0])
        # sqrt(2)=a^4-4a^2+2, so the real coefficient is c0-2*c4.
        relative_real.append((relative[0]-2*relative[4]) % 8)
    assert norm_residues == [7]+[1]*8
    assert relative_real[1:] == [5]+[1]*7

    def act(mask):
        value = 0
        for i, column in enumerate(columns):
            if mask & (1 << i):
                value ^= column
        return value

    # -theta mod 8, since theta = -a^7+8a^5-20a^3+16a.
    candidates = [dyadic_mask((c, 0, 0, 4, 0, 0, 0, 1)) for c in (1,3,5,7)]
    assert candidates == [8,264,264,8]
    orbit = set(candidates)
    for _ in range(7):
        orbit |= {act(m) for m in orbit}
    assert len(orbit) == 16
    full = set(range(512))
    norm_plus = {m for m in full if not m & 1}
    for space, size, allowed, total in [(full,128,2,2), (norm_plus,64,2,4)]:
        image = {act(m)^m for m in space}
        assert len(image) == size
        coset = lambda m: min(m^n for n in image)
        assert len({coset(m) for m in candidates}) == allowed
        assert len({coset(m) for m in norm_plus}) == total
    return len(orbit), len(norm_plus)


def genus_two_counts(p):
    squares = {x*x % p for x in range(1,p)}
    chi = lambda z: 0 if z % p == 0 else (1 if z % p in squares else -1)
    delta = next(x for x in range(2,p) if chi(x) < 0)
    def ff_mul(a, b):
        return ((a[0]*b[0]+delta*a[1]*b[1]) % p, (a[0]*b[1]+a[1]*b[0]) % p)
    def value(x):
        v = (2,0)
        for b in (-16,40,-32,4,0):
            i,j = ff_mul(v,x)
            v = ((i+b) % p,j)
        return v
    n1 = p+1+sum(chi(value((x,0))[0]) for x in range(p))
    n2 = p*p+1
    for r in range(p):
        for s in range(p):
            a,b = value((r,s))
            n2 += chi(a*a-delta*b*b)
    return n1,n2


def main():
    for p in range(3,53,2):
        if prime(p):
            assert {1,p-1} <= {pow(h(c)%p, (p-1)//2, p) for c in range(p)}
    assert genus_two_counts(3) == (4,10)
    assert genus_two_counts(7) == (12,54)
    orbit_size, norm_plus = dyadic_data()
    fraction = Fraction(orbit_size,norm_plus)
    for p, (g,n) in MASK_TABLE.items():
        assert prime(p)
        masks = masks_at(p,g)
        assert len(masks) == n
        assert {m.bit_count()%2 for m in masks} == {0,1}
        if p == 31:
            rotations = set(masks)
            for _ in range(7):
                rotations |= {(m>>1)|((m&1)<<7) for m in rotations}
            assert len(rotations) == 180 and 0 not in rotations
        fraction *= Fraction(n,1<<g)
    print('dyadic classes',orbit_size,'of',norm_plus)
    print('odd places with losses',len(MASK_TABLE))
    print('relative prime sieve density',fraction,float(fraction))
    print('genus two (#F3,#F9); (#F7,#F49)',genus_two_counts(3),genus_two_counts(7))

if __name__ == '__main__':
    main()
