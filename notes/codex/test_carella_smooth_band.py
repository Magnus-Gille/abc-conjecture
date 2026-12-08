"""Compare the band scanner with an independent enumeration of smooth products."""
import argparse
from bisect import bisect_left
from math import prod
import subprocess


def products(primes, limit, i=0, value=1, factors=()):
    if i == len(primes):
        yield value, factors
        return
    q = primes[i]
    yield from products(primes, limit, i+1, value, factors)
    exponent = 0
    while value*q <= limit:
        value *= q
        exponent += 1
        yield from products(primes, limit, i+1, value, (*factors, (q, exponent)))


def rows(binary, *args):
    stdout = subprocess.check_output([binary, *map(str, args)], text=True)
    return {tuple(map(int, line.split()[1:])) for line in stdout.splitlines() if line.startswith("hit\t")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scanner")
    args = parser.parse_args()
    lower, upper = 19, 500
    alphabet = (2, 3, 5, 7, 11, 13)
    primes = [p for p in range(lower+1, upper+1) if all(p % q for q in range(2, p))]
    powers = [p**5 for p in primes]
    expected = set()
    for c, factors in products(alphabet, upper**5+upper**3):
        i = bisect_left(powers, c)-1
        if i < 0:
            continue
        p = primes[i]
        if c <= powers[i]+p**3 and c % p:
            a = prod(q**(e//5) for q, e in factors)
            expected.add((c//a**5, p, a, c, prod(q for q, _ in factors), factors[-1][0], len(factors)))
    actual = set.union(*(rows(args.scanner, "--smooth-band", 13, upper, 6, 1, i, lower) for i in range(5)))
    legacy = {row for row in rows(args.scanner, "--smooth", 13, upper) if row[1] > lower}
    if actual != expected or legacy != expected or len(expected) != 53:
        raise SystemExit("band and/or legacy scanner disagrees with the independent smooth-product enumeration")
    print(f"Exact agreement for {len(expected)} windows in five bands")


if __name__ == "__main__":
    main()
