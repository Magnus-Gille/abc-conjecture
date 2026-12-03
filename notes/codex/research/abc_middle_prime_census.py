"""Exact seed-driven census for octic divisibility in middle prime cells.

Discovery and primality proof use cypari/PARI. Recorded rows contain complete
factorizations, with a replay option using the independent FLINT primality test.
"""
import argparse
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
import gzip
from math import isqrt, log, prod
from pathlib import Path
import sys


def octic(c):
    z=c*c
    return (((z-32)*z+160)*z-256)*z+128


def octic_derivative(c):
    z=c*c
    return 8*c*(((z-24)*z+80)*z-64)


def odd_inputs(lo,hi):
    return range(lo+1+(lo%2),hi+1,2)


def cypari_isprime():
    from cypari import pari
    return lambda n: bool(pari(n).isprime())


def flint_isprime():
    from flint import fmpz
    return lambda n: bool(fmpz(n).is_prime())


def verify_row(c,row,isprime):
    if tuple(sorted(row))!=row or len({p for p,_ in row})!=len(row):
        raise ValueError(f'noncanonical factor row at c={c}')
    if any(p%32 not in (1,31) or e<=0 for p,e in row):
        raise ValueError(f'invalid split factor at c={c}')
    if prod(p**e for p,e in row)!=abs(octic(c)):
        raise ValueError(f'factor product mismatch at c={c}')
    if any(not isprime(p) for p,_ in row):
        raise ValueError(f'nonprime factor at c={c}')


def generate(lo,hi,known_path=None):
    from cypari import pari
    pari.allocatemem(10**7,400_000_000,silent=True)
    isprime=cypari_isprime()
    known=defaultdict(list)
    if known_path is not None:
        rectangle,candidates,_=read_probe(known_path)
        if rectangle[2:]!=(lo,hi):
            raise ValueError('pre-sieve input interval does not match factorization interval')
        for p,c in candidates:
            if p<2 or not (lo<c<=hi and c%2):
                raise ValueError(f'invalid pre-sieve input c={c}, p={p}')
            known[c].append(p)
    for i,c in enumerate(odd_inputs(lo,hi),1):
        remaining=abs(octic(c))
        row=[]
        for p in known[c]:
            exponent=0
            while remaining%p==0:
                remaining//=p
                exponent+=1
            if not exponent:
                raise ValueError(f'pre-sieve prime does not divide h(c) at c={c}, p={p}')
            row.append((p,exponent))
        if remaining>1:
            factors=pari(remaining).factor()
            row.extend((int(p),int(e)) for p,e in zip(*factors))
        row=tuple(sorted(row))
        verify_row(c,row,isprime)
        print(c,*(f'{p}:{e}' for p,e in row))
        if i%4096==0:
            sys.stdout.flush()
            print(f'factored through c={c}, {i} rows',file=sys.stderr,flush=True)


def read_rows(path):
    opener=gzip.open if path.suffix=='.gz' else open
    with opener(path,'rt',encoding='ascii') as source:
        for line in source:
            c,*raw=line.split()
            row=tuple(tuple(map(int,part.split(':'))) for part in raw)
            yield int(c),row


def valid_rows(lo,hi,paths,verifier):
    isprime=cypari_isprime() if verifier=='pari' else flint_isprime()
    visited=set()
    for path in paths:
        for c,row in read_rows(path):
            if c in visited or c%2==0 or not lo<c<=hi:
                raise ValueError(f'unexpected or duplicate c={c} in {path}')
            visited.add(c)
            verify_row(c,row,isprime)
            yield c,row
    expected=len(odd_inputs(lo,hi))
    if len(visited)!=expected:
        raise ValueError(f'incomplete coverage: {len(visited)} of {expected} odd inputs')



