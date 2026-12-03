"""Independent completeness check of all dumped square classes, using roots of unity."""
from collections import defaultdict
from math import isqrt
import sys

from abc_power_two_hit_verify import brute_classes, layer_values, primes_through


def order_mod_prime(p,small_primes):
    n=p-1
    order=n
    for q in small_primes:
        if q*q>n:
            break
        if n%q:
            continue
        while n%q==0:
            n//=q
        while order%q==0 and pow(2,order//q,p)==1:
            order//=q
    if n>1 and pow(2,order//n,p)==1:
        order//=n
    return order


def multiply(x,y,p):
    a,b=x
    c,d=y
    return (a*c-b*d)%p,(a*d+b*c)%p


def extension_power(x,n,p):
    result=(1,0)
    while n:
        if n%2:
            result=multiply(result,x,p)
        n//=2
        if n:
            x=multiply(x,x,p)
    return result


def split_generator(p,q):
    exponent=(p-1)//q
    a=2
    while True:
        z=pow(a,exponent,p)
        if pow(z,q//2,p)==p-1:
            return z,0
        a+=1


def norm_one_generator(p,q):
    a=1
    while pow((a*a+1)%p,(p-1)//2,p)!=p-1:
        a+=1
    norm_inverse=pow(a*a+1,-1,p)
    z=((a*a-1)*norm_inverse%p,(-2*a)*norm_inverse%p)
    return extension_power(z,(p+1)//q,p)


def expected_roots(p):
    nearest=p-1 if p%8==1 else p+1
    q=min(32,nearest&-nearest)
    split=p%8==1
    z=split_generator(p,q) if split else norm_one_generator(p,q)
    root_sets={}
    while q>=8:
        stage=q.bit_length()-3
        step=multiply(z,z,p)
        current=z
        roots=set()
        for _ in range(q//4):
            real=current[0]
            if split:
                trace=real+pow(real,-1,p)
                c=2*pow(trace,-1,p)%p
            else:
                c=pow(real,-1,p)
            if layer_values(c)[stage-1]%p:
                raise ValueError(f'not a layer root for p={p}, stage={stage}')
            roots.add(c)
            current=multiply(current,step,p)
        if len(roots)!=q//4:
            raise ValueError(f'failed to recover all roots for p={p}, stage={stage}')
        root_sets[stage]=roots
        z=step
        q//=2
    return root_sets


def verify(source):
    classes=defaultdict(list)
    limit=0
    for line in source:
        if line.startswith('M='):
            limit=int(line.split()[0].split('=')[1])
        if line.startswith('class '):
            p,j,m,period=map(int,line.split()[1:])
            classes[p].append((j,m,period))
    if not limit:
        raise ValueError('incomplete class stream')
    small_primes=primes_through(isqrt(limit))
    n_wieferich=0
    n_classes=0
    for p in primes_through(limit):
        if p%8 not in (1,7):
            continue
        observed=classes.pop(p,[])
        if len(observed)!=len(set(observed)):
            raise ValueError(f'duplicate class at p={p}')
        p2=p*p
        if pow(2,p-1,p2)==1:
            n_wieferich+=1
            if set(observed)!=brute_classes(p):
                raise ValueError(f'bad Wieferich classes at p={p}')
        else:
            r=order_mod_prime(p,small_primes)
            expected={(j,c) for j,roots in expected_roots(p).items() for c in roots
                      if pow(c+1,r,p)==1}
            recovered=set()
            for j,m,period in observed:
                if period!=p*r or not 1<=j<=3 or not 0<=m<period:
                    raise ValueError(f'bad class parameters at p={p}')
                c=pow(2,m+1,p2)-1
                if layer_values(c)[j-1]%p2:
                    raise ValueError(f'bad square class at p={p}')
                recovered.add((j,c%p))
            if len(recovered)!=len(observed) or recovered!=expected:
                raise ValueError(f'incomplete or redundant classes at p={p}')
        n_classes+=len(observed)
    if classes:
        raise ValueError('classes remain outside the checked prime set')
    print(f'independently checked {n_classes} complete classes, {n_wieferich} eligible Wieferich primes, p <= {limit}')


if __name__=='__main__':
    verify(sys.stdin)
