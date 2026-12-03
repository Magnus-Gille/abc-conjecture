import Mathlib

/-! The numerical consequence of the real interval and Riemann–Hurwitz
    estimates, and the explicit octic identity. The geometric estimates
    are hypotheses of the first theorem. -/
namespace MarkedLineQuality

theorem degree_comparison (d n b η : ℝ)
    (hd : 3 ≤ d) (hn : d ≤ n) (hb : 0 ≤ b)
    (hη : 1 ≤ η) (hη' : η ≤ d - 1)
    (hmin : n = d → d ≤ 2 + 2 * b)
    (hmid : d < n → n < 2 * d → 2 * d ≤ n + 2 * b) :
    n / (n + 1 + b - η) ≤ (2 * d) / (2 * d + 1 - η) := by
  apply (div_le_div_iff₀ (by linarith : 0 < n + 1 + b - η)
    (by linarith : 0 < 2 * d + 1 - η)).2
  rcases eq_or_lt_of_le hn with h | h
  · have hsmall := hmin h.symm
    have := mul_nonneg (by linarith : 0 ≤ d) (by linarith : 0 ≤ 2 * b - (η - 1))
    rw [← h]
    nlinarith
  · by_cases hlarge : 2 * d ≤ n
    · have hprod := mul_nonneg (sub_nonneg.mpr hlarge) (sub_nonneg.mpr hη)
      have hdprod := mul_nonneg (by linarith : 0 ≤ d) hb
      nlinarith
    · have hm := hmid h (lt_of_not_ge hlarge)
      have hprod := mul_nonneg (by linarith : 0 ≤ 2 * d - n)
        (by linarith : 0 ≤ d - (η - 1))
      have hprod' := mul_nonneg (by linarith : 0 ≤ d)
        (by linarith : 0 ≤ n + 2 * b - 2 * d)
      nlinarith

def octic (x : ℤ) := x^8 - 32*x^6 + 160*x^4 - 256*x^2 + 128

theorem marked_fibres (x : ℤ) :
    x^16 - (octic x)^2 =
      64 * (x^2-1) * ((x^2-2) * (x^4-8*x^2+8))^2 := by
  unfold octic
  ring

end MarkedLineQuality

namespace MarkedLineQuality

/-- The arithmetic comparison behind the mean-quality estimate, for
    0 ≤ s ≤ 8. The analytic cube bound is an independent input. -/
theorem quality_chord (s : ℝ) (hs : 0 ≤ s) (h8 : s ≤ 8) :
    16 / max (302 / 25 + s / 2) (35 / 3 + 2 * s / 3) ≤
      200 / 151 + s / 8 * (16 / 17 - 200 / 151) := by
  by_cases h : s ≤ 62 / 25
  · rw [max_eq_left (by linarith : 35 / 3 + 2 * s / 3 ≤ 302 / 25 + s / 2)]
    apply (div_le_iff₀ (by linarith : 0 < 302 / 25 + s / 2)).2
    have := mul_nonneg hs (sub_nonneg.mpr h)
    nlinarith
  · rw [max_eq_right (by linarith : 302 / 25 + s / 2 ≤ 35 / 3 + 2 * s / 3)]
    apply (div_le_iff₀ (by linarith : 0 < 35 / 3 + 2 * s / 3)).2
    have hp := mul_nonneg (by linarith : 0 ≤ s - 62 / 25) (sub_nonneg.mpr h8)
    nlinarith

theorem mean_chord_value :
    (7 / 8 : ℚ) * (200 / 151) + (1 / 8) * (16 / 17) = 3277 / 2567 := by
  norm_num

end MarkedLineQuality

namespace MarkedLineQuality

theorem revised_quality_chord (s : ℝ) (hs : 3 / 50 ≤ s) (h8 : s ≤ 8) :
    16 / max (2437 / 200 + s / 2) (35 / 3 + 2 * s / 3) ≤
      3200 / 2443 + ((s - 3 / 50) / (8 - 3 / 50)) * (16 / 17 - 3200 / 2443) := by
  have hc : (3200 / 2443 : ℝ) + ((s - 3 / 50) / (8 - 3 / 50)) * (16 / 17 - 3200 / 2443)
      = (21642736 - 765600 * s) / 16487807 := by ring
  rw [hc]
  by_cases h : s ≤ 311 / 100
  · rw [max_eq_left (by linarith : 35 / 3 + 2 * s / 3 ≤ 2437 / 200 + s / 2)]
    apply (div_le_iff₀ (by linarith : 0 < 2437 / 200 + s / 2)).2
    have := mul_nonneg (sub_nonneg.mpr hs) (sub_nonneg.mpr h)
    nlinarith
  · rw [max_eq_right (by linarith : 2437 / 200 + s / 2 ≤ 35 / 3 + 2 * s / 3)]
    apply (div_le_iff₀ (by linarith : 0 < 35 / 3 + 2 * s / 3)).2
    have := mul_nonneg (by linarith : 0 ≤ s - 311 / 100) (sub_nonneg.mpr h8)
    nlinarith

theorem revised_mean_value :
    (3200 / 2443 : ℚ) + ((1 - 3 / 50) / (8 - 3 / 50)) * (16 / 17 - 3200 / 2443)
      = 2982448 / 2355401 := by norm_num

end MarkedLineQuality
