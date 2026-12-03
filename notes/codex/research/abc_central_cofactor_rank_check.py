"""Replay GF(2) ranks and private odd-valuation factors in the complete octic shell."""
from argparse import ArgumentParser
from collections import defaultdict
from math import prod
from pathlib import Path

from abc_middle_prime_census import octic, read_rows
from abc_second_hensel_ledger import X, check_ledger_hash


def insert(vector, pivots):
    """Sparse elimination; the largest remaining prime is the pivot."""
    vector = set(vector)
    while vector:
        pivot = max(vector)
        if pivot not in pivots:
            pivots[pivot] = vector
            return True
        vector.symmetric_difference_update(pivots[pivot])
    return False


def report(path):
    check_ledger_hash(path)
    rows = list(read_rows(path))
    if [c for c, _ in rows] != list(range(X+1, 2*X, 2)):
        raise ValueError("wrong shell")
    owners = defaultdict(list)
    all_pivots = {}
    first_pivots = {}
    first_count = 0
    first_square_count = 0
    for c, row in rows:
        if prod(q**e for q, e in row) != octic(c):
            raise ValueError(f"inconsistent factorization at {c}")
        support = [q for q, e in row if e % 2]
        insert(support, all_pivots)
        if any(X*X <= q < 4*X*X for q, _ in row):
            first_count += 1
            insert(support, first_pivots)
        first_square_count += any(X*X <= q < 4*X*X and e >= 2 for q, e in row)
        for q, _ in row:
            owners[q].append(c)
    print("shell rows, squareclass rank", len(rows), len(all_pivots))
    print("first-root seeds, squareclass rank, square hits in [X^2,4X^2)",
          first_count, len(first_pivots), first_square_count)
    # The nearest other odd seed with q dividing h, within the complete ledger.
    distance = {}
    infinity = 2*X
    for q, seeds in owners.items():
        for idx, c in enumerate(seeds):
            left = c-seeds[idx-1] if idx else infinity
            right = seeds[idx+1]-c if idx+1 < len(seeds) else infinity
            distance[c, q] = min(left, right)
    radii = (16, 64, 256, 512, 4096)
    counts = {h: [0, 0, 0] for h in radii}
    private_all = [0, 0]
    for c, row in rows:
        odd = max((distance[c, q] for q, e in row if e % 2), default=0)
        simple = max((distance[c, q] for q, e in row if e == 1), default=0)
        private_all[0] += odd == infinity
        private_all[1] += simple == infinity
        for h in radii:
            if X+h < c <= 2*X-h:
                values = counts[h]
                values[0] += 1
                values[1] += odd > h
                values[2] += simple > h
    print("whole-shell private odd, simple (shell only)", *private_all)
    for h in radii:
        print("radius, eligible, private odd, private simple", h, *counts[h])


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("ledger", nargs="?", type=Path,
                     default=Path(__file__).with_name("abc_middle_prime_shell_18.rows.gz"))
    report(cli.parse_args().ledger)
