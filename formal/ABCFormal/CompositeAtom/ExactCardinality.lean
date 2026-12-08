/-
The split finite-field exact-cardinality clause behind Lemma 9 of the
companion note.

This file counts Cayley seed ratios coming from primitive roots in the
base finite field. It proves the counting clause of the split branch of
display (6.5) in the companion note, mildly generalized from a prime field
to any finite field.

It does not identify the counted values as roots of the homogeneous atom,
handle the norm-one branch, prove simplicity or the sign clause (6.6), or
formalize Hensel lifting.
-/
import ABCFormal.CompositeAtom.Cayley

namespace ABCFormal

variable {K F : Type*} [Field K] [Field F]

/-- A divisor of the order of a finite field's unit group occurs as the
exact order of a unit. -/
theorem exists_units_orderOf_eq [Fintype F]
    {k : ℕ} (hk0 : 0 < k) (hdvd : k ∣ Fintype.card F - 1) :
    ∃ u : Fˣ, orderOf u = k := by
  classical
  have hdvd' : k ∣ Fintype.card Fˣ := by
    rw [Fintype.card_units]
    exact hdvd
  have hcard := IsCyclic.card_orderOf_eq_totient (α := Fˣ) hdvd'
  have hpos : 0 < ({u : Fˣ | orderOf u = k} : Finset Fˣ).card := by
    rw [hcard]
    exact Nat.totient_pos.mpr hk0
  obtain ⟨u, hu⟩ := Finset.card_pos.mp hpos
  exact ⟨u, by simpa using hu⟩

/-- Field-level primitive-root existence under the split divisibility
condition. -/
theorem exists_primitiveRoot_of_dvd [Fintype F]
    {k : ℕ} (hk0 : 0 < k) (hdvd : k ∣ Fintype.card F - 1) :
    ∃ ζ : F, IsPrimitiveRoot ζ k := by
  obtain ⟨u, hu⟩ := exists_units_orderOf_eq hk0 hdvd
  refine ⟨(u : F), ?_⟩
  rw [← hu]
  exact IsPrimitiveRoot.coe_units_iff.mpr (IsPrimitiveRoot.orderOf u)

/-- The exact-order domain has Euler-totient cardinality when the order
divides the finite field's multiplicative-group order. -/
theorem card_primitiveRoots_of_dvd [Fintype F]
    {k : ℕ} (hk0 : 0 < k) (hdvd : k ∣ Fintype.card F - 1) :
    (primitiveRoots k F).card = Nat.totient k := by
  obtain ⟨ζ, hζ⟩ := exists_primitiveRoot_of_dvd hk0 hdvd
  exact hζ.card_primitiveRoots

/-- An element of exact order at least three cannot be `-1`. -/
theorem primitiveRoot_ne_neg_one {ζ : K} {k : ℕ}
    (hk : 3 ≤ k) (hζ : IsPrimitiveRoot ζ k) : ζ ≠ -1 := by
  intro h
  subst ζ
  have h2 : (-1 : K) ^ 2 = 1 := neg_one_sq
  have hk2 := Nat.le_of_dvd (by norm_num) (hζ.dvd_of_pow_eq_one 2 h2)
  omega

/-- Inversion has no fixed point on the elements of exact order at least
three. -/
theorem primitiveRoot_ne_inv {ζ : K} {k : ℕ}
    (hk : 3 ≤ k) (hζ : IsPrimitiveRoot ζ k) : ζ ≠ ζ⁻¹ := by
  intro heq
  have hζ0 : ζ ≠ 0 := hζ.ne_zero (by omega)
  have h2 : ζ ^ 2 = 1 := by
    rw [sq]
    nth_rewrite 2 [heq]
    exact mul_inv_cancel₀ hζ0
  have hk2 := Nat.le_of_dvd (by norm_num) (hζ.dvd_of_pow_eq_one 2 h2)
  omega

/-- The exact-order finset is closed under inversion. -/
theorem inv_mem_primitiveRoots [Fintype F] {k : ℕ} (hk0 : 0 < k)
    {ζ : F} (hζ : ζ ∈ primitiveRoots k F) :
    ζ⁻¹ ∈ primitiveRoots k F := by
  rw [mem_primitiveRoots hk0] at hζ ⊢
  exact hζ.inv

