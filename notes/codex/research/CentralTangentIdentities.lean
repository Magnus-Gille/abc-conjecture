import Mathlib.Tactic.Ring

/-! Ring identities for the integer norm and the two labelled companion sieves. -/
namespace ABCCentral

variable {R : Type*} [CommRing R]

theorem tangent_square (c b w p k l : R)
    (hk : 2 * w^2 = b^2 * (c^2 - 1) + k * p)
    (hl : b * c^4 = 8 * (c^2 - 2) * w + l * p) :
    (-2 * l * w - 4 * k * (c^2 - 2))^2 =
      2 * (k * (b*l + 8*k) * c^4 + ((b*l)^2 - 32*k^2) * (c^2 - 1)) := by
  calc
    _ = 2*l^2*(2*w^2) + 16*l*k*(c^2-2)*w + 16*k^2*(c^2-2)^2 := by ring
    _ = 2*(b*l)^2*(c^2-1) + 2*k*l*(8*(c^2-2)*w+l*p) + 16*k^2*(c^2-2)^2 := by
      rw [hk]
      ring
    _ = _ := by
      rw [← hl]
      ring

theorem tangent_norm (c A B z : R)
    (hz : z^2 = 2 * (A*c^4 + B*c^2 - B)) :
    (2*A*c^2+B)^2 - 2*A*z^2 = B*(B+4*A) := by
  rw [hz]
  ring

theorem tangent_discriminant (k t : R) :
    (t^2 - 32*k^2) + 4*(k*(t+8*k)) = t*(t+4*k) := by ring

theorem companion_five (c y : R) :
    (c*y-2*c^2+2)^2 = 3*c^4-4*c^2+4 +
       c*(c^3-4*c^2*y+c*y^2-4*c+4*y) := by ring

theorem companion_seven (c y : R) :
    (c*y+2*c^2-4)^2 = 3*c^4-8*c^2+16 +
       c*(c^3+4*c^2*y+c*y^2-8*c-8*y) := by ring

theorem degenerate_four (k c : R) :
    2*(k*(-4*k+8*k)*c^4 + ((-4*k)^2-32*k^2)*(c^2-1))
      = 8*k^2*(c^2-2)^2 := by ring

theorem degenerate_eight (k c : R) :
    2*(k*(-8*k+8*k)*c^4 + ((-8*k)^2-32*k^2)*(c^2-1))
      = 64*k^2*(c^2-1) := by ring

end ABCCentral
