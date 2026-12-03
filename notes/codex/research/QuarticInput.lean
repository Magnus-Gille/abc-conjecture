import Mathlib

/-! Concrete irreducibility and local admissibility for the quartic sieve input.
The large-prime theorem is a separate external result. -/
namespace ABCResearch.QuarticInput

open Polynomial
noncomputable section

/-- The quartic in the odd seed height. -/
def quarticHeight : ℤ[X] := X ^ 4 - C 8 * X ^ 2 + C 8

/-- The same quartic after the substitution `c = 2t + 1`. -/
def quarticSeed : ℤ[X] := quarticHeight.comp (C 2 * X + 1)

private def quartic3 : (ZMod 3)[X] := X ^ 4 + X ^ 2 + C 2

private theorem quartic3_degree : quartic3.natDegree = 4 := by
  unfold quartic3
  compute_degree <;> norm_num

private theorem quartic3_monic : quartic3.Monic := by
  unfold Monic
  rw [leadingCoeff, quartic3_degree]
  norm_num [quartic3, coeff_add, coeff_X_pow]

private theorem monic_quadratic_form (q : (ZMod 3)[X]) (hm : q.Monic) (hd : q.natDegree = 2) :
    q = X ^ 2 + C (q.coeff 1) * X + C (q.coeff 0) := by
  have h2 : q.coeff 2 = 1 := hd ▸ hm.coeff_natDegree
  ext n
  rcases n with _ | _ | _ | n
  · simp
  · simp
  · simp [h2]
  · rw [coeff_eq_zero_of_natDegree_lt (by omega : q.natDegree < n + 3)]
    simp [coeff_X_pow, coeff_add]

private theorem quartic3_irreducible : Irreducible quartic3 := by
  have hn1 : quartic3 ≠ 1 := fun h => by simpa [h] using quartic3_degree
  apply (quartic3_monic.irreducible_iff_lt_natDegree_lt hn1).mpr
  intro q hq hd hdiv
  have hd' : q.natDegree = 1 ∨ q.natDegree = 2 := by
    rw [quartic3_degree, Finset.mem_Ioc] at hd
    omega
  rcases hd' with hd1 | hd2
  · let a := q.coeff 0
    have he : q = X + C a := hq.eq_X_add_C hd1
    have hr : IsRoot q (-a) := by simp [IsRoot, he]
    have hp : IsRoot quartic3 (-a) := by
      obtain ⟨r, hrEq⟩ := hdiv
      change q.eval (-a) = 0 at hr
      simp only [IsRoot, hrEq, eval_mul, hr, zero_mul]
    have hbad : ∀ x : ZMod 3, x^4 + x^2 + 2 ≠ 0 := by decide
    exact hbad (-a) (by simpa [IsRoot, quartic3] using hp)
  · let a := q.coeff 1
    let b := q.coeff 0
    let u : ZMod 3 := -a^3 + 2*a*b - a
    let v : ZMod 3 := -a^2*b + b^2 - b + 2
    let rem : (ZMod 3)[X] := C u * X + C v
    have heq : quartic3 = (X ^ 2 - C a * X + C (a^2-b+1)) * q + rem := by
      rw [monic_quadratic_form q hq hd2]
      simp only [quartic3, rem, u, v, a, b, map_neg, map_sub, map_mul, map_add, map_pow]
      norm_num [map_ofNat]
      ring
    have hdvd : q ∣ rem := by
      have hh := dvd_sub hdiv (dvd_mul_left q (X ^ 2 - C a * X + C (a^2-b+1)))
      simpa only [heq, add_sub_cancel_left] using hh
    have hzero : rem = 0 := by
      by_contra hnz
      have hbad := natDegree_le_of_dvd hdvd hnz
      have hrem : rem.natDegree ≤ 1 := natDegree_linear_le
      omega
    have hu : u = 0 := by simpa [rem] using congrArg (fun f : (ZMod 3)[X] => f.coeff 1) hzero
    have hv : v = 0 := by simpa [rem] using congrArg (fun f : (ZMod 3)[X] => f.coeff 0) hzero
    have hbad : ∀ a b : ZMod 3, -a^3 + 2*a*b - a ≠ 0 ∨ -a^2*b + b^2-b+2 ≠ 0 := by decide
    exact (hbad a b).elim (fun h => h hu) (fun h => h hv)

private theorem height_degree : quarticHeight.natDegree = 4 := by
  unfold quarticHeight
  compute_degree <;> norm_num

private theorem height_monic : quarticHeight.Monic := by
  unfold Monic
  rw [leadingCoeff, height_degree]
  norm_num [quarticHeight, coeff_sub, coeff_add, coeff_X_pow, coeff_C_mul_X_pow]

