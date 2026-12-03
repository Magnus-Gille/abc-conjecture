"""Small-prime products and the no-simple-witness profile at every archived first pair."""

import argparse
import gzip
from collections import Counter, defaultdict
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from abc_central_tangent_bandwidth import load
from abc_central_trace_fingerprint import HERE, octic, prime_trial_table
from abc_middle_prime_census import read_rows


def product_tree(values):
    while len(values)>1:
        values=[prod(values[i:i+2]) for i in range(0,len(values),2)]
    return values[0] if values else 1


def small_parts(value,primorial):
    """Return all small prime powers and the squarefree representative of that part."""
    first=gcd(value,primorial)
    part=1
    sf=1
    while first!=1:
        value//=first
        second=gcd(value,first)
        value//=second
        part*=first*second
        sf*=first//second
        first=gcd(value,second)
    return part,sf


def tags(c,p,x,primorial):
    f=octic(c)
    A,S=small_parts(f,primorial)
    assert f%A==0 and A%S==0 and gcd(f//A,A)==1
    if A**200<x**107:
        bucket=0
    elif A**50<=x**47:
        bucket=1
    elif A**100<x**169:
        bucket=2
    else:
        bucket=3
    # Under the putative profile h=p^2*q^3*A, let q_*^3=h/(p^2*A).
    # All comparisons below are exact integer comparisons, even for false pairs.
    den=p*p*A
    odd_small=S**100<x**169
    large=f>(4*x)**3*den
    beyond=f**50>x**153*den**50
    sf_bound=(f*S**3)**100>=x**507*den**100
    return (bucket,odd_small,large,beyond,sf_bound),A,S


def cofactor_ledger(groups,reader=None):
    """Factor every first-pair seed after removing its already proven central primes."""
    from flint import fmpz

    digest=sha256()
    overall=Counter()
    for x,rows in sorted(groups.items()):
        by_seed=defaultdict(set)
        for c,p in rows:
            by_seed[c].add(p)
        sums=Counter()
        for c,central in sorted(by_seed.items()):
            if reader is None:
                v=octic(c)
                row=[]
                for p in sorted(central):
                    assert v%p==0
                    e=0
                    while v%p==0:
                        v//=p
                        e+=1
                    row.append((p,e))
                row.extend((int(q),int(e)) for q,e in fmpz(v).factor())
                row.sort()
            else:
                c0,*fs=next(reader).split()
                assert int(c0)==c
                row=[tuple(map(int,item.split(':'))) for item in fs]
            assert all(e>0 and fmpz(q).is_prime() for q,e in row)
            assert all(q<r for (q,_),(r,_) in zip(row,row[1:]))
            assert central.issubset({q for q,e in row})
            assert prod(q**e for q,e in row)==octic(c)
            line=f'{c} '+' '.join(f'{q}:{e}' for q,e in row)+'\n'
            digest.update(line.encode())
            sums['seeds']+=1
            for p in central:
                sums['pairs']+=1
                other=[(q,e) for q,e in row if q>4*x and q!=p]
                sums['no other large divisor']+=not other
                if not other:
                    print(f'only large first divisor c={c} p={p} factors={row}',flush=True)
                sums['another valuation one']+=any(e==1 for q,e in other)
                sums['another large repeated prime']+=any(e>=2 for q,e in other)
                sums['another large cube']+=any(e>=3 for q,e in other)
        print(f'factored shell={x.bit_length()-1} {dict(sums)}',flush=True)
        overall.update(sums)
    if reader is not None:
        assert next(reader,None) is None
    assert digest.hexdigest()=='76e1c05d23311d877e0b61f66f66220d7a6063ed7a0d252d1ea52e1d54cef720'
    print(f'factor totals {dict(overall)}; canonical-row SHA256 {digest.hexdigest()}',flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--factor',action='store_true',
                        help='also reconstruct all factorizations with Python-FLINT')
    parser.add_argument('--check-ledger',type=Path,help='re-prove archived factor rows, plain text or gzip')
    args=parser.parse_args()
    groups=load()
    if args.check_ledger:
        source=gzip.open if args.check_ledger.suffix=='.gz' else open
        with source(args.check_ledger,'rt') as reader:
            cofactor_ledger(groups,reader)
    elif args.factor:
        cofactor_ledger(groups)
    primes=prime_trial_table(4*max(groups))
    totals=Counter()
    for x,rows in sorted(groups.items()):
        primorial=product_tree([q for q in primes if q<=4*x and q%32 in (1,31)])
        cross={}
        if x==1<<18 or x==1<<20:
            filename=('abc_middle_prime_shell_18.rows.gz' if x==1<<18
                      else 'abc_central_trace_seed_stripes.txt.gz')
            target=set(c for c,p in rows)
            for c,factors in read_rows(HERE/filename):
                if c in target:
                    cross[c]=(prod(q**v for q,v in factors if q<=4*x),
                              prod(q for q,v in factors if q<=4*x and v%2))
        summary=Counter()
        for c,p in rows:
            (bucket,odd,large,beyond,strong),A,S=tags(c,p,x,primorial)
            if c in cross:
                assert (A,S)==cross[c]
                summary['ledger rows checked']+=1
            summary['pairs']+=1
            summary['small mass bucket '+str(bucket)]+=1
            if odd:
                summary['odd-small trigger']+=1
                if large:
                    summary['trigger and q above 4X']+=1
                    if beyond:
                        summary['also cube cutoff']+=1
                        if strong:
                            summary['all three shape constraints']+=1
        totals.update(summary)
        print(f'shell={x.bit_length()-1} '+str(dict(summary)),flush=True)
    print('all '+str(dict(totals)))
    assert totals['pairs']==41061 and totals['ledger rows checked']>=6934


if __name__=='__main__':
    main()
