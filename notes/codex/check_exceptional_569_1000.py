"""Check the 569/1000 refinement against its original exact branch certificate."""
from fractions import Fraction as Q
from itertools import combinations
import gzip
import json
from math import gcd
from runpy import run_path
import sys

checker, old_path, new_path = sys.argv[1:4]
v = run_path(checker)
v["verify"](old_path)
N, D, TA = v["N"], v["D"], v["TA"]
row, pos, totals = v["row"], v["pos"], v["totals"]
base, modules = v["valid_base"](), v["valid_modules"]()
proved_sigs = {(3, 3, 3), (2, 4, 4), (4, 2, 4), (4, 4, 2)}
forbidden = set()
for sig in v["SIGNATURES"]:
    if not any(all(a % b == 0 for a, b in zip(sig, p)) for p in proved_sigs):
        signature_row = row([(1, D)] + totals(-1) + [
            (1, pos(j, i)) for j, k in enumerate(sig) for i in range(k, 7, k)])
        forbidden.update(i for i, value in enumerate(base) if value == signature_row)

rho = [(1, TA)] + [(i, pos(0, i)) for i in range(1, 7)]
binary = [row([(1, D)] + totals(-1) + [
    (1, pos(j, i)) for j in pair for i in (2, 4, 6)])
    for pair in combinations(range(3), 2)]
F = [(1, pos(j, i)) for j in range(3) for i in (2, 4, 6)]
W = [(i, pos(j, i)) for j in range(3) for i in (2, 4, 6)]
conic = (row([(1, D)] + totals(-1) + F),
         row([(6, D)] + totals(-6) + [(6*w, i) for w, i in F]
             + [(-3*w, i) for w, i in W] + [(2*w, i) for w, i in rho], -4))


def ratio(key):
    q, i, k = key
    assert 1 <= i <= 6 and 1 <= k <= 6
    free, Z, z0, S = v["q_profile"](q)
    j, l = free
    d = gcd(i, k)
    left = [(1, D)] + totals(-1, free) + [(1, pos(j, i)), (1, pos(l, k))]
    left += [(-w, t) for w, t in S]
    right = left + Z + [(-i//d, pos(j, i)), (-k//d, pos(l, k))]
    if free == [1, 2]:
        return row(left), row(right + [(-w, t) for w, t in rho], -1-z0)
    return row(left), row(right, -z0)


def combination(rows, dual):
    sums, rhs = [Q(0)]*N, Q(0)
    for index, multiplier in dual:
        w = Q(multiplier)
        assert 0 <= index < len(rows) and w >= 0
        a, b = rows[index]
        rhs += w*b
        for j, c in enumerate(a):
            sums[j] += w*c
    return sums, rhs


def old_bound(rows, dual):
    sums, rhs = combination(rows, dual)
    assert sums[D] > 0
    return (rhs - sum(min(0, x) for j, x in enumerate(sums) if j != D))/sums[D]


def new_bound(rows, dual, claimed):
    sums, rhs = combination(rows, dual)
    if claimed is None:
        assert sum(min(0, x) for x in sums) > rhs
        return None
    sums[D] -= 1
    eq_bound = rhs - sum(min(0, x) for x in sums)
    assert eq_bound == Q(claimed)
    return eq_bound


def refine(rows, records):
    leaves = set()
    children = {}
    choices = {}
    bounds = []
    for path, dual, claimed in records:
        here, descendants = (), rows.copy()
        for arm, key in v["flat"](path):
            assert arm in (0, 1)
            assert (key is None) == (here == ())
            assert choices.setdefault(here, key) == key
            children.setdefault(here, set()).add(arm)
            descendants.append((conic if key is None else ratio(key))[arm])
            here += (arm,)
        assert here and here not in leaves
        leaves.add(here)
        bound = new_bound(descendants, dual, claimed)
        if bound is not None:
            bounds.append(bound)
    assert () in children and leaves.isdisjoint(children)
    assert all(arms == {0, 1} for arms in children.values())
    return max(bounds, default=Q(-1))


lookup = {
    "geo": v["geo_arm"], "geoT": v["tailgeo_arm"],
    "moment": lambda k: v["moment_arm"](*k),
    "interp": v["stronginterp_arm"], "half": v["half_arm"],
    "arch": lambda k: v["arch_arm"](*k), "mod": lambda k: modules[k],
}
with (gzip.open(new_path, "rt") if new_path.endswith(".gz") else open(new_path)) as f:
    entries = json.load(f)
refinements = dict(entries)
assert len(refinements) == len(entries)
with gzip.open(old_path, "rt") as f:
    old = json.load(f)
cache = {}
top_old, top_new = Q(0), Q(0)
for index, (path, dual) in enumerate(old["records"]):
    rows = list(base)
    for (kind, key), arm in v["flat"](path):
        if (kind, key) not in cache:
            cache[kind, key] = lookup[kind](key)
        rows.append(cache[kind, key][arm])
    prior = old_bound(rows, dual)
    if index in refinements:
        safe_rows = [r for j, r in enumerate(rows) if j not in forbidden]
        top_new = max(top_new, refine(safe_rows + binary, refinements.pop(index)))
    else:
        top_old = max(top_old, prior)
assert not refinements
assert max(top_old, top_new) <= Q(569, 1000)
print(f"Retained {top_old}, refined {top_new}, global {max(top_old, top_new)}")
