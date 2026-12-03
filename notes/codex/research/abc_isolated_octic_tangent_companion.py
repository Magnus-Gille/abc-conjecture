"""Check the auxiliary tangent lift on every octic root at small split primes."""
from collections import Counter
from math import isqrt


def octic(x):
    z=x*x
    return (((z-32)*z+160)*z-256)*z+128


def derivative(x):
    z=x*x
    return 8*x*(((z-24)*z+80)*z-64)


def check_hit(c,p,counts):
    modulus=p*p
    y=pow(c,4,modulus)*pow(8*(c*c-2),-1,modulus)%modulus
    if 2*y>modulus:
        y-=modulus
    k,remainder=divmod(2*y*y-c*c+1,modulus)
    assert remainder==0 and k%2==0
    l,remainder=divmod(c**4-8*(c*c-2)*y,modulus)
    assert remainder==0 and l%2
    linear=2*l*c**4+32*k*(c*c-2)**2
    assert l*l*modulus**2-linear*modulus+octic(c)==0
    a=k*(l+8*k)
    b=l*l-32*k*k
    q=a*c**4+b*c*c-b
    assert linear**2-4*l*l*octic(c)==128*(c*c-2)**2*q
    w=isqrt(2*q)
    assert w*w==2*q
    assert (2*a*c*c+b)**2-2*a*w*w==b*(b+4*a)
    assert b+4*a==l*(l+4*k)
    assert k==0 or a*b*(b+4*a)!=0
    counts['verified']+=1
    counts['k=0']+=(k==0)


def main():
    counts=Counter()
    for p in range(3,4001,2):
        if p%32 not in (1,31) or any(p%d==0 for d in range(3,isqrt(p)+1,2)):
            continue
        roots=[i for i in range(p) if octic(i)%p==0]
        assert len(roots)==8
        for r in roots:
            digit=-(octic(r)//p)*pow(derivative(r),-1,p)%p
            c=r+digit*p
            if c%2==0:
                c+=p*p
            check_hit(c,p,counts)
            check_hit(c+2*p*p,p,counts)
        counts['primes']+=1
    print(dict(counts))


if __name__=='__main__':
    main()
