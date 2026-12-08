"""Count fifth-power-free cores per prefix by independent meet in the middle."""

import argparse
from bisect import bisect_right
from collections import defaultdict
import gzip
from itertools import product
from math import prod
from pathlib import Path

from check_carella_before61_cutoff import CAP, LOWER, OMEGA, UPPER


ALPHABET = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)


def products_by_support(primes):
    grouped = defaultdict(list)
    powers = [[(p**e, int(e != 0)) for e in range(5)] for p in primes]
    for items in product(*powers):
        value = prod(n for n, _ in items)
        support = sum(w for _, w in items)
        grouped[support].append(value)
    return grouped


def predict(prefix_length, split):
    prefix = tuple(reversed(ALPHABET[-prefix_length:]))
    tail = ALPHABET[:-prefix_length]
    left = products_by_support(tail[:split])
    right = products_by_support(tail[split:])
    cumulative = [
        sorted(n for weight, values in right.items() if weight <= k for n in values)
        for k in range(OMEGA + 1)
    ]
    ceiling = UPPER**5 + UPPER**3
    counts = []
    for index in range(5**prefix_length):
        exponents = [(index // 5**j) % 5 for j in range(prefix_length)]
        value = prod(p**e for p, e in zip(prefix, exponents))
        limit = ceiling // value
        budget = OMEGA - sum(e != 0 for e in exponents)
        total = sum(
            bisect_right(cumulative[budget - weight], limit // n)
            for weight, values in left.items() if weight <= budget for n in values
        )
        counts.append(total - (index == 0))  # Drop the empty core m=1.
    return counts


def check_blocks(directory, counts, prefix_length):
    checked = set()
    for path in sorted(directory.glob("block-*.tsv.gz")):
        index = int(path.name.removeprefix("block-").removesuffix(".tsv.gz"))
        if not 0 <= index < len(counts) or index in checked:
            raise ValueError(f"unexpected or duplicate block {path}")
        with gzip.open(path, "rt") as stream:
            expected = ["smooth_band_bounds", *map(str, (CAP, UPPER, OMEGA,
                        prefix_length, index, LOWER))]
            if stream.readline().split() != expected:
                raise ValueError(f"wrong band in {path}")
            totals = [int(line.split()[1]) for line in stream if line.startswith("cores_scanned\t")]
        if totals != [counts[index]]:
            raise ValueError(f"{path} has counts {totals}, expected {counts[index]}")
        checked.add(index)
    return len(checked)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix-length", type=int, choices=(4, 5), default=5)
    parser.add_argument("--split", type=int, choices=(5, 6, 7), default=5)
    parser.add_argument("--table", type=Path)
    parser.add_argument("--blocks", type=Path)
    parser.add_argument("--require-complete", action="store_true")
    args = parser.parse_args()
    if args.require_complete and not args.blocks:
        parser.error("--require-complete needs --blocks")
    if args.blocks and not args.blocks.is_dir():
        parser.error("--blocks must name an existing directory")
    counts = predict(args.prefix_length, args.split)
    if args.table:
        with args.table.open("w", encoding="ascii") as stream:
            print("prefix_index\tcores_scanned", file=stream)
            for index, count in enumerate(counts):
                print(index, count, sep="\t", file=stream)
    checked = check_blocks(args.blocks, counts, args.prefix_length) if args.blocks else 0
    if args.require_complete and checked != len(counts):
        raise SystemExit(f"only {checked} of {len(counts)} blocks are present")
    print(f"{sum(counts)} cores, {len(counts)} prefixes, range {min(counts)} to {max(counts)}, "
          f"{checked} archive blocks matched")


if __name__ == "__main__":
    main()
