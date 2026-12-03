"""Summarize exact simple-prime counts from the certified octic factor ledger."""
from argparse import ArgumentParser
from collections import Counter
from math import log, log2
from pathlib import Path

from abc_middle_prime_census import read_rows
from abc_second_hensel_ledger import check_ledger_hash


X = 2**18
THRESHOLDS = (2, 31, 127, 1023, 8191, 65535, 131071)


def summarize(path):
    check_ledger_hash(path)
    populations = {y: Counter() for y in THRESHOLDS}
    smallest_largest = None
    power_failures = Counter()
    for i, (c, row) in enumerate(read_rows(path)):
        if c != X + 2*i + 1:
            raise ValueError(f'wrong input order at c={c}')
        primes = tuple(p for p, exponent in row if exponent == 1)
        largest = max(primes, default=0)
        candidate = (largest, c, row)
        if smallest_largest is None or candidate < smallest_largest:
            smallest_largest = candidate
        for numerator, denominator in ((27, 20), (7, 5)):
            power_failures[numerator, denominator] += largest**denominator <= c**numerator
        for y, population in populations.items():
            population[sum(p > y for p in primes)] += 1
    for y, population in populations.items():
        n = sum(population.values())
        if n != X//2:
            raise ValueError('incomplete certified shell')
        u = 18/log2(2*y)
        weight = 1/(1+log(u))
        cdf = [sum(population[j] for j in range(k+1)) for k in range(5)]
        mean = sum(j*count for j, count in population.items())/n
        moment = sum(weight**j*count for j, count in population.items())/n
        print(y, f'u={u:.8f}', cdf, f'mean={mean:.8f}', f'moment={moment:.8f}', f'u*moment={u*moment:.8f}')
        print('  histogram', sorted(population.items()))
    print('smallest largest simple prime, c, factorization', smallest_largest)
    print('failed strict inequalities q^denominator > c^numerator', dict(power_failures))


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('ledger', type=Path)
    summarize(cli.parse_args().ledger)
