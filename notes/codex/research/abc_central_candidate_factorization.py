"""Refactor all distinct seeds with an archived central first divisor (PARI/GP)."""
import argparse
import concurrent.futures
import gzip
import hashlib
import math
from collections import Counter, defaultdict
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def candidate_primes():
    by_seed = defaultdict(set)
    with gzip.open(HERE / "abc_central_trace_first_pairs.txt.gz", "rt") as source:
        for line in source:
            words = line.split()
            if words[0] == "range":
                x = int(words[3])
            if words[0] == "candidate":
                p, c = map(int, words[1:3])
                assert x < c <= 2 * x and x*x <= p < 4*x*x
                assert p not in by_seed[c]
                by_seed[c].add(p)
    x = 1 << 18
    with gzip.open(HERE / "abc_middle_prime_shell_18.rows.gz", "rt") as source:
        for line in source:
            c, *factors = line.split()
            for item in factors:
                p, _ = map(int, item.split(":"))
                if x*x <= p < 4*x*x:
                    by_seed[int(c)].add(p)
    assert (len(by_seed), sum(map(len, by_seed.values()))) == (40160, 41061)
    return by_seed


def octic(c):
    u = c*c
    return (((u-32)*u+160)*u-256)*u+128


def factor_chunk(folder, index, group, gp):
    # Groups are disjoint. The smaller input to factor is exact even at a
    # hypothetical higher valuation of one of the specified first primes.
    output = folder / f"part-{index:03d}.txt"
    job = folder / f"part-{index:03d}.gp"
    job.write_text(
        'default(parisizemax,250000000);\n'
        'run(c,k)={my(u=c^2,h=(((u-32)*u+160)*u-256)*u+128,'
        'n=h/prod(i=1,#k,k[i]),f=factor(n));'
        'if(type(n)!="t_INT"||factorback(f)!=n,error("product"));'
        'print1(c);for(i=1,#k,if(!isprime(k[i]),error("candidate"));'
        'print1(" ",k[i],":1"));for(i=1,matsize(f)[1],'
        'if(!isprime(f[i,1]),error("factor"));print1(" ",f[i,1],":",f[i,2]));'
        'print("");};\n'
        + ''.join(f'run({c},{sorted(primes)});\n' for c, primes in group) + 'quit\n')
    with output.open("w") as stream:
        result = subprocess.run([gp, "-q", "-f", str(job)], stdout=stream,
                                stderr=subprocess.PIPE, text=True)
    if result.returncode or any("***" in line and "Warning: new maximum" not in line
                                for line in result.stderr.splitlines()):
        raise RuntimeError(f"PARI batch {index}: {result.stderr[-1500:]}")
    if len(output.read_text().splitlines()) != len(group):
        raise RuntimeError(f"Incomplete PARI batch {index}")
    return output


def lines(file):
    opener = gzip.open if file.suffix == ".gz" else open
    with opener(file, "rt", encoding="ascii") as source:
        yield from source


