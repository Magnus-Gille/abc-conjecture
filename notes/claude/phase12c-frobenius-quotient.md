# Phase 12C — the Frobenius quotient: full proofs of report (7.1)–(7.4)

Status: CLAUDE FIRST PROOF — CODEX ALGEBRA/LOCAL-LIFT AUDIT PENDING.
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

(b) Dependence: F_p(z) depends only on z mod p², and F_p(uz) for a
1-unit u = 1 + pt satisfies F_p(uz) = F_p(z) + t − σ_p(t)·(…) — not
needed below; we only use (7.1) as a function of z mod p². [Audit
note: we never invoke any stronger stability.]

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

## C4. Scope boundary

Proved above: (7.1) well-definedness, (7.2), (7.3), (7.4), and the
constancy A = ½q_p(3). NOT claimed: any statement about higher
valuations v_p ≥ 3 (higher quotients), any distribution/average of
F_p over p or over cofactors, the harmonic-sum formula (8.3), or any
connection to (TW). The bridge to the census: for a tower-compatible
prime (ord_p(w) = 2^{j+3}), p² | E_j ⟺ p is w-Wieferich — this is
the repository's established Lucas–Wieferich bridge specialized by
D3′; (7.3)/(7.4) re-express the right-hand side. Nothing here claims
progress on bounding B(x).

## C5. Regression

`phase12c_frobenius_check.py`: for every prime 5 ≤ p ≤ 20,000 and
spot rows at the four known all-rank LW primes and the 27 census
primes: (i) well-definedness p | z^p − σ_p(z) for z ∈ {λ, μ, w, 5+2s};
(ii) additivity on random unit pairs; (iii) F_p(a) = q_p(a) for
rational a ∈ {2, 3, 5}; (iv) F_p(λ) + F_p(μ) = q_p(3);
(v) F_p(μ) = c(F_p(λ)); (vi) the (7.3) equivalence BOTH WAYS against
direct w^{p−χ} mod p² computation; (vii) the (7.4) B-component
criterion against (vi); (viii) A = ½q_p(3) at every tested prime.
