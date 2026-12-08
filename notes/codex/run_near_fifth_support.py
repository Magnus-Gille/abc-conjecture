"""Run disjoint support intervals and save each completed block atomically."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import tempfile


def run_block(binary, directory, first, last, ceiling):
    destination = directory / f"{first:09d}-{last:09d}.tsv"
    bounds = f"support_bounds\t{first}\t{last}\t{ceiling}"

    def verify(output):
        lines = output.splitlines()
        if not lines or lines[0] != bounds:
            raise ValueError(f"unexpected interval for {destination}")
        hits = sum(line.startswith("hit\t") for line in lines)
        if lines[-1] != f"hits\t{hits}":
            raise ValueError(f"incomplete block in {destination}")
        return hits

    if destination.exists():
        verify(destination.read_text())
        return
    result = subprocess.run(
        [binary, "--support", str(first), str(last), str(ceiling)],
        check=True, capture_output=True, text=True,
    )
    hits = verify(result.stdout)
    with tempfile.NamedTemporaryFile(mode="w", dir=directory, delete=False) as temp:
        temp.write(result.stdout)
        temp.flush()
        os.fsync(temp.fileno())
    try:
        os.link(temp.name, destination)
    except FileExistsError:
        if destination.read_text() != result.stdout:
            raise ValueError(f"concurrent results differ in {destination}")
    finally:
        Path(temp.name).unlink()
    print(f"checked {first}..{last}, {hits} hits", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("first", type=int)
    parser.add_argument("last", type=int)
    parser.add_argument("ceiling", type=int)
    parser.add_argument("--block", default=100_000, type=int)
    parser.add_argument("--workers", default=2, type=int)
    args = parser.parse_args()
    if not (1 <= args.first <= args.last and args.block > 0 and args.workers > 0):
        parser.error("invalid bounds, block size or worker count")
    args.directory.mkdir(parents=True, exist_ok=True)
    binary = args.binary.resolve(strict=True)

    def run(first):
        last = min(first + args.block - 1, args.last)
        run_block(binary, args.directory, first, last, args.ceiling)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for _ in pool.map(run, range(args.first, args.last + 1, args.block)):
            pass


if __name__ == "__main__":
    main()
