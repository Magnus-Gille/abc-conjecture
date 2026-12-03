"""Certified W4, octic square classes, and repeated primes for a finite input interval."""
from argparse import ArgumentParser
from collections import Counter
import importlib.util
from math import prod
from pathlib import Path

def h(x):
    u = x*x
    return (((u-32)*u+160)*u-256)*u+128

def run(repo, count):
    path = repo/'notes/codex/research/abc_consecutive_seed_w3_check.py'
    spec = importlib.util.spec_from_file_location('upstream_check', path)
    tools = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tools)
    squarefree = Counter()
    best = (0,1)
    smallest = None
    for start in range(1, count+1, 100):
        inputs = range(start, min(start+100,count+1))
        values = [v for t in inputs for v in (*tools.layers(t), abs(h(2*t+1)))]
        rows = tools.factor_batch(values)
        for t, f, g, octic in zip(inputs, rows[::3], rows[1::3], rows[2::3], strict=True):
            for prime in set(f+g+octic):
                assert tools.prove_prime(prime)
            squarefree[(len(set(f+g)) == len(f+g), len(set(octic)) == len(octic))] += 1
            valuations = Counter(octic)
            sf = prod(p for p,e in valuations.items() if e%2)
            if t>2 and (smallest is None or sf<smallest[0]):
                smallest=(sf,t)
            for p,e in valuations.items():
                if e>=2 and p*best[1] > best[0]*t:
                    best=(p,t)
        if (start+99)%1000==0 or inputs[-1]==count:
            print('through', inputs[-1], 'counts (W3=1,h free)', sorted(squarefree.items()),
                  'largest p/t', best, 'smallest positive square class (D,t)',smallest,flush=True)
if __name__=='__main__':
    parser = ArgumentParser()
    parser.add_argument('repo',type=Path)
    parser.add_argument('count',type=int)
    args = parser.parse_args()
    run(args.repo, args.count)
