# Phase 12C — the Frobenius quotient: full proofs of report (7.1)–(7.4)

Status: SUCCESSOR AFTER 0199 AUDIT (three repairs applied) — CODEX
RE-AUDIT/SIGNATURE PENDING.
Scope: exactly the report's §7 displays (7.1)–(7.4) for the minimal
pair, at first depth (mod p²). Higher-depth quotients, the harmonic
formula (§8 = 12D), and any analytic use are OUT of scope.

Throughout: K = Q(√−2), O = Z[√−2], s = √−2, λ = 1+s, μ = 1−s,
w = λ/μ, p a prime with p ∤ 6, χ_p = (−2/p), c = complex conjugation
(c(s) = −s). σ_p := id if χ_p = +1 (split), σ_p := c if χ_p = −1
(inert). All congruences are in O/p^aO via the pair ring
(Z/p^a)[s]/(s² + 2).

## C0. Setting and well-definedness of (7.1)

For a p-adic unit z ∈ O (i.e. p ∤ N(z)), define

  F_p(z) = (z^p − σ_p(z)) / (p · σ_p(z))  (mod p).      (7.1)

Two points make this well defined.

(a) p | z^p − σ_p(z). The reduction O/pO is F_p × F_p (split) or
F_{p²} (inert). Split: the p-power map is the identity on each F_p
factor (Fermat), and σ_p = id, so z^p ≡ z = σ_p(z) (mod p). Inert:
the p-power map is the Frobenius generator of Gal(F_{p²}/F_p), which
acts on the image of O by s ↦ s^p = (s²)^{(p−1)/2}·s = (−2)^{(p−1)/2}s
= χ_p·s = −s, i.e. exactly as c = σ_p. Hence z^p ≡ σ_p(z) (mod p) in
both cases, the quotient (z^p − σ_p(z))/p is an element of O/pO
determined by z mod p², and division by the unit σ_p(z) is legal.

(b) Dependence: F_p(z) depends only on z mod p². Precisely, for a
1-unit u = 1 + pt (t ∈ O):

  F_p(uz) = F_p(z) − σ_p(t)  (mod p).                   (C0.2)

Proof: u^p = (1+pt)^p ≡ 1 (mod p²) (every binomial term beyond the
0th carries p², since the C(p,1) term is p·pt), so (uz)^p ≡ z^p; and
σ_p(uz) = (1 + pσ_p(t))·σ_p(z). Hence

  F_p(uz) = (z^p − σ_p(z) − pσ_p(t)σ_p(z)) / (pσ_p(z)(1 + pσ_p(t)))
          ≡ F_p(z) − σ_p(t)  (mod p),

expanding the 1-unit inverse mod p. In particular F_p(uz) = F_p(z)
iff p | t: the value genuinely depends on z mod p², not merely mod p.
[0199 repair 1: the previous imprecise remark here is replaced by
this proved identity; it is exercised in the regression at every
tested prime.]

Equivalent 1-unit form used repeatedly:

  z^p = σ_p(z) · (1 + p·F_p(z))  (mod p²).              (C0.1)

## C1. Additivity (7.2)

Claim: F_p(xy) = F_p(x) + F_p(y) (mod p) for p-adic units x, y.

Proof. σ_p is a ring homomorphism, so by (C0.1)

  (xy)^p = x^p y^p
         = σ_p(x)(1 + pF_p(x)) · σ_p(y)(1 + pF_p(y))
         = σ_p(xy) · (1 + p(F_p(x) + F_p(y)))  (mod p²),

using (1+pa)(1+pb) ≡ 1 + p(a+b) (mod p²). Comparing with (C0.1) for
xy, and dividing by the unit σ_p(xy), gives the claim. ∎

Corollary (rational values). For a ∈ Z with p ∤ a: σ_p(a) = a, so
F_p(a) = (a^p − a)/(pa) = (a^{p−1} − 1)/p = q_p(a), the classical
Fermat quotient. In particular F_p(λ) + F_p(μ) = F_p(λμ) = F_p(3)
= q_p(3).                                                (C1.1)

## C1′. Ambient domain, inverses, and F_p(w) [0199 repair 2]

The natural domain of (7.1) is the localized unit group O_(p)^× =
{x/y : x, y ∈ O, p ∤ N(x)N(y)}. Every z ∈ O_(p)^× has a well-defined
image in (O/p²O)^×, and F_p (which by C0 depends only on that image)
therefore extends to O_(p)^×. Additivity C1 holds there verbatim (its
proof used only ring operations mod p²). Consequences:

  F_p(1) = (1 − 1)/(p·1) = 0,
  F_p(x⁻¹) = −F_p(x)          (additivity applied to x·x⁻¹ = 1),
  F_p(x/y) = F_p(x) − F_p(y).                            (C1.2)

