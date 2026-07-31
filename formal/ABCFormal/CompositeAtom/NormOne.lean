/-
The norm-one branch of the exact-cardinality clause behind Lemma 9 of
the companion note.

For a quadratic extension of finite fields `F ⊂ E` in odd
characteristic and `k ≥ 3` dividing `#F + 1`, this file proves the
counting clause of the norm-one branch of display (6.5): the Cayley
seed ratios of exact-order-`k` elements number exactly `φ(k)/2`, and
every one of them lies in the base field, i.e. in
`Set.range (algebraMap F E)`.  The structural connection to the paper's
norm-one subgroup is made explicit: norm one is equivalent to the
`(#F + 1)`-power equation, and the kernel of the units norm map has
exactly `#F + 1` elements.

It does not identify the counted values as roots of the homogeneous
atom, prove exhaustion by polynomial degree, prove simplicity or the
sign clause (6.6), formalize Hensel lifting or the CRT realization, and
it asserts no abc or Lucas-sequence consequence.  Only the bundled
theorem `normOne_counting_clause` may be cited as the norm-one counting
clause of display (6.5).
-/
import ABCFormal.CompositeAtom.ExactCardinality

namespace ABCFormal

variable {K : Type*} [Field K]

/-! ## Universal layer -/

/-- Export 1: any ring endomorphism sending `ζ` to `ζ⁻¹` fixes the
Cayley seed ratio of `ζ`. -/
theorem ringHom_fixes_cayleyRho {f : K →+* K} {ζ : K}
    (hζ0 : ζ ≠ 0) (hζneg : ζ ≠ -1) (hf : f ζ = ζ⁻¹) :
    f (cayleyRho ζ) = cayleyRho ζ := by
  have hcay : f (cayley ζ) = cayley ζ⁻¹ := by
    simp [cayley, map_div₀, map_sub, map_add, map_one, hf]
  calc
    f (cayleyRho ζ) = -(f (cayley ζ)) ^ 2 := by
      simp [cayleyRho]
    _ = -(cayley ζ⁻¹) ^ 2 := by rw [hcay]
    _ = -(-(cayley ζ)) ^ 2 := by rw [cayley_inv hζ0 hζneg]
    _ = cayleyRho ζ := by simp [cayleyRho]

