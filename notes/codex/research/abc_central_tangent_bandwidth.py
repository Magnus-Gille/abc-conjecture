"""Audit conditional translation bandwidth and third-digit carries on all archived first pairs."""

import argparse
import cmath
from collections import Counter, defaultdict
from dataclasses import dataclass, field
import gzip
from math import pi, sin, sqrt

from abc_central_trace_fingerprint import (
    HERE, derivative, load_certified_18, load_probes, octic, trace_basis
)

SCALE = 1 << 52
EXPONENTS = tuple(range(8))
WINDOWS = ((1,64),(1,4),(1,1),(16,1),(256,1))


def centered(n,p):
    return (n+p//2)%p-p//2


def character(a,p):
    return cmath.exp(2j*pi*centered(a,p)/p)


def h2(c):
    z = c*c
    return ((56*z-960)*z+1920)*z-512


def load():
    with gzip.open(HERE/'abc_central_trace_first_pairs.txt.gz','rt') as source:
        groups = load_probes(source)
    groups[1<<18] = load_certified_18(HERE/'abc_middle_prime_shell_18.rows.gz')
    assert set(groups)=={1<<j for j in range(14,21)}
    assert sum(map(len,groups.values()))==41061
    return groups


def two_digits(c,p):
    """Odd representative c+2p(a0+p a1) of the root modulo p^3."""
    f,fp = octic(c),derivative(c)
    assert f%p==0
    d = 2*fp%p
    inv = pow(d,-1,p)
    a0 = -(f//p)*inv%p
    ct = c+2*p*a0
    ft = octic(ct)
    assert ft%(p*p)==0
    raw2 = ft//(p*p)%p
    # Second-order Taylor formula, with the original integer cofactor.
    assert (f//p+2*a0*fp)%p==0
    assert raw2 == ((f//p+2*a0*fp)//p+2*a0*a0*h2(c))%p
    a1 = -raw2*inv%p
    assert octic(ct+2*p*p*a1)%(p**3)==0
    return a0,a1


def average(d,phase,p,M):
    """Exact geometric-sum expression with integer-reduced trigonometric arguments."""
    d = centered(d,p)
    if d==0:
        return character(phase,p)
    numerator = centered(M*d,2*p)
    magnitude = min(abs(numerator),p-abs(numerator))
    sine = sin(pi*magnitude/p)*(1 if numerator>=0 else -1)
    amplitude = sine/(M*sin(pi*d/p))
    return amplitude*character(2*phase+(M-1)*d,2*p)


@dataclass
class Cell:
    n: int = 0
    upper: int = 0
    energy: float = 0.
    fourth: float = 0.
    total: complex = 0j
    largest: tuple = (0.,0,0)
    near: int = 0
    min_abs: int | None = None

    def add(self,c,p,M,d,phase):
        sd = abs(centered(d,p))
        assert sd>0
        value = average(d,phase,p,M)
        square = abs(value)**2
        den = 4*M*M*sd*sd
        bound = min(SCALE,(SCALE*p*p+den-1)//den)
        assert square <= bound/SCALE+2e-12
        self.n += 1
        self.upper += bound
        self.energy += square
        self.fourth += square*square
        self.total += value
        self.largest = max(self.largest,(square,c,p))
        self.near += 2*M*sd <= p
        self.min_abs = sd if self.min_abs is None else min(self.min_abs,sd)

    def format(self):
        scale = sqrt(self.energy/2)
        return (f"N={self.n} energy={self.energy:.8g} "
                f"cert_upper={(self.upper*10**7+SCALE-1)//SCALE/10**7:.7f} "
                f"neff={self.energy**2/self.fourth:.4g} "
                f"actualZ={self.total.real/scale:+.3f},{self.total.imag/scale:+.3f} "
                f"max={self.largest[0]:.7g}@{self.largest[1]},{self.largest[2]} "
                f"near={self.near} min_abs_residue={self.min_abs}")


@dataclass
class Digits:
    counts: list = field(default_factory=lambda: [[0]*16 for _ in range(16)])
    modes: list = field(default_factory=lambda: [0j]*6)
    count: int = 0
    near1: int = 0
    near2: int = 0
    both: int = 0
    expected_both: float = 0.
    one_carry: int = 0
    carry_expected: float = 0.

    def add(self,c,p,a0,a1,M):
        self.count += 1
        self.counts[16*a0//p][16*a1//p] += 1
        near0,near1 = (64*abs(centered(a,p))<=p for a in (a0,a1))
        self.near1 += near0
        self.near2 += near1
        self.both += near0 and near1
        self.expected_both += ((2*(p//64)+1)/p)**2
        for i,v in enumerate((a0,a1,a0+a1,a0-a1,2*a0+a1,a0+2*a1)):
            self.modes[i] += character(v,p)
        self.one_carry += a0+1<M
        self.carry_expected += (M-1)/p

    def show(self,k):
        print(f"digits shell={k} N={self.count} radius=1/64 "
              f"near first={self.near1} next={self.near2} both={self.both} "
              f"uniform independent expected={self.expected_both:.5f} "
              f"carry at M=X:{self.one_carry} conditional model mean={self.carry_expected:.6f}")
        print("  actual normalized Fourier (=sum/sqrt(N)) for first,next,+,-,2first+next,first+2next",
              *(f"{v.real/sqrt(self.count):+.3f},{v.imag/sqrt(self.count):+.3f}" for v in self.modes))
        print("  16x16 equal-width bins: min/max=",min(map(min,self.counts)),max(map(max,self.counts)))


def analyze(groups,verbose):
    grand = defaultdict(Cell)
    total_digits = Digits()
    seen_primes = set()
    for x,rows in sorted(groups.items()):
        shell = x.bit_length()-1
        cells = defaultdict(Cell)
        digits = Digits()
        residues = [Counter() for _ in EXPONENTS]
        row_index=0
        for (c,p),r in rows.items():
            assert p not in seen_primes
            seen_primes.add(p)
            a0,a1 = two_digits(c,p)
            k = 2*a0%p
            assert -k*derivative(c)%p==r
            digits.add(c,p,a0,a1,x)
            total_digits.add(c,p,a0,a1,x)
            b = trace_basis(c,p)
            v1 = (b[2]+4*b[4]+5*b[6])%p
            assert 2*derivative(c)*v1%p == (-1024*c)%p
            assert r*v1%p == 512*c*k%p
            # At the two edges of the carry and at one interior point, check by
            # independent direct octic evaluation rather than by a digit update.
            for s in {0,a0,min(a0+1,p-1),p-1,x}:
                a,b1 = two_digits(c+2*p*s,p)
                assert a==(a0-s)%p and b1==(a1+(a0-s)//p)%p
            v=1
            for j in EXPONENTS:
                d = -2*v
                phase = v*k%p
                residues[j][centered(d,p)] += 1
                for numerator,denominator in WINDOWS:
                    M = max(1,x*numerator//denominator)
                    key = (numerator,denominator,j)
                    cells[key].add(c,p,M,d,phase)
                    grand[key].add(c,p,M,d,phase)
                    if j==1 and (numerator,denominator)==(1,64):
                        # cos(x)>=1-x^2/2 on the progression centered at its midpoint.
                        # Hence |A| >= 1 - pi^2(M^2-1)(2c)^2/(6p^2) > 0.9934.
                        assert 10*(M*M-1)*(2*c)**2*10000 < 66*6*p*p
                    if row_index==0 and M<=4096:
                        direct = sum(character((k-2*t)*v,p) for t in range(M))/M
                        assert abs(direct-average(d,phase,p,M)) < 2e-11
                v = v*c%p
            row_index += 1
        digits.show(shell)
        print(f"shell={shell} signed-slope distinct/multiplicity by degrees 0..7",
              *(f"{len(counts)}/{max(counts.values())}" for counts in residues))
        for key,cell in cells.items():
            if verbose or key in [(1,64,1),(1,1,1),(1,1,2),(1,1,3),(16,1,1),(16,1,2)]:
                n,d,j = key
                print(f"  shell={shell} M={n}/{d}X j={j} {cell.format()}")
    total_digits.show('all')
    for key,cell in sorted(grand.items()):
        n,d,j = key
        print(f"all M={n}/{d}X j={j} {cell.format()}")


def adaptive(groups):
    # Verify the triangular Fourier factor against explicit signed translations.
    for p,d,M in ((31,2,7),(97,-9,11),(193,13,16)):
        direct=sum((M-abs(m))*character(m*d,p) for m in range(1-M,M))/M**2
        assert abs(direct-abs(average(d,0,p,M))**2)<1e-12
    for x,rows in sorted(groups.items()):
        n=len(rows)
        scale=1
        while scale**3<n:
            scale+=1
        M=x*x//scale
        energies=[0.0]*8
        upper=[0]*8
        raw_drift=0.0
        for c,p in rows:
            d=-2
            for j in EXPONENTS:
                square=abs(average(d,0,p,M))**2
                energies[j]+=(1-square if j==0 else square)
                if j:
                    v=abs(centered(d,p))
                    den=4*M*M*v*v
                    upper[j]+=min(SCALE,(SCALE*p*p+den-1)//den)
                d=d*c%p
            raw_drift+=1-abs(average(-2048,0,p,M))**2
        print(f'adaptive shell={x.bit_length()-1} N={n} M={M} '
              f'digit resonant drift={energies[0]:.10g} raw drift={raw_drift:.10g} '
              f'nonres energies '+','.join(f'{v:.5g}' for v in energies[1:])+
              f' max exact upper={(max(upper)*10**12+SCALE-1)//SCALE/10**12:.12g}')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all-cells',action='store_true')
    parser.add_argument('--adaptive',action='store_true',help='check symmetric triangular translations')
    args=parser.parse_args()
    if args.adaptive:
        adaptive(load())
    else:
        analyze(load(),args.all_cells)
