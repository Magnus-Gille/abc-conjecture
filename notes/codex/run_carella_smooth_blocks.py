"""Run, resume, or independently verify a Carella smooth-block census."""

import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from dataclasses import dataclass
import fcntl
import gzip
import hashlib
import json
from itertools import chain
import math
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from mpmath import iv
from sympy import isprime, nextprime, primerange


COLUMNS = "columns\tm\tp\ta\tc\tradical\tmax_prime\tomega"
COUNTERS = (
    "cores_scanned", "proxy_lower_convergents", "proxy_exact_windows",
    "proxy_smooth_windows", "hits",
)
MAX_SMOOTH_CAP = 55
MAX_BAND_CAP = 59
MAX_UNBANDED_CEILING = 10**12
OLD_MAX_BAND_CEILING = 1_881_316_111_481
MAX_BAND_CEILING = 2_513_675_041_637
MAX_EXTENDED_BAND_OMEGA = 11


def at_most(left, right):
    if left <= right:
        return True
    if left > right:
        return False
    raise ArithmeticError(f"intervals overlap when testing {left} <= {right}")


def cutoffs(p):
    log_x = 5 * iv.ln(p)
    log_log_x = iv.ln(log_x)
    return log_x / (7 * log_log_x), log_log_x + 3 * iv.sqrt(log_log_x)


@dataclass(frozen=True)
class Spec:
    cap: int
    ceiling: int
    omega: int
    prefix_length: int
    primes: tuple
    lower: int | None = None

    @property
    def block_count(self):
        return 5 ** self.prefix_length

    def header(self, index):
        fields = (self.cap, self.ceiling, self.omega, self.prefix_length, index)
        if self.lower is None:
            return "smooth_block_bounds\t" + "\t".join(map(str, fields))
        return "smooth_band_bounds\t" + "\t".join(map(str, (*fields, self.lower)))

    def filename(self, index):
        return f"block-{index:0{len(str(self.block_count - 1))}d}.tsv.gz"

    def check_global_cutoffs(self):
        # Both cutoffs increase with p on p>=2, since log(p^5)>e.
        log_y, z = cutoffs(self.ceiling)
        if at_most(iv.ln(int(nextprime(self.cap))), log_y):
            raise ValueError("coarse cap omits a potentially eligible prime")
        eligible_primes = sum(at_most(iv.ln(p), log_y) for p in self.primes)
        if self.omega < eligible_primes and at_most(iv.mpf(self.omega + 1), z):
            raise ValueError("global omega cap omits potentially eligible supports")


def file_digest(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def sync_directory(path):
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def check_manifest(directory, spec, binary_digest, create):
    path = directory / "manifest.json"
    expected = {
        "format": 1, "binary_sha256": binary_digest, "cap": spec.cap,
        "ceiling": spec.ceiling, "omega": spec.omega,
        "prefix_length": spec.prefix_length, "prefix_primes_descending": list(
            reversed(spec.primes[len(spec.primes) - spec.prefix_length:])
        ),
    }
    if spec.lower is not None:
        expected.update(format=2, exclusive_lower=spec.lower)
    if path.exists():
        if json.loads(path.read_text()) != expected:
            raise ValueError("manifest mismatch: use a different output directory")
    elif not create or any(directory.glob("*.tsv.gz")):
        raise ValueError("missing manifest or unclaimed compressed blocks")
    else:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="ascii", dir=directory, delete=False,
        ) as temp:
            pending = Path(temp.name)
            try:
                json.dump(expected, temp, indent=2, sort_keys=True)
                temp.write("\n")
                temp.flush()
                os.fsync(temp.fileno())
                os.replace(pending, path)
                sync_directory(directory)
            finally:
                pending.unlink(missing_ok=True)
    return expected


