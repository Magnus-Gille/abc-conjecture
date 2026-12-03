import Mathlib

/-! Exact integral coordinates for a central square divisor, including composite
denominators that share a prime with the multiplier. -/
namespace MiddleSquareCofactor

def octic (c : ℤ) := c^8 - 32*c^6 + 160*c^4 - 256*c^2 + 128
def approxRoot (c : ℤ) := c^4 - 16*c^2 - 48
def defect (c : ℤ) := 1792*c^2 + 2176
def complement (c : ℤ) := c^8 - 32*c^6 + 160*c^4 + 3328*c^2 - 28544
def a : ℤ := -33024
def b : ℤ := -3211264
def d : ℤ := -87015424
def r (q j : ℤ) := j^4 + a*q^2*j^2 + b*q^3*j + d*q^4
def deriv (q j : ℤ) := 4*j^3 + 2*a*q^2*j + b*q^3
def l (q : ℤ) := 2*d*q
def h (q j : ℤ) := -b*j^3 + 4*d*q*j^2 - a*b*q^2*j + (2*a*d-b^2)*q^3
def residual (c p q s : ℤ) := q * approxRoot c - s*p
def carry (j p m q s : ℤ) := 2*s*j - (q^2*m-s^2)*p

theorem norm_identity (c q : ℤ) :
    r q (q * approxRoot c) = q^4 * octic c * complement c := by
  unfold r a b d approxRoot octic complement
  ring

theorem derivative_identity (q j : ℤ) :
    2*j*h q j - l q*deriv q j = -2*b*r q j := by
  unfold r deriv h l
  ring

theorem exact_carry (c p m q s : ℤ) (hs : octic c = m*p^2) :
    q^2 * defect c - (residual c p q s)^2 =
      carry (residual c p q s) p m q s * p := by
  have ha : (approxRoot c)^2 - octic c = defect c := by
    unfold approxRoot octic defect
    ring
  unfold carry residual
  rw [← ha, hs]
  ring

theorem integral_coordinates (c p m q s : ℤ) (hs : octic c = m*p^2) :
    let j := residual c p q s
    (p ∣ r q j) ∧ (p^2 ∣ l q * r q j + carry j p m q s * h q j * p) := by
  dsimp only
  let j := residual c p q s
  change (p ∣ r q j) ∧ (p^2 ∣ l q*r q j + carry j p m q s*h q j*p)
  let e := s^2*(6*j^2 + a*q^2 + 4*j*s*p + s^2*p^2)
  let w := q^4*m*complement c - e
  have hj : j+s*p = q*approxRoot c := by dsimp [j, residual]; ring
  have first : r q j + s*p*deriv q j = p^2*w := by
    calc
      _ = r q (j+s*p) - p^2*e := by unfold r deriv; dsimp [e]; ring
      _ = _ := by rw [hj, norm_identity, hs]; dsimp [w]; ring
  have base : r q j = p*(p*w-s*deriv q j) := by linear_combination first
  refine ⟨⟨_,base⟩,⟨l q*w - 2*b*s*(p*w-s*deriv q j) - (q^2*m-s^2)*h q j,?_⟩⟩
  calc
    _ = l q*(r q j+s*p*deriv q j) + s*p*(2*j*h q j-l q*deriv q j)
          - (q^2*m-s^2)*h q j*p^2 := by unfold carry; ring
    _ = _ := by rw [first, derivative_identity, base]; ring

end MiddleSquareCofactor
