import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace OcticTraceFingerprint

variable {R : Type*} [CommRing R]

def b2 (x : R) := x^2 - 2
def b3 (x : R) := x^3 - 3*x
def b4 (x : R) := x^4 - 4*x^2 + 2
def b5 (x : R) := x^5 - 5*x^3 + 5*x
def b6 (x : R) := x^6 - 6*x^4 + 9*x^2 - 2
def b7 (x : R) := x^7 - 7*x^5 + 14*x^3 - 7*x
def psi (x : R) := x^8 - 8*x^6 + 20*x^4 - 16*x^2 + 2

def kernel (x y : R) :=
  2 + x*y + b2 x*b2 y + b3 x*b3 y + b4 x*b4 y + b5 x*b5 y +
        b6 x*b6 y + b7 x*b7 y

/-- Christoffel–Darboux identity for the eight trace polynomials. -/
theorem christoffel (x y : R) :
    (x-y)*kernel x y = psi x*b7 y - b7 x*psi y := by
  unfold kernel psi b2 b3 b4 b5 b6 b7
  ring

theorem diagonal_identity (x : R) :
    kernel x x = 16 + psi x*(x^6-5*x^4+6*x^2-1) := by
  unfold kernel psi b2 b3 b4 b5 b6 b7
  ring

theorem diagonal (x : R) (hx : psi x = 0) : kernel x x = 16 := by
  rw [diagonal_identity, hx, zero_mul, add_zero]

theorem off_diagonal {K : Type*} [Field K] (x y : K)
    (hx : psi x = 0) (hy : psi y = 0) (hxy : x ≠ y) : kernel x y = 0 := by
  have h := christoffel x y
  rw [hx, hy, zero_mul, mul_zero, sub_zero] at h
  exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hxy)

/-- The order-eight Galois generator acts on the seven nonconstant trace
coordinates by a signed permutation at every root, in arbitrary characteristic. -/
theorem signed_permutation (x : R) (hx : psi x = 0) :
    b2 (b3 x) = b6 x ∧ b3 (b3 x) = -b7 x ∧ b4 (b3 x) = -b4 x ∧
    b5 (b3 x) = -x ∧ b6 (b3 x) = -b2 x ∧ b7 (b3 x) = -b5 x ∧
    psi (b3 x) = 0 := by
  have reduce {u v q : R} (h : u = v + psi x * q) : u = v := by
    simpa [hx] using h
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold b2 b3 b6
    ring
  · apply reduce (q := x)
    unfold psi b3 b7
    ring
  · apply reduce (q := x^4-4*x^2+2)
    unfold psi b3 b4
    ring
  · apply reduce (q := x*(x^6-7*x^4+14*x^2-7))
    unfold psi b3 b5
    ring
  · apply reduce (q := (x^2-2)*(x^8-8*x^6+19*x^4-12*x^2+1))
    unfold psi b3 b6 b2
    ring
  · apply reduce (q := x*(x^12-13*x^10+65*x^8-156*x^6+182*x^4-91*x^2+13))
    unfold psi b3 b7 b5
    ring
  · apply reduce (q := x^16-16*x^14+104*x^12-352*x^10+660*x^8-672*x^6+336*x^4-64*x^2+1)
    unfold psi b3
    ring

def traceLift (x : R) := x + 5*b3 x + 9*b5 x + 5*b7 x
def reciprocalDerivative (x : R) := 1-6*x^2+5*x^4-x^6
def hprime (c : R) := 8*c^7-192*c^5+640*c^3-512*c

theorem cleared_derivative (x c : R) (h : x*c = 2) :
    x^7 * hprime c = 1024 * reciprocalDerivative x := by
  calc
    _ = 8*(x*c)^7 - 192*x^2*(x*c)^5 + 640*x^4*(x*c)^3 - 512*x^6*(x*c) := by
      unfold hprime
      ring
    _ = _ := by rw [h]; unfold reciprocalDerivative; ring

theorem trace_lift_identity (x : R) :
    reciprocalDerivative x * traceLift x + x^7 =
      psi x * (-5*x^5+11*x^3-2*x) := by
  unfold reciprocalDerivative traceLift b3 b5 b7 psi
  ring

def polynomialLift (x : R) := 208 + 247*b2 x + 292*b4 x + 215*b6 x

theorem polynomial_lift_identity (x : R) :
    x^7 * traceLift x - 2*polynomialLift x =
      psi x * (5*x^6+14*x^4+42*x^2+132) := by
  unfold polynomialLift traceLift b2 b3 b4 b5 b6 b7 psi
  ring

theorem trace_lift {K : Type*} [Field K] (x c : K)
    (hx : psi x = 0) (hn : x ≠ 0) (hc : x*c = 2) :
    hprime c * traceLift x = -1024 := by
  have eq : x^7*(hprime c*traceLift x+1024) = 0 := calc
    _ = (x^7*hprime c)*traceLift x + 1024*x^7 := by ring
    _ = 1024*(reciprocalDerivative x * traceLift x + x^7) := by
      rw [cleared_derivative x c hc]
      ring
    _ = 0 := by rw [trace_lift_identity, hx]; ring
  exact eq_neg_of_add_eq_zero_left ((mul_eq_zero.mp eq).resolve_left (pow_ne_zero _ hn))

/-- If seven conjugate evaluations vanish mod p, their product has a p^7 factor. -/
theorem seven_factors (p a b c d e f g h : R)
    (hb : p ∣ b) (hc : p ∣ c) (hd : p ∣ d) (he : p ∣ e)
    (hf : p ∣ f) (hg : p ∣ g) (hh : p ∣ h) :
    p^7 ∣ a*b*c*d*e*f*g*h := by
  obtain ⟨b',rfl⟩ := hb
  obtain ⟨c',rfl⟩ := hc
  obtain ⟨d',rfl⟩ := hd
  obtain ⟨e',rfl⟩ := he
  obtain ⟨f',rfl⟩ := hf
  obtain ⟨g',rfl⟩ := hg
  obtain ⟨h',rfl⟩ := hh
  exact ⟨a*b'*c'*d'*e'*f'*g'*h', by ring⟩

end OcticTraceFingerprint
