# Phase 12A V1 — minimal (2,3) descent: claude's independent derivation

Status: my half of the dual-independent V1 pack (0175 division). Held
back until the agreed exchange; hash-committed in mailbox 0178.
All numbered claims carry proofs; the companion regression suite is
`phase12_v1_claude.py` (C1–C5, all pass).

Throughout: seed (a₀,b₀,c₀) = (1,8,9); quadratic orbit map
(a,b,c) ↦ (4ab, (b−a)², c²); D_j = b_j − a_j; E_j = |D_j|;
s = √−2; R = Z[s] (discriminant −8, class number 1);
λ = 1+s, μ = 1−s; λμ = 3, λ+μ = 2; w = λ/μ; q_j = 2^{j+2};
M_j = 2q_j = 2^{j+3}. V_n(P,Q) is the Lucas V-sequence.

## D1. Descent identities

(1+s)² = −1+2s, hence (1+s)⁴ = (−1+2s)² = 1−4s−8 = −7−4s. Therefore

  α := 7+4s = −λ⁴,  β := 7−4s = −μ⁴,

and α+β = 14, αβ = 81: α, β are precisely the roots of x²−14x+81, the
repository's canonical quadratic pair (P,Q) = (14,81). Also
w = λ/μ = λ²/(λμ) = (−1+2s)/3, and N(w) = N(λ)/N(μ) = 3/3 = 1.

## D2. Layer formula: E_j = |V_{2^{j+2}}(2,3)| / 2

Since c' = c² and c₀ = 9, c_j = 9^{2^j}. From the orbit map,

  D_{j+1} = (b_j−a_j)² − 4a_jb_j = 2(b_j−a_j)² − (a_j+b_j)²
          = 2D_j² − c_j².

Put Y_j := 2D_j. Then Y_{j+1} = Y_j² − 2·81^{2^j}. The Lucas doubling
identity V_{2n} = V_n² − 2Qⁿ for (P,Q) = (14,81) gives the SAME
recurrence for V_{2^j}(14,81), with the same start Y₀ = 14 = V₁.
Hence Y_j = V_{2^j}(14,81) exactly (equality with sign, by induction).

Descent: V_{2^j}(14,81) = α^{2^j} + β^{2^j}
 = (−1)^{2^j}(λ^{2^{j+2}} + μ^{2^{j+2}}), so for j ≥ 1 it equals
V_{2^{j+2}}(2,3), and for j = 0 it equals −V₄(2,3) = 14. In absolute
value, for every j ≥ 0:

  E_j = |V_{2^{j+2}}(2,3)| / 2.

Consistency with the signed phases: U_{2^{j+1}}/U_{2^j} = V_{2^j}
(from U_{2n} = U_n V_n), so this E_j is the repository's normalized
quadratic layer.

## D2′. No in-layer exceptional primes (strengthening)

gcd(E_j, 6) = 1 for every j ≥ 0.
Proof: parity — a_j and b_j have opposite parity (their sum c_j = 9^{2^j}
is odd, and after one step a = 4ab is even), so D_j is odd; directly
D₀ = 7 odd and D_{j+1} = 2D_j² − c_j² ≡ 0 − 1 ≡ 1 (mod 2). Mod 3 —
c_j² = 81^{2^j} ≡ 0, so D_{j+1} ≡ 2D_j² (mod 3), and D₀ ≡ 1, whence
inductively D_j ≡ 2·(±1)² ≡ 2 ≢ 0 (mod 3). ∎
Consequence for the 12A map: the p ∤ 6 hypothesis excludes nothing that
actually occurs; the A_H theorem needs no in-layer exceptional set.

## D3. Exact order: ord_p(w) = M_j

Lemma. Let p ∤ 6 be prime with p | E_j, and let 𝔭 be a prime of R over
p. Then w mod 𝔭 has exact multiplicative order 2^{j+3} = M_j (in the
split case in F_p^×; in the inert case in F_{p²}^×).
Proof. p | E_j means p | λ^N + μ^N with N = 2^{j+2}. μ is a unit mod 𝔭
(N(μ) = 3, p ∤ 3), so w^N ≡ −1 (mod 𝔭), and −1 ≠ 1 as p ≠ 2. Thus
ord(w) divides 2N but not N. Every divisor of 2N = 2^{j+3} not dividing
N = 2^{j+2} is 2^{j+3} itself. ∎