def summarize(files, expected, archive=None, verify_prime=None):
    by_seed = {}
    counts = defaultdict(Counter)
    maxima = {}
    ratio_records = {}
    neighborhood_failures = []
    from abc_octic_private_radius import distance_to_other_positive_root
    for file in files:
        for line in lines(file):
            raw_c, *atoms = line.split()
            c = int(raw_c)
            fac = Counter()
            for atom in atoms:
                q, exponent = map(int, atom.split(":"))
                fac[q] += exponent
            assert c in expected and c not in by_seed
            assert fac.keys() >= expected[c]
            assert all(q%32 in (1,31) and e>0 for q,e in fac.items())
            if verify_prime is not None:
                assert all(verify_prime(q) for q in fac)
            assert math.prod(q**e for q,e in fac.items()) == octic(c)
            by_seed[c] = fac
            x = 1 << (c.bit_length()-1)
            upper = (2 if x == 1 << 20 else 4) * x*x
            assert {q for q in fac if x*x <= q < upper} == expected[c]
            repeated = [q for q,e in fac.items() if e >= 2]
            largest = max(repeated, default=1)
            counts[x].update(seeds=1, first_pairs=len(expected[c]),
                             squarefree=int(not repeated), above_4x=int(largest>4*x),
                             above_x2=int(largest>=x*x),
                             large_extra=int(any(q>4*x and q not in expected[c] for q in fac)))
            if expected[c]:
                witnesses = [q for q,e in fac.items() if q not in expected[c] and e == 1]
                distances = [distance_to_other_positive_root(c,q) for q in witnesses]
                best = max(distances, default=0)
                counts[x].update(private_sqrt=int(best>math.isqrt(x)),
                                 private_shell=int(best>x),
                                 exceeds_central_cofactor=int(max(witnesses,default=0)*x**4>octic(c)))
                if best <= math.isqrt(x):
                    neighborhood_failures.append(c)
            if x not in maxima or largest > maxima[x][0]:
                maxima[x] = largest,c
            if x not in ratio_records or largest*ratio_records[x][1]**2>ratio_records[x][0]*c**2:
                ratio_records[x] = largest,c
    assert set(by_seed) == set(expected)
    digest = hashlib.sha256()
    def canonical_rows():
        for c, fac in sorted(by_seed.items()):
            row = str(c)+" "+" ".join(f"{p}:{fac[p]}" for p in sorted(fac))+"\n"
            encoded = row.encode("ascii")
            digest.update(encoded)
            yield encoded
    if archive:
        with archive.open("wb") as raw, gzip.GzipFile(filename="",fileobj=raw,mode="wb",mtime=0) as packed:
            packed.writelines(canonical_rows())
    else:
        for _ in canonical_rows():
            pass
    for x in sorted(counts):
        print(x, dict(counts[x]), "largest repeated (prime, seed)", maxima[x],
              "max repeated prime / c^2 at", ratio_records[x])
    if all(expected[c] for c in by_seed):
        pivots = {}
        owner_count = Counter(q for fac in by_seed.values() for q in fac)
        missing_private = 0
        for c, fac in sorted(by_seed.items()):
            vector = {q for q,e in fac.items() if q not in expected[c] and e%2}
            missing_private += not any(owner_count[q]==1 for q in vector)
            while vector:
                q = max(vector)
                if q not in pivots:
                    pivots[q] = vector
                    break
                vector ^= pivots[q]
        print("Rank after omitting all selected first primes", len(pivots),
              "rows lacking a private odd-valuation prime in this sample",missing_private)
    print("Selected seeds without an additional valuation-one private prime through sqrt(X):",
          sorted(neighborhood_failures))
    print("Canonical sorted factor-row SHA-256", digest.hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", default="gp")
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--keep", type=Path, help="directory for replayable factor rows")
    parser.add_argument("--archive", type=Path, help="write the verified rows in sorted gzip format")
    parser.add_argument("--verify-ledger", type=Path, help="independently prove all primes in a canonical ledger with python-flint")
    parser.add_argument("--recheck", action="store_true", help="recheck existing factor rows in --keep")
    parser.add_argument("--shell-log", type=int, choices=range(14, 21),
                        help="factor consecutive odd inputs in one of the seven scanned shells")
    parser.add_argument("--start-index", type=int, default=0, help="zero-based odd index in shell")
    parser.add_argument("--count", type=int, help="number of consecutive odd inputs")
    args = parser.parse_args()
    candidates = candidate_primes()
    if args.shell_log is not None:
        x = 1 << args.shell_log
        count = args.count if args.count is not None else x//2 - args.start_index
        if not (0 <= args.start_index < x//2 and 0 < count <= x//2 - args.start_index):
            parser.error("range falls outside the odd shell")
        inputs = [x+2*i+1 for i in range(args.start_index, args.start_index+count)]
        candidates = {c: candidates.get(c, set()) for c in inputs}
    if args.verify_ledger:
        from abc_middle_prime_census import flint_isprime
        summarize([args.verify_ledger], candidates, verify_prime=flint_isprime())
        return
    with tempfile.TemporaryDirectory() as tmp:
        folder = args.keep or Path(tmp)
        folder.mkdir(parents=True, exist_ok=True)
        if args.recheck:
            if args.keep is None:
                parser.error("--recheck requires --keep from a previous successful PARI run")
            # Product and coverage replay. The original run made the prime proofs.
            summarize(sorted(folder.glob("part-*.txt")), candidates, args.archive)
            return
        rows = sorted(candidates.items())
        groups = [rows[i::64] for i in range(64)]
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as executor:
            futures = [executor.submit(factor_chunk, folder, i, group, args.gp)
                       for i,group in enumerate(groups)]
            files = [future.result() for future in futures]
        summarize(files, candidates, args.archive)


if __name__ == "__main__":
    main()
