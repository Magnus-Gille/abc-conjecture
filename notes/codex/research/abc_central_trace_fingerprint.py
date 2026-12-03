"""Reproduce the octic eight-coordinate sieve on central first divisors."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
from itertools import product
from math import cos, gcd, isqrt, pi, prod, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCALE = 1 << 29

# Independent floor-quotient counts of primes 1 and -1 mod 32, inclusive.
SPLIT_COUNTS = {
    268435455: (914174, 914764),
    1073741823: (3399145, 3400136),
    4294967295: (12704305, 12706098),
    17179869183: (47681959, 47684443),
    68719476735: (179647218, 179652304),
    274877906943: (679140493, 679147002),
    549755813887: (1321992677, 1321982631),
    1099511627775: (2575188090, 2575187695),
    1649267441663: (3804880586, 3804889836),
    2199023255551: (5019773138, 5019788096),
}


def octic(c):
    z = c*c
    return (((z-32)*z+160)*z-256)*z+128


def derivative(c):
    z = c*c
    return 8*c*(((z-24)*z+80)*z-64)


def trace_basis(c, p):
    a = 2*pow(c, -1, p) % p
    values = [2, a]
    for _ in range(7):
        values.append((a*values[-1]-values[-2]) % p)
    assert values[8] == 0
    return [1, *values[1:8]]


def prime_trial_table(bound):
    flags = bytearray([1])*(bound+1)
    flags[:2] = bytes(2)
    for q in range(2, isqrt(bound)+1):
        if flags[q]:
            flags[q*q::q] = bytes((bound-q*q)//q+1)
    return [q for q, allowed in enumerate(flags) if allowed]


@lru_cache(maxsize=1)
def trial_primes():
    return prime_trial_table(1 << 21)


@lru_cache(maxsize=None)
def prove_prime(p):
    """Use fully factored p-1 and Lucas's element-order criterion."""
    assert 2 < p < 1 << 41
    remainder = p-1
    factors = []
    for q in trial_primes():
        if q*q > remainder:
            break
        if remainder % q == 0:
            factors.append(q)
            while remainder % q == 0:
                remainder //= q
    if remainder > 1:
        factors.append(remainder)
    for q in factors:
        for a in range(2, 1024):
            if pow(a,p-1,p) == 1 and gcd(pow(a,(p-1)//q,p)-1,p) == 1:
                break
        else:
            raise ValueError(f"No suitable order witness for {p}, factor {q}")
    return True


def witness(c, p, high=None, lift=None):
    assert prove_prime(p) and p % 32 in (1,31)
    value = octic(c)
    assert value % p == 0
    r = value//p % p
    k = -r*pow(derivative(c), -1, p) % p
    assert octic(c+k*p) % (p*p) == 0
    a = 2*pow(c,-1,p)%p
    u = a*(((5*a*a-26)*a*a+30)*a*a-4)%p
    assert u*derivative(c)%p == (-1024)%p
    assert u*r%p == 1024*k%p
    # Minimal polynomial-chart lift vector, evaluated in the trace basis.
    _,_,b2,_,b4,_,b6,_ = trace_basis(c,p)
    v = (208+247*b2+292*b4+215*b6)%p
    assert (pow(c,7,p)*v)%p == (64*u)%p
    assert (pow(c,7,p)*v*r)%p == (65536*k)%p
    if high is not None:
        assert (r,k) == (high,lift)
    return r


def load_probes(stream, windows=None):
    per_shell = defaultdict(dict)
    rectangle = None
    local_rows = Counter()
    seen_signs = set()
    true_rows = Counter()
    for line in stream:
        fields = line.split()
        if fields[0] == "range":
            if rectangle is not None:
                assert seen_signs == {-1,1}
            rectangle = tuple(map(int,fields[1:]))
            p0,p1,x,x1 = rectangle
            assert x1==2*x and x & (x-1)==0 and x*x<=p0<p1<=4*x*x
            if windows is not None:
                windows[x].append((p0,p1))
            seen_signs.clear()
            true_rows.clear()
            local_rows.clear()
        elif fields[0] == "candidate":
            p,c,high,lift = map(int, fields[1:])
            assert p0<=p<p1 and x<c<=x1 and c%2
            key = (c,p)
            assert key not in per_shell[x]
            per_shell[x][key] = witness(c,p,high,lift)
            local_rows[p%32] += 1
            true_rows[p%32] += (high == 0)
        elif fields[0] == "class":
            sign = int(fields[1])
            counts = dict(t.split('=') for t in fields[2:])
            assert sign in (-1,1) and sign not in seen_signs
            assert int(counts['candidates']) == local_rows[sign%32]
            assert int(counts['hits']) == true_rows[sign%32]
            if p0-1 in SPLIT_COUNTS and p1-1 in SPLIT_COUNTS:
                column = 0 if sign==1 else 1
                population = SPLIT_COUNTS[p1-1][column]-SPLIT_COUNTS[p0-1][column]
                assert int(counts['primes']) == population
            seen_signs.add(sign)
    assert seen_signs == {-1,1}
    return per_shell


def load_certified_18(path):
    x = 1<<18
    candidates = {}
    with gzip.open(path,'rt') as source:
        for index, line in enumerate(source):
            a,*raw = line.split()
            c = int(a)
            assert c == x+2*index+1
            row = [tuple(map(int,t.split(':'))) for t in raw]
            assert prod(p**e for p,e in row) == octic(c)
            for p,e in row:
                if x*x <= p < 4*x*x:
                    r = witness(c,p)
                    assert (r==0)==(e>=2)
                    candidates[c,p] = r
    assert index+1 == x//2 and len(candidates)==7113
    return candidates


def h4_aliases(b,p):
    """Count nonzero kernel frequencies with zero residue modulo p."""
    if p > (15*3**2)**4:
        return 0
    coeffs = list(product(range(-3,4),repeat=4))
    left = Counter(sum(k*v for k,v in zip(ks,b[:4]))%p for ks in coeffs)
    return sum(left[-sum(k*v for k,v in zip(ks,b[4:]))%p] for ks in coeffs)-1


def up_div(a,b):
    return -(-a//b)


def cosine_square_upper(a,p):
    """A rigorous upper bound at scale SCALE for cos(pi*a/p)^2."""
    a %= p
    d = min(a,p-a)
    # 157/50 < pi, so z/SCALE <= pi*d/p in [0,pi/2].
    z = 157*d*SCALE//(50*p)
    t = z*z
    s2 = SCALE*SCALE
    numerator = (((t-56*s2)*t + 1680*s2**2)*t - 20160*s2**3)*t + 40320*s2**4
    denominator = 40320*s2**4
    return min(SCALE, up_div(SCALE*numerator*numerator,denominator*denominator))


def kernel_rows(w,p,levels):
    """Products of normalized Fejér kernels of orders 2,4,...,2**levels."""
    upper = SCALE
    numeric = 1.0
    result = []
    coordinates = list(w)
    for _ in range(levels):
        for a in coordinates:
            upper = up_div(upper*cosine_square_upper(a,p),SCALE)
            angle = pi*min(a,p-a)/p
            numeric *= cos(angle)**2
        coordinates = [(2*a)%p for a in coordinates]
        result.append((upper,numeric))
    return result


def display_sum(value):
    # Round upwards to six decimal places, preserving the certificate.
    units = up_div(value*1_000_000,SCALE)
    return f"{units//1_000_000}.{units%1_000_000:06d}"


def profile(x, rows, mode, levels):
    h = x.bit_length()-1
    total_upper = [0]*levels
    total_numeric = [0.0]*levels
    max_row = [0.0]*levels
    sub = defaultdict(lambda: [0]*levels)
    counts, freq, seed_rows = Counter(),defaultdict(complex),Counter(c for c,p in rows)
    min_rho, min_record = 1.0, None
    min_grid = [None]*8
    for (c,p), r in rows.items():
        b = trace_basis(c,p)
        mult = r if mode == 'trace' else r*pow(c,7,p)%p
        w = [mult*v%p for v in b]
        abs_residues = [min(v,p-v) for v in w]
        maximum = max(abs_residues)
        if r:
            assert 18**4*maximum**8 >= p**7
        else:
            assert maximum==0
        # The rational squared Euclidean test is stronger than the max-norm test.
        quadratic = 4*abs_residues[0]**2+2*sum(v*v for v in abs_residues[1:])
        assert not r or quadratic**4 >= p**7
        rho = maximum/p
        if rho<min_rho:
            min_rho, min_record = rho, (c,p,maximum)
        for j in range(8):
            m = max(abs_residues[:j+1])
            old = min_grid[j]
            if old is None or m*old[1]<old[0]*p:
                min_grid[j] = (m,p,c)
        values = kernel_rows(w,p,levels)
        labels = (f"p%32={p%32}",f"c%8={c%8}", f"seed multiplicity {min(seed_rows[c],2)}")
        for l in labels:
            counts[l] += 1
        for i,(up,val) in enumerate(values):
            total_upper[i] += up
            total_numeric[i] += val
            max_row[i] = max(max_row[i],val)
            for l in labels:
                sub[l][i] += up
        for j,v in enumerate(w):
            ang = 2*pi*min(v,p-v)/p
            freq[j] += complex(cos(ang),(1 if 2*v<=p else -1)*sin(ang))
        counts['exact'] += (r==0)
        counts['box_1_8'] += 8*maximum<=p
        counts['box_1_6'] += 6*maximum<=p
        counts['box_1_4'] += 4*maximum<=p
    print(f"shell={h} mode={mode} N={len(rows)} exact={counts['exact']} "
          f"nearest={min_record} radius={min_rho:.8f} "
          f"boxes_1/8,1/6,1/4={counts['box_1_8']},{counts['box_1_6']},{counts['box_1_4']}")
    print("  total upper", *(display_sum(t) for t in total_upper))
    print("  total actual", *(f'{t:.8f}' for t in total_numeric))
    print("  maximum row", *(f'{t:.8f}' for t in max_row))
    print("  prefix nearest", *(f'{t[0]/t[1]:.6g}' for t in min_grid))
    print("  first modes / sqrt(N)", *(f'{v.real/sqrt(len(rows)):.3f}{v.imag/sqrt(len(rows)):+.3f}i' for v in freq.values()))
    for l in sorted(sub):
        print(f"  {l} N={counts[l]}", *(display_sum(t) for t in sub[l]))
    return total_upper


def exact_trace_norm(w):
    """Integer determinant of multiplication by the DCT element in Z[T]/psi."""
    traces = [[2], [0,1]]
    for _ in range(2,8):
        trace = [0]+traces[-1]
        for j,k in enumerate(traces[-2]):
            trace[j] -= k
        traces.append(trace)
    # The coefficient at j=0 is multiplied by two in the DCT element.
    column = [0]*8
    for v,trace in zip(w,traces):
        for j,k in enumerate(trace):
            column[j] += v*k
    columns = [column]
    for _ in range(7):
        high = column[-1]
        column = [0]+column[:-1]
        for i,k in ((0,-2),(2,16),(4,-20),(6,8)):
            column[i] += high*k
        columns.append(column)
    matrix = list(map(list,zip(*columns)))
    denominator, sign = 1,1
    for j in range(7):
        pivot_row = next((i for i in range(j,8) if matrix[i][j]),None)
        if pivot_row is None:
            return 0
        if pivot_row!=j:
            matrix[j],matrix[pivot_row] = matrix[pivot_row],matrix[j]
            sign = -sign
        pivot = matrix[j][j]
        for i in range(j+1,8):
            for k in range(j+1,8):
                numerator = pivot*matrix[i][k]-matrix[i][j]*matrix[j][k]
                matrix[i][k],remainder = divmod(numerator,denominator)
                assert remainder==0
        denominator = pivot
    return sign*matrix[-1][-1]


def verify_projectors(rows, polynomial):
    """Check exact norms on selected actual single- and two-denominator rows."""
    records = []
    step = max(1,len(rows)//16)
    for (c,p),r in list(rows.items())[::step][:16]:
        mult = r*pow(c,7,p) if polynomial else r
        coords = [(v*mult+p//2)%p-p//2 for v in trace_basis(c,p)]
        norm = abs(exact_trace_norm(coords))
        quadratic = 4*coords[0]**2+2*sum(v*v for v in coords[1:])
        assert norm % p**7==0 and norm<=quadratic**4 and bool(norm)==bool(r)
        if r:
            records.append((p,coords))
    for (p,w),(q,v) in zip(records,records[1:]):
        if p==q:
            continue
        den = p*q
        coords = [(q*a-p*b+den//2)%den-den//2 for a,b in zip(w,v)]
        norm = abs(exact_trace_norm(coords))
        assert norm and norm%den**7 == 0
    return len(records)


def exact_filter_control(include_central=False):
    """Find the smallest coefficient box surjecting to F_p at test primes."""
    primes = [31, 97, 193, 12289, 65537, 786433, 7340033]
    if include_central:
        primes.append(269332703)
    for p in primes:
        assert prove_prime(p)
        first_seed = {31: 109, 269332703: 26797}.get(p)
        if first_seed is not None:
            witness(first_seed,p)
            a = 2*pow(first_seed,-1,p)%p
        else:
            for g in range(2,p):
                z = pow(g,(p-1)//32,p)
                if pow(z,16,p)==p-1:
                    break
            a = (z+pow(z,-1,p))%p
        orbit = [2,a]
        for j in range(2,33):
            orbit.append((a*orbit[-1]-orbit[-2])%p)
        assert orbit[8]==0 and orbit[32]==2
        basis = [1,*orbit[1:8]]
        selected = sorted(min(v,p-v) for v in basis[1:])
        assert len({orbit[j] for j in range(1,16,2)})==8
        for u in range(1,16,2):
            other = [orbit[u*j%32] for j in range(1,8)]
            assert sorted(min(v,p-v) for v in other)==selected
        full = (1<<p)-1

        def coverage(width):
            # Bit i indicates that residue i is reachable. Compute bounded
            # Minkowski sums with each axis by doubling the digit interval.
            reached = 1
            for v in basis:
                initial = reached
                length = 1
                for bit in bin(width)[3:]:
                    shift = length*v % p
                    reached |= ((reached<<shift)|(reached>>(p-shift))) & full
                    length *= 2
                    if bit=='1':
                        shift = length*v % p
                        reached |= ((initial<<shift)|(initial>>(p-shift))) & full
                        length += 1
            return reached.bit_count()

        low, high = 1, 2
        while coverage(high)<p:
            low,high = high,2*high
        while high-low>1:
            mid = (low+high)//2
            if coverage(mid)<p:
                low = mid
            else:
                high = mid
        width,previous = high,coverage(low)
        print(f"exact filter p={p} width={width} "
              f"previous coverage={previous}/{p} ratio width/p^(1/8)={width/p**.125:.4f}")


def check_stripe_factors(rows,path):
    from abc_middle_prime_census import flint_isprime, read_rows, verify_row
    x = 1<<20
    seeds = [x+32768*j+2*i+1 for j in range(32) for i in range(64)]
    expected = {}
    prime = flint_isprime()
    recorded = list(read_rows(path))
    assert [c for c,row in recorded]==seeds
    for c,row in recorded:
        verify_row(c,row,prime)
        for p,e in row:
            if x*x<=p<2*x*x:
                expected[c,p] = octic(c)//p%p
                assert (expected[c,p]==0)==(e>=2)
    selected = set(seeds)
    observed = {(c,p):r for (c,p),r in rows.items() if c in selected}
    assert observed == expected
    print(f"FLINT full-factor replay: {len(seeds)} high-shell seeds, "
          f"{len(expected)} central first pairs, "
          f"{sum(r==0 for r in expected.values())} squares")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", action='append',type=Path, default=[])
    parser.add_argument("--ledger",type=Path,default=HERE/'abc_middle_prime_shell_18.rows.gz')
    parser.add_argument("--mode",choices=('trace','polynomial','both'),default='both')
    parser.add_argument("--levels",type=int,default=3)
    parser.add_argument("--exact-filter-control",action="store_true",
                        help="audit the reduced Fourier basis at seven primes and exit")
    parser.add_argument("--exact-filter-central",action="store_true",
                        help="include the full 269332703-residue central control and exit")
    parser.add_argument("--check-stripe-factors",type=Path,
                        help="crosscheck the dispersed high-shell factor sample with FLINT")
    args = parser.parse_args()
    if args.exact_filter_control or args.exact_filter_central:
        exact_filter_control(args.exact_filter_central)
        return
    levels = args.levels
    if levels < 1:
        parser.error("--levels must be positive")
    per_shell = {}
    windows = defaultdict(list)
    for path in args.probe or [HERE/'abc_central_trace_first_pairs.txt.gz']:
        opener = gzip.open if path.suffix=='.gz' else open
        with opener(path,'rt') as f:
            part = load_probes(f, windows)
        for x,rows in part.items():
            dest=per_shell.setdefault(x,{})
            assert dest.keys().isdisjoint(rows)
            dest.update(rows)
    if args.check_stripe_factors:
        check_stripe_factors(per_shell[1<<20],args.check_stripe_factors)
        return
    archived_rows = load_certified_18(args.ledger)
    if 1<<18 in per_shell:
        assert all(archived_rows.get(k)==v for k,v in per_shell[1<<18].items())
    per_shell[1<<18] = archived_rows
    if not args.probe:
        assert set(windows) == {1<<k for k in (14,15,16,17,19,20)}
        for x,intervals in windows.items():
            ordered = sorted(intervals)
            assert ordered[0][0] == x*x
            assert ordered[-1][1] == (2 if x == 1<<20 else 4)*x*x
            assert all(old[1]==new[0] for old,new in zip(ordered,ordered[1:]))
            print(f"covered shell {x} prime window [{ordered[0][0]}, {ordered[-1][1]})")
    grand = defaultdict(lambda: [0]*levels)
    for x,rows in sorted(per_shell.items()):
        alias = sum(h4_aliases(trace_basis(c,p),p) for c,p in rows if p <= (15*3**2)**4)
        if not args.probe:
            assert alias == 0
        print(f"shell={x.bit_length()-1} H=4 nonzero aliases={alias} "
              f"complete-digit expected hits={sum(1/p for c,p in rows):.11g}")
        for mode in ('trace','polynomial') if args.mode=='both' else (args.mode,):
            n = verify_projectors(rows,mode=='polynomial')
            print(f"  determinant replay {mode}: {n} nonzero selected rows")
            for i, bound in enumerate(profile(x,rows,mode,levels)):
                grand[mode][i] += bound
    for mode,scores in grand.items():
        print(f"all shells {mode} N={sum(map(len,per_shell.values()))} upper",
              *(display_sum(t) for t in scores))
    for c,p in ((109,31),(13225782173361,83915559263),(13971591802827,166795363039)):
        r = witness(c,p)
        assert r == 0
        for multiplier in (1, pow(c,7,p)):
            w = [r*multiplier*a%p for a in trace_basis(c,p)]
            assert kernel_rows(w,p,levels)==[(SCALE,1.0)]*levels
    print('Positive controls verified.')


if __name__ == '__main__':
    main()
