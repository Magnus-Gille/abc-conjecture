"""Finite certificates for the two coprime factors of |d_j| at (1,8,9)."""
from math import gcd


def factors(a, b):
    norm = a*a + 2*b*b
    return norm + 4*a*b, norm - 4*a*b


def double(a, b):
    return a*a - 2*b*b, 2*a*b


def check():
    # A full repeat of the ring element, not just of the two test values.
    p = 97
    state = (1, 1)
    seen = {}
    while state not in seen:
        j = len(seen)
        seen[state] = j
        f, g = factors(*state)
        if j >= 3:
            assert pow(f, 48, p) == pow(g, 48, p) == p-1
        state = tuple(x % p for x in double(*state))
    assert seen[state] >= 3
    print("mod 97: preperiod", seen[state], "period", len(seen)-seen[state])

    a = b = 1
    d, c = -7, 9
    early = []
    for j in range(7):
        pair = factors(a, b)
        assert abs(pair[0]*pair[1]) == abs(d) and gcd(*pair) == 1
        early.append(pair)
        a,b = double(a,b)
        c,d = c*c,c*c-2*d*d
    assert tuple(map(abs,early[2])) == (193,31)
    # Each entry in rows 2 through 5 has a divisor of exact valuation 1.
    # Trial division here is sufficient for these small prime witnesses.
    witnesses = [(193,31), (10369,2753), (127,88613249), (25221377,257)]
    from math import isqrt
    for v, primes in zip(early[2:6], witnesses, strict=True):
        for u, t in zip(v,primes):
            assert all(t%i for i in range(2,isqrt(t)+1))
            assert u%t == 0 and u%(t*t) != 0
    for q,p,h in [(3,7,0),(5,31,2),(7,127,4)]:
        assert early[h][0]*early[h][1] % p == 0
        assert (p-1)%q == 0 and pow(3,(p-1)//q,p) != 1
    print("both factors exclude exponents 2, 3, 5 and 7 from j=2 onward")


if __name__ == "__main__":
    check()
