"""Count admissible cores independently and check the archived block totals."""

import argparse
import gzip
from bisect import bisect_right
from collections import defaultdict
from itertools import product
from math import prod
from pathlib import Path


CEILING = 1_881_316_111_481
PREFIX = (53, 47, 43, 41)
OMEGA = 11


def products_by_weight(primes):
    groups = defaultdict(list)
    for exponents in product(range(5), repeat=len(primes)):
        value = prod(p**e for p, e in zip(primes, exponents))
        groups[sum(e != 0 for e in exponents)].append(value)
    return groups


def predict():
    left = products_by_weight((2, 3, 5, 7, 11, 13))
    right = products_by_weight((17, 19, 23, 29, 31, 37))
    cumulative = [sorted(n for w, values in right.items() if w <= k for n in values)
                  for k in range(OMEGA + 1)]
    result = {}
    for index in range(5**len(PREFIX)):
        exponents = [(index // 5**j) % 5 for j in range(len(PREFIX))]
        prefix = prod(p**e for p, e in zip(PREFIX, exponents))
        remaining = OMEGA - sum(e != 0 for e in exponents)
        limit = (CEILING**5 + CEILING**3) // prefix
        # The all-zero prefix includes the all-zero core, which is excluded.
        result[index] = sum(
            bisect_right(cumulative[remaining - weight], limit // n)
            for weight, values in left.items() if weight <= remaining for n in values
        ) - (index == 0)
    return result


def check_blocks(directory, predicted):
    checked = set()
    for path in sorted(directory.glob("block-*.tsv.gz")):
        index = int(path.name.split(".")[0].split("-")[1])
        if index not in predicted or index in checked:
            raise ValueError(f"unexpected or duplicate block {path}")
        with gzip.open(path, "rt") as stream:
            header = stream.readline().split()
            expected = ["smooth_band_bounds", "53", str(CEILING), str(OMEGA),
                        str(len(PREFIX)), str(index), "1000000000000"]
            if header != expected:
                raise ValueError(f"wrong band in {path}")
            totals = [int(line.split()[1]) for line in stream if line.startswith("cores_scanned\t")]
            if totals != [predicted[index]]:
                raise ValueError(f"{path} has counts {totals}, expected {predicted[index]}")
        checked.add(index)
    return checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--require-complete", action="store_true")
    parser.add_argument("--table", type=Path, help="write the independent count per block as TSV")
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error("block directory does not exist")
    predicted = predict()
    total = sum(predicted.values())
    if total != 30_785_302_206:
        raise ValueError(f"computed an unexpected total of {total} cores")
    checked = check_blocks(args.directory, predicted)
    if args.require_complete and len(checked) != len(predicted):
        raise SystemExit(f"only {len(checked)} of {len(predicted)} blocks are complete")
    if args.table:
        with args.table.open("w") as out:
            print("prefix_index\tcores_scanned", file=out)
            for index, count in predicted.items():
                print(index, count, sep="\t", file=out)
    print(f"{total} cores in {len(predicted)} prefixes, {len(checked)} archive blocks matched")


if __name__ == "__main__":
    main()
