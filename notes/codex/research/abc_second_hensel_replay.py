"""Independent root, digit, covariance, and primality replays for the phase census."""
from argparse import ArgumentParser
from collections import Counter
from decimal import Decimal
from math import isqrt, sqrt
from pathlib import Path

from abc_consecutive_deeper_check import primes_through, sieve_root_sets
from abc_middle_prime_census import octic, prime_table
from abc_second_hensel_ledger import first_digits, mask_intervals, overlap


SCALE=10**18
WEIGHTS=(4,-1,-1,-1,-1)
COUNTS=('zero','raw-plus','raw-minus','phase-quarter','phase-half')


def read_log(path):
    frame=None
    summaries={}
    hits=set()
    with Path(path).open() as source:
        for line in source:
            words=line.split()
            if words[0]=='range':
                if frame is not None:
                    raise ValueError('duplicate frame')
                frame=tuple(map(int,words[1:]))
            elif words[0]=='summary':
                sign=int(words[1])
                summaries[sign]={name:int(value) for item in words[2:]
                                 for name,value in [item.split('=')]}
            elif words[0]=='hit':
                pair=tuple(map(int,words[1:]))
                if pair in hits:
                    raise ValueError(f'duplicate hit {pair}')
                hits.add(pair)
    if not frame or set(summaries)!={-1,1}:
        raise ValueError(f'incomplete result in {path}')
    return frame,summaries,hits


def prove_hits(path):
    (lo,hi,pmin,pmax),summaries,hits=read_log(path)
    divisors=prime_table(isqrt(pmax-1))
    seen=Counter()
    for p,c in hits:
        if not (pmin<=p<pmax and lo<c<=hi and c%2 and p%32 in (1,31)):
            raise ValueError(f'out-of-frame hit {(p,c)}')
        if any(p%q==0 for q in divisors if q*q<=p) or octic(c)%(p*p):
            raise ValueError(f'incorrect hit {(p,c)}')
        seen[1 if p%32==1 else -1]+=1
    if any(seen[sign]!=row['zero'] for sign,row in summaries.items()):
        raise ValueError(f'hit list and summary disagree: {path}')
    print(f'{len(hits)} hits independently proved by trial division and direct Horner: {Path(path).name}')


def root_for(a,k,p,lo,hi):
    c=a+k*p
    if lo<c<=hi and c%2:
        return c
    opposite=p*p-c
    if lo<opposite<=hi and opposite%2:
        return opposite
    return 0


