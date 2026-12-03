import Mathlib

/-! Elementary lemmas for the consecutive-seed audit. The external two-logarithm
theorem supplies finiteness of good approximants. The joint sieve takes the
marginal densities and the finite CRT limits as mathematical inputs. -/
namespace ABCResearch.DyadicSine

theorem irrational_angle_of_odd_height {theta : ℝ} {d c : ℕ}
    (hd : 0 < d) (hlt : d < c) (hodd : Odd c)
    (hcos : Real.cos theta = (d : ℝ) / c) : Irrational (theta / Real.pi) := by
  rintro ⟨r, hr⟩
  have hc : 0 < (c : ℝ) := by exact_mod_cast hd.trans hlt
  have hangle : theta = (r : ℝ) * Real.pi :=
    (div_eq_iff Real.pi_ne_zero).mp hr.symm
  have hratcos : Real.cos theta = (((d : ℚ) / c : ℚ) : ℝ) := by simpa using hcos
  have hv := niven ⟨r, hangle⟩ ⟨_, hratcos⟩
  have hpos : 0 < Real.cos theta := by rw [hcos]; positivity
  have hone : Real.cos theta < 1 := by
    rw [hcos, div_lt_one hc]
    exact_mod_cast hlt
  have hhalf : Real.cos theta ≠ 1/2 := by
    rw [hcos]
    intro h
    have he : (d : ℝ) * 2 = c := by
      simpa only [one_mul] using (div_eq_div_iff hc.ne' (by norm_num : (2:ℝ) ≠ 0)).mp h
    have hen : d * 2 = c := by exact_mod_cast he
    obtain ⟨k, hk⟩ := hodd
    omega
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hv
  rcases hv with h | h | h | h | h <;> first | exact hhalf h | linarith

/-- The reduced-denominator predicate of QuadraticPi.ExponentConclusion. -/
def goodApproximants (x s : ℝ) : Set ℚ :=
  {r | 2 ≤ r.den ∧ 0 < |x - (r : ℝ)| ∧ |x - (r : ℝ)| < (r.den : ℝ) ^ (-s)}

private theorem denominator_bound {x s : ℝ} (hx : Irrational x) (hs : 0 < s)
    (hfin : (goodApproximants x s).Finite) :
    ∃ c : ℝ, 0 < c ∧ ∀ (p : ℤ) (q : ℕ), 0 < q →
      c * (q : ℝ) ^ (-s) ≤ |x - (p : ℝ) / q| := by
  classical
  let weight (r : ℚ) : ℝ := |x - (r : ℝ)| / (r.den : ℝ) ^ (-s)
  have pos (r : ℚ) : 0 < weight r := by
    have hne : x ≠ (r : ℝ) := fun h => hx ⟨r, h.symm⟩
    exact div_pos (abs_pos.mpr (sub_ne_zero.mpr hne)) (Real.rpow_pos_of_pos (by positivity) _)
  have bound (S : Finset ℚ) : ∃ c : ℝ, 0 < c ∧ c ≤ 1 ∧ ∀ r ∈ S, c ≤ weight r := by
    induction S using Finset.induction_on with
    | empty => exact ⟨1, by norm_num, le_rfl, by simp⟩
    | insert a S _ ih =>
      obtain ⟨c, hc, hc1, hS⟩ := ih
      refine ⟨min c (weight a), lt_min hc (pos a), (min_le_left _ _).trans hc1, ?_⟩
      intro r hr
      rcases Finset.mem_insert.mp hr with rfl | h
      · exact min_le_right _ _
      · exact (min_le_left _ _).trans (hS r h)
  obtain ⟨c, hc, hc1, hS⟩ := bound (insert ((round x : ℤ) : ℚ) hfin.toFinset)
  refine ⟨c, hc, ?_⟩
  intro p q hq
  let r := Rat.divInt p (q : ℤ)
  have hr : (r : ℝ) = (p : ℝ) / q := by
    simp [r, Rat.divInt_eq_div]
  have hd : r.den ≤ q := by
    apply Nat.le_of_dvd hq
    exact_mod_cast Rat.den_dvd p (q : ℤ)
  have hpower := Real.rpow_le_rpow_of_nonpos (by exact_mod_cast r.den_pos : 0 < (r.den : ℝ))
    (by exact_mod_cast hd : (r.den : ℝ) ≤ q) (neg_nonpos.mpr hs.le)
  rw [← hr]
  apply (mul_le_mul_of_nonneg_left hpower hc.le).trans
  by_cases hmem : r ∈ hfin.toFinset
  · exact (le_div_iff₀ (Real.rpow_pos_of_pos (by positivity) _)).mp (hS r (Finset.mem_insert_of_mem hmem))
  · by_cases hd1 : r.den = 1
    · have hint : (r.num : ℝ) = (r : ℝ) := by
        exact_mod_cast Rat.coe_int_num_of_den_eq_one hd1
      have hcround := hS ((round x : ℤ) : ℚ) (Finset.mem_insert_self _ _)
      simp [weight] at hcround
      simpa [hd1, hint] using hcround.trans (round_le x r.num)
    · have hd2 : 2 ≤ r.den := by have := r.den_pos; omega
      have he : 0 < |x - (r : ℝ)| := abs_pos.mpr (sub_ne_zero.mpr (hx.ne_rat r))
      have hlarge : (r.den : ℝ) ^ (-s) ≤ |x - (r : ℝ)| := by
        by_contra! hsmall
        exact hmem (hfin.mem_toFinset.mpr ⟨hd2, he, hsmall⟩)
      exact (mul_le_of_le_one_left (Real.rpow_nonneg (by positivity) _) hc1).trans hlarge

theorem sine_and_log_bound {x s : ℝ} (hx : Irrational x) (hs : 0 < s)
    (hfin : (goodApproximants x s).Finite) :
    ∃ C : ℝ, 0 < C ∧ ∀ n : ℕ,
      C * ((2 : ℝ) ^ n) ^ (1 - s) ≤ |Real.sin ((2 : ℝ) ^ n * (Real.pi * x))| ∧
      (n : ℝ) * Real.log 2 - Real.log |Real.sin ((2 : ℝ) ^ n * (Real.pi * x))| ≤
        s * n * Real.log 2 - Real.log C := by
  obtain ⟨c, hc, h⟩ := denominator_bound hx hs hfin
  refine ⟨2*c, by positivity, ?_⟩
  intro n
  let q : ℕ := 2 ^ n
  have hq : 0 < q := by dsimp [q]; positivity
  have hqr : 0 < (q : ℝ) := by exact_mod_cast hq
  let k := round ((q : ℝ) * x)
  let u := Real.pi * ((q : ℝ) * x - k)
  have hu : |u| ≤ Real.pi / 2 := by
    dsimp [u, k]
    rw [abs_mul, abs_of_pos Real.pi_pos]
    have half := abs_sub_round ((q : ℝ) * x)
    nlinarith [mul_le_mul_of_nonneg_left half Real.pi_pos.le]
  have hsin : |Real.sin u| = |Real.sin ((q : ℝ) * (Real.pi * x))| := by
    have e : u = (q : ℝ) * (Real.pi * x) - k * Real.pi := by dsimp [u]; ring
    rw [e, Real.sin_sub_int_mul_pi, abs_mul, abs_neg_one_zpow, one_mul]
  have hdist : c * (q : ℝ) ^ (1 - s) ≤ |(q : ℝ) * x - k| := by
    have e : (q : ℝ) * x - k = (x - (k : ℝ) / q) * q := by field_simp
    rw [e, abs_mul, abs_of_pos hqr, show 1 - s = -s + 1 by ring, Real.rpow_add_one hqr.ne', ← mul_assoc]
    exact mul_le_mul_of_nonneg_right (h k q hq) hqr.le
  have chord := Real.mul_abs_le_abs_sin hu
  rw [hsin] at chord
  have hscale : 2 / Real.pi * |u| = 2 * |(q : ℝ) * x - k| := by
    dsimp [u]
    rw [abs_mul, abs_of_pos Real.pi_pos]
    field_simp
  rw [hscale] at chord
  have hb : (2*c) * (q : ℝ) ^ (1-s) ≤ |Real.sin ((q : ℝ) * (Real.pi * x))| := by
    linarith [mul_le_mul_of_nonneg_left hdist (by norm_num : 0 ≤ (2:ℝ))]
  have he : (q : ℝ) = (2 : ℝ) ^ n := by simp [q]
  rw [he] at hb
  refine ⟨hb, ?_⟩
  have hlog := Real.log_le_log (by positivity) hb
  rw [Real.log_mul (by positivity) (by positivity), Real.log_rpow (by positivity), Real.log_pow] at hlog
  linarith

#print axioms irrational_angle_of_odd_height
#print axioms sine_and_log_bound
end ABCResearch.DyadicSine

namespace ABCResearch.JointSieve

open Filter
open scoped Topology

/-- A normalized finite sample count. The applications use subsets of [1,X]. -/
noncomputable def frequency (s : Finset ℕ) (X : ℕ) : ℝ := (s.card : ℝ) / X

private theorem missed {f g F G : Finset ℕ} (hf : f ⊆ F) (hg : g ⊆ G) (X : ℕ) :
    frequency (F ∩ G) X - frequency (f ∩ g) X ≤
    (frequency F X - frequency f X) + (frequency G X - frequency g X) := by
  have hi : f ∩ g ⊆ F ∩ G := Finset.inter_subset_inter hf hg
  have hs : (F ∩ G) \ (f ∩ g) ⊆ (F \ f) ∪ (G \ g) := by
    intro i h
    simp only [Finset.mem_sdiff, Finset.mem_inter, Finset.mem_union] at h ⊢
    tauto
  have card := (Finset.card_le_card hs).trans (Finset.card_union_le _ _)
  rw [Finset.card_sdiff_of_subset hi, Finset.card_sdiff_of_subset hf,
      Finset.card_sdiff_of_subset hg] at card
  have hf' := Finset.card_le_card hf
  have hg' := Finset.card_le_card hg
  have bound : (F ∩ G).card + f.card + g.card ≤ F.card + G.card + (f ∩ g).card := by omega
  have boundR : ((F ∩ G).card : ℝ) + f.card + g.card ≤ F.card + G.card + ((f ∩ g).card : ℝ) := by
    exact_mod_cast bound
  unfold frequency
  rw [← sub_div, ← sub_div, ← sub_div, ← add_div]
  exact div_le_div_of_nonneg_right (by linarith) (by positivity)

/-- For fixed cutoff the simultaneous sieve has the CRT density. Marginal
survival probabilities tend to their full densities. Together these give a
natural density for the intersection, even when the two events are dependent. -/
theorem joint_density
    (f g : ℕ → Finset ℕ) (F G : ℕ → ℕ → Finset ℕ)
    (df dg d : ℕ → ℝ) (af ag a : ℝ)
    (hf : ∀ P X, f X ⊆ F P X) (hg : ∀ P X, g X ⊆ G P X)
    (hfullf : Tendsto (fun X => frequency (f X) X) atTop (𝓝 af))
    (hfullg : Tendsto (fun X => frequency (g X) X) atTop (𝓝 ag))
    (hF : ∀ P, Tendsto (fun X => frequency (F P X) X) atTop (𝓝 (df P)))
    (hG : ∀ P, Tendsto (fun X => frequency (G P X) X) atTop (𝓝 (dg P)))
    (hFG : ∀ P, Tendsto (fun X => frequency (F P X ∩ G P X) X) atTop (𝓝 (d P)))
    (hdf : Tendsto df atTop (𝓝 af)) (hdg : Tendsto dg atTop (𝓝 ag))
    (hd : Tendsto d atTop (𝓝 a)) :
    Tendsto (fun X => frequency (f X ∩ g X) X) atTop (𝓝 a) := by
  let err (P : ℕ) := (df P - af) + (dg P - ag)
  have hlim : Tendsto err atTop (𝓝 0) := by
    simpa [err] using (hdf.sub (tendsto_const_nhds (x := af))).add
      (hdg.sub (tendsto_const_nhds (x := ag)))
  refine Metric.tendsto_nhds.mpr fun ε hε => ?_
  have hsmall : 0 < ε / 5 := by linarith
  obtain ⟨P, hdP, heP⟩ := ((Metric.tendsto_nhds.mp hd _ hsmall).and
    (Metric.tendsto_nhds.mp hlim _ hsmall)).exists
  have he : Tendsto (fun X => (frequency (F P X) X - frequency (f X) X) +
      (frequency (G P X) X - frequency (g X) X)) atTop (𝓝 (err P)) :=
    ((hF P).sub hfullf).add ((hG P).sub hfullg)
  filter_upwards [Metric.tendsto_nhds.mp (hFG P) _ hsmall,
    Metric.tendsto_nhds.mp he _ hsmall] with X hv hE
  have lo := missed (hf P X) (hg P X) X
  have hi : frequency (f X ∩ g X) X ≤ frequency (F P X ∩ G P X) X := by
    unfold frequency
    apply div_le_div_of_nonneg_right _ (by positivity)
    exact_mod_cast Finset.card_le_card (Finset.inter_subset_inter (hf P X) (hg P X))
  simp only [Real.dist_eq, abs_lt] at hdP heP hv hE ⊢
  constructor <;> linarith

#print axioms joint_density
end ABCResearch.JointSieve
