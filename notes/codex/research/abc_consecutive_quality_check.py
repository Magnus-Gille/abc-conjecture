"""Finite exact comparison of hits and large square divisors at depth four.

A GNU factor-format file may supply cached candidates for any subset of input
values. Every product and every prime is checked independently of that file.
"""
import argparse
from collections import Counter
from math import log, prod
from pathlib import Path
from abc_consecutive_deeper_check import flint_factor_batch, orbit_layers, prove_batch

def compare(last, input_file):
    rows = {}
    if input_file:
        for line in Path(input_file).read_text().splitlines():
            value, factors = line.split(":")
            rows[int(value)] = tuple(map(int,factors.split()))
    used = set()
    totals = Counter()
    witnesses = []
    highest = (0,0)
    above_threshold = []
    for t in range(1,last+1):
        c = 2*t+1
        data = (t,t+1,c,*map(abs,orbit_layers(t,4)))
        counts = Counter()
        layer_counts = Counter()
        for i,v in enumerate(data):
            if v not in rows:
                rows.update(flint_factor_batch([v]))
            fs = rows[v]
            if prod(fs) != v:
                raise ValueError(f"Incorrect factorization for {v}")
            counts.update(fs)
            if i>=3:
                layer_counts.update(fs)
            used.update(fs)
        radical = prod(counts)
        hit = radical < c**16
        sources = [p for p,e in layer_counts.items() if e>=2 and 4*p>c]
        if sources and not hit:
            raise AssertionError((t,sources,radical))
        totals[hit,bool(sources)] += 1
        if sources:
            witnesses.append((t,sources))
        if hit and c**4000 > radical**289:
            above_threshold.append(t)
        quality = 16*log(c)/log(radical)
        highest = max(highest,(quality,t))
    print("triple count",last,"verified primes (Lucas, trial)",prove_batch(used,flint_factor_batch))
    print("hits",sum(v for (hit,_),v in totals.items() if hit))
    print("hits with prime > c/4",len(witnesses),"first examples",witnesses[:12])
    print("seeds above exact threshold 289/250",above_threshold)
    print("largest quality",highest)
if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--last",type=int,default=300)
    cli.add_argument("--candidate-file")
    args = cli.parse_args()
    compare(args.last,args.candidate_file)