def finite_difference(a,p):
    return ((octic(a+p)-octic(a))//p)%p


def collect(row,p,n,observed,moment,contrast):
    row['pairs']+=1
    row['candidates']+=n
    row['expected-floor']+=SCALE*n//p
    row['variance-floor']+=SCALE*n*(p-n)//(p*p)
    row['contrast-floor']+=SCALE*contrast//p
    if moment!=n:
        raise ValueError('a phase control changed the uniform marginal distribution')
    row.update(dict(zip(COUNTS,observed)))


def choose_offsets(a,p):
    inverse=pow(finite_difference(a,p),-1,p)
    return (0,-inverse,inverse,p//4,p//2)


def brute_pair(a,p,offsets,lo,hi,k):
    total=moment=contrast=0
    observed=None
    expected=[0]*5
    for v in range(p):
        values=[root_for(a,(v+offset)%p,p,lo,hi) for offset in offsets]
        present=[int(c>0) for c in values]
        if v==k:
            observed=present
        total+=present[0]
        contrast+=sum(w*t for w,t in zip(WEIGHTS,present))**2
        for j,t in enumerate(present):
            expected[j]+=t
    if expected!=[total]*5:
        raise ValueError('small brute mask invariant failed')
    moment=total
    return total,observed,moment,contrast


def analytic_pair(a,p,offsets,lo,hi,k):
    u,n=first_digits(lo,hi,p,a)
    v,m=first_digits(lo,hi,p,p-a)
    total=n+m
    # Reflect the opposite-root progression before shifting it backwards.
    masks=[]
    for offset in offsets:
        first=mask_intervals(u-offset,n,p)
        last=mask_intervals((p-1)-(v+2*(m-1))-offset,m,p)
        masks.append(first+last)
    observed=[int(root_for(a,(k+offset)%p,p,lo,hi)>0) for offset in offsets]
    moment=total
    contrast=20*total
    for i,mask in enumerate(masks):
        if sum((hi-lo)//2+1 for lo,hi in mask)!=total:
            raise ValueError('interval shifts changed the uniform marginal')
        for j,other in enumerate(masks[:i]):
            joint=sum(overlap(a,b) for a in mask for b in other)
            contrast+=2*WEIGHTS[i]*WEIGHTS[j]*joint
    return total,observed,moment,contrast



def sum_of_floors(n,m,a,b):
    aq,a=divmod(a,m)
    bq,b=divmod(b,m)
    whole=aq*n*(n-1)//2+bq*n
    t=(a*(n-1)+b)//m
    if not t:
        return whole
    # For each positive horizontal level, count i up to n-1 above it.
    return whole+t*n-sum_of_floors(t,a,m,m-b+a-1)


def cluster_moments(lo,hi,p,lifts,brute):
    inverse={a:pow(finite_difference(a,p),-1,p) for a in lifts}
    regions={}
    for a in lifts:
        u,n=first_digits(lo,hi,p,a)
        v,m=first_digits(lo,hi,p,p-a)
        regions[a]=mask_intervals(u,n,p)+mask_intervals(p-v-2*m+1,m,p)
    sizes=[sum((end-begin)//2+1 for begin,end in mask) for mask in regions.values()]
    pair_joint=sum(v*sum(sizes[:j]) for j,v in enumerate(sizes))
    pair_joint_floor=SCALE*pair_joint//p**2
    if brute:
        values=[sum(root_for(a,(k-u*inverse[a])%p,p,lo,hi)!=0
                    for a,k in lifts.items()) for u in range(p)]
        n=sum(values)
        n2=sum(v*v for v in values)
        return SCALE*(p*n2-n*n)//p**2,pair_joint_floor,SCALE*(n2-n)//(2*p)
    total=sum(sizes)
    joint=0
    for a,ka in lifts.items():
        for b,kb in lifts.items():
            if b>=a:
                continue
            slope=inverse[b]*finite_difference(a,p)%p
            intercept=(kb-slope*ka)%p
            for u,ue in regions[a]:
                for v,ve in regions[b]:
                    n=(ue-u)//2+1
                    m=(ve-v)//2+1
                    bi=((slope*u+intercept-v)*((p+1)//2))%p
                    # Indicator of (slope*i+bi mod p) lying below m.
                    joint+=n+sum_of_floors(n,p,slope,bi)-sum_of_floors(n,p,slope,bi+p-m)
    return SCALE*((total+2*joint)*p-total*total)//p**2,pair_joint_floor,SCALE*joint//p

def independent_scan(path,brute=False):
    (lo,hi,pmin,pmax),expected,expected_hits=read_log(path)
    computed={-1:Counter(),1:Counter()}
    hits=set()
    for p in primes_through(pmax-1):
        if p<pmin or p%32 not in (1,31):
            continue
        row=computed[1 if p%32==1 else -1]
        row['primes']+=1
        if brute:
            bases=[a for a in range(1,(p+1)//2) if octic(a)%p==0]
            lifts={a:next(k for k in range(p) if octic(a+k*p)%(p*p)==0) for a in bases}
        else:
            terminal=dict(sieve_root_sets(p,4))[3]
            c_lifts={(2*t+1)%(p*p) for t in terminal}
            lifts={r%p:r//p for r in c_lifts if 2*(r%p)<p}
            bases=sorted(lifts)
        if len(bases)!=4:
            raise ValueError(f'expected four opposite pairs at p={p}')
        moments=cluster_moments(lo,hi,p,lifts,brute)
        for name,value in zip(('constant-variance-floor','pair-cohit-floor','constant-cohit-floor'),moments):
            row[name]+=value
        for a,k in lifts.items():
            r=a+k*p
            if octic(r)%(p*p):
                raise ValueError(f'independently constructed lift is incorrect at {p},{r}')
            offsets=choose_offsets(a,p)
            summary=(brute_pair if brute else analytic_pair)(a,p,offsets,lo,hi,k)
            collect(row,p,*summary)
            c=root_for(a,k,p,lo,hi)
            if c:
                hits.add((p,c))
    if hits!=expected_hits:
        raise ValueError('independent lift set disagrees')
    for sign,row in expected.items():
        if dict(computed[sign])!=row:
            diffs={k:(computed[sign][k],v) for k,v in row.items() if computed[sign][k]!=v}
            raise ValueError(f'independent data differ at sign {sign}: {diffs}')
    method='direct finite enumeration' if brute else 'nested trace-halving and finite differences'
    print(f'independent full replay ({method}): {len(hits)} hits, all counts and moment floors match')



def read_canonical(path):
    frame=None
    rows={}
    digit_hits=set()
    control_hits=set()
    sign=None
    with path.open() as handle:
        for line in handle:
            items=line.split()
            kind=items[0]
            if kind=='canonical':
                frame=tuple(map(int,items[1:]))
            elif kind in ('digit-hit','control-hit'):
                witnesses=digit_hits if kind=='digit-hit' else control_hits
                p,c,d=map(int,items[1:])
                if (p,c,d) in witnesses:
                    raise ValueError(f'duplicate {kind} witness')
                witnesses.add((p,c,d))
            elif kind=='primes':
                sign=int(items[1])
                rows[sign]={'primes':int(items[2]),'expected-floor':int(items[4])}
            elif kind=='parity':
                parity=int(items[1])
                rows[sign][parity,'control']=list(map(int,items[3:8]))
                rows[sign][parity,'digit']=list(map(int,items[9:]))
            else:
                raise ValueError(f'unknown canonical log field {kind}')
    if not frame or set(rows)!={-1,1}:
        raise ValueError('incomplete canonical log')
    return frame,rows,digit_hits,control_hits


def canonical_check(path,brute=False):
    (lo,hi),rows,digits,controls=read_canonical(path)
    prime_divisors=prime_table(isqrt(hi-1))
    for tag,witnesses,max_digit in [('digit',digits,16),('control',controls,5)]:
        counted={(sign,parity):[0]*max_digit for sign in (-1,1) for parity in (0,1)}
        for p,c,d in witnesses:
            if not (lo<=p<hi and 0<=d<max_digit and p%32 in (1,31)):
                raise ValueError(f'out-of-frame {tag} witness {p},{c},{d}')
            if any(p%q==0 for q in prime_divisors if q*q<=p):
                raise ValueError(f'composite in {tag} witness {p},{c},{d}')
            if tag=='digit':
                if c//p!=d or octic(c)%p**2:
                    raise ValueError(f'incorrect digit witness {p},{c},{d}')
            else:
                if not 0<c<p:
                    raise ValueError('control witness has nonzero first quotient')
                a=min(c,p-c)
                target=0 if c==a else p-1
                k=-(octic(a)//p)*pow(finite_difference(a,p),-1,p)%p
                if octic(a)%p or (k+choose_offsets(a,p)[d])%p!=target:
                    raise ValueError(f'incorrect control witness {p},{c},{d}')
                if d<=2 and (octic(c)+(0,p,-p)[d])%p**2:
                    raise ValueError(f'incorrect integer perturbation witness {p},{c},{d}')
            counted[1 if p%32==1 else -1,c%2][d]+=1
        if any(rows[sign][parity,tag]!=count for (sign,parity),count in counted.items()):
            raise ValueError(f'{tag} witnesses do not account for all reported hits')
    if brute:
        if hi>10000:
            raise ValueError('the direct canonical control is for a small interval')
        all_digits=set()
        all_controls=set()
        prime_data={-1:Counter(),1:Counter()}
        for p in primes_through(hi-1):
            if not (lo<=p and p%32 in (1,31)):
                continue
            sign=1 if p%32==1 else -1
            prime_data[sign]['primes']+=1
            prime_data[sign]['expected-floor']+=SCALE*4//p
            for a in range(1,(p+1)//2):
                if octic(a)%p:
                    continue
                k=next(k for k in range(p) if octic(a+k*p)%p**2==0)
                for c,d in ((a,k),(p-a,p-1-k)):
                    if d<16:
                        all_digits.add((p,c+d*p,d))
                for i,offset in enumerate(choose_offsets(a,p)):
                    v=(k+offset)%p
                    if v in (0,p-1):
                        all_controls.add((p,a if v==0 else p-a,i))
        if (all_digits,all_controls)!=(digits,controls) or any(
            rows[sign][key]!=expected for sign,data in prime_data.items() for key,expected in data.items()
        ):
            raise ValueError('small canonical brute-force replay mismatch')
    print(f'{len(digits)} digit and {len(controls)} control witnesses independently proved')
    for p,c,_ in sorted(item for item in digits if item[2]==0):
        quotient=octic(c)//(p*p)
        exponent=2
        while quotient%p==0:
            exponent+=1
            quotient//=p
        print(f'literal zero p={p} c={c} v_p={exponent} p/c={p/c:.9f}')
    if brute:
        print('complete small canonical replay matches direct finite enumeration')



def endpoints(path):
    frame=None
    sign=None
    prime_counts={}
    data={}
    with path.open() as handle:
        for line in handle:
            items=line.split()
            if items[0]=='endpoint':
                frame=tuple(map(int,items[1:]))
            elif items[0]=='primes':
                sign=int(items[1])
                prime_counts[sign]=int(items[2])
            elif items[0]=='radius-power':
                power=int(items[1])
                data[sign,power]=Counter(dict(zip(COUNTS,map(int,items[2:7]))))
                data[sign,power]['expected-floor']=int(items[8])
                data[sign,power]['variance-floor']=int(items[10])
            else:
                raise ValueError(f'unknown endpoint record kind {items[0]}')
    if not frame or set(prime_counts)!={-1,1} or set(data)!={(s,e) for s in (-1,1) for e in (2,3)}:
        raise ValueError('incomplete endpoint log')
    return frame,prime_counts,data


def endpoint_check(path):
    (lo,hi),prime_counts,target=endpoints(path)
    if hi>10000:
        raise ValueError('use a small endpoint interval for the direct replay')
    counts=Counter()
    found={(s,e):Counter() for s in (-1,1) for e in (2,3)}
    for p in primes_through(hi-1):
        if p<lo or p%32 not in (1,31):
            continue
        sign=1 if p%32==1 else -1
        counts[sign]+=1
        for power in (2,3):
            cut=max(r for r in range(isqrt(p)+1) if r**power<=p)
            n=2*cut
            row=found[sign,power]
            row['expected-floor']+=SCALE*4*n//p
            row['variance-floor']+=SCALE*4*n*(p-n)//p**2
            allowed=set(range(cut))|set(range(p-cut,p))
            for a in range(1,(p+1)//2):
                if octic(a)%p:
                    continue
                k=next(k for k in range(p) if octic(a+k*p)%p**2==0)
                for name,offset in zip(COUNTS,choose_offsets(a,p)):
                    row[name]+=(k+offset)%p in allowed
    if counts!=prime_counts or found!=target:
        raise ValueError('small centered endpoints disagree with direct enumeration')
    print('centered endpoint counts and moment floors match direct small replay')


def endpoint_summary(paths):
    combined={power:Counter() for power in (2,3)}
    for path in paths:
        _,_,data=endpoints(path)
        for power in (2,3):
            row=data[-1,power]+data[1,power]
            combined[power].update(row)
            print_endpoint(path.name,power,row)
    for power in (2,3):
        print_endpoint('ALL',power,combined[power])


def print_endpoint(label,power,row):
    mu=float(Decimal(row['expected-floor'])/SCALE)
    sigma=sqrt(row['variance-floor']/SCALE)
    print(label,power,[row[k] for k in COUNTS], 'mean',mu, 'z',zscore(row['zero']-mu,sigma))

def check_prime_counts(prime_log,paths):
    endpoint={}
    with prime_log.open() as handle:
        for line in handle:
            n,plus,minus=map(int,line.split())
            endpoint[n]={-1:minus,1:plus}
    for path in paths:
        data=path.read_text().splitlines()[0].split()
        if data[0]=='canonical':
            (lo,hi),rows,_,_=read_canonical(path)
        elif data[0]=='endpoint':
            (lo,hi),counts,_=endpoints(path)
            rows={sign:{'primes':n} for sign,n in counts.items()}
        else:
            (_,_,lo,hi),rows,_=read_log(path)
        for sign,row in rows.items():
            if endpoint[hi-1][sign]-endpoint[lo-1][sign]!=row['primes']:
                raise ValueError(f'independent prime counts differ in {path}')
    print(f'quotient-block split-prime counts agree in all {len(paths)} intervals')

def summarize(paths):
    aggregate=Counter()
    all_hits=Counter()
    for path in paths:
        _,summaries,hits=read_log(path)
        all_hits.update(p for p,c in hits)
        row=Counter()
        for result in summaries.values():
            row.update(result)
        aggregate.update(row)
        number_row(path.name,row)
    number_row('ALL',aggregate)
    print('observed same-prime co-hits',sum(n*(n-1)//2 for n in all_hits.values()),
          'pair and constant model means',[float(Decimal(aggregate[field])/SCALE)
          for field in ('pair-cohit-floor','constant-cohit-floor')])


def zscore(delta,sigma):
    return round(delta/sigma,5) if sigma else None


def number_row(label,row):
    expected=Decimal(row['expected-floor'])/SCALE
    expected_upper=Decimal(row['expected-floor']+row['pairs'])/SCALE
    variance=Decimal(row['variance-floor'])/SCALE
    sigma=sqrt(variance)
    contrast=sum(w*row[k] for w,k in zip(WEIGHTS,COUNTS))
    contrast_sigma=sqrt(row['contrast-floor']/SCALE)
    constant_sigma=sqrt(row['constant-variance-floor']/SCALE)
    print(label, 'primes', row['primes'], 'candidates', row['candidates'],
          'counts', [row[k] for k in COUNTS],
          'expected interval',f'[{expected},{expected_upper}]',
          'z',zscore(float(row['zero']-expected),sigma),
          'contrast z',zscore(contrast,contrast_sigma),
          'constant-perturbation z',zscore(float(row['zero']-expected),constant_sigma))


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    modes=parser.add_subparsers(dest='mode',required=True)
    for mode in ('witnesses','summary'):
        child=modes.add_parser(mode)
        child.add_argument('paths',type=Path,nargs='+')
    canonical=modes.add_parser('canonical')
    canonical.add_argument('path',type=Path)
    canonical.add_argument('--brute',action='store_true')
    endpoint=modes.add_parser('endpoint')
    endpoint.add_argument('paths',type=Path,nargs='+')
    endpoint.add_argument('--brute',action='store_true')
    prime_counts=modes.add_parser('primes')
    prime_counts.add_argument('prime_log',type=Path)
    prime_counts.add_argument('paths',type=Path,nargs='+')
    verify=modes.add_parser('independent')
    verify.add_argument('path',type=Path)
    verify.add_argument('--brute',action='store_true')
    args=parser.parse_args()
    if args.mode=='witnesses':
        for path in args.paths:
            prove_hits(path)
    elif args.mode=='summary':
        summarize(args.paths)
    elif args.mode=='canonical':
        canonical_check(args.path,args.brute)
    elif args.mode=='endpoint':
        if args.brute:
            for path in args.paths:
                endpoint_check(path)
        else:
            endpoint_summary(args.paths)
    elif args.mode=='primes':
        check_prime_counts(args.prime_log,args.paths)
    else:
        independent_scan(args.path,args.brute)
