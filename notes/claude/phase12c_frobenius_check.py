#!/usr/bin/env python3
"""Phase 12C regression: Frobenius quotient (7.1)-(7.4), claude.

Pair-ring arithmetic in (Z/p^a)[s]/(s^2+2). Checks C5 items (i)-(viii)
of notes/claude/phase12c-frobenius-quotient.md for all primes
5 <= p <= PMAX plus spot rows (known all-rank LW primes; census primes).
"""
import random
import sympy as sp

PMAX = 20000
random.seed(12)  # deterministic

def qmul(x, y, m):
    (a, b), (c, d) = x, y
    return ((a * c - 2 * b * d) % m, (a * d + b * c) % m)

def qpow(x, e, m):
    r = (1, 0)
    while e:
        if e & 1:
            r = qmul(r, x, m)
        x = qmul(x, x, m)
        e >>= 1
    return r

def qconj(x, m):
    return (x[0] % m, (-x[1]) % m)

def qinv(x, m):
    # inverse via norm: (a+bs)^-1 = (a-bs)/(a^2+2b^2)
    a, b = x
    n = (a * a + 2 * b * b) % m
    ninv = pow(n, -1, m)
    return ((a * ninv) % m, (-b * ninv) % m)

def sigma(x, chi, m):
    return x if chi == 1 else qconj(x, m)

