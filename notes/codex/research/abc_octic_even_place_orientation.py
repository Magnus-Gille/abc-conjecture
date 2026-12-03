"""Exact Kummer sign table plus an independent census on primes of two fixed twists."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from abc_octic_positive_kernel_check import split_primes, theta


# Increasing order of sec(k pi/16) for odd k mod 32, after taking k in 1,...,15.
REAL_RANK = {1:4,3:5,5:6,7:7,9:0,11:1,13:2,15:3}


def root_difference_classes():
    conjugates=[pow(3,j,32) for j in range(8)]
    ranks=[REAL_RANK[min(a,32-a)] for a in conjugates]
    result={}
    for i in range(8):
        for j in range(8):
            if i==j:
                continue
            signs=sum((ranks[(i+k)%8]<ranks[(j+k)%8])<<k for k in range(8))
            result[i,j]=(1<<8)|signs
    return result


def exact_tables():
    classes=root_difference_classes()
    both=[]
    for minus in (0,1):
        histogram=Counter()
        for character in range(512):
            if (character&255).bit_count()%2!=minus:
                continue
            admissible=set()
            for i in range(8):
                mask=sum((((character&classes[i,j]).bit_count()%2)<<j)
                         for j in range(8) if i!=j)
                admissible.update((mask,mask|(1<<i)))
            histogram[len(admissible)]+=1
        denominator=256*256
        density=Fraction(sum(k*n for k,n in histogram.items()),denominator)
        joint=Fraction(sum(k*k*n for k,n in histogram.items()),denominator*256)
        print('split class',-1 if minus else 1,'table',sorted(histogram.items()),
              'one twist',density,'two independent twists',joint)
        both.append((density,joint))
    print('pooled',*((x+y)/2 for x,y in zip(*both)))
    assert [a for a,_ in both]==[Fraction(117,2048),Fraction(3,64)]


def numerical_census(limit):
    totals=Counter()
    for p in split_primes(limit):
        if p in (193,12289,449,60289):
            continue
        ts=theta(p)
        residues=(p-1)//2
        twist_values=[[pow(c-t,residues,p) for t in ts] for c in (7,9)]
        accepts=[False,False]
        for i,t in enumerate(ts):
            row=[None if j==i else pow(t-u,residues,p) for j,u in enumerate(ts)]
            for twist,chars in enumerate(twist_values):
                accepts[twist]|=all(row[j]==chars[j] for j in range(8) if j!=i)
        pct=1 if p%32==1 else -1
        totals[pct,'primes']+=1
        totals[pct,'seven']+=accepts[0]
        totals[pct,'nine']+=accepts[1]
        totals[pct,'both']+=all(accepts)
    for pct in (1,-1):
        print('p <=',limit,'class',pct,*(f'{key}={totals[pct,key]}' for key in ('primes','seven','nine','both')))


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--prime-limit',type=int,default=2000000)
    args=parser.parse_args()
    exact_tables()
    if args.prime_limit:
        numerical_census(args.prime_limit)
