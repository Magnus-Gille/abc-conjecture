import QuarticInput
import OAI.NumberTheory.PowerFree.Sieve

/-! Indirectly exercise the actual OpenAI definitions in Model and Sieve.
The external proofs in Main are explicit premises here. -/
namespace ABCResearch.QuarticInput

open OAI.QuarticPowerFree Filter
open scoped Topology

/-- Use the value at zero to prove the exact local admissibility predicate. -/
theorem quarticSeed_admissible : LocallyAdmissible quarticSeed 2 := by
  intro p hp
  unfold rho
  let S := (Finset.range (p ^ 2)).filter fun n : ℕ =>
    ((p ^ 2 : ℕ) : ℤ) ∣ quarticSeed.eval (n : ℤ)
  change S.card < p ^ 2
  have hS : S ⊆ Finset.range (p ^ 2) := Finset.filter_subset _ _
  have h0 : 0 ∈ Finset.range (p ^ 2) := Finset.mem_range.mpr (pow_pos hp.pos _)
  have hnot : 0 ∉ S := by
    have hb : ¬ (p : ℤ) ^ 2 ∣ 1 := by
      intro hd
      have hd' : p ^ 2 ∣ 1 := by exact_mod_cast hd
      have hb := Nat.le_of_dvd Nat.one_pos hd'
      nlinarith [hp.two_le, sq_nonneg (p - 2 : ℤ)]
    simpa [S, h0, quarticSeed_inputs.2.2.1, Nat.cast_pow] using hb
  have hproper : S ⊂ Finset.range (p ^ 2) := Finset.ssubset_iff_subset_ne.mpr
    ⟨hS, fun he => hnot (he ▸ h0)⟩
  simpa only [Finset.card_range] using Finset.card_lt_card hproper

/-- Exact specialization of the released comparator endpoint for this line. -/
theorem specialize_density
    (h : ∀ f : Polynomial ℤ, Irreducible (f.map (Int.castRingHom ℚ)) →
      4 ≤ f.natDegree → LocallyAdmissible f (f.natDegree - 2) →
      DensityStatement f (f.natDegree - 2)) : DensityStatement quarticSeed 2 := by
  obtain ⟨hi, hd, _, _, _⟩ := quarticSeed_inputs
  have hk : quarticSeed.natDegree - 2 = 2 := by omega
  simpa only [hk] using h quarticSeed hi hd.ge (by simpa only [hk] using quarticSeed_admissible)

/-- Exact specialization of the auxiliary quantitative tail for this line. -/
theorem specialize_tail
    (h : ∀ f : Polynomial ℤ, f.IsPrimitive → Irreducible (f.map (Int.castRingHom ℚ)) →
      0 < f.leadingCoeff → f.natDegree = 4 →
      ∃ C : ℝ, 0 < C ∧ ∀ᶠ N : ℕ in atTop,
         (dyadicTailCount f (f.natDegree - 2) N : ℝ) ≤ C * (N : ℝ) ^ (1 - 3/1000 : ℝ)) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ N : ℕ in atTop,
      (dyadicTailCount quarticSeed 2 N : ℝ) ≤ C * (N : ℝ) ^ (997/1000 : ℝ) := by
  obtain ⟨hi, hd, _, hp, hc⟩ := quarticSeed_inputs
  have hk : quarticSeed.natDegree - 2 = 2 := by omega
  have he : (1 - 3/1000 : ℝ) = 997/1000 := by norm_num
  simpa only [hk, he] using h quarticSeed hp hi hc hd

#print axioms quarticSeed_admissible
#print axioms specialize_density
#print axioms specialize_tail
end ABCResearch.QuarticInput
