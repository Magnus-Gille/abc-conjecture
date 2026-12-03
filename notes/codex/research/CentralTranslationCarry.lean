import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CentralTranslationCarry

variable {R : Type*} [CommRing R]

def h (c : R) := c^8 - 32*c^6 + 160*c^4 - 256*c^2 + 128

def hp (c : R) := 8*c^7 - 192*c^5 + 640*c^3 - 512*c

def halfHpp (c : R) := 28*c^6 - 480*c^4 + 960*c^2 - 256

def v1 (x : R) := 5*x^6 - 26*x^4 + 30*x^2 - 4

/-- The nonconstant low mode is supported on just three even trace coordinates. -/
theorem three_trace_coordinates (x : R) :
    (x^2-2) + 4*(x^4-4*x^2+2) + 5*(x^6-6*x^4+9*x^2-2) = v1 x := by
  unfold v1
  ring

/-- Cleared derivative identity directly in the seed coordinate. -/
theorem affine_slope {K : Type*} [Field K] (x c : K)
    (hc : h c = 0) (hn : c ≠ 0) (hxc : c*x=2) :
    2*hp c*v1 x = -1024*c := by
  have clear_v : c^6*v1 x = 320 - 416*c^2 + 120*c^4 - 4*c^6 := calc
    _ = 5*(c*x)^6 - 26*c^2*(c*x)^4 + 30*c^4*(c*x)^2 - 4*c^6 := by unfold v1; ring
    _ = _ := by rw [hxc]; ring
  have eq : c^6*(2*hp c*v1 x + 1024*c) = 0 := calc
    _ = 2*hp c*(c^6*v1 x)+1024*c^7 := by ring
    _ = h c*(-64*c^5+1408*c^3-2560*c) := by rw [clear_v]; unfold h hp; ring
    _ = 0 := by rw [hc]; ring
  have hz := (mul_eq_zero.mp eq).resolve_left (pow_ne_zero _ hn)
  calc
    _ = (2*hp c*v1 x + 1024*c) - 1024*c := by ring
    _ = _ := by rw [hz]; ring

/-- The coefficient of the square term is integral, including over residue rings. -/
theorem taylor_cube (c t : R) :
    t^3 ∣ h (c+t) - h c - t*hp c - t^2*halfHpp c := by
  refine ⟨56*c^5-640*c^3+640*c + t*(70*c^4-480*c^2+160) +
          t^2*(56*c^3-192*c) + t^3*(28*c^2-32) + 8*c*t^4+t^5, ?_⟩
  unfold h hp halfHpp
  ring

/-- At a first digit a satisfying the displayed exact carry, this is the
second-order obstruction for the root lifted to c+2pa, modulo p cubed. -/
theorem first_lift_carry (c p a q carry : R) (hf : h c=p*q)
    (hq : q+2*a*hp c=p*carry) :
    p^3 ∣ h (c+2*p*a)-p^2*(carry+4*a^2*halfHpp c) := by
  obtain ⟨k,hk⟩ := taylor_cube c (2*p*a)
  refine ⟨8*a^3*k, ?_⟩
  calc
    _ = (h (c+2*p*a)-h c-(2*p*a)*hp c-(2*p*a)^2*halfHpp c) +
         (h c-p*q)+p*(q+2*a*hp c-p*carry) := by ring
    _ = _ := by rw [hk,hf,hq]; ring

/-- Polynomial identity used in the curved-arc calibration. -/
theorem auxiliary_residual (c y : R) (hy : 8*(c^2-2)*y=c^4) :
    32*(c^2-2)^2*(2*y^2-c^2+1)=h c := calc
  _ = (8*(c^2-2)*y)^2-32*(c^2-2)^2*(c^2-1) := by ring
  _ = _ := by rw [hy]; unfold h; ring

/-- At odd first roots the auxiliary denominator and derivative are units.
Only the Bezout identity, valid in every commutative ring, is used here. -/
theorem auxiliary_coprime (c : R) :
    (-4*c^4+15*c^2+2)*h c+(4*c^7-119*c^5+372*c^3-176*c)*
        (c*(c^2-4)*(c^2-2))=256 := by
  unfold h
  ring

variable {F : Type*} [Field F] [LinearOrder F] [IsStrictOrderedRing F]

def left (β μ z : F) := β*z-1+(1-z)*μ
def gap (β μ v z : F) := (left β μ z)^2-z*(1-z)*v

omit [LinearOrder F] [IsStrictOrderedRing F] in
theorem gap_expansion (β μ v z t : F) :
    gap β μ v (z+t) = gap β μ v z +
        t*(2*(β-μ)*left β μ z-(1-2*z)*v) + t^2*((β-μ)^2+v) := by
  unfold gap left
  ring

/-- Rational certificates need the sign of the discrepancy, its slope,
and its unsquared left side only at a single point. -/
theorem exclude_large_bad_fraction (β μ v z z0 r : F)
    (hv : 0 ≤ v) (hb : μ < β)
    (hr2 : r^2=z*(1-z)*v) (hm : left β μ z ≤ r)
    (hl : 0 < left β μ z0) (hg : 0 < gap β μ v z0)
    (hd : 0 < 2*(β-μ)*left β μ z0-(1-2*z0)*v) : z < z0 := by
  by_contra! hz
  have ht : 0 ≤ z-z0 := by linarith
  have h0 : 0 < left β μ z := by
    have hinc : left β μ z = left β μ z0 + (z-z0)*(β-μ) := by unfold left; ring
    rw [hinc]
    exact add_pos_of_pos_of_nonneg hl (mul_nonneg ht (le_of_lt (sub_pos.mpr hb)))
  have hs : left β μ z ^ 2 ≤ r^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hm) (by linarith : 0 ≤ r+left β μ z)]
  have he := gap_expansion β μ v z0 (z-z0)
  rw [show z0+(z-z0)=z by ring] at he
  have hn : 0 ≤ (z-z0)^2*((β-μ)^2+v) := mul_nonneg (sq_nonneg _) (add_nonneg (sq_nonneg _) hv)
  have hn' := mul_nonneg ht hd.le
  have hpos : 0 < gap β μ v z := by linarith
  unfold gap at hpos
  linarith

theorem primary_seven (z r : F)
    (hr2 : r^2=z*(1-z)*(1/8)) (hm : left 8 (1/2) z ≤ r) :
    z < 7942/100000 := by
  apply exclude_large_bad_fraction 8 (1/2) (1/8) z (7942/100000) r
  all_goals first | assumption | norm_num [gap,left]

theorem primary_three (z r : F)
    (hr2 : r^2=z*(1-z)*(1/8)) (hm : left (649/200) (1/2) z ≤ r) :
    z < 23692/100000 := by
  apply exclude_large_bad_fraction (649/200) (1/2) (1/8) z (23692/100000) r
  all_goals first | assumption | norm_num [gap,left]

theorem primary_five (z r : F)
    (hr2 : r^2=z*(1-z)*(1/8)) (hm : left (21827/10000) (1/2) z ≤ r) :
    z < 4001/10000 := by
  apply exclude_large_bad_fraction (21827/10000) (1/2) (1/8) z (4001/10000) r
  all_goals first | assumption | norm_num [gap,left]

end CentralTranslationCarry