def validate_hit(fields, spec, index):
    if len(fields) != 7:
        raise ValueError("invalid hit columns")
    m, p, a, c, radical, largest, omega = map(int, fields)
    if not ((spec.lower or 1) < p <= spec.ceiling and isprime(p) and 1 <= a < p
            and m >= 2 and m * a**5 == c
            and p**5 < c <= p**5 + p**3 and math.gcd(c, p) == 1
            and 1 <= omega <= spec.omega):
        raise ValueError(f"invalid primitive fifth-power hit at {p}, {c}")

    remaining = c
    core = 1
    factors = []
    core_exponents = {}
    for q in spec.primes:
        exponent = 0
        while remaining % q == 0:
            remaining //= q
            exponent += 1
        if exponent:
            factors.append(q)
            core_exponents[q] = exponent % 5
            core *= q ** (exponent % 5)
    if (remaining != 1 or core != m or math.prod(factors) != radical
            or not factors or factors[-1] != largest or len(factors) != omega):
        raise ValueError(f"factorization mismatch at {p}, {c}")

    residual_index = index
    for q in reversed(spec.primes[len(spec.primes) - spec.prefix_length:]):
        if core_exponents.get(q, 0) != residual_index % 5:
            raise ValueError(f"wrong core prefix at {p}, {c}")
        residual_index //= 5
    log_y, z = cutoffs(p)
    smoothness = at_most(iv.ln(largest), log_y)
    few_primes = at_most(iv.mpf(omega), z)
    if smoothness and few_primes:
        verdict = "eligible"
    elif smoothness:
        verdict = "omega"
    elif few_primes:
        verdict = "smoothness"
    else:
        verdict = "both"
    return (p, c, largest, omega), radical, verdict


def validate_block(path, spec, index):
    raw = {}
    counters = {}
    with gzip.open(path, "rt", encoding="ascii", newline="") as handle:
        if handle.readline() != spec.header(index) + "\n":
            raise ValueError(f"wrong parameters or block index in {path}")
        if handle.readline() != COLUMNS + "\n":
            raise ValueError(f"missing columns in {path}")
        for line in handle:
            if not line.endswith("\n"):
                raise ValueError(f"unterminated line in {path}")
            tag, *fields = line[:-1].split("\t")
            if tag == "hit":
                if counters:
                    raise ValueError(f"hit after counters in {path}")
                row, radical, verdict = validate_hit(fields, spec, index)
                key = row[:2]
                if key in raw:
                    raise ValueError(f"duplicate hit in {path}: {key}")
                raw[key] = row, radical, verdict
                continue
            position = len(counters)
            if (position >= len(COUNTERS) or tag != COUNTERS[position]
                    or len(fields) != 1 or not fields[0].isascii()
                    or not fields[0].isdecimal()):
                raise ValueError(f"invalid counter in {path}: {line.strip()}")
            counters[tag] = int(fields[0])
    if tuple(counters) != COUNTERS or counters["hits"] != len(raw):
        raise ValueError(f"incomplete block {path}")
    funnel = [counters[key] for key in COUNTERS[1:]]
    if any(a < b for a, b in zip(funnel, funnel[1:])):
        raise ValueError(f"inconsistent counters in {path}")
    return counters, raw


def run_block(binary, directory, spec, index):
    destination = directory / spec.filename(index)
    command = [
        str(binary), "--smooth-block", str(spec.cap), str(spec.ceiling),
        str(spec.omega), str(spec.prefix_length), str(index),
    ]
    if spec.lower is not None:
        command[1] = "--smooth-band"
        command.append(str(spec.lower))
    with tempfile.NamedTemporaryFile(dir=directory, delete=False) as temp:
        pending = Path(temp.name)
        try:
            with tempfile.TemporaryFile(dir=directory) as stderr:
                with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=stderr) as process:
                    with gzip.GzipFile(filename="", mode="wb", fileobj=temp, mtime=0) as compressed:
                        shutil.copyfileobj(process.stdout, compressed)
                    if process.wait():
                        stderr.seek(0)
                        raise RuntimeError(
                            f"block {index} exited {process.returncode}: "
                            + stderr.read().decode(errors="replace")
                        )
            temp.flush()
            os.fsync(temp.fileno())
            validated = validate_block(pending, spec, index)
            os.replace(pending, destination)
            sync_directory(directory)
            return validated
        finally:
            pending.unlink(missing_ok=True)


