import ConsecutiveSeedAudit

/-! Instantiate the arithmetic and branch hypotheses of Chudnovsky Corollary 12.3.
The external irrationality exponent theorem is not imported. -/
namespace ABCResearch.QuadraticSeed

open Polynomial ABCResearch.DyadicSine
noncomputable section

private def tracePolynomial (r : ℚ) : ℚ[X] := X ^ 2 - C (2*r) * X + 1

private theorem tracePolynomial_degree (r : ℚ) : (tracePolynomial r).natDegree = 2 := by
  unfold tracePolynomial
  compute_degree <;> norm_num

private theorem tracePolynomial_monic (r : ℚ) : (tracePolynomial r).Monic := by
  unfold Monic
  rw [leadingCoeff, tracePolynomial_degree]
  norm_num [tracePolynomial, coeff_sub, coeff_add, coeff_X_pow, coeff_one]

private theorem tracePolynomial_irreducible {r : ℚ} (hr : 0 < r) (hr' : r < 1) :
    Irreducible (tracePolynomial r) := by
  apply irreducible_of_degree_le_three_of_not_isRoot
  · rw [tracePolynomial_degree]
    decide
  · intro y hy
    have he : y^2 - 2*r*y + 1 = 0 := by simpa [tracePolynomial, IsRoot] using hy
    have hs : r*r < 1 := (mul_lt_mul_of_pos_left hr' hr).trans (by simpa using hr')
    nlinarith only [he, hs, sq_nonneg (y-r)]

private theorem tracePolynomial_exp_root {r : ℚ} {theta : ℝ}
    (hcos : Real.cos theta = (r : ℝ)) :
    (tracePolynomial r).eval₂ (algebraMap ℚ ℂ) (Complex.exp ((theta : ℂ) * Complex.I)) = 0 := by
  have hidR : Real.sin theta ^ 2 + (r : ℝ)^2 = 1 := by
    simpa [hcos] using Real.sin_sq_add_cos_sq theta
  have hid : (↑(Real.sin theta) : ℂ)^2 + (r : ℂ)^2 = 1 := by
    exact_mod_cast hidR
  simp only [tracePolynomial, eval₂_add, eval₂_sub, eval₂_pow, eval₂_mul, eval₂_X,
    eval₂_C, eval₂_one, Complex.exp_ofReal_mul_I, hcos, Complex.ofReal_ratCast,
    map_mul, map_ofNat]
  norm_num
  rw [← Complex.ofReal_sin]
  linear_combination -hid + ((↑(Real.sin theta) : ℂ)^2) * Complex.I_sq

/-- The arithmetic degree and fields, the two norms, one complex embedding and
all branch equalities required at the external quadratic norm-one endpoint. -/
theorem quadratic_norm_one_seed_data {d c : ℕ} (hd : 0 < d) (hlt : d < c)
    (hodd : Odd c) {theta : ℝ} (hcos : Real.cos theta = (d : ℝ) / c) :
    ∃ (E : Type) (field : Field E) (numberField : @NumberField E field),
      letI := field
      letI := numberField
      ∃ (a b : E) (sigma : E →+* ℂ),
        Module.finrank ℚ E = 2 ∧ Algebra.norm ℚ a = 1 ∧ Algebra.norm ℚ b = 1 ∧
          Complex.exp ((theta : ℂ) * Complex.I) = sigma a ∧
          Complex.exp ((Real.pi : ℂ) * Complex.I) = sigma b ∧
          (Real.pi : ℂ) * Complex.I ≠ 0 ∧
          ((theta / Real.pi : ℝ) : ℂ) * ((Real.pi : ℂ) * Complex.I) =
            (theta : ℂ) * Complex.I ∧ Irrational (theta / Real.pi) := by
  let r : ℚ := (d : ℚ) / c
  have hc : 0 < c := hd.trans hlt
  have hcr : (0 : ℚ) < c := by exact_mod_cast hc
  have hr : 0 < r := by dsimp [r]; positivity
  have hr' : r < 1 := (div_lt_one hcr).2 (by exact_mod_cast hlt)
  have hcosr : Real.cos theta = (r : ℝ) := by simpa [r] using hcos
  let p := tracePolynomial r
  letI : Fact (Irreducible p) := ⟨tracePolynomial_irreducible hr hr'⟩
  let basisP := AdjoinRoot.powerBasis (tracePolynomial_monic r).ne_zero
  letI : NumberField (AdjoinRoot p) :=
    { to_charZero := charZero_of_injective_algebraMap (algebraMap ℚ (AdjoinRoot p)).injective
      to_finiteDimensional := basisP.finite }
  let a := AdjoinRoot.root p
  let sigma := AdjoinRoot.liftAlgHom p (Algebra.ofId ℚ ℂ)
    (Complex.exp ((theta : ℂ) * Complex.I)) (tracePolynomial_exp_root hcosr)
  have hdim : basisP.dim = 2 := tracePolynomial_degree r
  have hfin : Module.finrank ℚ (AdjoinRoot p) = 2 := basisP.finrank.trans hdim
  have han : Algebra.norm ℚ a = 1 := by
    change Algebra.norm ℚ basisP.gen = 1
    have hmin : minpoly ℚ basisP.gen = p :=
      AdjoinRoot.minpoly_powerBasis_gen_of_monic (tracePolynomial_monic r)
    rw [Algebra.PowerBasis.norm_gen_eq_coeff_zero_minpoly, hdim, hmin]
    norm_num [p, tracePolynomial, coeff_sub, coeff_add, coeff_X_pow, coeff_C_mul_X]
  have hbn : Algebra.norm ℚ (-1 : AdjoinRoot p) = 1 := by
    have he : (-1 : AdjoinRoot p) = algebraMap ℚ (AdjoinRoot p) (-1) := by simp
    rw [he, Algebra.norm_algebraMap, hfin]
    norm_num
  refine ⟨AdjoinRoot p, inferInstance, inferInstance, a, -1, sigma.toRingHom,
    hfin, han, hbn, ?_, ?_, ?_, ?_, ?_⟩
  · symm
    simp [sigma, a]
  · simp [Complex.exp_pi_mul_I]
  · exact mul_ne_zero (by exact_mod_cast Real.pi_ne_zero) Complex.I_ne_zero
  · push_cast
    field_simp [Real.pi_ne_zero]
  · exact irrational_angle_of_odd_height hd hlt hodd hcos

private def exponentSet (x : ℝ) : Set ℝ :=
  {s | 0 < s ∧ (goodApproximants x s).Infinite}

private def irrationalityExponent (x : ℝ) : ℝ := sSup (exponentSet x)

/-- The used universe-zero instance of the published external theorem's type. -/
def QuadraticNormOneBound : Prop :=
  ∀ {E : Type} [Field E] [NumberField E],
    Module.finrank ℚ E = 2 → ∀ (a b : E),
    Algebra.norm ℚ a = 1 → Algebra.norm ℚ b = 1 →
    ∀ (sigma : E →+* ℂ) (logA logB : ℂ) (x : ℝ),
    Complex.exp logA = sigma a → Complex.exp logB = sigma b →
    logB ≠ 0 → (x : ℂ) * logB = logA → Irrational x →
    2 ≤ irrationalityExponent x ∧ irrationalityExponent x ≤ 3

private theorem finite_of_exponent_bounds {x s : ℝ} (hs : 3 < s)
    (hlower : 2 ≤ irrationalityExponent x) (hupper : irrationalityExponent x ≤ 3) :
    (goodApproximants x s).Finite := by
  have hbounded : BddAbove (exponentSet x) := by
    by_contra hb
    unfold irrationalityExponent at hlower
    rw [Real.sSup_of_not_bddAbove hb] at hlower
    norm_num at hlower
  by_contra hn
  have hm : s ∈ exponentSet x := ⟨by linarith, hn⟩
  exact (not_le_of_gt hs) ((le_csSup hbounded hm).trans hupper)

/-- Sine and log bounds for every positive rational cosine of odd height in
(0,1), given the published norm-one theorem as an explicit premise. -/
theorem dyadic_sine_bound_of_quadratic_endpoint (hcor : QuadraticNormOneBound)
    {d c : ℕ} (hd : 0 < d) (hlt : d < c) (hodd : Odd c) {theta : ℝ}
    (hcos : Real.cos theta = (d : ℝ) / c) {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ,
      C * ((2 : ℝ) ^ n) ^ (-(2 + ε)) ≤ |Real.sin ((2 : ℝ) ^ n * theta)| ∧
      (n : ℝ) * Real.log 2 - Real.log |Real.sin ((2 : ℝ) ^ n * theta)| ≤
        (3 + ε) * n * Real.log 2 - Real.log C := by
  obtain ⟨E, field, numberField, a, b, sigma, hdeg, han, hbn, hexpA, hexpB,
    hlogB, hrel, hirr⟩ := quadratic_norm_one_seed_data hd hlt hodd hcos
  letI : Field E := field
  letI : NumberField E := numberField
  obtain ⟨hlower, hupper⟩ := hcor hdeg a b han hbn sigma _ _ _ hexpA hexpB hlogB hrel hirr
  have hfinite := finite_of_exponent_bounds (show 3 < 3 + ε by linarith) hlower hupper
  have htheta : Real.pi * (theta / Real.pi) = theta := by
    field_simp [Real.pi_ne_zero]
  have hexp : 1 - (3 + ε) = -(2 + ε) := by ring
  simpa only [htheta, hexp] using sine_and_log_bound hirr (show 0 < 3 + ε by linarith) hfinite

#print axioms quadratic_norm_one_seed_data
#print axioms dyadic_sine_bound_of_quadratic_endpoint
end
end ABCResearch.QuadraticSeed
