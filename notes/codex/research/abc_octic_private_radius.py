"""Compute exact private-prime radii for the certified positive odd inputs."""
from collections import Counter
from pathlib import Path

from abc_middle_prime_census import octic, read_rows
from abc_second_hensel_ledger import X, check_ledger_hash


def all_roots(c, prime):
    # Evaluate T_j(1/c) by recurrence for j=1,3,5,7 and invert at odd degrees.
    inv = pow(c, -1, prime)
    previous, current = 1, inv
    roots = set()
    for degree in range(1, 8):
        if degree % 2:
            root = pow(current, -1, prime)
            roots.update((root, prime-root))
        previous, current = current, (2*inv*current-previous) % prime
    if len(roots) != 8 or any(octic(r) % prime for r in roots):
        raise ValueError(f"incomplete roots at prime {prime}")
    return roots


def distance_to_other_positive_root(c, prime):
    smallest = prime
    for root in all_roots(c, prime):
        below = root + (c-root)//prime * prime
        for neighbor in (below-prime, below, below+prime):
            if neighbor > 0 and neighbor != c:
                smallest = min(smallest, abs(neighbor-c))
    return smallest


def run():
    path = Path(__file__).with_name("abc_middle_prime_shell_18.rows.gz")
    check_ledger_hash(path)
    stats = Counter()
    worst = None
    for index, (c, row) in enumerate(read_rows(path)):
        if c != X+2*index+1:
            raise ValueError("incomplete shell")
        best = max((distance_to_other_positive_root(c, prime), prime)
                   for prime, exponent in row if exponent == 1)
        candidate = (best[0], c, best[1])
        if worst is None or candidate < worst:
            worst = candidate
        for power in (1, 2, 3):
            stats[power] += best[0] > X**power
    assert index+1 == X//2
    print("shell", X, "rows", index+1)
    print("smallest of the best distances, seed, witnessing prime", *worst)
    print("seeds with nearest distance > X^k", dict(stats))


if __name__ == "__main__":
    run()
