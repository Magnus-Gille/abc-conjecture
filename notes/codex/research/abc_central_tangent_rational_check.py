"""Check rational tangent identities, both denominator parities and Pell factors."""
from collections import Counter

from abc_middle_prime_census import octic, octic_derivative, prime_table


def verify_lift(c, p, counts):
    modulus = p*p
    delta = c*c-2
    y = c**4*pow(8*delta, -1, modulus) % modulus
    for b in (*range(1, 39), 8*delta):
        for shift in (0, 1):
            w = (b*y+modulus//2) % modulus-modulus//2 + shift*modulus
            if b == 8*delta:
                w = c**4  # Force the exceptional l=0 identity.
            k, remainder = divmod(2*w*w-b*b*(c*c-1), modulus)
            assert remainder == 0
            l, remainder = divmod(b*c**4-8*delta*w, modulus)
            assert remainder == 0
            t = b*l
            a, d = k*(t+8*k), t*t-32*k*k
            z = -2*l*w-4*k*delta
            assert z*z == 2*(a*c**4+d*(c*c-1))
            assert (2*a*c*c+d)**2-2*a*z*z == d*(d+4*a)
            assert d+4*a == t*(t+4*k)
            assert k == 0 or t not in (-8*k, -4*k)
            assert d != 0 or k == t == 0
            assert l != 0 or b == 8*delta
            if b % p:
                values = [(2*w*w+b*b)**2 + sign*8*w*b*(2*w*w-b*b) for sign in (-1, 1)]
                assert sum(value % modulus == 0 for value in values) == 1
            counts["cases"] += 1
            counts["zero l"] += l == 0


def run():
    counts = Counter()
    for p in prime_table(2500):
        if p % 32 not in (1, 31):
            continue
        for root in range(p):
            if octic(root) % p:
                continue
            c = root + p*(-(octic(root)//p)*pow(octic_derivative(root), -1, p) % p)
            if c % 2 == 0:
                c += p*p
            verify_lift(c, p, counts)
    print(dict(counts))


if __name__ == "__main__":
    run()
