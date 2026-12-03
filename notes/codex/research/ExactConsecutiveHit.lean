import Mathlib.Tactic

namespace ExactConsecutiveHit

/-- Cross-multiplied integer criterion for a positive value on the radical side. -/
theorem hit_iff_large_excess {P R D c H : ℕ} (hP : P = D * R)
    (lower : (c - 1) * H < 4 * P) (upper : 4 * P < c * H)
    (separate : c ≠ 4 * D) : R < H ↔ c < 4 * D := by
  have product : 4 * P = (4 * D) * R := by rw [hP, Nat.mul_assoc]
  constructor
  · intro hit
    by_contra! h
    have bound : 4 * D ≤ c - 1 := by omega
    have impossible := calc
      4 * P = (4 * D) * R := product
      _ ≤ (c - 1) * H := Nat.mul_le_mul bound hit.le
    exact (not_le_of_gt lower) impossible
  · intro large
    by_contra! h
    have impossible := calc
      c * H ≤ (4 * D) * R := Nat.mul_le_mul large.le h
      _ = 4 * P := product.symm
    exact (not_le_of_gt upper) impossible

/-- Product of the three normalized layer polynomials and the base factor,
with the common factor `c` removed from `4 * P₄`. The input is `c²`. -/
def depthFourProduct (u : ℝ) : ℝ :=
  (u - 1) * (u - 2) * (u^2 - 8*u + 8) * (u^4 - 32*u^3 + 160*u^2 - 256*u + 128)

lemma product_lt_leading {u : ℝ} (hu : 2 ≤ u) : depthFourProduct u < u^8 := by
  have h : u^8 - depthFourProduct u =
      43*(u-2)^7 + 56*(u-2)^6 + 204*(u-2)^5 + 1040*(u-2)^4 +
      2064*(u-2)^3 + 2048*(u-2)^2 + 1088*(u-2) + 256 := by
    unfold depthFourProduct
    ring
  have hz : 0 ≤ u-2 := sub_nonneg.mpr hu
  apply sub_pos.mp
  rw [h]
  positivity

lemma product_gt_two_terms {u : ℝ} (hu : 1 ≤ u) : u^8 - 43*u^7 < depthFourProduct u := by
  have h : depthFourProduct u - (u^8 - 43*u^7) =
      546*(u-1)^6 + 132*(u-1)^5 + 2150*(u-1)^4 + 1176*(u-1)^3 +
      910*(u-1)^2 + 292*(u-1) + 42 := by
    unfold depthFourProduct
    ring
  have hz : 0 ≤ u-1 := sub_nonneg.mpr hu
  apply sub_pos.mp
  rw [h]
  positivity

/-- The depth-four product divided by `c^16` lies in an interval of length
one quarter immediately below `c/4`. -/
theorem depth_four_height_bracket {c : ℝ} (hc : 43 < c) :
    (c-1)*c^16 < c*depthFourProduct (c^2) ∧
      c*depthFourProduct (c^2) < c*c^16 := by
  have hpos : 0 < c := by linarith
  have hsq : 2 ≤ c^2 := by nlinarith [sq_nonneg (c-43)]
  have low := mul_lt_mul_of_pos_left (product_gt_two_terms (show 1 ≤ c^2 by linarith)) hpos
  have high := mul_lt_mul_of_pos_left (product_lt_leading hsq) hpos
  constructor
  · calc
      (c-1)*c^16 < c*((c^2)^8 - 43*(c^2)^7) := by
        have positive := mul_pos (sub_pos.mpr hc) (pow_pos hpos 15)
        nlinarith only [positive]
      _ < c*depthFourProduct (c^2) := low
  · have exponent : (c^2)^8 = c^16 := (pow_mul c 2 8).symm
    simpa only [exponent] using high

/-- The exact hit threshold with the depth-four polynomial and an explicit
height cutoff. The user of the lemma supplies the standard factor formula. -/
theorem depth_four_hit_iff {P R D c : ℕ} (hP : P = D*R)
    (hc : 43 < c) (hodd : c % 2 = 1)
    (hprod : 4*(P : ℝ) = (c : ℝ)*depthFourProduct ((c : ℝ)^2)) :
    R < c^16 ↔ c < 4*D := by
  have hc' : (43 : ℝ) < (c : ℝ) := by exact_mod_cast hc
  obtain ⟨hl,hh⟩ := depth_four_height_bracket hc'
  rw [← hprod] at hl hh
  have h1 : 1 ≤ c := by omega
  have lower : (c-1) * c^16 < 4*P := by exact_mod_cast hl
  have upper : 4*P < c*c^16 := by exact_mod_cast hh
  exact hit_iff_large_excess hP lower upper (by omega)

/-- The factor polynomial is exactly the quadratic/quartic/octic product
from the depth-four recurrence. -/
theorem product_identity (c : ℝ) :
    c*depthFourProduct (c^2) =
      (c^3-c)*(c^2-2)*((c^2-4)^2-8)*(2*((c^2-4)^2-8)^2-c^8) := by
  unfold depthFourProduct
  ring

#print axioms hit_iff_large_excess
#print axioms product_identity
#print axioms depth_four_height_bracket
#print axioms depth_four_hit_iff

end ExactConsecutiveHit
