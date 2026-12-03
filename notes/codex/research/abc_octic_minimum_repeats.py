"""Enumerate repeats of the certified least squareclass in its forced progression."""
from argparse import ArgumentParser
from math import isqrt

D = 2371777


def octic(c):
    u = c*c
    return (((u-32)*u+160)*u-256)*u+128


def search(limit):
    step = 2*D
    end = (limit-7)//step+1
    sieve = []
    for q in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79):
        residues = {D*x*x%q for x in range(q)}
        bad = [k for k in range(q) if octic((7+step*k)%q)%q not in residues]
        sieve.append((q,bad))
    tested, found = 0, []
    for start in range(0,end,2**20):
        size = min(2**20,end-start)
        live = bytearray([1])*size
        for q,bad in sieve:
            for k in bad:
                first = (k-start)%q
                live[first::q] = bytes(len(range(first,size,q)))
        i = live.find(1)
        while i>=0:
            c = 7+step*(start+i)
            n, r = divmod(octic(c),D)
            assert r == 0
            tested += 1
            if isqrt(n)**2==n:
                found.append(c)
            i = live.find(1,i+1)
    print("Maximum seed",limit,"progression entries",end,"exact square tests",tested,"solutions",found)


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit",type=int,default=10**16)
    search(parser.parse_args().limit)