/-- Every fiber of the Cayley seed-ratio map on primitive `k`-th roots is
exactly one inversion pair. -/
theorem cayleyRho_fiber_primitiveRoots [Fintype F] [DecidableEq F]
    [NeZero (2 : F)] {k : ℕ} (hk : 3 ≤ k)
    {ζ : F} (hζ : ζ ∈ primitiveRoots k F) :
    {a ∈ primitiveRoots k F | cayleyRho a = cayleyRho ζ} = {ζ, ζ⁻¹} := by
  have hk0 : 0 < k := by omega
  have hζprim := (mem_primitiveRoots hk0).mp hζ
  have hζ0 := hζprim.ne_zero (by omega)
  have hζneg := primitiveRoot_ne_neg_one hk hζprim
  ext a
  constructor
  · intro ha
    have ha' := Finset.mem_filter.mp ha
    have haprim := (mem_primitiveRoots hk0).mp ha'.1
    have ha0 := haprim.ne_zero (by omega)
    have haneg := primitiveRoot_ne_neg_one hk haprim
    have hfiber := (cayleyRho_eq_iff ha0 hζ0 haneg hζneg).mp ha'.2
    simpa only [Finset.mem_insert, Finset.mem_singleton] using hfiber
  · intro ha
    have ha' : a = ζ ∨ a = ζ⁻¹ := by
      simpa only [Finset.mem_insert, Finset.mem_singleton] using ha
    rcases ha' with rfl | rfl
    · exact Finset.mem_filter.mpr ⟨hζ, rfl⟩
    · exact Finset.mem_filter.mpr
        ⟨inv_mem_primitiveRoots hk0 hζ, cayleyRho_inv hζ0 hζneg⟩

/-- Every Cayley seed-ratio fiber on the exact-order domain has cardinality
two. -/
theorem card_cayleyRho_fiber_primitiveRoots [Fintype F] [DecidableEq F]
    [NeZero (2 : F)] {k : ℕ} (hk : 3 ≤ k)
    {ζ : F} (hζ : ζ ∈ primitiveRoots k F) :
    ({a ∈ primitiveRoots k F | cayleyRho a = cayleyRho ζ} : Finset F).card = 2 := by
  rw [cayleyRho_fiber_primitiveRoots hk hζ]
  exact Finset.card_pair (primitiveRoot_ne_inv hk
    ((mem_primitiveRoots (by omega)).mp hζ))

/-- Lossless split-case count: twice the number of distinct Cayley seed
ratios attached to exact-order-`k` elements is `φ(k)`. -/
theorem two_mul_card_cayleyRho_image_primitiveRoots [Fintype F]
    [DecidableEq F] [NeZero (2 : F)] {k : ℕ}
    (hk : 3 ≤ k) (hdvd : k ∣ Fintype.card F - 1) :
    2 * ((primitiveRoots k F).image cayleyRho).card = Nat.totient k := by
  have hk0 : 0 < k := by omega
  calc
    2 * ((primitiveRoots k F).image cayleyRho).card =
        ∑ ρ ∈ (primitiveRoots k F).image cayleyRho, 2 := by
          simp [mul_comm]
    _ = ∑ ρ ∈ (primitiveRoots k F).image cayleyRho,
          ({ζ ∈ primitiveRoots k F | cayleyRho ζ = ρ} : Finset F).card := by
          apply Finset.sum_congr rfl
          intro ρ hρ
          obtain ⟨ζ, hζ, rfl⟩ := Finset.mem_image.mp hρ
          rw [card_cayleyRho_fiber_primitiveRoots hk hζ]
    _ = (primitiveRoots k F).card :=
      (Finset.card_eq_sum_card_image cayleyRho (primitiveRoots k F)).symm
    _ = Nat.totient k := card_primitiveRoots_of_dvd hk0 hdvd

/-- In odd characteristic, the Cayley seed ratios attached to primitive
`k`-th roots form exactly `φ(k) / 2` inversion pairs. -/
theorem card_cayleyRho_image_primitiveRoots [Fintype F] [DecidableEq F]
    [NeZero (2 : F)] {k : ℕ}
    (hk : 3 ≤ k) (hdvd : k ∣ Fintype.card F - 1) :
    ((primitiveRoots k F).image cayleyRho).card = Nat.totient k / 2 := by
  have h := two_mul_card_cayleyRho_image_primitiveRoots hk hdvd
  omega

end ABCFormal
