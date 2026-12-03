import Mathlib.Tactic.Ring

/-! Integer divisibility steps of the three-block central cofactor test.
The integer k represents the quotient in the defining congruence. -/
namespace CentralCofactorFlag

theorem first_block {p m r s t k : ℤ}
    (h : r + p*s + p^2*t = p^2*m*k) : p ∣ r := by
  refine ⟨p*m*k - s - p*t, ?_⟩
  calc
    r = (r + p*s + p^2*t) - p*s - p^2*t := by ring
    _ = _ := by rw [h]; ring

theorem second_block {p m s t k : ℤ} (hp : p ≠ 0)
    (h : p*s + p^2*t = p^2*m*k) : p ∣ s := by
  have hh : p*(s+p*t) = p*(p*m*k) := by
    calc
      _ = p*s + p^2*t := by ring
      _ = p^2*m*k := h
      _ = _ := by ring
  have hs : s+p*t = p*m*k := mul_left_cancel₀ hp hh
  refine ⟨m*k-t, ?_⟩
  calc
    s = (s+p*t)-p*t := by ring
    _ = _ := by rw [hs]; ring

theorem pure_last_block {p m t k : ℤ} (hp : p ≠ 0)
    (h : p^2*t = p^2*m*k) : m ∣ t := by
  refine ⟨k, ?_⟩
  apply mul_left_cancel₀ (pow_ne_zero 2 hp)
  calc
    p^2*t = p^2*m*k := h
    _ = p^2*(m*k) := by ring

end CentralCofactorFlag
