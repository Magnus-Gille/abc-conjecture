"""Verify the recovered 20 PARI batches against FLINT and the earlier ledgers."""
import gzip
import hashlib
from itertools import zip_longest
from pathlib import Path

from abc_central_candidate_factorization import candidate_primes
from abc_middle_prime_census import flint_isprime, verify_row

HERE = Path(__file__).resolve().parent
DIGEST = "432d3b1dbcdaf55e2fe68878e96697ea2dc2570bf6dcd869e85a2d40cd31e95a"


def main():
    first = candidate_primes()
    with gzip.open(HERE / "abc_central_factor_candidates.rows.gz", "rb") as stream:
        prior = {int(line.split(maxsplit=1)[0]): line for line in stream}
    seeds = (917505 + 128 * block + 2 * lane
             for block in range(1024) for lane in range(20))
    digest = hashlib.sha256()
    isprime = flint_isprime()
    checked = overlap = squarefree = 0
    with gzip.open(HERE / "abc_central_factor_shell19_supplement.rows.gz", "rb") as stream:
        for seed, line in zip_longest(seeds, stream):
            if seed is None or line is None:
                raise ValueError("unexpected ledger length")
            raw_seed, *fields = line.split()
            if int(raw_seed) != seed:
                raise ValueError(f"expected seed {seed}, found {raw_seed!r}")
            factors = tuple(tuple(map(int, field.split(b":"))) for field in fields)
            verify_row(seed, factors, isprime)
            band = {p for p, _ in factors if 2**38 <= p < 2**40}
            if band != first.get(seed, set()):
                raise ValueError(f"first-prime mismatch at {seed}")
            if seed in prior:
                if prior[seed] != line:
                    raise ValueError(f"earlier factorization differs at {seed}")
                overlap += 1
            digest.update(line)
            squarefree += all(e == 1 for _, e in factors)
            checked += 1
    if digest.hexdigest() != DIGEST:
        raise ValueError("canonical SHA-256 mismatch")
    print(f"{checked} verified rows, {overlap} earlier rows, {checked-overlap} new seeds, "
          f"{squarefree} squarefree values")
    print(digest.hexdigest())


if __name__ == "__main__":
    main()