/-- From `ζ^(q+1) = 1`, the `q`-power is inversion. -/
theorem pow_eq_inv_of_pow_succ_eq_one {ζ : K} {q : ℕ}
    (h : ζ ^ (q + 1) = 1) : ζ ^ q = ζ⁻¹ :=
  eq_inv_of_mul_eq_one_right (by rw [← pow_succ']; exact h)

/-- Exact order dividing `q + 1` gives the `(q+1)`-power equation. -/
theorem primitiveRoot_pow_eq_one_of_dvd {F : Type*} [Field F]
    {ζ : F} {k q : ℕ} (hζ : IsPrimitiveRoot ζ k) (hdvd : k ∣ q + 1) :
    ζ ^ (q + 1) = 1 :=
  (hζ.pow_eq_one_iff_dvd _).mpr hdvd

/-! ## Arithmetic bridges -/

/-- The square-minus-one factorization in `ℕ`. -/
theorem sq_sub_one_eq_mul {q : ℕ} (hq : 1 ≤ q) :
    q ^ 2 - 1 = (q + 1) * (q - 1) := by
  obtain ⟨n, rfl⟩ : ∃ n, q = n + 1 := ⟨q - 1, by omega⟩
  have e : n + 1 - 1 = n := by omega
  have h : (n + 1) ^ 2 = (n + 1 + 1) * n + 1 := by ring
  rw [e]
  omega

/-- `q + 1` divides `q² - 1`. -/
theorem add_one_dvd_sq_sub_one (q : ℕ) : (q + 1) ∣ q ^ 2 - 1 := by
  cases q with
  | zero => simp
  | succ n => exact ⟨n, by simpa using sq_sub_one_eq_mul (q := n + 1) (by omega)⟩

/-- Transfer of `k ∣ q + 1` to the split-count hypothesis over the
quadratic extension. -/
theorem dvd_cardE_sub_one {k q c : ℕ} (hc : c = q ^ 2)
    (hdvd : k ∣ q + 1) : k ∣ c - 1 := by
  subst hc
  exact hdvd.trans (add_one_dvd_sq_sub_one q)

/-- Exact quotient `(q² - 1)/(q - 1) = q + 1` for `q ≥ 2`. -/
theorem sq_sub_one_div_sub_one {q : ℕ} (hq : 2 ≤ q) :
    (q ^ 2 - 1) / (q - 1) = q + 1 := by
  rw [sq_sub_one_eq_mul (by omega)]
  exact Nat.mul_div_cancel _ (by omega)

/-! ## Quadratic-extension layer -/

/-- The card relation of a quadratic extension. -/
theorem card_eq_sq_of_finrank_two {F E : Type*} [Field F] [Field E]
    [Algebra F E] [Fintype F] [Fintype E]
    (h2 : Module.finrank F E = 2) :
    Fintype.card E = Fintype.card F ^ 2 := by
  rw [Module.card_eq_pow_finrank (K := F) (V := E), h2]

/-- Export 2 (C2): in a quadratic extension of finite fields, norm one
is exactly the `(#F + 1)`-power equation. -/
theorem norm_eq_one_iff_pow_card_add_one {F E : Type*} [Field F]
    [Field E] [Algebra F E] [Fintype F] [Fintype E]
    (h2 : Module.finrank F E = 2) (ζ : E) :
    Algebra.norm F ζ = 1 ↔ ζ ^ (Fintype.card F + 1) = 1 := by
  have hq : 2 ≤ Fintype.card F := Fintype.one_lt_card
  have hexp : (Nat.card E - 1) / (Nat.card F - 1) = Fintype.card F + 1 := by
    rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card,
      card_eq_sq_of_finrank_two h2]
    exact sq_sub_one_div_sub_one hq
  have hkey := FiniteField.algebraMap_norm_eq_pow (K := F) (K' := E) (x := ζ)
  rw [hexp] at hkey
  constructor
  · intro h
    rw [h, map_one] at hkey
    exact hkey.symm
  · intro h
    exact (algebraMap F E).injective (by rw [hkey, h, map_one])

/-- Export 3 (C3): the kernel of the units norm map — the paper's
norm-one subgroup — has exactly `#F + 1` elements. -/
theorem card_ker_unitsMap_norm {F E : Type*} [Field F] [Field E]
    [Algebra F E] [Fintype F] [Fintype E]
    (h2 : Module.finrank F E = 2) :
    Nat.card (Units.map (Algebra.norm F (S := E))).ker
      = Fintype.card F + 1 := by
  have hq : 2 ≤ Fintype.card F := Fintype.one_lt_card
  have hrange : (Units.map (Algebra.norm F (S := E))).range = ⊤ :=
    MonoidHom.range_eq_top.mpr (FiniteField.unitsMap_norm_surjective F E)
  have hindex : (Units.map (Algebra.norm F (S := E))).ker.index
      = Fintype.card F - 1 := by
    rw [Subgroup.index_ker, hrange, Subgroup.card_top, Nat.card_units,
      Nat.card_eq_fintype_card]
  have hE : Nat.card Eˣ
      = (Fintype.card F + 1) * (Fintype.card F - 1) := by
    rw [Nat.card_units, Nat.card_eq_fintype_card,
      card_eq_sq_of_finrank_two h2, sq_sub_one_eq_mul (by omega)]
  have hmul := Subgroup.card_mul_index
    (H := (Units.map (Algebra.norm F (S := E))).ker)
  rw [hindex, hE] at hmul
  exact Nat.eq_of_mul_eq_mul_right (by omega) hmul

/-- Export 6a (C4): pointwise base-field descent of the Cayley seed
ratio, from the `(#F + 1)`-power equation alone. -/
theorem cayleyRho_mem_range_algebraMap {F E : Type*} [Field F] [Field E]
    [Algebra F E] [Fintype F] [Fintype E]
    {ζ : E} (hζ0 : ζ ≠ 0) (hζneg : ζ ≠ -1)
    (hpow : ζ ^ (Fintype.card F + 1) = 1) :
    cayleyRho ζ ∈ Set.range (algebraMap F E) := by
  rw [IsGalois.mem_range_algebraMap_iff_fixed]
  intro f
  obtain ⟨n, rfl⟩ :=
    (FiniteField.bijective_frobeniusAlgEquivOfAlgebraic_pow F E).surjective f
  have hfrob : FiniteField.frobeniusAlgEquivOfAlgebraic F E (cayleyRho ζ)
      = cayleyRho ζ := by
    have hf : FiniteField.frobeniusAlgEquivOfAlgebraic F E ζ = ζ⁻¹ := by
      rw [FiniteField.coe_frobeniusAlgEquivOfAlgebraic]
      exact pow_eq_inv_of_pow_succ_eq_one hpow
    exact ringHom_fixes_cayleyRho
      (f := (FiniteField.frobeniusAlgEquivOfAlgebraic F E : E →+* E))
      hζ0 hζneg hf
  rw [AlgEquiv.coe_pow]
  exact Function.iterate_fixed hfrob n.1

/-! ## Norm-one counting exports -/

/-- Export 4 (11A): E-side doubled count under `k ∣ #F + 1`. -/
theorem two_mul_card_cayleyRho_image_of_dvd_card_add_one
    {F E : Type*} [Field F] [Field E] [Algebra F E]
    [Fintype F] [Fintype E] [DecidableEq E] [NeZero (2 : E)]
    (h2 : Module.finrank F E = 2) {k : ℕ}
    (hk : 3 ≤ k) (hdvd : k ∣ Fintype.card F + 1) :
    2 * ((primitiveRoots k E).image cayleyRho).card = Nat.totient k :=
  two_mul_card_cayleyRho_image_primitiveRoots hk
    (dvd_cardE_sub_one (card_eq_sq_of_finrank_two h2) hdvd)

/-- Export 5: the `/2` cardinality corollary of 11A. -/
theorem card_cayleyRho_image_of_dvd_card_add_one
    {F E : Type*} [Field F] [Field E] [Algebra F E]
    [Fintype F] [Fintype E] [DecidableEq E] [NeZero (2 : E)]
    (h2 : Module.finrank F E = 2) {k : ℕ}
    (hk : 3 ≤ k) (hdvd : k ∣ Fintype.card F + 1) :
    ((primitiveRoots k E).image cayleyRho).card = Nat.totient k / 2 :=
  card_cayleyRho_image_primitiveRoots hk
    (dvd_cardE_sub_one (card_eq_sq_of_finrank_two h2) hdvd)

/-- Export 6b (11B): every counted Cayley value descends to the base
field.  Strengthening found during implementation: the quadratic
hypothesis `finrank F E = 2` is NOT needed for descent — only the
divisibility `k ∣ #F + 1` enters.  Flagged to the fidelity reviewer per
the `w1_lifting` precedent. -/
theorem cayleyRho_image_subset_range_algebraMap
    {F E : Type*} [Field F] [Field E] [Algebra F E]
    [Fintype F] [Fintype E] [DecidableEq E] [NeZero (2 : E)]
    {k : ℕ} (hk : 3 ≤ k) (hdvd : k ∣ Fintype.card F + 1) :
    ∀ ρ ∈ (primitiveRoots k E).image cayleyRho,
      ρ ∈ Set.range (algebraMap F E) := by
  intro ρ hρ
  obtain ⟨ζ, hζ, rfl⟩ := Finset.mem_image.mp hρ
  have hζprim := (mem_primitiveRoots (by omega : 0 < k)).mp hζ
  exact cayleyRho_mem_range_algebraMap (hζprim.ne_zero (by omega))
    (primitiveRoot_ne_neg_one hk hζprim)
    (primitiveRoot_pow_eq_one_of_dvd hζprim hdvd)

/-- Export 7: the bundled norm-one counting clause of companion display
(6.5) — the exact `φ(k) / 2` cardinality together with base-field
membership of every counted value.  Only this theorem carries the
(6.5) norm-one label; the lossless doubled identity remains available
separately as `two_mul_card_cayleyRho_image_of_dvd_card_add_one`. -/
theorem normOne_counting_clause
    {F E : Type*} [Field F] [Field E] [Algebra F E]
    [Fintype F] [Fintype E] [DecidableEq E] [NeZero (2 : E)]
    (h2 : Module.finrank F E = 2) {k : ℕ}
    (hk : 3 ≤ k) (hdvd : k ∣ Fintype.card F + 1) :
    ((primitiveRoots k E).image cayleyRho).card = Nat.totient k / 2 ∧
    ∀ ρ ∈ (primitiveRoots k E).image cayleyRho,
      ρ ∈ Set.range (algebraMap F E) :=
  ⟨card_cayleyRho_image_of_dvd_card_add_one h2 hk hdvd,
   cayleyRho_image_subset_range_algebraMap hk hdvd⟩

end ABCFormal