private theorem height_irr : Irreducible (quarticHeight.map (Int.castRingHom ℚ)) := by
  apply (IsPrimitive.Int.irreducible_iff_irreducible_map_cast height_monic.isPrimitive).mp
  apply Monic.irreducible_of_irreducible_map (Int.castRingHom (ZMod 3)) quarticHeight height_monic
  convert quartic3_irreducible using 1
  change (quarticHeight.map (Int.castRingHom (ZMod 3))) = quartic3
  simp only [quarticHeight, quartic3, Polynomial.map_add, Polynomial.map_sub,
    Polynomial.map_mul, Polynomial.map_pow, map_X, Polynomial.map_C]
  have h8 : (Int.castRingHom (ZMod 3)) (8 : ℤ) = 2 := by decide
  have hneg : -(2 : ZMod 3) = 1 := by decide
  rw [h8, sub_eq_add_neg, ← neg_mul, ← map_neg, hneg, C_1, one_mul]

private def affine : ℚ[X] := C 2 * X + 1
private def inverseAffine : ℚ[X] := C (1/2) * (X - 1)

private def compAffine : ℚ[X] ≃+* ℚ[X] :=
  { compRingHom affine with
    invFun := fun p => p.comp inverseAffine
    left_inv := by
      intro p
      change (p.comp affine).comp inverseAffine = p
      have h : affine.comp inverseAffine = X := by
        simp [affine, inverseAffine, add_comp, mul_comp]
        have hprod : C (2 : ℚ) * C ((2 : ℚ)⁻¹) = 1 := by rw [← map_mul]; norm_num
        linear_combination (X - 1) * hprod
      rw [comp_assoc, h, comp_X]
    right_inv := by
      intro p
      change (p.comp inverseAffine).comp affine = p
      have h : inverseAffine.comp affine = X := by
        simp [affine, inverseAffine, mul_comp, sub_comp]
        have hprod : C ((2 : ℚ)⁻¹) * C 2 = 1 := by rw [← map_mul]; norm_num
        rw [← mul_assoc, hprod, one_mul]
      rw [comp_assoc, h, comp_X] }

/-- Exact unreduced arguments for the published quartic theorem. -/
theorem quarticSeed_inputs : Irreducible (quarticSeed.map (Int.castRingHom ℚ)) ∧
    quarticSeed.natDegree = 4 ∧ quarticSeed.eval 0 = 1 ∧ quarticSeed.IsPrimitive ∧
    0 < quarticSeed.leadingCoeff := by
  have hpoly : quarticSeed = C 16 * X^4 + C 32 * X^3 - C 8 * X^2 - C 24 * X + 1 := by
    simp [quarticSeed, quarticHeight, add_comp, sub_comp, pow_comp, mul_comp]
    ring
  have hdegree : quarticSeed.natDegree = 4 := by
    rw [hpoly]
    compute_degree <;> norm_num
  have heval : quarticSeed.eval 0 = 1 := by rw [hpoly]; simp
  refine ⟨?_, hdegree, heval, ?_, ?_⟩
  · have hcomp : quarticSeed.map (Int.castRingHom ℚ) = compAffine (quarticHeight.map (Int.castRingHom ℚ)) := by
      change (quarticHeight.comp _).map _ = (quarticHeight.map _).comp affine
      rw [map_comp]
      simp only [affine, Polynomial.map_add, Polynomial.map_mul, map_X,
        Polynomial.map_one, Polynomial.map_ofNat, C_ofNat]
    rw [hcomp]
    exact (MulEquiv.irreducible_iff compAffine).mpr height_irr
  · intro r hr
    have h := (C_dvd_iff_dvd_coeff _ _).mp hr 0
    rw [coeff_zero_eq_eval_zero, heval] at h
    exact isUnit_of_dvd_one h
  · rw [leadingCoeff, hdegree, hpoly]
    norm_num [coeff_sub, coeff_add, coeff_X, coeff_X_pow, coeff_C_mul_X_pow, coeff_one]

/-- The universal prime-square obstruction is excluded by the value at zero. -/
theorem quarticSeed_no_fixed_square (p : ℕ) (hp : p.Prime) :
    ¬∀ n : ℕ, (p : ℤ) ^ 2 ∣ quarticSeed.eval (n : ℤ) := by
  intro h
  have hdiv := h 0
  rw [Nat.cast_zero, quarticSeed_inputs.2.2.1] at hdiv
  have hn : p ^ 2 ∣ 1 := by exact_mod_cast hdiv
  have hb : p ^ 2 ≤ 1 := Nat.le_of_dvd Nat.one_pos hn
  nlinarith [hp.two_le, sq_nonneg (p - 2 : ℤ)]

#print axioms quarticSeed_inputs
#print axioms quarticSeed_no_fixed_square
end
end ABCResearch.QuarticInput
