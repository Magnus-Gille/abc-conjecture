#!/usr/bin/env python3
"""Independent arithmetic-derivative construction, using exact rationals."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm, prod


@lru_cache(maxsize=None)
def factors(n):
    out = {}
    trial = 2
    while trial * trial <= n:
        exponent = 0
        while n % trial == 0:
            n //= trial
            exponent += 1
        if exponent:
            out[trial] = exponent
        trial = 3 if trial == 2 else trial + 2
    if n != 1:
        out[n] = 1
    return out


def ceil_sqrt(n):
    root = isqrt(n)
    return root + (root * root < n)


def signed_residue(x, p):
    return (x + p // 2) % p - p // 2


def exact_int(x):
    assert x.denominator == 1, x
    return x.numerator


def crt_residue(multiplier, target, radical, p):
    numerator = exact_int(multiplier * target * radical)
    return signed_residue(numerator * pow(radical // p, -1, p), p)


def coefficients(values):
    a, b, c = values
    assert a <= b and a + b == c and gcd(a, b) == 1
    by_n = [factors(n) for n in values]
    merged = {p: exp for decomposition in by_n for p, exp in decomposition.items()}
    assert len(merged) == sum(map(len, by_n))
    radicals = tuple(prod(dec) for dec in by_n)
    ra, rb, rc = radicals
    radical = prod(radicals)
    ell = lcm(*merged.values())
    large = [(i, p) for i, dec in enumerate(by_n) for p in dec if p * p > c]
    assert len({i for i, _ in large}) == len(large)

    if len(large) >= 2:
        (i, p), (j, q) = large[:2]
        left = (1 if i < 2 else -1) * values[i] * merged[p] // p
        right = (1 if j < 2 else -1) * values[j] * merged[q] // q
        divisor = gcd(left, right)
        psi = dict.fromkeys(merged, 0)
        psi[p], psi[q] = right // divisor, -left // divisor
        assert max(map(abs, psi.values())) ** 2 < c
        return f"sparse-{len(large)}", psi, None, None, ell, radical

    u = signed_residue(-(c // rc) * pow(rb, -1, ra), ra) if ra > 1 else 0
    xi = (Fraction(u, ra), Fraction(u, ra) + Fraction(c, radical),
          Fraction(u, ra) + Fraction(b, radical))
    assert all((rad * val).denominator == 1 for rad, val in zip(radicals, xi))
    assert a * xi[0] + b * xi[1] == c * xi[2]
    k = 1
    j = 0
    branch = "crt-none"
    q = None
    if large:
        i, q = large[0]
        pure = len(by_n[i]) == 1
        excluded = pure and a == 1
        branch = "crt-pure-unit" if excluded else ("crt-pure" if pure else "crt-mixed")
        if not excluded:
            upper = ceil_sqrt((q * q + c - 1) // c)
            assert upper * upper * c >= q * q > (upper - 1) ** 2 * c
            k = next((candidate for candidate in range(1, upper + 1)
                      if crt_residue(candidate, xi[i], radicals[i], q) ** 2 <= c), None)
            assert k is not None
            if pure:
                smallest_residue = crt_residue(k, xi[i], radicals[i], q)
                j = exact_int(Fraction(smallest_residue, q) - k * xi[i])
            else:
                j = -round(k * xi[0])

    assert a > 1 or xi[0] == j == 0
    psi = {}
    z = {}
    for index, dec in enumerate(by_n):
        target = k * xi[index] + j
        assert abs(target) <= 1 + Fraction(k * c, radical)
        if not dec:
            assert target == 0
            continue
        residues = {p: crt_residue(k, xi[index], radicals[index], p) for p in dec}
        correction = exact_int(target - sum((Fraction(residue, p) for p, residue in residues.items()), Fraction(0)))
        smallest = min(dec)
        residues[smallest] += correction * smallest
        if q is not None and branch != "crt-pure-unit":
            assert all(abs(value) <= (4 + len(dec)) * ceil_sqrt(c) for value in residues.values())
        assert sum((Fraction(residue, p) for p, residue in residues.items()), Fraction(0)) == target
        for p, residue in residues.items():
            z[p] = residue
            psi[p] = exact_int(Fraction(ell * residue, dec[p]))
    if q is not None and branch != "crt-pure-unit":
        assert abs(z[q]) <= ceil_sqrt(c)
    if branch == "crt-pure-unit":
        i, q = large[0]
        other = 3 - i
        assert z[q] == values[other] // radicals[other]
        assert psi[q] == ell * values[other] // radicals[other]
    return branch, psi, z, k, ell, radical


def check(values):
    a, b, c = values
    branch, psi, z, k, ell, radical = coefficients(values)
    def derivative(n):
        return sum((n // p) * exp * psi[p] for p, exp in factors(n).items())
    da, db, dc = map(derivative, values)
    assert da + db == dc, (values, psi, da, db, dc)
    wronskian = a * db - b * da
    assert wronskian != 0, (values, psi, da, db, dc)
    assert wronskian == a * dc - c * da == c * db - b * dc
    if k is not None:
        assert wronskian == ell * k * (a * b * c // radical)
    else:
        large = [p for n in values for p in factors(n) if p * p > c]
        assert abs(wronskian) == a * b * c // (large[0] * large[1])
    return branch, psi, z, k, ell, radical, wronskian


def main():
    cutoff = 300
    counts = Counter()
    cases = {}
    high_exponent_counts = Counter()
    excluded_overshoot = 0
    max_crt_ratio = Fraction()
    max_crt_case = None
    max_k = 0
    max_k_case = None
    for c in range(2, cutoff + 1):
        for a in range(1, c // 2 + 1):
            b = c - a
            if gcd(a, b) != 1:
                continue
            values = (a, b, c)
            if values == (1, 1, 2):
                counts["impossible-double-unit"] += 1
                continue
            branch, psi, z, k, ell, radical, w = check(values)
            counts[branch] += 1
            cases.setdefault(branch, (values, psi, k, w))
            if any(exp > 1 for n in values for exp in factors(n).values()):
                high_exponent_counts[branch] += 1
            if branch == "crt-pure-unit":
                excluded_overshoot += any(p * p > c and abs(value) > ceil_sqrt(c)
                                          for p, value in z.items())
            if k is not None and k > max_k:
                max_k, max_k_case = k, values
            if z and branch != "crt-pure-unit":
                ratio = Fraction(max(map(abs, z.values())), ceil_sqrt(c))
                if ratio > max_crt_ratio:
                    max_crt_ratio, max_crt_case = ratio, values
    print(f"sorted primitive triples c<={cutoff}: {counts.total()}")
    print(f"branches: {dict(sorted(counts.items()))}")
    print(f"branch subsets containing p^e with e>1: {dict(sorted(high_exponent_counts.items()))}")
    print(f"pure-prime unit cases with |z_q|>ceil(sqrt(c)): {excluded_overshoot}")
    print(f"largest CRT k: {max_k}, at {max_k_case}")
    print(f"largest nonexcluded CRT max|z_p|/ceil(sqrt(c)): {max_crt_ratio}, at {max_crt_case}")
    for branch in sorted(cases):
        print(f"first {branch}: {cases[branch]}")
    examples = [(1, 2**8, 2**8 + 1), (1, 2**16, 2**16 + 1),
                (1, 2**20 - 1, 2**20), (1, 2400, 2401), (2, 6436341, 6436343),
                (2, 10**6 - 1, 10**6 + 1), (3, 2**17 - 3, 2**17),
                (11, 16, 27), (5**7, 2**23 - 5**7, 2**23)]
    for values in examples:
        branch, psi, z, k, ell, radical, w = check(values)
        print(f"selected {values}: {branch}, L={ell}, R={radical}, k={k}, W={w}, max|psi|={max(map(abs, psi.values()))}")


if __name__ == "__main__":
    main()
