"""Reproduce the full primitive-box checks for depth 3. Python standard library.

Run from any directory. The box census uses exact trial division, the product
uses outward-rounded integer endpoints, and the sample logarithms use floats.
"""
import argparse
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, log


def primes(bound):
    flags = bytearray([1]) * (bound + 1)
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((bound - p*p) // p + 1)
    return [p for p in range(2, bound + 1) if flags[p]]


def excess(value, trial_primes):
    """value/rad(value); after p^3 > residual only a prime square can repeat."""
    assert value > 0
    rest = value
    answer = 1
    for p in trial_primes:
        if p**3 > rest:
            break
        if rest % p == 0:
            rest //= p
            while rest % p == 0:
                answer *= p
                rest //= p
    root = isqrt(rest)
    if root * root == rest:
        answer *= root
    return answer


def layer_values(a, b):
    c = a + b
    layers = []
    d = a - b
    for _ in range(3):
        layers.append(abs(d))
        c *= c
        d = c - 2*d*d
    return layers


def census(height):
    # All three values are at most (2H)^4;  cube-root threshold proved in integers.
    top = (2 * height)**4
    cap = 1
    while cap**3 < top:
        cap *= 2
    trial_primes = primes(cap)
    counts = Counter()
    for b in range(2, height + 1):
        for a in range(1 + b % 2, b, 2):
            if gcd(a, b) == 1:
                d0, d1, d2 = layer_values(a, b)
                assert gcd(d0, d1) == gcd(d1, d2) == gcd(d2, d0) == 1
                w = excess(d0, trial_primes) * excess(d1, trial_primes) * excess(d2, trial_primes)
                counts[w] += 2  # Swapping a,b preserves the three absolute values.
    total = sum(counts.values())
    print(f"H={height}  admissible={total}  W3=1:{counts[1]}  share={counts[1]/total:.8f}")
    print("sample mean log W3:", sum(log(w)*n for w,n in counts.items()) / total)


def directed_decimal(r, upper=False, places=14):
    units, rem = divmod(r.numerator * 10**places, r.denominator)
    if rem and upper:
        units += 1
    return f"{units // 10**places}.{units % 10**places:0{places}d}"


def product_bounds(bound):
    scale = 10**25
    models = ("box depth 3", "line depth 4", "line depth 5")
    low = dict.fromkeys(models, scale)
    high = low.copy()
    mean = 0.
    for p in primes(bound):
        if p == 2:
            continue
        def count(j):
            m = 1 << (j+2)
            return (1 << j) if p % m in (1, m-1) else 0
        box = sum(count(j) for j in range(3))
        line4 = sum(count(j) for j in range(1,4))
        line5 = line4 + count(4)
        mean += box * log(p)/(p*p-1)
        for label, bad, mod in zip(models, (box, line4, line5), (p*(p+1), p*p, p*p)):
            low[label] = low[label] * (mod-bad) // mod
            high[label] = (high[label] * (mod-bad) + mod-1) // mod
    for model, maxroots in zip(models, (7,14,30)):
        lo = Fraction(low[model], scale) * max(0, 1-Fraction(maxroots, bound))
        hi = Fraction(high[model], scale)
        print(model, "in", directed_decimal(lo), directed_decimal(hi, True))
    print("partial box mean log W3:", mean, "at P =", bound)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--height", type=int, default=512)
    cli.add_argument("--prime-limit", type=int, default=1_000_000)
    opt = cli.parse_args()
    if opt.height < 2 or opt.prime_limit < 2:
        cli.error("both bounds must be at least 2")
    census(opt.height)
    product_bounds(opt.prime_limit)
