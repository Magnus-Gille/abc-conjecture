"""Certified Euler products and finite census for consecutive-seed W_n.

Examples (Python 3.10+ and, for census only, GNU factor):
    python3 abc_consecutive_deeper_check.py local --prime-limit 100000
    python3 abc_consecutive_deeper_check.py infinite --prime-limit 10000000
    python3 abc_consecutive_deeper_check.py census --depth 4 --seeds 2000
    python3 abc_consecutive_deeper_check.py census --depth 5 --seeds 300 --high-layer-sympy
    python3 abc_consecutive_deeper_check.py sieve --depth 5 --seeds 1000000 --prime-limit 1000000
    python3 abc_consecutive_deeper_check.py witness --depth 4 --sympy 11586 27701
"""

import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
import subprocess


SCALE = 10**45


def dense_primes(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit - p*p) // p + 1)
    return (p for p in range(2, limit + 1) if flags[p])


def primes_through(limit):
    if limit <= 2_000_000:
        yield from dense_primes(limit)
        return
    yield 2
    base = tuple(p for p in dense_primes(isqrt(limit)) if p > 2)
    block_odds = 1_000_000
    for low in range(3, limit + 1, 2*block_odds):
        count = min(block_odds, (limit - low)//2 + 1)
        high = low + 2*(count - 1)
        flags = bytearray(b"\x01")*count
        for p in base:
            if p*p > high:
                break
            multiple = max(p*p, ((low+p-1)//p)*p)
            if multiple % 2 == 0:
                multiple += p
            start = (multiple - low)//2
            if start < count:
                flags[start::p] = bytes((count-1-start)//p + 1)
        yield from (low + 2*i for i, flag in enumerate(flags) if flag)


def lift_depth_bound(p):
    # For p odd, the greater of v2(p-1), v2(p+1).
    nearest = p - 1 if p % 4 == 1 else p + 1
    return (nearest & -nearest).bit_length() - 1


def count_roots(valuation, depth):
    last_j = min(valuation - 2, depth - 1)
    return 2**(last_j + 1) - 2


def orbit_layers(t, depth):
    a, b = t, t + 1
    for _ in range(depth):
        yield a - b
        a, b = 4*a*b, (a-b)**2


def orbit_layers_mod(t, depth, modulus):
    a, b = t % modulus, (t + 1) % modulus
    for _ in range(depth):
        yield (a - b) % modulus
        a, b = 4*a*b % modulus, (a-b)**2 % modulus


def square_root_mod_prime(a, p, odd_part, nonresidue_power):
    """Tonelli-Shanks, with p-1's odd part and initial power precomputed."""
    if a == 0:
        return 0
    if p % 4 == 3:
        root = pow(a, (p+1)//4, p)
    else:
        m = ((p-1)//odd_part).bit_length() - 1
        c = nonresidue_power
        t = pow(a, odd_part, p)
        root = pow(a, (odd_part+1)//2, p)
        while t != 1:
            square = t*t % p
            i = 1
            while i < m and square != 1:
                square = square*square % p
                i += 1
            assert i < m
            b = pow(c, 2**(m-i-1), p)
            root = root*b % p
            c = b*b % p
            t = t*c % p
            m = i
    assert root*root % p == a
    return root


def layer_at(t, j, modulus):
    a, b = t % modulus, (t+1) % modulus
    for _ in range(j):
        a, b = 4*a*b % modulus, (a-b)**2 % modulus
    return (a-b) % modulus


def sieve_root_sets(p, depth):
    """Hensel-lift t roots computed independently with nested traces."""
    last_j = min(lift_depth_bound(p)-2, depth-1)
    if last_j < 1:
        return
    odd_part = p-1
    while odd_part % 2 == 0:
        odd_part //= 2
    c = 0
    if p % 4 == 1:
        nonresidue = next(x for x in range(2, p) if pow(x, (p-1)//2, p) == p-1)
        c = pow(nonresidue, odd_part, p)
    inv2 = (p+1)//2
    traces = [0]
    modulus = p*p
    for j in range(1, last_j+1):
        roots = [square_root_mod_prime((2+t) % p, p, odd_part, c) for t in traces]
        traces = roots + [(-x) % p for x in roots]
        assert len(traces) == len(set(traces)) == 2**j and 0 not in traces
        lifts = []
        for trace in traces:
            a = (pow(trace, -1, p) - inv2) % p
            value = layer_at(a, j, modulus)
            difference = layer_at(a+p, j, modulus) - value
            assert value % p == difference % p == 0
            multiplier = -(value//p)*pow(difference//p, -1, p) % p
            lift = a + multiplier*p
            assert layer_at(lift, j, modulus) == 0
            lifts.append(lift)
        yield j, lifts


def local_root_check(depth, prime_limit=101):
    # Independent exhaustive enumeration in the orbit, without characters.
    for p in primes_through(prime_limit):
        q = p*p
        counts = [0] * depth
        direct_roots = [set() for _ in range(depth)]
        for t in range(q):
            hits = [j for j, d in enumerate(orbit_layers_mod(t, depth, q)) if d == 0]
            assert len(hits) <= 1
            for j in hits:
                counts[j] += 1
                direct_roots[j].add(t)
        expected = [0] * depth
        if p > 2:
            for j in range(1, depth):
                order = 2**(j + 2)
                if p % order in (1, order - 1):
                    expected[j] = 2**j
        assert counts == expected
        if p > 2:
            for j, lifts in sieve_root_sets(p, depth):
                assert set(lifts) == direct_roots[j]


def endpoints(lo, hi, numerator, denominator):
    return (lo*numerator // denominator,
            (hi*numerator + denominator - 1) // denominator)


def format_fraction(value, digits, upper=False):
    n = value.numerator * 10**digits
    d = value.denominator
    units = (n + d - 1) // d if upper else n // d
    whole, fractional = divmod(units, 10**digits)
    return f"{whole}.{fractional:0{digits}d}"


def report_interval(label, lo, hi, digits):
    print(f"{label}: [{format_fraction(lo, digits)}, {format_fraction(hi, digits, True)}]")


def character_multiplicities(depth):
    """Exponents in the regular representations and their exterior square.

    Return each exponent array tagged by conductor modulus 2**k, with k=2
    representing the principal character on the odd primes.
    """
    m = 2**(depth - 1)
    a = [0] * m
    for j in range(1, depth):
        for i in range(0, m, m // 2**j):
            a[i] += 1
    b = [0] * m
    for i, count in enumerate(a):
        b[(2*i) % m] -= count
        for j, next_count in enumerate(a):
            b[(i+j) % m] += count*next_count
    assert all(x >= 0 and x % 2 == 0 for x in b)
    b = [x // 2 for x in b]
    result = []
    for exponents in (a, b):
        by_conductor = {2: exponents[0]}
        for i in range(1, m):
            order = m // gcd(m, i)
            k = order.bit_length() + 1
            assert k not in by_conductor or by_conductor[k] == exponents[i]
            by_conductor[k] = exponents[i]
        result.append(by_conductor)
    assert sum(a) == 2**depth - 2
    assert sum(b) == sum(a)*(sum(a) - 1)//2
    return tuple(result)


def determinant(matrix):
    """Exact fraction-free elimination (Bareiss)."""
    sign = previous = 1
    for i in range(len(matrix) - 1):
        if matrix[i][i] == 0:
            pivot_row = next((k for k in range(i + 1, len(matrix)) if matrix[k][i]), None)
            if pivot_row is None:
                return 0
            matrix[i], matrix[pivot_row] = matrix[pivot_row], matrix[i]
            sign = -sign
        pivot = matrix[i][i]
        for r in range(i + 1, len(matrix)):
            for c in range(i + 1, len(matrix)):
                numerator = matrix[r][c]*pivot - matrix[r][i]*matrix[i][c]
                matrix[r][c], remainder = divmod(numerator, previous)
                assert remainder == 0
            matrix[r][i] = 0
        previous = pivot
    return sign*matrix[-1][-1]


@cache
def normalized_primitive_l_product_squared(k, s):
    """Product of |L(s, chi)|^2 / pi^(2s), all primitive even chi at 2**k."""
    if k == 2:
        return Fraction(1, (8 if s == 2 else 96)**2)
    q = 2**k
    dimension = q // 8
    coeff = [0]*dimension
    x = 1
    for j in range(2*dimension):
        value = x*(x-q)
        if s == 4:
            value *= value
        coeff[j % dimension] += (2 if j < dimension else -2)*value
        x = (5*x) % q
    assert x == 1
    matrix = [[coeff[(r-c) % dimension] * (1 if r >= c else -1)
               for c in range(dimension)] for r in range(dimension)]
    norm = determinant(matrix)
    denominator = q**(2*s + 1) * (1 if s == 2 else 9)
    return Fraction(norm*norm, denominator**dimension)


def pi_bounds():
    # Consecutive alternating partial sums in the Machin identity.
    def atan_bounds(d):
        terms = [Fraction((-1)**j, (2*j + 1)*d**(2*j + 1)) for j in range(45)]
        return sum(terms[:-1]), sum(terms)
    alo, ahi = atan_bounds(5)
    blo, bhi = atan_bounds(239)
    lo = 16*alo - 4*bhi
    hi = 16*ahi - 4*blo
    return Fraction(lo.numerator*SCALE // lo.denominator, SCALE), Fraction(
        (hi.numerator*SCALE + hi.denominator - 1) // hi.denominator, SCALE)


def sqrt_bounds(rational):
    floor = isqrt(rational.numerator*SCALE*SCALE // rational.denominator)
    return Fraction(floor, SCALE), Fraction(floor + 1, SCALE)


def multiply_intervals(left, right):
    return (left[0]*right[0]//SCALE,
            (left[1]*right[1] + SCALE - 1)//SCALE)


def interval_power(base, exponent):
    result = (SCALE, SCALE)
    while exponent:
        if exponent % 2:
            result = multiply_intervals(result, base)
        exponent //= 2
        if exponent:
            base = multiply_intervals(base, base)
    return result


def l_product_inverse_bounds(exponents, s, pi_lo, pi_hi):
    result = (SCALE, SCALE)
    for k, exponent in exponents.items():
        count = 1 if k == 2 else 2**(k - 3)
        ratio = normalized_primitive_l_product_squared(k, s)
        lo, hi = sqrt_bounds(1/ratio)
        lo, hi = lo/pi_hi**(s*count), hi/pi_lo**(s*count)
        units = (lo.numerator*SCALE//lo.denominator,
                 (hi.numerator*SCALE + hi.denominator-1)//hi.denominator)
        result = multiply_intervals(result, interval_power(units, exponent))
    return result


def regular_exponents(primitive_exponents):
    return {k: exponent-primitive_exponents.get(k+1, 0)
            for k, exponent in primitive_exponents.items()}


def euler_inverse_bounds(valuation, q, exponents):
    """Enclose the inverse Euler factor at z=1/q of a character product."""
    result = (SCALE, SCALE)
    for k, multiplicity in exponents.items():
        if multiplicity == 0:
            continue
        order = 2**max(0, k - valuation)
        count = 2**(k - 2) // order
        n = q**order
        num, den = (n, n-1) if multiplicity > 0 else (n-1, n)
        units = endpoints(SCALE, SCALE, num, den)
        result = multiply_intervals(result, interval_power(units, count*abs(multiplicity)))
    return result


def accelerated(depth, limit):
    a, b = character_multiplicities(depth)
    a_regular, b_regular = regular_exponents(a), regular_exponents(b)
    R = 2**depth - 2
    E = R*(R-1)//2
    assert limit > R
    result = (SCALE, SCALE)
    for p in primes_through(limit):
        if p == 2:
            continue
        v = lift_depth_bound(p)
        n = p*p
        roots = count_roots(v, depth)
        factor = endpoints(SCALE, SCALE, n-roots, n)
        factor = multiply_intervals(factor, euler_inverse_bounds(v, n, a_regular))
        factor = multiply_intervals(factor, euler_inverse_bounds(v, n*n, b_regular))
        result = multiply_intervals(result, factor)
    pi_lo, pi_hi = pi_bounds()
    result = multiply_intervals(result, l_product_inverse_bounds(a, 2, pi_lo, pi_hi))
    result = multiply_intervals(result, l_product_inverse_bounds(b, 4, pi_lo, pi_hi))
    delta = Fraction(1, (limit + 1)**2)
    bound = (Fraction(R**3, 3)/(1-R*delta) + Fraction(R, 3)/(1-delta)
             + Fraction(E, 2)*delta/(1-delta**2)) / (5*limit**5)
    assert 0 < bound < 1
    lo, hi = result
    return Fraction(lo, SCALE)*(1-bound), Fraction(hi, SCALE)/(1-bound)


def direct(depth, limit):
    lo = hi = SCALE
    for p in primes_through(limit):
        if p == 2 or p % 8 not in (1, 7):
            continue
        v = lift_depth_bound(p)
        roots = 2**(v - 1)-2 if depth is None else count_roots(v, depth)
        n = p*p
        lo, hi = endpoints(lo, hi, n-roots, n)
    return Fraction(lo, SCALE), Fraction(hi, SCALE)


def infinite_prime_tail(limit):
    # Majorize each progression by a decreasing sum over its entire integer
    # progression, then group all remaining moduli into a geometric series.
    q = 8
    bound = Fraction(0)
    while q <= limit + 1:
        for shift in (-1, 1):
            k = max(1, (limit - shift) // q + 1)
            first = q*k + shift
            assert first > limit
            bound += (q//4)*(Fraction(1, first**2) + Fraction(1, q*first))
        q *= 2
    # Each sign has q*k +/- 1 >= (q-1)*k. Use zeta(2) < 5/3.
    # For doubled moduli the bound is at most half the previous bound.
    return bound + Fraction(5*q, 3*(q-1)**2)


def local(limit, maximum_depth):
    local_root_check(maximum_depth)
    print("Exhaustive p^2 root and disjointness check through p=101 passed.")
    assert normalized_primitive_l_product_squared(3, 2) == Fraction(1, 128)
    assert normalized_primitive_l_product_squared(4, 2) == Fraction(5, 512)**2
    assert normalized_primitive_l_product_squared(3, 4) == Fraction(121, 1179648)
    for depth in range(3, maximum_depth + 1):
        lo, hi = accelerated(depth, limit)
        direct_lo, direct_hi = direct(depth, limit)
        direct_tail_bound = Fraction(2**depth - 2, limit)
        assert direct_lo*(1-direct_tail_bound) <= hi and lo <= direct_hi
        report_interval(f"W{depth} local product", lo, hi, 27)
        if depth == 3:
            assert lo < Fraction(9208429375906268334, 10**19)
            assert hi > Fraction(9208429375906268149, 10**19)


def factor_batch(values):
    buffer = "".join(f"{v}\n" for v in values)
    run = subprocess.run(["factor"], input=buffer, capture_output=True, text=True, check=True)
    rows = {}
    for value, row in zip(values, run.stdout.splitlines(), strict=True):
        left, right = row.split(":")
        factors = tuple(map(int, right.split()))
        assert int(left) == value == prod(factors) and all(f >= 2 for f in factors)
        rows[value] = factors
    return rows


def sympy_factor_batch(values):
    # Optional ECM candidate source for the larger orbit layers. All returned
    # factors undergo the same independent verification as GNU candidates.
    from sympy import factorint
    result = {}
    for value in values:
        result[value] = tuple(p for p, e in factorint(value).items() for _ in range(e))
    return result


def flint_factor_batch(values):
    # Optional native candidate source. The verifier below accepts a factor
    # only after the same recursive modular certificate as GNU candidates.
    from flint import fmpz
    return {value: tuple(int(p) for p, e in fmpz(value).factor() for _ in range(e))
            for value in values}


def prove_batch(candidate_primes, factor_source=factor_batch):
    """Recursively certify factors using complete factorizations of p-1."""
    table = {}
    awaiting = set(candidate_primes)
    trial_primes = tuple(primes_through(317))
    small = set()
    while awaiting:
        big = sorted(p for p in awaiting if p >= 100000)
        for p in awaiting.difference(big):
            assert p >= 2 and all(p % q for q in trial_primes if q*q <= p)
            small.add(p)
        following = set()
        for start in range(0, len(big), 128):
            batch = big[start:start + 128]
            rows = factor_source([p-1 for p in batch])
            for p in batch:
                divisors = rows[p-1]
                assert prod(divisors) == p-1 and all(q >= 2 for q in divisors)
                table[p] = set(divisors)
                following.update(table[p])
        awaiting = following.difference(table, small)
    for p in sorted(table):
        for q in table[p]:
            assert q < p and (q in table or q in small)
            for a in range(2, min(p, 100000)):
                if pow(a, p-1, p) == 1 and gcd(pow(a, (p-1)//q, p)-1, p) == 1:
                    break
            else:
                raise ArithmeticError(f"No primality witness found for p={p}, q={q}")
    return len(table), len(small)


def census(depth, seeds, cached_candidates=None, factorizer="gnu"):
    if cached_candidates is None:
        cached_candidates = {}
    certified = set()
    high_layer_source = {"gnu": factor_batch, "sympy": sympy_factor_batch, "flint": flint_factor_batch}[factorizer]
    layers = {t: tuple(map(abs, orbit_layers(t, depth))) for t in range(1, seeds + 1)}
    assert all(v[0] == 1 and all(v) for v in layers.values())
    survivors = list(layers)
    results = []
    for j in range(1, depth):
        failures = {}
        current = []
        candidate_source = high_layer_source if j >= 4 else factor_batch
        for start in range(0, len(survivors), 128):
            batch = survivors[start:start + 128]
            values = [layers[t][j] for t in batch]
            rows = candidate_source([v for v in values if v not in cached_candidates])
            for t, v in zip(batch, values, strict=True):
                factors = rows[v] if v in rows else cached_candidates[v]
                assert prod(factors) == v and all(f >= 2 for f in factors)
                certified.update(factors)
                counts = Counter(factors)
                repeated = tuple((p, e) for p, e in sorted(counts.items()) if e > 1)
                if repeated:
                    failures[t] = repeated
                else:
                    current.append(t)
        survivors = current
        results.append((j + 1, len(survivors), failures))
    certificate_source = flint_factor_batch if factorizer == "flint" else factor_batch
    big, small = prove_batch(certified, certificate_source)
    print(f"t=1..{seeds}; {big} Lucas-certified candidates and {small} trial-certified candidates")
    for n, good, failures in results:
        print(f"W{n}=1: {good}/{seeds}; first failure at W{n}: {len(failures)}")
        if n >= 4 and failures:
            counts = Counter(p for fs in failures.values() for p, _ in fs)
            beyond_seed_bound = sum(any(p > seeds for p, _ in fs) for fs in failures.values())
            print(f"  witnesses first t: {list(failures.items())[:5]}")
            print(f"  repeated prime frequencies: {sorted(counts.items())}")
            print(f"  failures with some repeated prime > {seeds}: {beyond_seed_bound}")


def finite_sieve(depth, seeds, limit):
    local_root_check(depth)
    first_failure = bytearray([depth+1])*(seeds+1)
    for p in primes_through(limit):
        if p == 2 or p % 8 not in (1, 7):
            continue
        modulus = p*p
        for j, lifts in sieve_root_sets(p, depth):
            n = j+1
            for lift in lifts:
                for t in range(lift or modulus, seeds+1, modulus):
                    if n < first_failure[t]:
                        first_failure[t] = n
    count = Counter(first_failure[1:])
    print(f"Finite sieve on t=1..{seeds}; rejected only for primes <= {limit}")
    if depth >= (limit+1).bit_length()-2:
        print("All orbit layers relevant to these primes were tested.")
    for n in range(2, depth+1):
        remaining = seeds - sum(count[i] for i in range(2, n+1))
        print(f"W{n} sieve survivors: {remaining}/{seeds}; first observed at W{n}: {count[n]}")


def witness(depth, seeds, use_sympy):
    certificates = set()
    results = {}
    candidate_source = sympy_factor_batch if use_sympy else factor_batch
    for t in seeds:
        layers = tuple(orbit_layers(t, depth))
        rows = candidate_source(tuple(map(abs, layers)))
        for value in layers:
            factors = rows[abs(value)]
            assert all(p >= 2 for p in factors) and prod(factors) == abs(value)
            certificates.update(factors)
        results[t] = [(v, rows[abs(v)]) for v in layers]
    big, small = prove_batch(certificates)
    print(f"{big} Lucas-certified candidates and {small} trial-certified candidates")
    for t, results_per_seed in results.items():
        kernel = 1
        print(f"t={t}")
        for j, (value, factors) in enumerate(results_per_seed):
            kernel *= prod(factors)//prod(set(factors))
            print(f"  d{j}={value}, absolute factors={factors}, W{j+1}={kernel}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("local")
    p.add_argument("--depth", type=int, default=5)
    p.add_argument("--prime-limit", type=int, default=100000)
    p = commands.add_parser("infinite")
    p.add_argument("--prime-limit", type=int, default=10000000)
    p = commands.add_parser("census")
    p.add_argument("--depth", type=int, default=4)
    p.add_argument("--seeds", type=int, default=2000)
    candidates = p.add_mutually_exclusive_group()
    candidates.add_argument("--high-layer-sympy", dest="factorizer", action="store_const", const="sympy",
                            help="use installed SymPy to find candidate factors at depths >= 5")
    candidates.add_argument("--high-layer-flint", dest="factorizer", action="store_const", const="flint",
                            help="use installed python-flint for high layers and certificate candidates")
    p.set_defaults(factorizer="gnu")
    p = commands.add_parser("sieve")
    p.add_argument("--depth", type=int, default=5)
    p.add_argument("--seeds", type=int, default=1_000_000)
    p.add_argument("--prime-limit", type=int, default=1_000_000)
    p = commands.add_parser("witness")
    p.add_argument("--depth", type=int, default=4)
    p.add_argument("--sympy", action="store_true", help="use installed SymPy to find candidate factors")
    p.add_argument("seeds", type=int, nargs="+")
    args = parser.parse_args()
    if args.command == "local":
        if not 3 <= args.depth <= 7 or args.prime_limit <= 2**args.depth - 2:
            parser.error("local requires 3 <= depth <= 7 and prime limit > 2**depth - 2")
        local(args.prime_limit, args.depth)
    elif args.command == "infinite":
        if args.prime_limit < 2:
            parser.error("prime limit must be at least 2")
        lo, hi = direct(None, args.prime_limit)
        tail = infinite_prime_tail(args.prime_limit)
        report_interval("Infinite-depth finite prime cutoff", lo, hi, 18)
        report_interval("Infinite-depth local product", lo*(1-tail), hi, 18)
    elif args.command == "census":
        if args.depth < 2 or args.seeds < 1:
            parser.error("census requires depth >= 2 and seeds >= 1")
        census(args.depth, args.seeds, factorizer=args.factorizer)
    elif args.command == "sieve":
        if not 2 <= args.depth <= 32 or args.seeds < 1 or args.prime_limit < 2:
            parser.error("sieve requires 2 <= depth <= 32, seeds >= 1 and prime limit >= 2")
        finite_sieve(args.depth, args.seeds, args.prime_limit)
    else:
        if args.depth < 2 or min(args.seeds) < 1:
            parser.error("witness requires depth >= 2 and positive seeds")
        witness(args.depth, args.seeds, args.sympy)


if __name__ == "__main__":
    main()