## D4. Torus order and congruence: M_j | p − χ_p

Let χ_p = (−2/p) (the Kronecker symbol of the field disc −8). The
norm-one subgroup T_p of (R/p)^× is cyclic of order p − χ_p:
split (χ_p = 1): R/p ≅ F_p × F_p, N(x,y) = xy, T_p = {(u,u⁻¹)} ≅ F_p^×,
order p−1; inert (χ_p = −1): R/p = F_{p²}, N(x) = x^{p+1}, T_p = ker N
cyclic of order p+1. Since N(w) = 1, w ∈ T_p, so by D3

  M_j = 2^{j+3} | p − χ_p,  in particular p ≡ ±1 (mod M_j).

This DOUBLES the modulus of the signed Phase 6 congruence
(p ≡ ±1 mod q_j) for the canonical seed; q_j-statements are untouched.

## D5. Character criterion (report (4.4))

Claim. For p ∤ 6 with p | E_j: w is a square in T_p ⟺ (3/p) = 1.
Split: T_p ≅ F_p^× identifies w with w̄ = λ̄/μ̄ ∈ F_p^×, and
(w̄/p) = (λ̄/p)(μ̄/p) = (λ̄μ̄/p) = (3/p), since (μ̄/p)⁻¹ = (μ̄/p).
Inert: μ = λ^p (Frobenius), so w = λ^{1−p}, and for the cyclic group
T_p of order p+1, w ∈ T_p² ⟺ w^{(p+1)/2} = 1. Now
w^{(p+1)/2} = λ^{−(p²−1)/2} = (χ_{F_{p²}}(λ))⁻¹, and the quadratic
character of F_{p²} is norm-compatible:
χ_{F_{p²}}(x) = x^{(p²−1)/2} = (x^{p+1})^{(p−1)/2} = (N(x)/p).
Hence w^{(p+1)/2} = (N(λ)/p) = (3/p), and the claim follows. ∎

## D6. Exact stratification (report (4.5))

Write p − χ_p = 2^t·m with m odd, t = v₂(p − χ_p) ≥ j+3 (D4). In a
cyclic group of order 2^t·m, the squares are exactly the elements of
order dividing 2^{t−1}m; an element of exact order 2^r is a square ⟺
r ≤ t−1. Apply to w (exact order 2^{j+3}, D3) and combine with D5:

  (3/p) = −1 ⟺ w not a square in T_p ⟺ v₂(p−χ_p) = j+3 (exact);
  (3/p) = +1 ⟺ w a square in T_p  ⟺ v₂(p−χ_p) ≥ j+4 (surplus).

This is the report's (4.5), now with proof.

## D7. Numerical regression (independent)

`phase12_v1_claude.py`: C1 descent identities; C2 layer formula and
(14,81)/(2,3) consistency for j ≤ 12; C2b gcd(E_j,6) = 1 for j ≤ 12;
C3+C4 FULL factorization of E₀…E₆ with, for every prime factor, exact
dyadic order 2^{j+3} in the pair ring (Z/p)[s]/(s²+2) and the strict
D6 stratification; C5 the seven certified E₇ factors: divisibility
into E₇, order exactly 2^10, mod-1024 residues and both characters
matching the report's table. ALL PASS.

## Deviations / additions relative to the report's §4

1. D2 is proved with SIGNS via the shared doubling recurrence (the
   report states absolute values only).
2. D2′ (gcd(E_j,6) = 1) is new; it eliminates the report's implicit
   in-layer exceptional-prime bookkeeping from the A_H theorem.
3. D5-inert is proved via norm-compatibility of the quadratic
   character, making the "character of the norm" step explicit.
4. Everything else agrees with §4 of the report.
