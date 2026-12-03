"""Independently verify the minimum positive odd-seed octic kernel from norm generators."""
from argparse import ArgumentParser
from ast import literal_eval
import gzip
from functools import lru_cache
from itertools import product
from math import isqrt, prod
from pathlib import Path

BOUND = 65536
# Monic minimal polynomial of alpha, ascending coefficients.
PSI = (2, 0, -16, 0, 20, 0, -8, 0, 1)
ONE = (1, 0, 0, 0, 0, 0, 0, 0)


def value(coef, x, modulus):
    result = 0
    for a in reversed(coef):
        result = (result*x+a) % modulus
    return result


def homogeneous(coef, x, den):
    degree = len(coef)-1
    return sum(a*x**i * den**(degree-i) for i, a in enumerate(coef))


def isolate_roots():
    den = 16
    edges = [i for i in range(-2*den, 2*den)
             if homogeneous(PSI, i, den)*homogeneous(PSI, i+1, den) < 0]
    assert len(edges) == 8
    for _ in range(32):
        den *= 2
        edges = [2*i if homogeneous(PSI, 2*i, den)*homogeneous(PSI, 2*i+1, den)<0
                 else 2*i+1 for i in edges]
    return edges, den


def determinant(matrix):
    rows = [list(row) for row in matrix]
    sign, previous = 1, 1
    for j in range(len(rows)-1):
        if rows[j][j] == 0:
            k = next(k for k in range(j+1, len(rows)) if rows[k][j])
            rows[j], rows[k] = rows[k], rows[j]
            sign *= -1
        pivot = rows[j][j]
        for k in range(j+1, len(rows)):
            for i in range(j+1, len(rows)):
                num = pivot*rows[k][i] - rows[k][j]*rows[j][i]
                rows[k][i], rem = divmod(num, previous)
                assert rem == 0
        previous = pivot
    return sign*rows[-1][-1]


def verify_generator(q, beta, edges, den):
    assert len(beta) == 8 and all(type(x) is int for x in beta)
    deriv = sum(i*abs(beta[i])*2**(i-1) for i in range(1,8))
    assert all(homogeneous(beta, t, den)>deriv*den**6 for t in edges)
    # Columns (here transposed) for multiplication by beta on its integral power basis.
    rows = [beta]
    for _ in range(7):
        row = rows[-1]
        rows.append(tuple(a-row[-1]*b for a,b in zip((0,)+row[:7], PSI[:8])))
    assert determinant(rows) == q


