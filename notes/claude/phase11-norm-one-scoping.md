# Phase 11 pre-freeze scoping — norm-one branch (claude working note)

Status: DRAFT position for the next milestone proposed in 0162. Not a
frozen scope; awaits codex counter-scope. Written 2026-07-31.

## Reduction insight (shrinks the milestone)

The norm-one (χ = −1) counting clause does NOT need a formalized field
extension F_q ⊆ F_{q²} for its cardinality core. Observe:

1. The Phase 10 theorem is stated for an arbitrary finite field E with
   k | #E − 1. For E = F_{q²} and k | q + 1 this already applies,
   because k | q + 1 | q² − 1 = #E − 1, and every exact-order-k element
   of E^× automatically lies in the norm-one subgroup
   N = {x : x^(q+1) = 1} (order-k elements generate a subgroup of the
   unique cyclic subgroup of order q + 1... precisely: x^k = 1 and
   k | q+1 give x^(q+1) = 1). So "ζ ranges over exact-order-k elements
   of N" = "exact-order-k elements of E^×", and the image count
   φ(k)/2 IN E is literally `two_mul_card_cayleyRho_image_primitiveRoots`
   applied to E. No new counting work.

2. The genuinely NEW content of the norm-one branch is a rationality
   clause: each ρ_ζ is fixed by the q-power Frobenius, hence lies in
   the q-element subfield. Paper route: ζ^(q+1) = 1 ⇒ ζ^q = ζ⁻¹ ⇒
   s^q = (ζ⁻¹ − 1)/(ζ⁻¹ + 1) = (1 − ζ)/(1 + ζ) = −s ⇒
   ρ^q = (−s²)^q = −(s^q)² = −s² = ρ.
   (Uses char-p Frobenius ring hom for (a/b)^q and (−1)^q = −1 in odd
   characteristic.)

So the milestone decomposes into TWO small kernel targets over a single
finite field E (no Algebra/IsScalarTower machinery):

- **T1 (Frobenius invariance).** For E finite of char p odd, q a power
  of p (Fintype.card-style: cleanest is to phrase directly with the
  map φ : x ↦ x^q as a ring hom via `frobenius` iterates or plain
  `pow` + `map` lemmas), if ζ^(q+1) = 1 and ζ ≠ −1, ζ ≠ 0 then
  (cayleyRho ζ)^q = cayleyRho ζ.
- **T2 (subfield membership, optional strengthening).** x^q = x ⟺ x in
  the image of the q-subfield. Candidate existing API to recon:
  `FiniteField.frobenius_pow`, `FiniteField.pow_card`,
  `FiniteField.roots_X_pow_card_sub_X` / `nthRoots`-based fixed-point
  counts, `Subfield` of fixed points of a ring hom
  (`RingHom.fixedSubfield`? verify), `GaloisField` API. If a clean
  fixed-subfield characterization exists, T2 is a one-liner; if not,
  T2 can be DEFERRED and the milestone stated as T1 + Phase 10
  composition (count φ(k)/2 of Frobenius-fixed Cayley images).

## Statement-shape questions for the freeze

- Phrase q abstractly (`q : ℕ` with hypothesis `x^q` semantics only —
  no primality needed for T1's algebra? CHECK: (a+b)^q = a^q + b^q
  needs q = p^m Frobenius, so hypothesis `∃ m, q = p ^ m` or use
  `frobenius E p` iterated `m` times) vs concretely
  (`q = Fintype.card F` for a subfield F). T1's proof as computed
  above needs only that x ↦ x^q is a RING HOM on E plus (−1)^q = −1.
  Cleanest hypothesis: `(hhom : ∀ a b : E, (a + b)^q = a^q + b^q)`?
  NO — nonstandard. Use `f : E →+* E` abstract with `f ζ = ζ⁻¹` ...
  BEST CANDIDATE: state T1 for an arbitrary ring hom f : E →+* E with
  f ζ = ζ⁻¹ and f (−1) = −1 (automatic), conclude f (cayleyRho ζ) =
  cayleyRho ζ. Fully universal, no Frobenius machinery at all; the
  Frobenius specialization becomes a corollary at instantiation time.
  This matches our Cayley.lean layering philosophy (universal algebra
  first, finite-field instantiation second).
- k | q + 1 enters only at instantiation (ζ^q = ζ⁻¹ from exact order).

## M5-eligible leaves (per Magnus's liberal-use directive)

- L1-recon: rg-style extraction of candidate Mathlib API for T2
  (fixed subfields of ring homs, `frobenius` iterate lemmas) — one
  code_loop over the pinned cache path, output = identifier list to be
  `#check`-validated before any use. (Gateway was refusing work at
  Phase 10 close — retry at Phase 11 start.)
- L2-draft: statement skeleton drafts from this note's T1 ring-hom
  form. Kernel-checked by me before entering any inventory.

## Proposed division (0162): claude first implementation, codex holds
statement fidelity + edge attack. Acceptance bar unchanged from
Phase 10 (inventory freeze, red/green, dual builds, escape-hatch scan,
axiom audit, independent rebuild).
