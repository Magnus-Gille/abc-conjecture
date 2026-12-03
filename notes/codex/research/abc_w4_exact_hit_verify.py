"""Certify the finite exceptions to the depth-four hit threshold."""
from math import prod


def prime_support(n):
    p=2
    support=set()
    while p*p<=n:
        if n%p==0:
            support.add(p)
            while n%p==0:
                n//=p
        p+=1 if p==2 else 2
    if n>1:
        support.add(n)
    return support


def main():
    exceptions=[]
    for t in range(1,22):
        c=2*t+1
        f=c*c-2
        g=2*f*f-c**4
        h=2*g*g-c**8
        values=(t,t+1,c,abs(f),abs(g),abs(h))
        radical=prod(set.union(*(prime_support(value) for value in values)))
        excess,remainder=divmod(prod(values),radical)
        assert remainder==0
        if (radical<c**16)!=(4*excess>c):
            exceptions.append((t,c,excess,radical<c**16))
    assert exceptions==[(2,5,1,True),(16,33,8,True)]
    print('t, c, P4/rad(P4), hit:',exceptions)


if __name__=='__main__':
    main()
