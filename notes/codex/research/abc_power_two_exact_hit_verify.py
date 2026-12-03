"""Verify complete factor and quality certificates for 24 all-hit exponents."""
import argparse
from fractions import Fraction
import json
from math import prod
from pathlib import Path
import runpy

from abc_power_two_density_bound import log_interval, outward


def verify(bundle,research):
    pocklington=runpy.run_path(str(research.parent/'pocklington_certificate.py'))
    elliptic=runpy.run_path(str(research/'abc_fixed_seed_verify_layer9.py'))
    if not pocklington['verify_bundle'](bundle['leaves']):
        raise ValueError('rejected Pocklington leaves')
    leaves=set(bundle['leaves']['roots'])
    chains=bundle['elliptic']
    for p,chain in chains.items():
        elliptic['verify_chain'](chain,int(p),leaves)
    primes=leaves|set(map(int,chains))
    out={}
    for hit in bundle['rows']:
        m=hit['m']
        t=2**m-1
        c=2*t+1
        f=c*c-2
        g=2*f*f-c**4
        h=2*g*g-c**8
        support=set()
        for j,(n,row) in enumerate(zip((t,c,abs(f),abs(g),abs(h)),hit['rows'],strict=True)):
            if prod(p**e for p,e in row)!=n:
                raise ValueError(f'wrong factor product at m={m}, layer={j}')
            for p,e in row:
                if p not in primes or p in support or p==2 or e<1 or (j>=2 and e!=1):
                    raise ValueError(f'invalid or repeated layer factor at m={m}, layer={j}')
                support.add(p)
        radical=2*prod(support)
        if m in out or radical>=c**16:
            raise ValueError(f'invalid hit at m={m}')
        out[m]=(c,radical)
    return out


def bounded_log(value):
    bits=value.numerator.bit_length()-value.denominator.bit_length()
    if value<2**bits:
        bits-=1
    ratio=value/2**bits
    scale=10**42
    units=ratio.numerator*scale//ratio.denominator
    lo2,hi2=log_interval(2)
    lo=bits*lo2+log_interval(Fraction(units,scale),terms=60)[0]
    hi=bits*hi2+log_interval(Fraction(units+1,scale),terms=60)[1]
    return lo,hi


def quality_excess(c,radical):
    low_r,high_r=bounded_log(Fraction(radical))
    low_defect,high_defect=bounded_log(Fraction(c**16,radical))
    return low_defect/high_r,high_defect/low_r


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--research',type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument('bundle',type=Path)
    args=parser.parse_args()
    bundle=json.loads(args.bundle.read_text())
    rows=verify(bundle,args.research)
    primes=set(bundle['leaves']['roots'])|set(map(int,bundle['elliptic']))
    print(f'{len(rows)} exact hits with W4=1 and {len(primes)} proved prime entries or leaves')
    for m in (20,36,55,60):
        c,radical=rows[m]
        lower,upper=quality_excess(c,radical)
        print(f'm={m}, t={(c-1)//2}: Q4-1 in {outward(lower,places=25)} to {outward(upper,True,25)}')
    for m,k in ((20,65),(36,190),(60,250)):
        c,radical=rows[m]
        assert c**(16*k)>radical**(k+1)


if __name__=='__main__':
    main()