def prime_table(limit):
    flags=bytearray(b'\x01')*(limit+1)
    flags[:2]=b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p]=bytes((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if flags[p]]


def bounded_prime_check(upper,verifier):
    if verifier=='pari':
        return cypari_isprime()
    if verifier=='flint':
        return flint_isprime()
    trial_primes=prime_table(isqrt(upper-1))

    def prove(p):
        if not 2<=p<upper:
            return False
        for q in trial_primes:
            if q*q>p:
                break
            if p%q==0:
                return False
        return True
    return prove


def hensel_data(c,p):
    value=octic(c)
    if value%p:
        raise ValueError(f'not a mod-p candidate: c={c}, p={p}')
    high=(value//p)%p
    lift=-high*pow(octic_derivative(c),-1,p)%p
    if octic(c+lift*p)%(p*p):
        raise ValueError(f'incorrect Hensel lift at c={c}, p={p}')
    return high,lift


def read_probe(path):
    candidates={}
    stats={}
    rectangle=None
    for line in path.read_text().splitlines():
        fields=line.split()
        if fields[0]=='range':
            rectangle=tuple(map(int,fields[1:]))
        elif fields[0]=='candidate':
            p,c,high,lift=map(int,fields[1:])
            if (p,c) in candidates:
                raise ValueError(f'duplicate candidate c={c}, p={p}')
            candidates[p,c]=high,lift
        elif fields[0]=='class':
            sign=int(fields[1])
            stats[sign]=dict(field.split('=') for field in fields[2:])
    if rectangle is None or set(stats)!={-1,1}:
        raise ValueError('incomplete prime probe output')
    return rectangle,candidates,stats


def check_probe(path,factor_paths,verifier,witnesses_only=False):
    rectangle,observed,stats=read_probe(path)
    plo,phi,clo,chi=rectangle
    expected=set()
    if witnesses_only:
        if factor_paths:
            raise ValueError('omit factor rows in witnesses-only mode')
        isprime=bounded_prime_check(phi,verifier)
        for p,c in observed:
            if not (plo<=p<phi and clo<c<=chi and c%2 and p%32 in (1,31) and isprime(p)):
                raise ValueError(f'invalid probe witness p={p}, c={c}')
        expected=set(observed)
    elif factor_paths:
        if verifier=='trial':
            raise ValueError('full factor rows require proved PARI or FLINT primality')
        for c,row in valid_rows(clo,chi,factor_paths,verifier):
            expected.update((p,c) for p,_ in row if plo<=p<phi)
    else:
        if phi>1_000_000 or chi-clo>10_000:
            raise ValueError('provide complete factor rows for the large rectangle')
        primes=[p for p in prime_table(phi-1) if plo<=p and p%32 in (1,31)]
        for sign in (-1,1):
            if sum(p%32==sign%32 for p in primes)!=int(stats[sign]['primes']):
                raise ValueError(f'prime count mismatch for class {sign}')
        values={c:octic(c) for c in odd_inputs(clo,chi)}
        for p in primes:
            expected.update((p,c) for c,value in values.items() if value%p==0)
    if set(observed)!=expected:
        at=list(set(observed)^expected)[:8]
        raise ValueError(f'candidate set mismatch at {at}')
    for (p,c),data in observed.items():
        if hensel_data(c,p)!=data:
            raise ValueError(f'Hensel digit mismatch at p={p}, c={c}')
    for sign in (-1,1):
        group=[data for (p,_),data in observed.items() if p%32==sign%32]
        if len(group)!=int(stats[sign]['candidates']) or sum(k==0 for _,k in group)!=int(stats[sign]['hits']):
            raise ValueError(f'candidate count mismatch for class {sign}')
    mode='reported witnesses only' if witnesses_only else 'full candidate set'
    print(f'independently checked {len(expected)} candidates and their lifts in {rectangle} ({mode})')


def check_near(path,verifier):
    rows=set()
    quartic_rows=set()
    rectangle=None
    counts={}
    quartic_counts={}
    for line in path.read_text().splitlines():
        fields=line.split()
        if fields[0]=='range-near':
            rectangle=tuple(map(int,fields[1:]))
        elif fields[0]=='near':
            p,c=map(int,fields[1:])
            if (p,c) in rows:
                raise ValueError(f'duplicate near match c={c}, p={p}')
            rows.add((p,c))
        elif fields[0]=='near-class':
            counts[int(fields[1])]=dict(field.split('=') for field in fields[2:])
        elif fields[0]=='quartic-small':
            p,u,square=map(int,fields[1:])
            if (p,u,square) in quartic_rows:
                raise ValueError(f'duplicate quartic pair U={u}, p={p}')
            quartic_rows.add((p,u,square))
        elif fields[0]=='quartic-class':
            data=dict(field.split('=') for field in fields[2:])
            quartic_counts[int(fields[1]),int(data['multiple'])]=data
    if rectangle is None or set(counts)!={-1,1}:
        raise ValueError('incomplete near output')
    lo,hi,multiple=rectangle
    isprime=bounded_prime_check(hi,verifier)
    for p,c in sorted(rows,key=lambda pair:Fraction(pair[1],pair[0])):
        if not (lo<=p<hi and 0<c<=multiple*p and c%2 and p%32 in (1,31) and isprime(p)):
            raise ValueError(f'invalid near match c={c}, p={p}')
        q=abs(octic(c))
        v=0
        while q%p==0:
            q//=p
            v+=1
        if v<2:
            raise ValueError(f'near match is not a square c={c}, p={p}')
        print(f'certified near p={p} c={c} valuation={v} c/p={c/p:.12g}')
    for sign in (-1,1):
        side=[(p,c) for p,c in rows if p%32==sign%32]
        if len(side)!=int(counts[sign]['hits']):
            raise ValueError(f'near count mismatch for class {sign}')
        best=min(side,key=lambda pair:Fraction(pair[1],pair[0]),default=(0,0))
        if best!=(int(counts[sign]['best_p']),int(counts[sign]['best_c'])):
            raise ValueError(f'near extremum mismatch for class {sign}')
    def quartic(u):
        return (((u-32)*u+160)*u-256)*u+128

    for p,u,square in sorted(quartic_rows):
        if not (lo<=p<hi and 0<u<=4*p and p%32 in (1,31) and isprime(p)):
            raise ValueError(f'invalid quartic pair U={u}, p={p}')
        if quartic(u)%(p*p) or square!=(isqrt(u)**2==u):
            raise ValueError(f'incorrect quartic lift at U={u}, p={p}')
    if quartic_counts:
        if set(quartic_counts)!={(sign,a) for sign in (-1,1) for a in (1,2,4)}:
            raise ValueError('incomplete quartic count summary')
        for (sign,a),data in quartic_counts.items():
            group=[(p,u,sq) for p,u,sq in quartic_rows if p%32==sign%32 and u<=a*p]
            if len(group)!=int(data['candidates']) or sum(sq for _,_,sq in group)!=int(data['squares']):
                raise ValueError(f'quartic count mismatch at {sign}, {a}')
    # Directly enumerate roots for the small validation call. Work modulo p^2
    # at all lifts of each odd root mod p through the target window.
    if hi<=10000 and multiple<=32:
        expected=set()
        quartic_expected=set()
        for p in prime_table(hi-1):
            if p<lo or p%32 not in (1,31):
                continue
            modulus=p*p
            if quartic_counts:
                for u in range(1,1+4*p):
                    if quartic(u)%modulus==0:
                        quartic_expected.add((p,u,int(isqrt(u)**2==u)))
            for c in range(1,1+multiple*p,2):
                if octic(c)%modulus==0:
                    expected.add((p,c))
        if expected!=rows or (quartic_counts and quartic_expected!=quartic_rows):
            raise ValueError('direct near enumeration mismatch')
        print(f'independent exhaustive near check passed for {len(rows)} octic and {len(quartic_rows)} quartic rows')


def log2_bucket(numerator,denominator):
    j=numerator.bit_length()-denominator.bit_length()
    scaled_numerator=numerator<<max(0,-j)
    scaled_denominator=denominator<<max(0,j)
    if scaled_numerator<scaled_denominator:
        j-=1
    return j


def profile(x,paths,verifier,c_hi):
    level_range=range(-3,4)
    fixed=defaultdict(Counter)
    relative=defaultdict(Counter)
    broad=defaultdict(Counter)
    near=[]
    digits=defaultdict(lambda:[0]*16)
    nearest=defaultdict(list)
    lifted_expectation=Counter()
    scale=10**30
    for c,row in valid_rows(x,c_hi,paths,verifier):
        for p,e in row:
            fixed_level=log2_bucket(p,x*x)
            if fixed_level in level_range:
                fixed[fixed_level][e]+=1
                _,lift=hensel_data(c,p)
                if (lift==0)!=(e>=2):
                    raise ValueError(f'valuation disagrees with lift at p={p}, c={c}')
                digits[fixed_level][16*lift//p]+=1
                lifted_expectation[fixed_level]+=scale//p
                nearest[fixed_level].append((Fraction(min(lift,p-lift),p),p,c,lift))
            relative_level=log2_bucket(p,c*c)
            if relative_level in level_range:
                relative[relative_level][e]+=1
            broad_level=log2_bucket(p,c)
            if e>=2:
                broad[broad_level][e]+=1
                near.append((p,c,e))
    print(f'complete odd interval ({x}, {c_hi}], {len(odd_inputs(x,c_hi))} values')
    for title,table in [('fixed p/X^2',fixed),('relative p/c^2',relative),('repeats p/c',broad)]:
        print(title)
        for level,data in sorted(table.items()):
            print(f'  exponent {level}: {dict(sorted(data.items()))}')
    for level in level_range:
        total=sum(fixed[level].values())
        lower=Decimal(lifted_expectation[level])/scale
        upper=Decimal(lifted_expectation[level]+total)/scale
        print(f'fixed exponent {level}: lift bins={digits[level]} model expectation in [{lower}, {upper}]')
        for gap,p,c,k in sorted(nearest[level])[:2]:
            print(f'  nearest circular lift distance {float(gap):.12g}: p={p}, c={c}, k={k}')
    for p,c,e in sorted(near,key=lambda value:Fraction(value[0],value[1]),reverse=True)[:12]:
        print(f'broad repeat p={p} c={c} valuation={e} p/c={p/c:.12g}')


def chart(a,b,r,lo,hi):
    from math import gcd
    from cypari import pari
    if a<1 or b<1 or r<0 or gcd(a,b)!=1 or lo<2 or hi<=lo:
        raise ValueError('invalid rational chart arguments')
    pari.allocatemem(10**7,400_000_000,silent=True)
    isprime=cypari_isprime()
    matched=set()
    tested=hits=0
    possible={((sign*b+8*a-a*c*c)%32) for sign in (-1,1) for c in range(1,32,2)}
    for x in range(-r,r+1):
        if x%32 not in possible:
            continue
        value=x**4-224*a*a*x*x+1792*a**3*x-3968*a**4
        if value==0:
            raise ValueError('unexpected rational root of the quartic chart')
        # Skip p below the smallest allowed p for this fixed x, if its
        # existence is already ruled out by the size of C(x).
        minimum=(a*((lo+1)**2-8)+x+b-1)//b
        if abs(value)<max(2,minimum):
            continue
        factors=pari(abs(value)).factor()
        row=tuple((int(p),int(e)) for p,e in zip(*factors))
        if prod(p**e for p,e in row)!=abs(value) or any(not isprime(p) for p,_ in row):
            raise ValueError(f'incomplete chart factorization at x={x}')
        tested+=1
        for p,_ in row:
            u,remainder=divmod(b*p+8*a-x,a)
            if remainder or u<0 or p%32 not in (1,31):
                continue
            c=isqrt(u)
            if c*c!=u or not lo<c<=hi or c%2==0:
                continue
            if (c,p) in matched:
                raise ValueError('duplicate chart incidence')
            matched.add((c,p))
            high,lift=hensel_data(c,p)
            hits+=lift==0
            print(f'chart candidate c={c} p={p} x={x} digit={high} lift={lift}')
    print(f'chart a={a} b={b} |x|<={r}: among {tested} factored C(x), mod-p={len(matched)} mod-p^2={hits}')



def quality_examples(inputs,verifier):
    from cypari import pari
    isprime=cypari_isprime() if verifier=='pari' else flint_isprime()
    for c in inputs:
        if c<3 or c%2==0:
            raise ValueError(f'expected positive odd c>=3, received {c}')
        t=(c-1)//2
        f=c*c-2
        g=(c*c-4)**2-8
        values=(t,t+1,c,abs(f),abs(g),abs(octic(c)))
        factors=[]
        support=set()
        for value in values:
            if value==1:
                factors.append([])
                continue
            row=[(int(p),int(e)) for p,e in zip(*pari(value).factor())]
            if prod(p**e for p,e in row)!=value or any(not isprime(p) for p,_ in row):
                raise ValueError(f'incomplete factorization at c={c}, value={value}')
            factors.append(row)
            support.update(p for p,_ in row)
        radical=prod(support)
        excess=prod(values)//radical
        hit=radical<c**16
        print(f'c={c} t={t} excess={excess} Q4≈{16*log(c)/log(radical):.12g} hit={hit}')
        print(f'  full factors: {factors}')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    actions=parser.add_subparsers(dest='action',required=True)
    for name in ('generate','verify','profile'):
        sub=actions.add_parser(name)
        if name=='profile':
            sub.add_argument('x',type=int)
            sub.add_argument('--c-hi',type=int)
        else:
            sub.add_argument('lo',type=int)
            sub.add_argument('hi',type=int)
        if name=='generate':
            sub.add_argument('--known',type=Path)
        else:
            sub.add_argument('paths',type=Path,nargs='+')
            sub.add_argument('--verifier',choices=('pari','flint'),default='flint')
    probe=actions.add_parser('check-probe')
    probe.add_argument('log',type=Path)
    probe.add_argument('paths',type=Path,nargs='*')
    probe.add_argument('--verifier',choices=('pari','flint','trial'),default='flint')
    probe.add_argument('--witnesses-only',action='store_true')
    near=actions.add_parser('check-near')
    near.add_argument('log',type=Path)
    near.add_argument('--verifier',choices=('pari','flint','trial'),default='trial')
    examples=actions.add_parser('examples')
    examples.add_argument('inputs',type=int,nargs='+')
    examples.add_argument('--verifier',choices=('pari','flint'),default='flint')
    thin=actions.add_parser('chart')
    for argument in ('a','b','r','lo','hi'):
        thin.add_argument(argument,type=int)
    args=parser.parse_args()
    if args.action=='generate':
        if args.lo<2 or args.hi<=args.lo:
            parser.error('require 2 <= lo < hi')
        generate(args.lo,args.hi,args.known)
    elif args.action=='verify':
        count=sum(1 for _ in valid_rows(args.lo,args.hi,args.paths,args.verifier))
        print(f'verified {count} complete {args.verifier} factor rows')
    elif args.action=='profile':
        upper=args.c_hi if args.c_hi is not None else 2*args.x
        if not 2<=args.x<upper<=2*args.x:
            parser.error('require 2 <= x < c-hi <= 2x')
        profile(args.x,args.paths,args.verifier,upper)
    elif args.action=='check-probe':
        check_probe(args.log,args.paths,args.verifier,args.witnesses_only)
    elif args.action=='check-near':
        check_near(args.log,args.verifier)
    elif args.action=='examples':
        quality_examples(args.inputs,args.verifier)
    else:
        chart(args.a,args.b,args.r,args.lo,args.hi)
