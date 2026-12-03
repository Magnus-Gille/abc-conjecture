"""Reproduce the local sieve, product enclosure and finite seed census of the W3 note.

Usage: python3 abc_consecutive_seed_w3_check.py
Python standard library. The optional census uses GNU factor as a candidate
factorizer and independently proves every returned prime by Lucas certificates.
"""
import argparse
from collections import Counter
from functools import cache
from fractions import Fraction
from math import gcd, isqrt, log, prod
import subprocess


def primes_through(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            start = p * p
            flags[start::p] = bytes((limit - start) // p + 1)
    return (p for p in range(2, limit + 1) if flags[p])


def layers(t):
    c = 2 * t + 1
    f = c * c - 2
    g = (f - 2) ** 2 - 8
    return f, g


def orbit_layers(t, count, modulus=None):
    a, b = t, t + 1
    result = []
    for _ in range(count):
        result.append(a - b)
        a, b = 4 * a * b, (a - b) ** 2
        if modulus:
            a, b = a % modulus, b % modulus
    return result


def root_counts(p):
    return (2 if p % 8 in (1, 7) else 0,
            4 if p % 16 in (1, 15) else 0)


def local_checks():
    for t in range(1, 501):
        a, b = layers(t)
        assert orbit_layers(t, 3) == [-1, a, -b]
        assert gcd(a, b) == 1
    for p in primes_through(251):
        counts = root_counts(p)
        roots = [{t for t in range(p) if layers(t)[j] % p == 0} for j in range(2)]
        assert not roots[0] & roots[1]
        assert tuple(map(len, roots)) == counts
        for j, root_set in enumerate(roots):
            for root in root_set:
                assert sum(layers(root + p * a)[j] % (p * p) == 0 for a in range(p)) == 1
        if p <= 97:
            for j, expected in enumerate(counts):
                assert sum(layers(t)[j] % (p * p) == 0 for t in range(p * p)) == expected
        per_level = [0] * 7
        for t in range(p):
            hits = [j for j, d in enumerate(orbit_layers(t, 7, p)) if d % p == 0]
            assert len(hits) <= 1
            for j in hits:
                per_level[j] += 1
        for j in range(1, 7):
            order = 2 ** (j + 2)
            expected = 2**j if p % order in (1, order - 1) else 0
            assert per_level[j] == expected
    assert orbit_layers(54, 4) == [-1, 11879, -141063121, -19871981795619361]
    d3 = orbit_layers(54, 4)[3]
    assert d3 % (31**2) == 0 and d3 % (31**3) != 0
    for v in layers(54):
        assert all(v % (p*p) for p in primes_through(isqrt(v)))
    print("recurrence/signs/gcd t=1..500; roots/lifts p<=251; full p^2 enumeration p<=97; layers j=1..6: passed")


def finite_crt_check():
    # Enumerate a complete period with the quadratic alone active at 7,
    # both old layers active at 17 and 31, and the octic active at 31.
    primes = (7, 17, 31)
    period = prod(p*p for p in primes)
    masks = []
    for p in primes:
        q = p*p
        local = bytes(all(v % q for v in layers(t)) for t in range(q))
        masks.append(local * (period // q))
    joint = bytes(a & b & c for a, b, c in zip(*masks))
    octic_mod = 31**2
    octic = bytes(orbit_layers(t, 4, octic_mod)[3] % octic_mod == 0 for t in range(octic_mod))
    drops = sum(a & b for a, b in zip(joint, octic * (period // octic_mod)))
    assert sum(joint) == 47 * 283 * 955
    assert drops == 47 * 283 * 8
    print(f"complete CRT period at 7,17,31: {period}; three-layer survivors={sum(joint)}, drops at 31={drops}")


def decimal_bound(value, places, upper=False):
    scale = 10**places
    n = value.numerator * scale
    d = value.denominator
    units = (n + d - 1) // d if upper else n // d
    return f"{units // scale}.{units % scale:0{places}d}"


def enclose_factor(lower, upper, q, roots):
    return lower * (q - roots) // q, (upper * (q - roots) + q - 1) // q


def euler_product(limit):
    # Fixed point endpoints. Each update rounds outwards, including the last.
    scale = 10**24
    lower = upper = scale
    four_lower = four_upper = scale
    prime_count = contributing = 0
    mean = 0.0
    for p in primes_through(limit):
        prime_count += 1
        r = sum(root_counts(p))
        if r:
            q = p * p
            lower, upper = enclose_factor(lower, upper, q, r)
            octic = 8 if p % 32 in (1, 31) else 0
            four_lower, four_upper = enclose_factor(four_lower, four_upper, q, r + octic)
            mean += r * log(p) / (p * (p - 1))
            contributing += 1
    # In each following block of 16, the sum of class weights over all
    # integers is 16. Integrate the decreasing bound after the first block.
    tail = Fraction(16, (limit + 1)**2) + Fraction(1, limit + 1)
    lo = Fraction(lower, scale)
    hi = Fraction(upper, scale)
    print(f"P={limit} primes={prime_count} nontrivial_factors={contributing}")
    print("D_P in", decimal_bound(lo, 17), decimal_bound(hi, 17, True))
    print("relative product loss <=", decimal_bound(tail, 17, True))
    print("D in", decimal_bound(lo * (1 - tail), 17), decimal_bound(hi, 17, True))
    print(f"truncated mean(log W3) = {mean:.10f} (floating point)")
    # Finite-sieve upper bound for density of W4=1, without an octic tail theorem.
    four_hi = Fraction(four_upper, scale)
    print("upper density W4=1 <=", decimal_bound(four_hi, 17, True))
    print("lower density W3=1 and W4>1 >=", decimal_bound(lo * (1 - tail) - four_hi, 17))
    return lo * (1 - tail), hi


def pi_bounds():
    """Machin's formula, with consecutive alternating rational partial sums."""
    def arctangent_bounds(d):
        terms = [Fraction((-1)**j, (2*j + 1) * d**(2*j + 1)) for j in range(37)]
        return sum(terms[:-1]), sum(terms)

    a_lo, a_hi = arctangent_bounds(5)
    b_lo, b_hi = arctangent_bounds(239)
    return 16*a_lo - 4*b_hi, 16*a_hi - 4*b_lo


def accelerated_product(limit=1_000_000):
    # Divide by the Euler factors for four even Dirichlet characters mod 16.
    # Linear terms cancel. The note derives the elementary constant and tail.
    scale = 10**26
    lower = upper = scale
    for p in primes_through(limit):
        if p == 2:
            continue
        n = p*p
        residue = p % 16
        if residue in (1, 15):
            numerator = (n - 6)*n**5
            denominator = (n - 1)**6
        elif residue in (7, 9):
            numerator = (n - 2)*n**5
            denominator = (n - 1)**4 * (n + 1)**2
        else:
            numerator = n**6
            denominator = (n*n - 1)**2 * (n*n + 1)
        lower = lower * numerator // denominator
        upper = (upper * numerator + denominator - 1) // denominator
    pi_lo, pi_hi = pi_bounds()
    b = Fraction(10, limit**3)
    lo = Fraction(lower * 4194304, scale * 5) * (1 - b) / pi_hi**12
    hi = Fraction(upper * 4194304, scale * 5) / ((1 - b) * pi_lo**12)
    print(f"character product P={limit}: D in", decimal_bound(lo, 19), decimal_bound(hi, 19, True))
    return lo, hi


def factor_batch(values):
    data = "".join(f"{v}\n" for v in values)
    run = subprocess.run(["factor"], input=data, capture_output=True, text=True, check=True)
    rows = []
    for value, line in zip(values, run.stdout.splitlines(), strict=True):
        left, right = line.split(":")
        factors = tuple(map(int, right.split()))
        assert int(left) == value == prod(factors)
        rows.append(factors)
    return rows


@cache
def prove_prime(p):
    # The powers in the complete factorization of p-1 need not share a
    # witness. Each witness forces the full q-part into the group order
    # modulo every prime divisor of p (Lucas/Pocklington).
    if p <= 100000:
        return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
    factors, = factor_batch([p - 1])
    for q in set(factors):
        if not prove_prime(q):
            return False
        for a in range(2, p):
            if pow(a, p - 1, p) == 1 and gcd(pow(a, (p - 1) // q, p) - 1, p) == 1:
                break
        else:
            return False
    return True


def census(limit):
    table = Counter()
    sum_log = 0.0
    for start in range(1, limit + 1, 500):
        values = [v for t in range(start, min(limit + 1, start + 500)) for v in layers(t)]
        rows = factor_batch(values)
        for fs, gs in zip(rows[::2], rows[1::2], strict=True):
            assert all(prove_prime(p) for p in fs + gs)
            wf = prod(fs) // prod(set(fs))
            wg = prod(gs) // prod(set(gs))
            table[(wf == 1, wg == 1)] += 1
            sum_log += log(wf * wg)
    print(f"t=1..{limit}: both={table[True, True]} f_only={table[True, False]} "
          f"g_only={table[False, True]} neither={table[False, False]}")
    print(f"share={table[True, True] / limit:.8f} mean(log W3)={sum_log / limit:.8f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-limit", type=int, default=10_000_000)
    parser.add_argument("--seeds", type=int, default=2000,
                        help="number of seeds for certified GNU factor census (0 skips)")
    args = parser.parse_args()
    if args.prime_limit < 16 or args.prime_limit % 16 or args.seeds < 0:
        parser.error("prime limit must be a positive multiple of 16, seeds nonnegative")
    local_checks()
    finite_crt_check()
    lo, hi = euler_product(args.prime_limit)
    other_lo, other_hi = accelerated_product()
    assert max(lo, other_lo) <= min(hi, other_hi)
    if args.seeds:
        census(args.seeds)