def census(binary, directory, spec, workers, summary_only):
    spec.check_global_cutoffs()
    if not summary_only:
        directory.mkdir(parents=True, exist_ok=True)
    with (directory / ".lock").open("a+b") as lock:
        # One driver owns the directory, including any manifest creation.
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with tempfile.TemporaryDirectory(prefix="carella-executable-", dir=directory) as scratch:
            # The manifest hashes the exact executable launched by every block.
            snapshot = Path(scratch) / "scanner"
            shutil.copyfile(binary, snapshot)
            snapshot.chmod(0o700)
            manifest = check_manifest(directory, spec, file_digest(snapshot), not summary_only)
            existing = set()
            for path in directory.glob("*.tsv.gz"):
                digits = path.name.removeprefix("block-").removesuffix(".tsv.gz")
                if not digits.isascii() or not digits.isdecimal():
                    raise ValueError(f"unexpected compressed block filename: {path.name}")
                index = int(digits)
                if index >= spec.block_count or path.name != spec.filename(index):
                    raise ValueError(f"unexpected compressed block filename: {path.name}")
                existing.add(index)

            totals = dict.fromkeys(COUNTERS, 0)
            hits = {}

            def incorporate(validated):
                counts, raw = validated
                overlapping = hits.keys() & raw.keys()
                if overlapping:
                    raise ValueError(f"duplicate hit across blocks: {min(overlapping)}")
                hits.update(raw)
                for key, count in counts.items():
                    totals[key] += count

            missing = []
            first_unseen = 0
            for index in sorted(existing):
                if index > first_unseen:
                    missing.append([first_unseen, index - 1])
                incorporate(validate_block(directory / spec.filename(index), spec, index))
                first_unseen = index + 1
            if first_unseen < spec.block_count:
                missing.append([first_unseen, spec.block_count - 1])
            if missing and not summary_only:
                jobs = chain.from_iterable(range(lo, hi + 1) for lo, hi in missing)
                with ThreadPoolExecutor(max_workers=workers) as pool:
                    def submit(index):
                        return pool.submit(run_block, snapshot, directory, spec, index)

                    active = set()
                    for _ in range(workers):
                        index = next(jobs, None)
                        if index is None:
                            break
                        active.add(submit(index))
                    while active:
                        done, active = wait(active, return_when=FIRST_COMPLETED)
                        for job in done:
                            incorporate(job.result())
                            index = next(jobs, None)
                            if index is not None:
                                active.add(submit(index))
                missing = []

    result = {
        **manifest, "complete": not missing, "block_count": spec.block_count,
        "missing_inclusive_ranges": missing,
        "missing_count": sum(hi - lo + 1 for lo, hi in missing), "counters": totals,
    }
    if missing:
        return result

    digest = hashlib.sha256()
    failures = {"smoothness": 0, "omega": 0, "both": 0}
    eligible = []
    for _, (row, radical, verdict) in sorted(hits.items()):
        digest.update((",".join(map(str, row)) + "\n").encode("ascii"))
        p, c, largest, omega = row
        if verdict == "eligible":
            eligible.append({
                "p": p, "c": c, "gap": c - p**5, "largest_prime": largest,
                "omega": omega, "radical": radical,
            })
        else:
            failures[verdict] += 1
    result.update(
        sorted_primitive_candidates_sha256=digest.hexdigest(),
        rejected=failures, carella_hits=eligible,
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("cap", type=int)
    parser.add_argument("ceiling", type=int)
    parser.add_argument("omega", type=int)
    parser.add_argument("prefix_len", type=int)
    parser.add_argument("--lower", type=int, help="exclusive lower prime bound for a band scan")
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--summary-only", action="store_true")
    args = parser.parse_args()
    band = args.lower is not None
    max_ceiling = MAX_BAND_CEILING if band else MAX_UNBANDED_CEILING
    max_cap = MAX_BAND_CAP if band else MAX_SMOOTH_CAP
    extended_band = band and (args.cap > MAX_SMOOTH_CAP or args.ceiling > OLD_MAX_BAND_CEILING)
    max_omega = MAX_EXTENDED_BAND_OMEGA if extended_band else 16
    if band and not 1 <= args.lower < args.ceiling:
        parser.error("require 1 <= LOWER < P")
    if not (2 <= args.cap <= max_cap and 2 <= args.ceiling <= max_ceiling
            and 0 <= args.omega <= max_omega and args.workers >= 1):
        parser.error("invalid cap, P, omega or worker count")
    primes = tuple(map(int, primerange(2, args.cap + 1)))
    if not 0 <= args.prefix_len <= len(primes):
        parser.error("prefix length must be between zero and the number of allowed primes")
    iv.dps = 50 if args.lower is None else 80
    spec = Spec(args.cap, args.ceiling, args.omega, args.prefix_len, primes, args.lower)
    try:
        result = census(args.binary, args.directory, spec, args.workers, args.summary_only)
    except (ArithmeticError, EOFError, OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["complete"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
