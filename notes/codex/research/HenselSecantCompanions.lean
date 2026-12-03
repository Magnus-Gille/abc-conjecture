import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace SecantCompanion

variable {R : Type*} [CommRing R]

def h (x : R) : R := x^8 - 32*x^6 + 160*x^4 - 256*x^2 + 128

def d3 (x : R) : R := 4 - 3*x^2
def d5 (x : R) : R := 16 - 20*x^2 + 5*x^4
def d7 (x : R) : R := 64 - 112*x^2 + 56*x^4 - 7*x^6

def f3 (x y : R) : R := x^3 + (3*x^2-4)*y
def f5 (x y : R) : R := x^3 - 4*x^2*y + x*y^2 - 4*x + 4*y
def f7 (x y : R) : R := x^3 + 4*x^2*y + x*y^2 - 8*x - 8*y

theorem clear_three (x y : R) (hy : d3 x * y = x^3) :
    f3 x y = 0 := by
  calc
    f3 x y = x^3 - d3 x * y := by unfold f3 d3; ring
    _ = 0 := by rw [hy, sub_self]

theorem clear_five (x y : R) (hy : d5 x * y = x^5) :
    (d5 x)^2 * f5 x y = h x * (6*x^3 - 8*x) := by
  calc
    _ = (x^3 - 4*x)*(d5 x)^2 + (4-4*x^2)*(d5 x*y)*d5 x + x*(d5 x*y)^2 := by
      unfold f5
      ring
    _ = _ := by rw [hy]; unfold d5 h; ring

theorem clear_seven (x y : R) (hy : d7 x * y = x^7) :
    (d7 x)^2 * f7 x y = h x * (22*x^7 - 192*x^5 + 416*x^3 - 256*x) := by
  calc
    _ = (x^3 - 8*x)*(d7 x)^2 + (4*x^2-8)*(d7 x*y)*d7 x + x*(d7 x*y)^2 := by
      unfold f7
      ring
    _ = _ := by rw [hy]; unfold d7 h; ring

theorem clear_triple (x y z : R) (hy : d3 x * y = x^3) (hz : d5 x * z = x^5) :
    d3 x * d5 x * (z*(x+y)-4) = -2 * h x := by
  calc
    _ = (d5 x*z)*(x*d3 x + d3 x*y) - 4*d3 x*d5 x := by ring
    _ = _ := by rw [hy, hz]; unfold d3 d5 h; ring

theorem bezout_three (x : R) :
    -81*h x + (-27*x^6 + 828*x^4 - 3216*x^2 + 2624)*d3 x = 128 := by
  unfold h d3
  ring

theorem bezout_five (x : R) :
    (125*x^2-350)*h x + (-25*x^6+770*x^4-3080*x^2+2816)*d5 x = 256 := by
  unfold h d5
  ring

theorem bezout_seven (x : R) :
    (-1617*x^4+11172*x^2-13720)*h x + (-231*x^6+7140*x^4-29176*x^2+27456)*d7 x = 1024 := by
  unfold h d7
  ring

/-- Valid in rings with zero divisors, in particular modulo odd prime powers. -/
theorem companion_identities (x a b d : R) (hx : h x = 0) (h2 : IsUnit (2 : R))
    (ha : d3 x * a = x^3) (hb : d5 x * b = x^5) (hd : d7 x * d = x^7) :
    f3 x a = 0 ∧ f5 x b = 0 ∧ f7 x d = 0 ∧ b*(x+a) = 4 := by
  have num3 := bezout_three x
  have num5 := bezout_five x
  have num7 := bezout_seven x
  simp only [hx, mul_zero, zero_add] at num3 num5 num7
  have unit3 : IsUnit (d3 x) := by
    apply isUnit_of_mul_isUnit_right (x := -27*x^6 + 828*x^4 - 3216*x^2 + 2624)
    rw [num3]
    convert h2.pow 7 using 1
    norm_num
  have unit5 : IsUnit (d5 x) := by
    apply isUnit_of_mul_isUnit_right (x := -25*x^6 + 770*x^4 - 3080*x^2 + 2816)
    rw [num5]
    convert h2.pow 8 using 1
    norm_num
  have unit7 : IsUnit (d7 x) := by
    apply isUnit_of_mul_isUnit_right (x := -231*x^6 + 7140*x^4 - 29176*x^2 + 27456)
    rw [num7]
    convert h2.pow 10 using 1
    norm_num
  refine ⟨clear_three x a ha, ?_, ?_, ?_⟩
  · apply (unit5.pow 2).mul_left_cancel
    simpa [hx] using clear_five x b hb
  · apply (unit7.pow 2).mul_left_cancel
    simpa [hx] using clear_seven x d hd
  · apply sub_eq_zero.mp
    apply (unit3.mul unit5).mul_left_cancel
    simpa [hx] using clear_triple x a b ha hb

end SecantCompanion
