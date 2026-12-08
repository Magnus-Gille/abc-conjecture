"""Verify the 57/100 tree with exact rational arithmetic and no optimizer."""

from collections import defaultdict
from fractions import Fraction
from itertools import product, permutations
from math import gcd
import json
import gzip
import sys

N = 23
D = 21
TA = 22
SIGNATURES = sorted({s for base in ((2,4,8),(4,4,4),(2,8,8),(3,3,9),
                                    (5,5,5),(3,9,9),(3,3,3),(2,4,4))
                     for s in permutations(base)})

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
    for signature in SIGNATURES:
        rows.append(row([(1,D)] + totals(-1) + [(1,pos(j,i)) for j,e in enumerate(signature) for i in range(e,7,e)]))
    rows += [row([(1,TA)]+[(i,pos(0,i)) for i in range(1,7)],1),
             row([(-1,TA)]+totals(7,[0])+layers(-7,[0]))]
    for choices in product(range(4),repeat=3):
        if 3 not in choices:
            continue
        terms=[(6,D)]+totals(-4)
        rhs=0
        for j,k in enumerate(choices):
            if k<3:
                terms+=layers(1,[j],((2,4,6),(3,6),(5,))[k])
            else:
                terms+=totals(8,[j])+layers(-8,[j])
                if j==0:
                    terms.append((-1,TA))
                else:
                    terms += [(i,pos(j,i)) for i in range(1,7)]
                    rhs+=1
        rows.append(row(terms,rhs))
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

def q_profile(index):
    assert 0 <= index < 448
    if index>=384:
        j,mask,tail=0,index-384,1
    else:
        j,z=divmod(index,128)
        mask,tail=divmod(z,2)
    free = [i for i in range(3) if i!=j]
    chosen=[i for i in range(1,7) if mask & (1<<(i-1))]
    omitted=[i for i in range(1,7) if i not in chosen]
    modulus=[(i,pos(j,i)) for i in chosen]
    q_constant=0
    cost=layers(1,[j],chosen)
    if tail:
        cost=totals(1,[j])+layers(-1,[j],omitted)
        if j:
            modulus=[(-i,pos(j,i)) for i in omitted]
            q_constant=1
        else:
            modulus+= [(1,TA)] if index>=384 else totals(7,[j])+layers(-7,[j])
    return free,modulus,q_constant,cost

def half_arm(index):
    free,modulus,q_constant,cost=q_profile(index)
    main=[(2,D)]+[(-2*w,i) for w,i in cost]
    return (row(main+totals(-2,free)+modulus,-q_constant),
            row(main+totals(-1,free)))

def stronginterp_arm(index):
    free,modulus,q_constant,cost=q_profile(index)
    out=[]
    bterms=[(500,D)]+totals(-500,free)+[(-500*w,i) for w,i in cost]
    for first in (False,True):
        for second in (False,True):
            terms=list(bterms)
            for flag,i in zip((first,second),free):
                terms+=[(207*w,k) for w,k in modulus] if flag else totals(207,[i])
            out.append(row(terms,-207*(first+second)*q_constant))
    return tuple(out)