def F(z, p, chi):
    """F_p(z) in O/p, from z given mod p^2."""
    p2 = p * p
    zp = qpow(z, p, p2)
    sz = sigma(z, chi, p2)
    num = ((zp[0] - sz[0]) % p2, (zp[1] - sz[1]) % p2)
    assert num[0] % p == 0 and num[1] % p == 0, "well-definedness fail"
    mvec = ((num[0] // p) % p, (num[1] // p) % p)
    return qmul(mvec, qinv(sigma(z, chi, p), p), p)

def qp_fermat(a, p):
    return ((pow(a, p - 1, p * p) - 1) // p) % p

LAM = (1, 1)
MU = (1, -1)

def checks(p):
    chi = int(sp.jacobi_symbol(-2, p))
    p2 = p * p
    lam = (1 % p2, 1 % p2)
    mu = (1 % p2, (p2 - 1))
    # (i) well-definedness for sample units (asserted inside F)
    Fl = F(lam, p, chi)
    Fm = F(mu, p, chi)
    F52 = F((5 % p2, 2 % p2), p, chi) if p not in (3, 11) else None  # N=33
    # (i-b) localized value: F_p(w) = F_p(lambda) - F_p(mu)   (C1.3)
    inv3_ = pow(3, -1, p2)
    wrep = ((-inv3_) % p2, (2 * inv3_) % p2)
    Fw = F(wrep, p, chi)
    assert Fw == ((Fl[0] - Fm[0]) % p, (Fl[1] - Fm[1]) % p), (p, "C1.3")
    # (i-c) 1-unit dependence (C0.2): F((1+pt)z) = F(z) - sigma(t)
    for _ in range(2):
        t = (random.randrange(p), random.randrange(p))
        z = (random.randrange(p2), random.randrange(p2))
        if (z[0] * z[0] + 2 * z[1] * z[1]) % p == 0:
            continue
        u = ((1 + p * t[0]) % p2, (p * t[1]) % p2)
        lhs = F(qmul(u, z, p2), p, chi)
        st = sigma((t[0] % p, t[1] % p), chi, p)
        Fz = F(z, p, chi)
        assert lhs == ((Fz[0] - st[0]) % p, (Fz[1] - st[1]) % p), (p, "C0.2")
    # (ii) additivity on random unit pairs
    for _ in range(3):
        x = (random.randrange(p2), random.randrange(p2))
        y = (random.randrange(p2), random.randrange(p2))
        if (x[0]**2 + 2*x[1]**2) % p == 0 or (y[0]**2 + 2*y[1]**2) % p == 0:
            continue
        lhs = F(qmul(x, y, p2), p, chi)
        rhs = qmul(( (F(x,p,chi)[0]+F(y,p,chi)[0])%p, (F(x,p,chi)[1]+F(y,p,chi)[1])%p ), (1,0), p)
        assert lhs == rhs, (p, "additivity")
    # (iii) rational values = Fermat quotients
    for a in (2, 3, 5):
        if a % p == 0:
            continue
        Fa = F((a % p2, 0), p, chi)
        assert Fa == (qp_fermat(a, p), 0), (p, a, "fermat")
    # (iv) F(lam)+F(mu) = q_p(3)
    ssum = ((Fl[0] + Fm[0]) % p, (Fl[1] + Fm[1]) % p)
    assert ssum == (qp_fermat(3, p), 0), (p, "sum")
    # (v) F(mu) = conj F(lam)
    assert Fm == qconj(Fl, p), (p, "conj")
    # (vi) (7.3) equivalence both ways vs direct w^{p-chi} mod p^2
    inv3 = pow(3, -1, p2)
    w = ((-inv3) % p2, (2 * inv3) % p2)
    wchk = qpow(w, p - chi, p2)
    wief = wchk == (1, 0)
    quotient_equal = Fl == Fm
    assert wief == quotient_equal, (p, "(7.3)")
    # (vii) trace-free criterion: B-component of F(lam)
    assert (Fl[1] % p == 0) == wief, (p, "(7.4) B")
    # (viii) A = q_p(3)/2 always
    inv2 = pow(2, -1, p)
    assert Fl[0] % p == (qp_fermat(3, p) * inv2) % p, (p, "(7.4) A")
    return wief

def depth_transfer(p, j):
    """(ix)/(C4.1): v_p(w^{p-chi} - 1) computed mod p^3, for a
    tower-compatible prime at level j. Returns the depth (capped 2)."""
    chi = int(sp.jacobi_symbol(-2, p))
    p3 = p ** 3
    inv3 = pow(3, -1, p3)
    w = ((-inv3) % p3, (2 * inv3) % p3)
    x = qpow(w, p - chi, p3)
    d = ((x[0] - 1) % p3, x[1] % p3)
    assert d[0] % p == 0 and d[1] % p == 0, (p, "C4.1 base")
    if d[0] % (p * p) == 0 and d[1] % (p * p) == 0:
        return 2  # >= 2
    return 1

def main():
    hits = []
    n = 0
    for p in sp.primerange(5, PMAX + 1):
        if checks(int(p)):
            hits.append(int(p))
        n += 1
    print(f"primes checked 5..{PMAX}: {n}; all (7.1)-(7.4) invariants hold")
    print(f"w-Wieferich hits (all ranks) below {PMAX}: {hits}")
    # spot rows: known all-rank LW primes for the three canonical pairs
    for p in (47, 53, 65519, 31220573):
        wief = checks(p)
        print(f"spot p={p}: invariants hold; w-Wieferich={wief}")
    # census primes (all should be non-Wieferich: v_p = 1)
    census = [(7,0), (17,1), (31,2), (193,2), (2753,3), (10369,3),
              (127,4), (19841,4), (257,5), (6143,6), (189439,7),
              (51199,8), (270337,9), (8191,10), (65537,13), (786431,13),
              (131071,14), (524287,16), (2030591,6), (4087807,10),
              (2981887,12), (8814593,12), (7340033,17),
              (16515073,14), (25221377,5), (29675263,5), (88613249,4)]
    bad = [p for (p, j) in census if checks(p)]
    print(f"census primes re-tested through (7.3): non-Wieferich for all "
          f"{len(census)} = {not bad}")
    # (ix) exact depth transfer C4.1 at every census row: depth 1 = v_p
    depths = [depth_transfer(p, j) for (p, j) in census]
    print(f"(C4.1) depth transfer: all census depths = 1: "
          f"{all(d == 1 for d in depths)}")
    # and the one known positive: 65519 has depth >= 2 (all-rank; not
    # tower-compatible, so C4.1 does not apply to it — direct check of
    # the Wieferich depth only)
    print(f"65519 Wieferich depth >= 2: {depth_transfer(65519, -1) == 2}")

if __name__ == "__main__":
    main()
