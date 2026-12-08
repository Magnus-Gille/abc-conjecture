"""Replay a sextic refinement of the 569/1000 overlay using exact arithmetic."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from runpy import run_path
import gzip
import json
import sys

directory = Path(__file__).resolve().parent
ratio_checker = str(directory / "check_exceptional_569_1000.py")
old_checker = str(directory / "check_exceptional_57_100.py")
old_cert = str(directory / "exceptional-57-100-certificate.json.gz")
ratio_cert = str(directory / "exceptional-569-1000-refinement.json.gz")
sextic_cert = directory / "exceptional-113-200-refinement.json.gz"
sys.argv = [ratio_checker, old_checker, old_cert, ratio_cert]
r = run_path(ratio_checker)
target = Fraction(113, 200)
v = r["v"]
row, pos, totals = v["row"], v["pos"], v["totals"]
D, TA = v["D"], v["TA"]
rho = [(1, TA)] + [(i, pos(0, i)) for i in range(1, 7)]


def sextic(signature, mask):
    assert sorted(signature) == [2, 3, 6]
    choices = [(j, i) for j, e in enumerate(signature) for i in range(e, 7, e)]
    assert 0 < mask < (1 << len(choices))
    selected = [layer for h, layer in enumerate(choices) if (mask >> h) & 1]
    weights = [6 // e for e in signature]
    first = [(1, D)] + totals(-1) + [(1, pos(j, i)) for j, i in selected]
    scaled = [(72*w, x) for w, x in first]
    z_terms = [(12*weights[0]*w, x) for w, x in rho]
    z_terms.extend((-12*weights[j]*i, pos(j, i)) for j, i in selected)
    return row(first), row(scaled + z_terms, 7 - 12*sum(weights[1:]))


def choices(kind, key):
    if kind == "sextic":
        return sextic(*key)
    if kind == "ratio":
        return r["ratio"](key)
    assert kind == "legacy"
    name, index = key
    assert name != "arch" or (len(index[1]) == 1 and index[1][0] <= 6 and index[-1] == -1)
    return r["lookup"][name](index)


positive = Counter()
result_leaves = 0


def check_branch(rows, entries):
    global result_leaves
    visited = set()
    children, choices_at = {}, {}
    top = Fraction(-1)
    for path, dual, claimed in entries:
        active = list(rows)
        prefix = ()
        for kind, key, arm in v["flat"](path):
            key_at = kind, key
            assert choices_at.setdefault(prefix, key_at) == key_at
            arms = choices(kind, key)
            assert 0 <= arm < len(arms)
            children.setdefault(prefix, set()).add(arm)
            active.append(arms[arm])
            prefix += (arm,)
        assert prefix not in visited
        visited.add(prefix)
        result_leaves += 1
        for j, weight in dual:
            if j >= len(rows) and Fraction(weight) > 0:
                kind, key, arm = v["flat"](path)[j-len(rows)]
                positive[kind, tuple(key[0]) if kind == "sextic" else ()] += 1
        bound = r["new_bound"](active, dual, claimed)
        if bound is not None:
            top = max(top, bound)
    assert visited and visited.isdisjoint(children)
    assert () in visited or () in children
    for prefix, key in choices_at.items():
        assert children[prefix] == set(range(len(choices(*key))))
    return top


with gzip.open(sextic_cert, "rt") as f:
    raw = json.load(f)
patches = {(i, j): proof for i, j, proof in raw}
assert len(patches) == len(raw)
over = dict(r["entries"])
top = Fraction(0)
original_cache = r["cache"]
for i, (path, dual) in enumerate(r["old"]["records"]):
    original = list(r["base"])
    for (kind, key), arm in v["flat"](path):
        original.append(original_cache[kind, key][arm])
    safe_rows = [a for j, a in enumerate(original) if j not in r["forbidden"]] + r["binary"]
    if i not in over:
        if (i, -1) in patches:
            top = max(top, check_branch(safe_rows, patches.pop((i, -1))))
        else:
            top = max(top, r["old_bound"](original, dual))
        continue
    for j, (trace, _, old_claim) in enumerate(over[i]):
        if (i, j) in patches:
            old_rows = [(r["conic"] if key is None else r["ratio"](key))[arm]
                        for arm, key in v["flat"](trace)]
            top = max(top, check_branch(safe_rows + old_rows, patches.pop((i, j))))
        elif old_claim is not None:
            top = max(top, Fraction(old_claim))
assert not patches
assert top <= target
print(f"Verified {len(raw)} refined leaves, global {top} ({float(top):.12f}), target {target}.")
print('Replacement leaves', result_leaves, 'positive selected row uses', sorted(positive.items()))