def moment_arm(index,k,indices):
    free,modulus,q_constant,cost=q_profile(index)
    assert 1 <= k <= 3
    assert tuple(sorted(set(indices)))==indices and 0<len(indices)<=2*k
    assert all(h//7 in free and 1<=h%7<=6 for h in indices)
    sides=[(2*k,D)]+totals(-2*k,free)+[(-2*k*w,i) for w,i in cost]
    rows=[]
    for subset in range(1<<len(indices)):
        terms=list(sides)
        rhs=0
        for i,h in enumerate(indices):
            if subset & (1<<i):
                terms+=modulus
                rhs-=q_constant
            else:
                terms.append((k,h))
        rows.append(row(terms,rhs))
    return tuple(rows)

def geo_arm(groups):
    assert len(groups)==3
    assert all(tuple(sorted(set(g)))==g and all(1<=i<=6 for i in g) for g in groups)
    return (row([(1,D)]+totals(-1)+[(1,pos(j,i)) for j,I in enumerate(groups) for i in I]),
            row([(1,D)]+totals(-1)+[(1-i,pos(j,i)) for j,I in enumerate(groups) for i in I],-1))

def tailgeo_arm(groups):
    assert len(groups)==3
    assert all(tuple(sorted(set(g)))==g and all(1<=i<=7 for i in g) for g in groups)
    lo=[(1,D)]+totals(-1)
    hi=[(1,D)]+totals(-1)
    num=0
    for j,I in enumerate(groups):
        for i in I:
            if i<7:
                lo.append((1,pos(j,i)))
                hi.append((1-i,pos(j,i)))
            else:
                lo+=totals(1,[j])+layers(-1,[j])
                if j==0:
                    hi+=totals(1,[j])+layers(-1,[j])+[(-1,TA)]
                else:
                    num+=1
                    hi+=totals(1,[j])+[(i-1,pos(j,i)) for i in range(1,7)]
    return row(lo),row(hi,num-1)

def arch_arm(side, I, e, q):
    assert side in (1,2)
    assert 0<len(I)<=7 and tuple(sorted(set(I)))==I and all(1<=i<=7 for i in I)
    assert e==(1 if 7 in I else gcd(*I))
    if q == -1:
        mod, modconst, cost = [],0,[]
    else:
        assert 0<=q<128 or 384<=q<448
        _,mod,modconst,cost=q_profile(q)
    gamma=layers(1,[side],[i for i in I if i<7])
    height=[(i,pos(side,i)) for i in I if i<7]
    const=0
    if 7 in I:
        gamma+=totals(1,[side])+layers(-1,[side])
        height+=[(-i,pos(side,i)) for i in range(1,7)]
        const=1
    simple=[(e,D)]+totals(-e,[1,2])+[(e*w,i) for w,i in gamma]+[(-e*w,i) for w,i in cost]
    length=[(-e,TA)]+[(-e*i,pos(0,i)) for i in range(1,7)]
    length +=[(-w,i) for w,i in height]+[(e*w,i) for w,i in mod]
    return row(simple),row(simple+length,-e+const-e*modconst)

def verify(path):
    if not __debug__:
        raise RuntimeError("The verifier requires ordinary Python assertions.")
    with (gzip.open(path,'rt') if path.endswith('.gz') else open(path)) as stream:
        data=json.load(stream)
    base=valid_base()
    assert base==flat(data['base'])
    # Locate the candidate signature rows by their actual coefficients. Require
    # every used signature row to follow from a proved genus-one signature.
    genus_one = set(permutations((2,4,4))) | {(3,3,3)}
    forbidden = set()
    for signature in SIGNATURES:
        if any(all(e % d == 0 for d, e in zip(proved, signature)) for proved in genus_one):
            continue
        candidate = row([(1,D)] + totals(-1) + [
            (1,pos(j,i)) for j,e in enumerate(signature) for i in range(e,7,e)])
        forbidden.update(i for i, r in enumerate(base) if r == candidate)
    modules=valid_modules()
    assert modules==flat(data['modules'])
    target=Fraction(data['target'])
    assert target == Fraction(57, 100)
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
                elif kind=='geoT':
                    cache[key]=tailgeo_arm(index)
                elif kind=='moment':
                    cache[key]=moment_arm(*index)
                elif kind=='interp':
                    cache[key]=stronginterp_arm(index)
                elif kind=='half':
                    cache[key]=half_arm(index)
                elif kind=='arch':
                    side, chosen, exponent, modulus = index
                    assert len(chosen) == 1 and chosen[0] <= 6 and modulus == -1
                    cache[key]=arch_arm(*index)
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
            assert not weight or i not in forbidden
            coeff,b=rows[i]
            rhs+=b*weight
            for k,c in enumerate(coeff):
                if c:cols[k]+=c*weight
        assert cols[D]>0
        ub=(rhs-sum(min(0,c) for i,c in enumerate(cols) if i!=D))/cols[D]
        assert ub<=target
        top=max(top,ub)
    assert not (leaves & set(nodes))
    assert () in leaves or () in nodes
    for history,key in nodes.items():
        assert children[history]==set(range(len(cache[key])))
    print('verified',len(nodes)+len(leaves),'nodes',len(leaves),'leaves','max dual bound',top,'target',target)

if __name__=='__main__':
    verify(sys.argv[1])
