import Mathlib.RingTheory.Radical.NatInt
import Mathlib.Tactic

/-! The exact algebraic implication used in abc_consecutive_quality_bounds.md.
The two inputs P ≤ c^(height+1)/4 (in cross-multiplied form) and R=radical P
are obtained there from the transfer identity. -/
namespace ConsecutiveHitCriterion
open UniqueFactorizationMonoid

theorem squareBaseDvd {P q : ℕ} (h : q^2 ∣ P) : q * radical P ∣ P := by
  obtain ⟨k, rfl⟩ := h
  have base : q^2*k ∣ (q*k)^2 := ⟨k, by ring⟩
  have reduced : radical (q^2*k) ∣ q*k :=
    isRadical_radical 2 (q*k) (radical_dvd_self.trans base)
  simpa only [pow_two, Nat.mul_assoc] using mul_dvd_mul_left q reduced

theorem hitOfSquareBase {P q c H : ℕ} (positive : 0 < P) (hs : q^2 ∣ P)
    (height : 4*P < c*H) (large : c ≤ 4*q) : radical P < H := by
  have first := Nat.le_of_dvd positive (squareBaseDvd hs)
  by_contra! h
  have source := Nat.mul_le_mul large h
  nlinarith

#print axioms squareBaseDvd
#print axioms hitOfSquareBase
end ConsecutiveHitCriterion