def primes(n):
    ok = bytearray([1])*(n+1)
    ok[:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if ok[p]:
            ok[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(2,n+1) if ok[p]]


@lru_cache(None)
def roots(p):
    def trace8(r):
        for _ in range(3):
            r = (r*r-2)%p
        return r
    if p%32 == 1:
        a = next(a for a in range(2,p) if pow(a,(p-1)//2,p)==p-1)
        z = pow(a,(p-1)//32,p)
        r = (z+pow(z,-1,p))%p
    else:
        assert p%32 == 31
        r = 0
        for _ in range(3):
            r = pow((2+r)%p,(p+1)//4,p)
    assert trace8(r) == 0
    seq = [r]
    for _ in range(7):
        r = (r*r*r-3*r)%p
        seq.append(r)
    assert len(set(seq)) == 8 and all(value(PSI,t,p)==0 for t in seq)
    return tuple(seq)


@lru_cache(None)
def local_compatibility(p):
    rr = roots(p)
    theta = tuple(2*pow(t,-1,p)%p for t in rr)
    def character(t):
        result = pow(t%p,(p-1)//2,p)
        return -1 if result==p-1 else result
    def signs(t):
        return tuple(character(t-y) for y in theta)
    return theta, signs, character


@lru_cache(None)
def possible_masks(p):
    _, signs, _ = local_compatibility(p)
    return {tuple(bits) for t in range(p) for bits in
            product(*[(s,) if s else (-1,1) for s in signs(t)])}


def check(factors, generators, auxiliary):
    options = list(product(range(8),repeat=len(factors)))
    for p in (*factors, *auxiliary):
        if not options:
            break
        theta, signs, character = local_compatibility(p)
        vals = [[value(generators[q],t,p) for t in roots(p)] for q in factors]
        ramified = p in factors
        if not ramified:
            allowed = possible_masks(p)
        left = []
        for rotations in options:
            elements = tuple(prod(v[(k+r)%8] for r,v in zip(rotations, vals))%p
                             for k in range(8))
            chars = tuple(character(e) for e in elements)
            if ramified:
                assert elements.count(0) == 1
                valid = chars == signs(theta[elements.index(0)])
            else:
                valid = chars in allowed
            if valid:
                left.append(rotations)
        options = left
    return len(options)


def main():
    for c in range(7, 33, 2):
        h = c**8-32*c**6+160*c**4-256*c**2+128
        assert h > 0 and isqrt(h)**2 != h
    source = Path(__file__).with_name("abc_octic_positive_generators_65536.txt")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--generators", type=Path, default=source)
    parser.add_argument("--bound", type=int, default=BOUND)
    parser.add_argument("--aux-limit", type=int, default=577)
    args = parser.parse_args()
    source = args.generators
    generators = {}
    edges, den = isolate_roots()
    contents = gzip.decompress(source.read_bytes()).decode() if source.suffix==".gz" else source.read_text()
    for line in contents.splitlines():
        p, values = line.split(maxsplit=1)
        p = int(p)
        assert p not in generators
        generators[p] = tuple(literal_eval(values))
        verify_generator(p, generators[p], edges, den)
    allowed_primes = {p for p in primes(args.bound) if p%32 in (1,31)}
    assert set(generators) == allowed_primes
    # Enumerate squarefree admissible kernels by a multiplicative sieve.
    candidates = []
    ordered = sorted(allowed_primes)
    def extend(d, factors, start):
        for i in range(start,len(ordered)):
            p = ordered[i]
            n = p*d
            if n>args.bound:
                break
            enlarged = factors+(p,)
            if n%32==1:
                candidates.append(enlarged)
            extend(n,enlarged,i+1)
    extend(1,(),0)
    aux = sorted(p for p in allowed_primes if p<=args.aux_limit)
    survivors = sorted(prod(f) for f in candidates if check(f,generators,aux))
    if args.bound==2371777 and args.aux_limit>=1500:
        assert len(candidates) == 12358
        assert survivors == [1815361, 2371777]
        assert check((193,12289),generators,aux)==1
        # O_K/2 = F_2[a]/a^8; even powers span its squares.
        beta = generators[1815361]
        assert all(beta[i]%2==0 for i in (1,3,5,7))
        # Hence every conjugate of beta is square mod 2. But c-theta has a^7 coefficient 1.
        assert PSI[:-1] == (2,0,-16,0,20,0,-8,0) and all(j%2==0 for j in PSI[:-1])
        theta = (0,16,0,-20,0,8,0,-1)
        # alpha * theta = 2 using the minimal polynomial, and theta mod 2 is alpha^7.
        alpha_theta = tuple(a-theta[-1]*b for a,b in zip((0,)+theta[:7],PSI[:8]))
        assert alpha_theta == (2,0,0,0,0,0,0,0)
        assert tuple(x%2 for x in theta) == (0,0,0,0,0,0,0,1)
        survivors.remove(1815361)
    if args.bound==BOUND:
        assert len(candidates)==443 and not survivors
    assert 7**8-32*7**6+160*7**4-256*7**2+128 == 193*12289
    assert check((193,12289),generators,aux)>0
    print(len(generators), "positive norm generators,", len(candidates),
          "candidate squareclasses, h(7) positive control passed. Survivors:",survivors)


if __name__ == "__main__":
    main()
