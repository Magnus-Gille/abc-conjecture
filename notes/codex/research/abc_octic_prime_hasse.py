"""Exact finite-place sieve for rational points on the prime twists.

Requires only the companion abc_octic_cofactor_descent_check.py. This also
checks the individual everywhere locally soluble twist with parameter 193.
"""
from collections import Counter
from fractions import Fraction
from math import prod
import abc_octic_cofactor_descent_check as c


def subset_values(columns):
    out = [0]*(1 << len(columns))
    for mask in range(1,len(out)):
        bit = mask & -mask
        out[mask] = out[mask^bit] ^ columns[bit.bit_length()-1]
    return out


def rotate(mask, length, times=1):
    for _ in range(times % length):
        mask = (mask >> 1) | ((mask & 1) << (length-1))
    return mask


def chars(values,p):
    return sum((pow(x % p,(p-1)//2,p) == p-1) << j for j,x in enumerate(values))


def real_unit_options():
    exponents = [min(pow(3,j,32),32-pow(3,j,32)) for j in range(8)]
    # 1+2cos(pi*e/16) is negative exactly when 11<=e<=15.
    unit = sum((x>=11) << i for i,x in enumerate(exponents))
    signs = subset_values([rotate(unit,8,j) for j in range(8)])
    assert len(set(signs)) == 256
    target = [0, sum((x<=7) << i for i,x in enumerate(exponents)),
              sum((x in (5,7)) << i for i,x in enumerate(exponents))]
    return sorted(signs.index(mask) for mask in target)


def dyadic_conditions():
    # theta has depth 7. A primitive (a,b) giving odd d must have a odd.
    allowed = {c.dyadic_mask((a,0,0,(4*b)%8,0,0,0,b%8))
               for a in range(1,8,2) for b in range(8)}
    assert allowed == {0,8,128,136,256,264,384,392}
    unit = c.add(c.ONE,c.ALPHA)
    columns = []
    for _ in range(8):
        columns.append(c.dyadic_mask(unit))
        unit = c.sigma(unit)
    action = subset_values([c.dyadic_mask(c.sigma(c.UNITS[k])) for k in c.DEPTHS])
    return allowed, subset_values(columns), action


def oriented_odd_place(p,g):
    # Index residue components by the action of sigma at each place.
    if g == 8:
        a = next(i for i in range(p) if not c.psi(i) % p)
        roots = []
        for _ in range(8):
            roots.append(a)
            a = (a**3 - 3*a) % p
        theta = [2*pow(a,-1,p) % p for a in roots]
        factors = lambda x: [x-r for r in theta]
        unit_values = [1+a for a in roots]
    elif g == 4:
        u = next(i for i in range(1,p) if not c.quartic(i) % p)
        roots = []
        for _ in range(4):
            roots.append(u)
            a2 = 4*pow(u,-1,p) % p
            u = u*pow(a2-3,-2,p)%p
        assert len(set(roots)) == 4
        factors = lambda x: [x*x-r for r in roots]
        unit_values = [1-4*pow(u,-1,p) for u in roots]
    else:
        t = next(i for i in range(p) if i*i%p == 2)
        def factors(x):
            a,b = x**4-16*x*x+16,8*(x*x-1)
            return [a-t*b,a+t*b]
        unit_values = [-1-t,-1+t]
    unit = chars(unit_values,p)
    scalar = (1<<g)-1 if g == 8 else 0
    accepted = {0,scalar}
    for x in range(p):
        values = [t%p for t in factors(x)]
        assert prod(values)%p == c.h(x)%p
        char = chars(values,p)
        zero = sum((not t) << j for j,t in enumerate(values))
        accepted.update([char,char|zero,char^scalar,(char|zero)^scalar])
    return accepted, subset_values([rotate(unit,g,k) for k in range(8)])


def concrete_193():
    # Norm g = -193 by the integral determinant below.
    def int_mul(a,b):
        v = [0]*15
        for i,x in enumerate(a):
            for j,y in enumerate(b):v[i+j] += x*y
        for j in range(14,7,-1):
            for d,t in [(8,-2),(6,16),(4,-20),(2,8)]:v[j-d] += t*v[j]
        return v[:8]
    gen = [-1,-3,-1,1,1,0,0,0]
    cols = [int_mul(gen,[int(k==j) for k in range(8)]) for j in range(8)]
    det = Fraction(1)
    mat = [[Fraction(x) for x in row] for row in cols]
    for j in range(8):
        k = next(k for k in range(j,8) if mat[k][j])
        if k != j: mat[j],mat[k] = mat[k],mat[j]; det = -det
        pivot = mat[j][j]; det *= pivot
        for k in range(j+1,8):
            u = mat[k][j]/pivot
            mat[k] = [x-u*y for x,y in zip(mat[k],mat[j])]
    assert det == -193
    cand,units,act = dyadic_conditions()
    m = c.dyadic_mask(tuple(v%8 for v in gen)); possible = []
    for k in range(8):
        possible.extend((k,u) for u in range(256) if m^units[u] in cand)
        m = act[m]
    assert len(possible) == 32
    p = 31
    a = next(i for i in range(p) if not c.psi(i)%p)
    vals = []
    for _ in range(8):
        vals.append(sum(b*(a**j) for j,b in enumerate(gen))%p)
        a = (a**3-3*a)%p
    assert all(vals)
    m = chars(vals,p);accepted,units = oriented_odd_place(p,8)
    assert not [(k,u) for k,u in possible if rotate(m,8,k)^units[u] in accepted]
    print('q=193 global candidates at (none,2,2 and 31): 2048,32,0')


def prime_density():
    units = real_unit_options()
    assert units == [0,77,195]
    choices = [(k,u) for k in range(8) for u in units]
    accepted,local_units,act = dyadic_conditions()
    dyadic_types = Counter()
    for base in range(0,512,2):
        rotations = [base]
        for _ in range(7):rotations.append(act[rotations[-1]])
        index = tuple(i for i,(k,u) in enumerate(choices)
                      if rotations[k]^local_units[u] in accepted)
        dyadic_types[index] += 1
    by_choice = [[] for _ in choices];denom = 1;limits = []
    bound = Fraction(24*len(accepted),256)
    for p,(g,_) in c.MASK_TABLE.items():
        ok,units_at_p = oriented_odd_place(p,g)
        count = 1<<g
        if len(ok)==count:continue
        limits.append((1<<count)-1)
        denom *= count
        bound *= Fraction(len(ok),count)
        for i,(k,u) in enumerate(choices):
            vec = sum(1<<base for base in range(count) if (rotate(base,g,k)^units_at_p[u]) in ok)
            by_choice[i].append(vec)
    assert len(limits) == 16
    def numerator(options):
        cumul = 0
        def visit(remaining, masks,sign):
            nonlocal cumul
            for j,k in enumerate(remaining):
                common = [a&b for a,b in zip(masks,by_choice[k])]
                volume = prod(a.bit_count() for a in common)
                if volume:
                    cumul += sign*volume
                    visit(remaining[j+1:],common,-sign)
        visit(options,limits,1)
        return cumul
    fraction = Fraction(sum(n*numerator(options) for options,n in dyadic_types.items()),256*denom)
    assert 0 < fraction <= bound < Fraction(13,1000)
    print('projective union bound',bound,float(bound))
    print('projective finite sieve density',fraction,float(fraction))

if __name__ == '__main__':
    concrete_193()
    prime_density()
