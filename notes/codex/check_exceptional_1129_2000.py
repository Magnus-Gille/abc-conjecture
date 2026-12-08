"""Verify the 1129/2000 refinement, or use --trace for the 14/25 certificate."""
from collections import Counter
from fractions import Fraction as Q
import gzip
import json
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError("Certificate checking requires Python assertions")
use_trace = "--trace" in sys.argv[1:]
if use_trace:
    sys.argv.remove("--trace")
directory = Path(__file__).resolve().parent
repository = Path(sys.argv[1]) if len(sys.argv) > 1 else directory.parents[1]
target = Q(14, 25) if use_trace else Q(1129, 2000)
path = (Path(sys.argv[2]) if len(sys.argv) > 2 else
        directory / f"exceptional-{target.numerator}-{target.denominator}-refinement.json.gz")
upstream = run_path(str(repository / "notes/codex/check_exceptional_113_200.py"))
r, v = upstream["r"], upstream["v"]
prior_arms = upstream["choices"]
D, row, pos, totals, freeze = (v[k] for k in ("D", "row", "pos", "totals", "flat"))


def choice(kind, key):
    if kind != "qf":
        return prior_arms(kind, key)
    z, m, mask = key
    assert 0 <= z < 3 and m in (3, 4, 6)
    possible = [(j, i) for j in range(3) for i in range(1, 7) if i % (m if j == z else 2) == 0]
    assert 0 < mask < 2 ** len(possible)
    selected = [(j, i) for bit, (j, i) in enumerate(possible) if mask & (1 << bit)]
    base = [(1, D)] + totals(-1) + [(1, pos(j, i)) for j, i in selected]
    denominator_two = [(2 * weight, variable) for weight, variable in base]
    denominator_two.extend((-2 * (i // m), pos(j, i)) for j, i in selected if j == z)
    denominator_two.extend((1, pos(j, i)) for j in range(3) if j != z for i in (1, 3, 5))
    return row(base), row(denominator_two)


def append_branch(rows, trace):
    result = list(rows)
    for kind, key, arm in freeze(trace):
        arms = prior_arms(kind, key)
        assert 0 <= arm < len(arms)
        result.append(arms[arm])
    return result


positive = Counter()
terminal_count = 0


def mixed_trace_rows():
    return [
        row([(1, D)] + totals(-1)
            + [(1, pos(square_side, i)) for i in (2, 4, 6)]
            + [(1, pos(power_side, i)) for i in range(m, 7, m)])
        for square_side in range(3) for power_side in range(3)
        if square_side != power_side for m in (3, 4, 6)
    ]


trace_rows = mixed_trace_rows() if use_trace else []


def check_patch(rows, leaves):
    global terminal_count
    inherited_count = len(rows)
    rows = list(rows) + trace_rows
    visited = set()
    children, rules = {}, {}
    largest = Q(0)
    for path, dual, claim in leaves:
        active = list(rows)
        prefix = ()
        for kind, key, arm in freeze(path):
            assert rules.setdefault(prefix, (kind, key)) == (kind, key)
            arms = choice(kind, key)
            assert 0 <= arm < len(arms)
            children.setdefault(prefix, set()).add(arm)
            active.append(arms[arm])
            prefix += (arm,)
        assert prefix not in visited
        visited.add(prefix)
        terminal_count += 1
        bound = r["new_bound"](active, dual, claim)
        if bound is not None:
            assert bound <= target
            largest = max(largest, bound)
        for i, weight in dual:
            if inherited_count <= i < len(rows) and Q(weight):
                positive["trace", (3, 4, 6)[(i - inherited_count) % 3]] += 1
            if i >= len(rows) and Q(weight):
                kind, key, _ = path[i - len(rows)]
                positive[kind, key[1] if kind == "qf" else 0] += 1
    assert visited and visited.isdisjoint(children)
    assert () in visited or () in children
    for prefix, (kind, key) in rules.items():
        assert children[prefix] == set(range(len(choice(kind, key))))
    return largest


with gzip.open(path, "rt") as f:
    raw = json.load(f)
new = {tuple(key): proof for key, proof in raw}
assert len(new) == len(raw)
sextic = {(i, j): proof for i, j, proof in upstream["raw"]}
over = dict(r["entries"])
top = Q(0)
inherited_count = 0


def evaluate(locus, rows, exact):
    global inherited_count
    if exact is None:
        assert locus not in new
        return Q(0)
    if exact <= target:
        assert locus not in new
        inherited_count += 1
        return exact
    assert locus in new
    return check_patch(rows, new.pop(locus))


for i, (path_old, dual_old) in enumerate(r["old"]["records"]):
    original = list(r["base"])
    original.extend(r["cache"][kind, key][arm] for (kind, key), arm in freeze(path_old))
    safe_rows = [constraint for j, constraint in enumerate(original) if j not in r["forbidden"]] + r["binary"]
    if i not in over:
        previous = [(-1, (), r["old_bound"](original, dual_old))]
    else:
        previous = [(j, trace, None if claim is None else Q(claim))
                    for j, (trace, _, claim) in enumerate(over[i])]
    for j, trace, bound in previous:
        prior = sextic.pop((i, j), None)
        if prior is None and (bound is None or bound <= target):
            top = max(top, evaluate((i, j, 0), (), bound))
            continue
        active = safe_rows + [(r["conic"] if key is None else r["ratio"](key))[arm]
                              for arm, key in freeze(trace)]
        for k, (prior_trace, _, prior_claim) in enumerate(prior or [((), None, bound)]):
            prior_bound = None if prior_claim is None else Q(prior_claim)
            rows = append_branch(active, prior_trace) if prior_bound is not None and prior_bound > target else ()
            top = max(top, evaluate((i, j, k), rows, prior_bound))
assert not sextic and not new
assert top <= target
print(f"Verified {len(raw)} patched branches, {terminal_count} replacement leaves, "
      f"and {inherited_count} finite inherited bounds.")
print(f"Maximum {top} ({float(top):.12f}) <= {target}.")
print("Positive new-cut uses", sorted(positive.items()))

