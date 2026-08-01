#!/usr/bin/env python3
"""Phase 12D dual-computation, claude half (independent).

Report (8.1)-(8.3): with U_n = U_n(2,3), chi = (-2/p), and
L_p = U_{p-chi}/p mod p (numerator divisible by p), the claim is

  chi = +1:  L_p ≡  q_p(2)/6 + sum_{r=0}^{(p-3)/2} (-2)^r H_{2r+1}
  chi = -1:  L_p ≡ -q_p(2)/2 - sum_{r=1}^{(p-3)/2} (-2)^r/(2r(2r+1))

(mod p), H_m = sum_{a=1}^m 1/a in F_p, q_p(2) = (2^{p-1}-1)/p mod p.

Checks for all primes 5 <= p <= PMAX:
  (a) p | U_{p-chi} (rank divides p-chi);
  (b) the case formula matches L_p exactly;
  (c) spot: L_p = 0 iff p^2 | U_{p-chi} (Wieferich-depth bridge),
      verified against the direct mod-p^2 Lucas value; in particular
      L_{65519} = 0 (the known quadratic all-rank LW prime).
"""
import sympy as sp

PMAX = 20000

def lucas_U_mod(n, m):
    """U_n(2,3) mod m by matrix fast-doubling: U_{k+2} = 2U_{k+1} - 3U_k."""
    # (U_{k+1}, U_k) via [[2,-3],[1,0]]^k applied to (U_1, U_0) = (1, 0)
    def matmul(A, B):
        return ((A[0][0]*B[0][0] + A[0][1]*B[1][0]) % m,
                (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % m), \
               ((A[1][0]*B[0][0] + A[1][1]*B[1][0]) % m,
                (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % m)
    M = ((2, -3 % m), (1, 0))
    R = ((1, 0), (0, 1))
    e = n
    while e:
        if e & 1:
            R = matmul(R, M)
        M = matmul(M, M)
        e >>= 1
    # (U_{n+1}, U_n)^T = R (U_1, U_0)^T = (R[0][0], R[1][0])
    return R[1][0]

def check(p):
    chi = int(sp.jacobi_symbol(-2, p))
    n = p - chi
    p2 = p * p
    Un = lucas_U_mod(n, p2)
    assert Un % p == 0, (p, "rank")
    Lp = (Un // p) % p
    q2 = ((pow(2, p - 1, p2) - 1) // p) % p
    if chi == 1:
        # H_{2r+1} prefix sums with weight (-2)^r
        inv = [0] * (p)  # inverses on demand
        H = 0
        acc = 0
        w = 1
        m = 0
        for r in range((p - 3) // 2 + 1):
            # extend H_m to m = 2r+1
            while m < 2 * r + 1:
                m += 1
                H = (H + pow(m, -1, p)) % p
            acc = (acc + w * H) % p
            w = (w * (-2)) % p
        rhs = (q2 * pow(6, -1, p) + acc) % p
    else:
        acc = 0
        w = -2 % p
        for r in range(1, (p - 3) // 2 + 1):
            term = w * pow(2 * r * (2 * r + 1) % p, -1, p) % p
            acc = (acc + term) % p
            w = (w * (-2)) % p
        rhs = (-q2 * pow(2, -1, p) - acc) % p
    assert Lp == rhs % p, (p, chi, Lp, rhs % p, "formula")
    return Lp

def main():
    zero_hits = []
    cnt = 0
    for p in sp.primerange(5, PMAX + 1):
        if check(int(p)) == 0:
            zero_hits.append(int(p))
        cnt += 1
    print(f"primes 5..{PMAX}: {cnt} checked; (8.3) holds at every prime")
    print(f"L_p = 0 hits (all-rank Wieferich depth): {zero_hits}")
    # spot: the known quadratic LW prime
    Lp = check(65519)
    print(f"spot p=65519: formula holds; L_p = {Lp} (expected 0)")
    assert Lp == 0
    # census tower-compatible primes must be nonzero (v_p = 1)
    census = [7, 17, 31, 193, 2753, 10369, 127, 19841, 257, 6143, 189439,
              51199, 270337, 8191, 65537, 786431, 131071, 524287,
              2030591, 4087807, 2981887, 8814593, 7340033,
              16515073, 25221377, 29675263, 88613249]
    bad = [p for p in census if check(p) == 0]
    print(f"census primes: L_p nonzero for all 27 = {not bad}")

if __name__ == "__main__":
    main()
