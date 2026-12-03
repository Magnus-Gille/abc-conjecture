"""Read exact Hensel phase diagnostics from the certified consecutive-seed ledger."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from decimal import Decimal
from hashlib import sha256
from math import expm1, log1p, sqrt
from pathlib import Path
import gzip

from abc_middle_prime_census import octic, octic_derivative, prime_table, read_rows, valid_rows


SCALE=10**60
RAW_SHA='049156e0efc209c03f8603b5e5cb41393d1ce208b5d9eae822d84ff3688a60fa'
X=2**18


def check_ledger_hash(path):
    opener=gzip.open if path.suffix=='.gz' else open
    digest=sha256()
    with opener(path,'rb') as handle:
        for chunk in iter(lambda:handle.read(1<<20),b''):
            digest.update(chunk)
    if digest.hexdigest()!=RAW_SHA:
        raise ValueError('input differs from the original certified factor ledger')


def first_digits(lo,hi,p,a):
    # Odd inputs in (lo,hi] in one residue class modulo p.
    u=max(0,(lo-a)//p+1)
    u+=(a+u*p)%2==0
    first=a+u*p
    count=0 if first>hi else (hi-first)//(2*p)+1
    return u,count


def mask_intervals(u,n,p):
    # The first n < p points of u+2j modulo odd p are disjoint AP segments.
    u%=p
    left=n
    intervals=[]
    while left:
        available=(p-1-u)//2+1
        take=min(available,left)
        intervals.append((u,u+2*(take-1)))
        u=(u+2*take)%p
        left-=take
    return intervals


def overlap(a,b):
    if a[0]%2!=b[0]%2:
        return 0
    lo=max(a[0],b[0])
    hi=min(a[1],b[1])
    return max(0,(hi-lo)//2+1)


def in_mask(k,intervals):
    return any(lo<=k<=hi and (k-lo)%2==0 for lo,hi in intervals)


def low_prime(p,roots,lo,hi):
    nfirst=0
    actual=[0]*5
    mean_floor=variance_floor=0
    for a in sorted(v for v in roots if 2*v<p):
        b=p-a
        u,n=first_digits(lo,hi,p,a)
        v,m=first_digits(lo,hi,p,b)
        nfirst+=n+m
        base_a,residual_a=divmod(n,p)
        base_b,residual_b=divmod(m,p)
        full=base_a+base_b
        mask_a=mask_intervals(u,residual_a,p)
        mask_b=[(p-1-e,p-1-d) for d,e in mask_intervals(v,residual_b,p)]
        raw=octic(a)
        if raw%p:
            raise ValueError(f'not a root {a} mod {p}')
        inverse=pow(octic_derivative(a),-1,p)
        k=-(raw//p)*inverse%p
        offsets=(0,-inverse,inverse,p//4,p//2)
        for j,offset in enumerate(offsets):
            rotated=(k+offset)%p
            actual[j]+=full+in_mask(rotated,mask_a)+in_mask(rotated,mask_b)
        union_overlap=sum(overlap(a,b) for a in mask_a for b in mask_b)
        mean_floor+=SCALE*(n+m)//p
        total=residual_a+residual_b
        # Only the residual masks fluctuate under a common uniform pair phase.
        variance_floor+=SCALE*((total+2*union_overlap)*p-total*total)//(p*p)
    return nfirst,actual,mean_floor,variance_floor


def phase_group(p,c):
    if p>=c**5:
        return 'p>=c^5 size control'
    for e in (23,27,31,33,36,38,40,60):
        if p<2**e:
            return f'upper=2^{e}'
    return '2^60<=p<c^5'


def phase_mask(k,p,width_denominator,j):
    distance=abs(4*k-j*p)
    distance=min(distance,4*p-distance)
    return 2*width_denominator*distance<4*p


def uniform_width(p,width_denominator,j):
    if j==0:
        return 2*((p-1)//(2*width_denominator))+1
    lo=(j*width_denominator-2)*p
    hi=(j*width_denominator+2)*p
    den=4*width_denominator
    return (hi-1)//den-lo//den


def show_counter(counter,keys):
    return [counter[k] for k in keys]



WIDTHS=(256,1024,4096)
CENTRAL_RADII=(2**16,2**20,2**24)


def central_digits(phase,p,b,k):
    phase['candidates']+=1
    phase['zero']+=k==0
    phase['expected']+=SCALE//p
    rounded_centers=(0,p//4,p//2,3*p//4)
    for r in CENTRAL_RADII:
        phase[r,'expected']+=SCALE*(2*r+1)//p
        for j,center in enumerate(rounded_centers):
            dz=(k-center)%p
            phase[r,j]+=min(dz,p-dz)<=r
    for width in WIDTHS:
        for center in range(4):
            phase[width,center,'k']+=phase_mask(k,p,width,center)
            phase[width,center,'b']+=phase_mask(b,p,width,center)
            phase[width,center,'expected']+=SCALE*uniform_width(p,width,center)//p


def display_central(rows,primes,nearest):
    pooled=Counter()
    print('seven critical prime cells; normalized bins centered at 0,1/4,1/2,3/4')
    for j,row in sorted(rows.items()):
        pooled.update(row)
        print(j,'candidates',row['candidates'],'zero',row['zero'],
              'uniform exact-digit mean',float(Decimal(row['expected'])/SCALE),
              'width=1/256',show_counter(row,((256,k,'k') for k in range(4))))
    print('pooled',pooled['candidates'],'zero',pooled['zero'],'mean',float(Decimal(pooled['expected'])/SCALE))
    for r in CENTRAL_RADII:
        print('  integer radius',r,'normalized',show_counter(pooled,((r,j) for j in range(4))),
              'model mean each',float(Decimal(pooled[r,'expected'])/SCALE))
    for width in WIDTHS:
        means=[round(float(Decimal(pooled[width,j,'expected'])/SCALE),6) for j in range(4)]
        print('  width',f'1/{width}','normalized',show_counter(pooled,((width,j,'k') for j in range(4))),
              'raw',show_counter(pooled,((width,j,'b') for j in range(4))), 'model means',means)
    d,p,c,k=nearest
    cdf=-expm1(sum(log1p(-(2*d+1)/q) for q in primes))
    print('  minimum integer distance',d,'at',(p,c,k),'uniform-model CDF',cdf)

def measure(path,verify):
    check_ledger_hash(path)
    iterator=valid_rows(X,2*X,[path],'flint') if verify else read_rows(path)
    phase=defaultdict(Counter)
    central=defaultdict(Counter)
    central_primes=set()
    closest=(2**44,0,0,0)
    low_roots=defaultdict(set)
    low_zeros=Counter()
    low_first=Counter()
    validate_phase_extras=Counter()
    for j,(c,row) in enumerate(iterator):
        if c!=X+2*j+1:
            raise ValueError('incomplete or unsorted ledger')
        if not row:
            raise ValueError(f'missing factorization at c={c}')
        n=octic(c)
        deriv=octic_derivative(c)
        for p,e in row:
            if p<2**14:
                low_roots[p].add(c%p)
                low_zeros[p]+=e>=2
                low_first[p]+=1
            if p<=2*X:
                continue
            if n%p:
                raise ValueError(f'nonfactor in ledger at c={c}, p={p}')
            b=(n//p)%p
            k=-b*pow(deriv,-1,p)%p
            if (k==0)!=(e>=2):
                raise ValueError(f'inconsistent valuation at c={c}, p={p}')
            if 2**33<=p<2**40:
                if p in central_primes:
                    raise ValueError(f'previously seen prime in central cells: {p}')
                central_primes.add(p)
                central_digits(central[p.bit_length()-37],p,b,k)
                closest=min(closest,(min(k,p-k),p,c,k))
            group=phase_group(p,c)
            if p>=c**5 and not (0<n<p*p and b==n//p and b*c*c<p):
                raise ValueError(f'structural raw quotient condition failed: {p},{c}')
            result=phase[group]
            result['N']+=1
            result['zero']+=k==0
            result['actual-expected']+=SCALE//p
            result['k-even']+=k%2==0
            for width in WIDTHS:
                for center in range(4):
                    result[width,center,'k']+=phase_mask(k,p,width,center)
                    result[width,center,'b']+=phase_mask(b,p,width,center)
                    result[width,center,'expected']+=SCALE*uniform_width(p,width,center)//p
            # Test the full squared congruence at the indicated lift for a fixed subsample.
            if (c+p)%257==0 or k==0:
                if octic(c+k*p)%(p*p):
                    raise ValueError('incorrect lift in deterministic witness sample')
                validate_phase_extras[group]+=1
    if c!=2*X-1:
        raise ValueError('incomplete ledger through last c')

    expected=set(p for p in prime_table(2**14-1) if p%32 in (1,31))
    if set(low_roots)!=expected or any(len(values)!=8 for values in low_roots.values()):
        raise ValueError('incomplete first-root sets in the low ranges')
    by_band=defaultdict(Counter)
    for p,roots in sorted(low_roots.items()):
        first,obs,expect,var=low_prime(p,roots,X,2*X)
        if (first,obs[0])!=(low_first[p],low_zeros[p]):
            raise ValueError(f'AP and complete factorization disagree at p={p}')
        counters=by_band[p.bit_length()-1]
        counters['primes']+=1
        counters['candidates']+=first
        counters['expected']+=expect
        counters['variance']+=var
        counters.update(dict(zip(('zero','raw-plus','raw-minus','quarter','half'),obs)))
    status='full primality replay' if verify else 'certified ledger SHA-256 verified'
    print(f'ledger replay for {X}<c<={2*X}; {status}')
    print('low-p exact zeros and controls, p in [2^j,2^(j+1))')
    for j,result in sorted(by_band.items()):
        print(j,show_counter(result,('primes','candidates','zero','raw-plus','raw-minus','quarter','half')),
              'expected',float(Decimal(result['expected'])/SCALE),
              'sigma',sqrt(result['variance']/SCALE))
    print('canonical digit phases at p>2X; centers 0,1/4,1/2,3/4')
    def phase_order(label):
        if label.startswith('upper='):
            return (0,int(label.rsplit('^',1)[1]))
        return (1,label)

    groups=sorted(phase,key=phase_order)
    for group in groups:
        result=phase[group]
        print(group, 'candidates',result['N'], 'zero',result['zero'],
              'zero model expectation',float(Decimal(result['actual-expected'])/SCALE),
              'k even',result['k-even'], 'verified lift witnesses',validate_phase_extras[group])
        for width in WIDTHS:
            means=[round(float(Decimal(result[width,center,'expected'])/SCALE),6) for center in range(4)]
            print('  width',f'1/{width}','normalized',show_counter(result,((width,j,'k') for j in range(4))),
                  'raw',show_counter(result,((width,j,'b') for j in range(4))), 'model means',means)

    print('canonical aggregate',sum(row['N'] for row in phase.values()),'zero model mean',
          float(Decimal(sum(row['actual-expected'] for row in phase.values()))/SCALE))
    display_central(central,central_primes,closest)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('ledger',type=Path)
    parser.add_argument('--verify',action='store_true',help='reprove all factors with FLINT')
    args=parser.parse_args()
    measure(args.ledger,args.verify)
