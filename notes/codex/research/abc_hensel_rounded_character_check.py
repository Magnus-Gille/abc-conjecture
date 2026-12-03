"""Small-prime character certificates on the complete central seed ledger."""
import argparse
from collections import Counter
import gzip
from math import isqrt
from pathlib import Path

from abc_middle_first_occurrence_check import H, evaluate, primes_up_to


def first_negative(c, p, tests):
    h = evaluate(H, c)
    assert h % p == 0
    n, rem = divmod(h, p*p)
    z = h + (1-n)*p*p
    assert z == p*(p+(h//p) % p)
    assert (isqrt(z)**2 == z) == (rem == 0)
    for q, residues in tests:
        if z % q not in residues:
            assert pow(z % q, (q-1)//2, q) == q-1
            return q
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", nargs="?", type=Path,
                        default=Path(__file__).with_name("abc_middle_prime_shell_18.rows.gz"))
    parser.add_argument("--limit", type=int, default=2000)
    args = parser.parse_args()
    tests = [(q, {i*i % q for i in range(q)}) for q in primes_up_to(args.limit)
             if q % 8 == 1]
    central, wide = Counter(), Counter()
    x = 2**18
    with gzip.open(args.ledger, "rt") as source:
        for index, row in enumerate(source):
            seed, *factors = row.split()
            c = int(seed)
            assert c == x+2*index+1
            for factor in factors:
                p, exponent = map(int, factor.split(":"))
                if not x*x//8 <= p < 16*x*x:
                    continue
                q = first_negative(c, p, tests)
                assert exponent == 1
                wide[q] += 1
                if x*x <= p < 4*x*x:
                    central[q] += 1
    assert index+1 == x//2 and sum(central.values()) == 7113 and sum(wide.values()) == 25315
    for name, result in (("Central two bands", central), ("Seven bands", wide)):
        print(name)
        left = sum(result.values())
        for q, _ in tests:
            left -= result[q]
            if result[q]:
                print(f"{q:4}: {result[q]:6} first negatives, {left:6} remaining")
            if left == 0:
                break
        print("Unresolved by requested prime cutoff:", result[None])
    controls = ((109, 31), (13225782173361, 83915559263),
                (13971591802827, 166795363039), (46277843882819, 255829046591))
    for c, p in controls:
        assert evaluate(H, c) % (p*p) == 0
        assert first_negative(c, p, tests) is None
    print("All four actual square divisors pass every character test.")


if __name__ == "__main__":
    main()
