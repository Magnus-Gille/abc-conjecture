from collections import defaultdict
from fractions import Fraction
from itertools import product, permutations
import gzip
import json
import sys

N = 22
D = 21

def flat(value):
    return tuple(map(flat,value)) if isinstance(value,list) else value

def row(terms, rhs=0):
    coefficients = [0]*N
    for weight, index in terms:
        coefficients[index] += weight
    return (tuple(coefficients), rhs)

def pos(j,i):
    return 7*j+i

def totals(weight,jset=range(3)):
    return [(weight,pos(j,0)) for j in jset]

def layers(weight,jset=range(3),iset=range(1,7)):
    return [(weight,pos(j,i)) for j in jset for i in iset]

def valid_base():
    rows=[row(totals(1),1)]
    for j in range(3):
        rows += [
          row(layers(1,[j])+totals(-1,[j])),
          row(totals(7,[j])+[(i-7,pos(j,i)) for i in range(1,7)],1),
          row([(1,D)]+totals(-1,[i for i in range(3) if i!=j])),
        ]
    for signatures in product([(2,4,6),(3,6),(5,)],repeat=3):
        rows.append(row([(6,D)] + totals(-4) + [(1,pos(j,i)) for j,I in enumerate(signatures) for i in I]))
    rows.append(row([(1,pos(1,0)),(-1,pos(2,0))]))
    base_signatures = [(2,4,8),(4,4,4),(2,8,8),(3,3,9),(5,5,5),(3,9,9),(3,3,3),(2,4,4)]
    for signature in sorted({part for base in base_signatures for part in permutations(base)}):
        rows.append(row([(1,D)] + totals(-1) + [(1,pos(j,i)) for j,e in enumerate(signature) for i in range(e,7,e)]))
    return tuple(rows)

def valid_modules():
    rows_half = []
    rows_twofifths = []
    for j in range(3):
        free = [i for i in range(3) if i!=j]
        for mask in range(64):
            chosen=[i for i in range(1,7) if mask & (1<<(i-1))]
            omitted=[i for i in range(1,7) if i not in chosen]
            for tail in (False,True):
                modulus = [(i,pos(j,i)) for i in chosen]
                q_constant = 0
                cost = layers(1,[j],chosen)
                if tail:
                    cost = totals(1,[j]) + layers(-1,[j],omitted)
                    if j:
                        modulus = [(-i,pos(j,i)) for i in omitted]
                        q_constant = 1
                    else:
                        modulus += totals(7,[j]) + layers(-7,[j])
                neg_cost2 = [(-2*w,i) for w,i in cost]
                neg_cost5 = [(-5*w,i) for w,i in cost]
                rows_half.append((
                    row([(2,D)]+totals(-2,free)+neg_cost2+modulus,-q_constant),
                    row([(2,D)]+totals(-1,free)+neg_cost2),
                ))
                pairs=[]
                for first in (False, True):
                    for second in (False, True):
                        expr=[(5,D)]+totals(-5,free)+neg_cost5
                        for choice,i in zip((first,second),free):
                            expr += [(2*w,k) for w,k in modulus] if choice else totals(2,[i])
                        pairs.append(row(expr,-2*(first+second)*q_constant))
                rows_twofifths.append(tuple(pairs))
    return tuple(rows_half+rows_twofifths)

def geo_arm(groups):
    assert len(groups)==3
    assert all(tuple(sorted(set(g)))==g and all(1<=i<=6 for i in g) for g in groups)
    return (row([(1,D)]+totals(-1)+[(1,pos(j,i)) for j,I in enumerate(groups) for i in I]),
            row([(1,D)]+totals(-1)+[(1-i,pos(j,i)) for j,I in enumerate(groups) for i in I],-1))

def verify(path):
    if not __debug__:
        raise RuntimeError("Run the verifier with ordinary Python assertions enabled.")
    with gzip.open(path, "rt", encoding="ascii") as stream:
        data=json.load(stream)
    base=valid_base()
    assert base==flat(data['base'])
    # All arithmetic rows with positive dual weight must follow from the
    # basic inequalities or one of the two genus-one numeric signatures.
    simple_signatures = set(permutations((2, 4, 4))) | {(3, 3, 3)}
    candidate_signatures = [(2,4,8),(4,4,4),(2,8,8),(3,3,9),
                            (5,5,5),(3,9,9),(3,3,3),(2,4,4)]
    signature_rows = sorted({s for group in candidate_signatures for s in permutations(group)})
    visible_start = len(base) - len(signature_rows)
    admissible = {
        visible_start + index for index, signature in enumerate(signature_rows)
        if any(all(b % a == 0 for a, b in zip(simple, signature))
               for simple in simple_signatures)
    }
    modules=valid_modules()
    assert modules==flat(data['modules'])
    target=Fraction(data['target'])
    assert target == Fraction(23, 40)
    nodes={}
    children=defaultdict(set)
    leaves=set()
    top=Fraction(-1000)
    cache={}
    for route, dual in data['records']:
        rows=list(base)
        history=()
        for (kind,index),arm in flat(route):
            key=(kind,index)
            if key not in cache:
                if kind=='geo':
                    cache[key]=geo_arm(index)
                else:
                    assert kind=='mod' and 0<=index<len(modules)
                    cache[key]=modules[index]
            choices=cache[key]
            assert 0<=arm<len(choices)
            assert nodes.setdefault(history,key)==key
            children[history].add(arm)
            history+=((key,arm),)
            rows.append(choices[arm])
        assert history not in leaves
        leaves.add(history)
        cols=[Fraction(0)]*N
        rhs=Fraction(0)
        for i,v in dual:
            assert 0<=i<len(rows)
            weight=Fraction(v)
            assert weight>=0
            if weight and visible_start <= i < len(base):
                assert i in admissible
            coeff,b=rows[i]
            rhs+=b*weight
            for k,c in enumerate(coeff):
                if c:cols[k]+=c*weight
        assert cols[D]>0
        ub=(rhs-sum(min(0,c) for c in cols[:D]))/cols[D]
        assert ub<target
        top=max(top,ub)
    assert not (leaves & set(nodes))
    assert () in leaves or () in nodes
    for history,key in nodes.items():
        assert children[history]==set(range(len(cache[key])))
    print('verified',len(nodes)+len(leaves),'nodes',len(leaves),'leaves','max dual bound',top,'target',target)

if __name__=='__main__':
    verify(sys.argv[1])