In particular w = λ/μ ∈ O_(p)^× for p ∤ 6, F_p(w) is defined, and

  F_p(w) = F_p(λ) − F_p(μ).                              (C1.3)

C2 below can therefore be read either through (C1.3) directly or, as
written, through integral λ, μ only; both routes are now on record.

## C2. The uniform Wieferich bridge (7.3)

Claim: w^{p−χ_p} ≡ 1 + p·(F_p(λ) − F_p(μ)) (mod p²); consequently

  p is w-Wieferich (w^{p−χ_p} ≡ 1 mod p²)
      ⟺  F_p(λ) = F_p(μ) (mod p).                       (7.3)

Proof. First, σ_p(w) = w^{χ_p}: split, σ_p = id gives σ_p(w) = w =
w^{+1}; inert, σ_p = c gives σ_p(w) = c(λ)/c(μ) = μ/λ = w^{−1}. Hence

  w^{p−χ_p} = w^p / w^{χ_p} = w^p / σ_p(w).

Next, by (C0.1) applied to λ and μ (both are p-adic units since
N(λ) = N(μ) = 3 and p ∤ 3):

  w^p = λ^p/μ^p
      = [σ_p(λ)(1 + pF_p(λ))] / [σ_p(μ)(1 + pF_p(μ))]
      = σ_p(w) · (1 + p(F_p(λ) − F_p(μ)))  (mod p²),

using (1+pb)^{−1} ≡ 1 − pb (mod p²). Divide by σ_p(w):

  w^{p−χ_p} ≡ 1 + p(F_p(λ) − F_p(μ))  (mod p²).         (C2.1)

The right side is ≡ 1 (mod p²) iff p | (F_p(λ) − F_p(μ)), i.e. iff
F_p(λ) = F_p(μ) in O/pO. ∎

[Audit note: (C2.1) needs the two divisions by 1-units mod p² only;
no logarithm, no binomial series, no completion beyond O/p²O.]

## C3. The trace-free formulation (7.4)

Claim: F_p(μ) = c(F_p(λ)), where c acts on O/pO through its action
on O (split: componentwise swap under O/p ≅ F_p × F_p; inert: the
Frobenius of F_{p²}). Consequently, writing F_p(λ) = A + B·s with
A, B ∈ F_p (split case via either component; inert case in F_{p²}
with A, B ∈ F_p the coordinates in the basis {1, s}):

  p is w-Wieferich
   ⟺ F_p(λ) = F_p(μ) = ½·q_p(3)
   ⟺ B = 0, i.e. the s-component (trace-free part) of F_p(λ)
      vanishes.                                          (7.4)

Proof. μ = c(λ). The maps z ↦ z^p and σ_p commute with c on O/p²O
(c is a ring automorphism of O; on the reduction it induces the swap
resp. Frobenius, both commuting with the p-power map and with σ_p —
split: σ_p = id; inert: σ_p = c and c commutes with itself). Hence

  F_p(μ) = F_p(c(λ)) = (c(λ)^p − σ_p c(λ)) / (p σ_p c(λ))
         = c( (λ^p − σ_p λ)/(p σ_p λ) ) = c(F_p(λ)).

Write F_p(λ) = A + Bs (A, B ∈ F_p). Then F_p(μ) = A − Bs, so:
F_p(λ) = F_p(μ) ⟺ 2Bs = 0 ⟺ B = 0 (p odd, s a unit in O/p since
p ∤ 2). By (C1.1), A + Bs + A − Bs = 2A = q_p(3), so A = ½q_p(3)
always — independent of the Wieferich condition. Combining with (7.3)
gives both displayed equivalences. ∎

[Audit note: "s a unit in O/p" — N(s) = 2, p ∤ 2. In the split case
s maps to the two square roots of −2 in F_p, nonzero; the coordinate
statement A + Bs uses the F_p-basis {1, s} of O/pO in both cases,
which is a basis because {1, s} is a Z-basis of O and p is odd.]

## C4. The local-lift bridge, proved [0199 repair 3]

Theorem (exact depth transfer). Let p ∤ 6 be tower-compatible at
level j: ord_p(w) = M_j = 2^{j+3}, N_j = M_j/2. Then

  v_p(w^{p−χ_p} − 1) = v_p(E_j).                         (C4.1)

