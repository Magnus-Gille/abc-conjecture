#!/usr/bin/env python3
"""Phase 12A V1 regression (claude, independent).

Checks, for the canonical quadratic orbit seed (1,8,9):
  (C1) descent identities alpha = -(1+s)^4, beta = -(1-s)^4, w = (-1+2s)/3
  (C2) layer formula E_j = |b_j - a_j| = |V_{2^{j+2}}(2,3)| / 2  (j <= JMAX)
       and consistency with E_j = |V_{2^j}(14,81)| / 2
  (C3) for every prime factor p (p not dividing 6) of every fully factored
       layer E_0..E_JSMALL: exact order of w in the quadratic ring mod p is
       2^{j+3}; hence 2^{j+3} | p - chi_p with chi_p = (-2/p)
  (C4) stratification: (3/p) = -1  =>  v2(p - chi_p) = j+3
                       (3/p) = +1  =>  v2(p - chi_p) >= j+4
  (C5) the seven certified E_7 factors: same checks + report table values
All computations use exact integers; quadratic ring arithmetic is done in
(Z/mZ)[s]/(s^2+2) by explicit pair arithmetic (no sympy dependence for the
ring part).
"""
import sympy as sp

JMAX = 12          # layer-formula check depth
JSMALL = 6         # full-factorization check depth (E_j grows doubly exp.)

# ---------- exact integer layers from the orbit ----------
def orbit_layers(jmax):
    a, b = 1, 8
    Ds = []
    for _ in range(jmax + 1):
        Ds.append(b - a)
        a, b = 4 * a * b, (b - a) ** 2
    return Ds  # D_j = b_j - a_j (signed)

def V(n, P, Q):
    """V_n(P,Q) by fast doubling on (V_k, V_{k+1})."""
    if n == 0:
        return 2
    # simple iteration is fine for the sizes used here
    v0, v1 = 2, P
    for _ in range(n):
        v0, v1 = v1, P * v1 - Q * v0
    return v0

def check_C1():
    s = sp.sqrt(-2)
    lam, mu = 1 + s, 1 - s
    assert sp.expand(-(lam ** 4)) == 7 + 4 * s
    assert sp.expand(-(mu ** 4)) == 7 - 4 * s
    assert sp.simplify(lam / mu - sp.Rational(-1, 3) - sp.Rational(2, 3) * s) == 0
    print("C1 descent identities: PASS")

def check_C2():
    Ds = orbit_layers(JMAX)
    for j, D in enumerate(Ds):
        v23 = V(2 ** (j + 2), 2, 3)
        v14 = V(2 ** j, 14, 81)
        assert 2 * abs(D) == abs(v23), f"C2 fail at j={j}"
        assert abs(v14) == abs(v23), f"C2 pair-consistency fail at j={j}"
        assert sp.gcd(abs(D), 6) == 1, f"C2b gcd(E_j,6) fail at j={j}"
    print(f"C2 layer formula + C2b gcd(E_j,6)=1, j<=%d: PASS" % JMAX)

# ---------- quadratic ring (Z/mZ)[s]/(s^2+2) ----------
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

def w_mod(m):
    """w = (-1+2s)/3 in the ring mod m (m coprime to 3)."""
    inv3 = pow(3, -1, m)
    return ((-1 * inv3) % m, (2 * inv3) % m)

def exact_dyadic_order(p):
    """Return r with ord(w mod p) = 2^r, or None if the order is not a
    2-power (checked via ord | p - chi and odd-part stripping)."""
    chi = int(sp.jacobi_symbol(-2, p))
    n = p - chi
    # strip odd part: if w^(2^t) != 1 for t = v2(n) then order has odd part
    t = 0
    m = n
    while m % 2 == 0:
        m //= 2
        t += 1
    x = qpow(w_mod(p), 2 ** t, p)
    if x != (1, 0):
        return None, chi
    # exact 2-power order
    r = 0
    x = w_mod(p)
    while x != (1, 0):
        x = qpow(w_mod(p), 2 ** (r + 1), p)
        r += 1
        if r > t + 1:
            raise RuntimeError("order search overflow")
    return r, chi

def check_layer_primes(j, Ej):
    ok = True
    for p, mult in sp.factorint(Ej).items():
        if p in (2, 3):
            continue
        r, chi = exact_dyadic_order(int(p))
        assert r == j + 3, f"order fail p={p} j={j}: r={r}"
        n = int(p) - chi
        v2 = 0
        while n % 2 == 0:
            n //= 2
            v2 += 1
        three = int(sp.jacobi_symbol(3, int(p)))
        if three == -1:
            assert v2 == j + 3, f"(4.5) exact fail p={p}"
        else:
            assert v2 >= j + 4, f"(4.5) surplus fail p={p}"
    return ok

def check_C3_C4():
    Ds = orbit_layers(JSMALL)
    for j, D in enumerate(Ds):
        E = abs(D)
        check_layer_primes(j, E)
    print(f"C3+C4 full factorizations j<=%d: PASS" % JSMALL)

E7_FACTORS = [189439, 750692351, 9825841153, 298196593663, 991245449894911,
              6726631000961507661177857,
              28434404151626641091139435909034910237447173121]

def check_C5():
    # certified level-7 factors (Phase 8 record)
    for p in E7_FACTORS:
        r, chi = exact_dyadic_order(p)
        assert r == 10, f"E7 order fail {p}: {r}"
        n = p - chi
        v2 = 0
        while n % 2 == 0:
            n //= 2
            v2 += 1
        three = int(sp.jacobi_symbol(3, p))
        assert (three == -1 and v2 == 10) or (three == 1 and v2 >= 11), p
    # product sanity: the seven primes with certified multiplicity-1 divide E_7
    D7 = orbit_layers(7)[7]
    E7 = abs(D7)
    for p in E7_FACTORS:
        assert E7 % p == 0, f"{p} does not divide E_7"
    print("C5 certified E_7 factors: PASS")

if __name__ == "__main__":
    check_C1(); check_C2(); check_C3_C4(); check_C5()
    print("ALL V1 CHECKS PASS")
