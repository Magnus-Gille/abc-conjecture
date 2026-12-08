"""Verify all inherited certificates, then substitute a smaller budget exactly."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
import argparse
import gzip
import json

cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("notes", type=Path)
cli.add_argument("out", type=Path)
args = cli.parse_args()
s = run_path(str(args.notes / "check_exceptional_113_200.py"))
r, v = s["r"], s["v"]
D = r["D"]
budget = v["row"](v["totals"](1), 1)
assert r["base"][0] == budget
# All descendants preserve row zero. The only RHS changed is this budget.
combined = set()
counts = [0, 0, 0]
stats = {"discarded_infeasible": 0}


def add(rows, dual, claimed, generation):
    assert rows[0] == budget
    weighted = [Q(0)] * r["N"]
    rhs = penalty = Q(0)
    for i, value in dual:
        w = Q(value)
        assert w >= 0
        coeff, b = rows[i]
        rhs += w * b
        if i == 0:
            penalty += w
        for j, c in enumerate(coeff):
            if c:
                weighted[j] += w * c
    if claimed is None and generation:
        assert sum(min(Q(0), c) for c in weighted) > rhs
        stats["discarded_infeasible"] += 1
        return
    if generation:
        assert rhs - sum(min(Q(0), c-int(j == D))
                         for j, c in enumerate(weighted)) == Q(claimed)
    scale = weighted[D]
    if scale <= 0:
        assert generation != 0
        intercept_at_one = rhs - sum(min(Q(0), c-int(j == D))
                                     for j, c in enumerate(weighted))
        slope = penalty
    else:
        intercept_at_one = (rhs - sum(min(Q(0), c) for j, c in enumerate(weighted) if j != D))/scale
        slope = penalty/scale
        # Dividing the D coefficient is never weaker when the asserted bound is below one.
        assert not generation or intercept_at_one <= Q(claimed)
    assert slope >= 0 and intercept_at_one <= Q(113, 200)
    counts[generation] += 1
    combined.add((slope, intercept_at_one - slope))


def refined_113(rows, records):
    for path, dual, claimed in records:
        active = rows + [s["choices"](kind, key)[arm] for kind, key, arm in v["flat"](path)]
        add(active, dual, claimed, 2)


over = dict(r["entries"])
top_overlay = {(i, j): a for i, j, a in s["raw"]}
for i, (path, dual) in enumerate(r["old"]["records"]):
    old = list(r["base"])
    for (kind, key), arm in v["flat"](path):
        old.append(r["cache"][kind, key][arm])
    safe = [row for j, row in enumerate(old) if j not in r["forbidden"]] + r["binary"]
    if i not in over:
        if (i, -1) in top_overlay:
            refined_113(safe, top_overlay.pop((i, -1)))
        else:
            add(old, dual, None, 0)
        continue
    for j, (path, new_dual, bound) in enumerate(over[i]):
        middle = safe + [(r["conic"] if key is None else r["ratio"](key))[arm]
                         for arm, key in v["flat"](path)]
        if (i, j) in top_overlay:
            refined_113(middle, top_overlay.pop((i, j)))
        else:
            add(middle, new_dual, bound, 1)
assert not top_overlay


def upper_hull(lines):
    for_slope = {}
    for m, b in lines:
        for_slope[m] = max(b, for_slope.get(m, b))
    hull = []
    for m, b in sorted(for_slope.items()):
        while hull:
            at, n, c = hull[-1]
            cross = (c-b)/(m-n)
            if at is None or cross > at:
                break
            hull.pop()
        hull.append((cross if hull else None, m, b))
    out = []
    for j, (left, m, b) in enumerate(hull):
        right = hull[j+1][0] if j+1 < len(hull) else Q(1)
        start = max(Q(0), left) if left is not None else Q(0)
        stop = min(Q(1), right)
        if start < stop:
            out.append((start, stop, m, b))
    assert out[0][0] == 0 and out[-1][1] == 1
    assert all(p[1] == q[0] for p, q in zip(out, out[1:]))
    for a, b, m, c in out:
        # Independent endpoint dominance suffices on the entire affine segment.
        for x in (a, b):
            assert max(n*x+d for n, d in lines) == m*x+c
    return out


hull = upper_hull(combined)
args.out.write_text(json.dumps([[str(x) for x in part] for part in hull], indent=2) + '\n')
print("Retained leaves by generation", counts, "distinct lines", len(combined), stats)
for lo, hi, m, b in hull:
    print(f"{lo}..{hi}: {m}*lambda + ({b})")
for x in map(Q, ["0",".5",".6",".7",".75",".8",".825",".85",".875",".9",".925",".95",".975","1"]):
    e = max(m*x+b for m, b in combined)
    value = min(e, 2*x/3, Q(113,200))
    print(f"lambda={float(x):.3f} derived={float(value):.9f} dual={float(e):.9f} baseline={float(min(2*x/3,Q(113,200))):.9f}")

# Find the open region on which both baselines are strictly beaten.
lo, hi, empty = Q(0), Q(1), False
for m, b in combined:
    for a, c in ((Q(2,3),Q(0)), (Q(0),Q(113,200))):
        if m > a:
            hi = min(hi,(c-b)/(m-a))
        elif m < a:
            lo = max(lo,(c-b)/(m-a))
        elif b >= c:
            empty = True
print("strict regime", "empty" if empty or lo>=hi else (str(lo), str(hi)))