In particular p² | E_j ⟺ p is w-Wieferich, and the full equivalence
(not merely the forward implication of the repository's Proposition E)
holds; moreover the 12B census field v_p(E_j) is EXACTLY the depth of
the Wieferich congruence.

Proof. Write p − χ_p = M_j·k. Since M_j ≥ 8 and 0 < p − χ_p ≤ p + 1,
we get 0 < k ≤ (p+1)/8 < p, so p ∤ k, and p ∤ 2k (p odd). Put
a := w^{N_j}. By D3/(6), a ≡ −1 (mod 𝔭) for every prime 𝔭 of the
relevant residue ring over p, and

  w^{p−χ_p} = a^{2k}.

Work in one unramified local component (O_𝔭, v = v_𝔭). Two cases on
the parity of k (both allowed: k odd in the exact-dyadic stratum,
k even possible in the surplus stratum — parity is irrelevant here):

- k odd: a^{2k} − 1 = (a^k − 1)(a^k + 1). Since a ≡ −1, a^k ≡ −1, so
  v(a^k − 1) = v(−2) = 0, and by LTE for the odd prime p with
  p | a + 1, p ∤ k: v(a^k + 1) = v(a + 1) + v(k) = v(a + 1).
- k even: a^{2k} − 1 = ((a²)^k − 1) with p | a² − 1, p ∤ k, and LTE
  for p | a² − 1 gives v((a²)^k − 1) = v(a² − 1) + v(k) = v(a² − 1)
  = v(a + 1) + v(a − 1) = v(a + 1), using v(a − 1) = v(−2) = 0.

Either way v(a^{2k} − 1) = v(a + 1). Now

  a + 1 = w^{N_j} + 1 = (λ^{N_j} + μ^{N_j}) / μ^{N_j}
        = (±2E_j) / μ^{N_j}                              (by D2/(3)),

and 2μ^{N_j} is a p-unit (p ∤ 6), so v(a + 1) = v(E_j) = v_p(E_j)
(E_j is rational). In the split case the same computation holds at the
second component: conjugation maps a + 1 to a⁻¹ + 1 = (a + 1)/a with
a a unit, so both components carry the same valuation and (C4.1) is a
statement about the rational prime p, well-defined. Finally
w^{p−χ_p} − 1 = a^{2k} − 1 gives (C4.1). ∎

[Audit note: LTE is used in the classical form for odd p in an
unramified local field: p | x − 1, p ∤ n ⇒ v(xⁿ − 1) = v(x − 1),
applied with x = −a resp. x = a², n = k. No ramified case arises:
p ∤ 6 excludes the ramified prime 2 and keeps λ, μ p-units, so
everything is unramified over p.]

## C4′. Scope boundary

Proved above: (7.1) well-definedness with the exact 1-unit dependence
(C0.2), the localized domain and inverse rules (C1.2)–(C1.3), (7.2),
(7.3), (7.4), the constancy A = ½q_p(3), and the exact depth-transfer
bridge (C4.1) discharging the local-lift obligation in-note. NOT
claimed: any statement about higher Frobenius quotients as functions
(depth ≥ 3 structure), any distribution/average of F_p over p or over
cofactors, the harmonic-sum formula (8.3) (= 12D), or any connection
to (TW). Nothing here claims progress on bounding B(x).

## C5. Regression

`phase12c_frobenius_check.py`: for every prime 5 ≤ p ≤ 20,000 and
spot rows at the four known all-rank LW primes and the 27 census
primes: (i) well-definedness p | z^p − σ_p(z) for z ∈ {λ, μ, 5+2s},
and for the localized unit w via its mod-p² representative
[0199: w moved to the localized clause; F_p(w) is asserted, not just
sampled]; (i-b) the localized identity F_p(w) = F_p(λ) − F_p(μ)
(C1.3) at every prime; (i-c) the 1-unit dependence (C0.2)
F_p((1+pt)z) = F_p(z) − σ_p(t) on random (t, z) at every prime;
(ii) additivity on random unit pairs; (iii) F_p(a) = q_p(a) for
rational a ∈ {2, 3, 5}; (iv) F_p(λ) + F_p(μ) = q_p(3);
(v) F_p(μ) = c(F_p(λ)); (vi) the (7.3) equivalence BOTH WAYS against
direct w^{p−χ} mod p² computation; (vii) the (7.4) B-component
criterion against (vi); (viii) A = ½q_p(3) at every tested prime;
(ix) the depth-transfer (C4.1) at every in-range tower-compatible
prime: v_p(w^{p−χ} − 1) computed mod p³ equals the census/direct
layer valuation (all equal 1 in tested territory).
