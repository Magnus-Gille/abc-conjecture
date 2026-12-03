#!/usr/bin/env python3
"""Replay the Pocklington bundle and its assignment to the two layer-eight factors."""
import argparse
import json
from math import gcd, prod
from pathlib import Path
import runpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--verifier", type=Path,
                        default=Path(__file__).resolve().parents[1] / "pocklington_certificate.py")
    parser.add_argument("--residual", type=int, default=1,
                        help="allow this explicit uncertified residual; the default requires completeness")
    args = parser.parse_args()
    bundle = json.loads(args.certificate.read_text())
    verify = runpy.run_path(str(args.verifier))["verify_bundle"]
    if not verify(bundle):
        raise ValueError("Pocklington certificate rejected")
    roots = [int(p) for p in bundle["roots"]]

    a, b = 1, 1
    c, d = 9, -7
    for _ in range(8):
        a,b = a*a-2*b*b, 2*a*b
        c,d = c*c, c*c-2*d*d
    B = a*a+2*b*b
    atoms = (abs(B-4*a*b), abs(B+4*a*b))
    if prod(atoms) != abs(d) or gcd(*atoms) != 1 or B*B != c:
        raise ValueError("coprime factor identity disagrees with orbit")
    if args.residual <= 0 or prod(roots)*args.residual != abs(d):
        raise ValueError("roots and stated residual do not multiply to E8")
    allocated = []
    remaining = []
    for atom in atoms:
        assigned = [p for p in roots if atom % p == 0]
        if any(atom % (p*p) == 0 for p in assigned):
            raise ValueError("repeated prime in atom")
        allocated.append(assigned)
        remaining.append(atom//prod(assigned))
    if prod(remaining) != args.residual:
        raise ValueError("atom assignment failed")
    for sign, assigned, cofactor in zip(("-", "+"), allocated, remaining):
        print(sign, len(assigned), "proved primes;", "cofactor", cofactor)
        for p in assigned:
            print(" ", p)
    print("squarefree E8 certified" if args.residual == 1 else "partial factorization verified")


if __name__ == "__main__":
    main()
