import Mathlib.Algebra.Polynomial.Homogenize
import Mathlib.RingTheory.Polynomial.Cyclotomic.Expand
import Mathlib.Tactic

/-! The cyclotomic substitution used to compress every global transfer atom
to a fixed member of a finite core family. The support premise is satisfied
by the radical core or by the core 4 in the pure two-power case. -/
namespace ABCResearch.AtomCompression

open Polynomial

theorem cyclotomic_expand_of_supported {R : Type*} [CommRing R] {k m : ℕ}
    (hm : 0 < m) (hs : ∀ p : ℕ, p.Prime → p ∣ m → p ∣ k) :
    expand R m (cyclotomic k R) = cyclotomic (m * k) R := by
  induction m using Nat.strong_induction_on with
  | h m ih =>
    by_cases hm1 : m = 1
    · simp [hm1]
    let p := m.minFac
    have hp : p.Prime := Nat.minFac_prime hm1
    obtain ⟨q, hq⟩ : p ∣ m := Nat.minFac_dvd m
    have hqpos : 0 < q := by
      rw [hq] at hm
      exact Nat.pos_of_mul_pos_left hm
    have hqlt : q < m := by
      calc
        q = 1 * q := (one_mul q).symm
        _ < p * q := Nat.mul_lt_mul_of_pos_right hp.one_lt hqpos
        _ = m := hq.symm
    have hqs : ∀ r : ℕ, r.Prime → r ∣ q → r ∣ k := by
      intro r hr hrq
      exact hs r hr (hq.symm ▸ dvd_mul_of_dvd_right hrq p)
    have hpk : p ∣ k := hs p hp (Nat.minFac_dvd m)
    rw [hq, expand_mul, ih q hqlt hqpos hqs,
      cyclotomic_expand_eq_cyclotomic hp (dvd_mul_of_dvd_right hpk q)]
    congr 1
    ac_rfl

noncomputable def homogeneousCyclotomic {F : Type*} [Field F] (k : ℕ) (u v : F) : F :=
  MvPolynomial.eval ![u, v] ((cyclotomic k F).homogenize (cyclotomic k F).natDegree)

theorem homogeneousCyclotomic_compress {F : Type*} [Field F] {k m : ℕ} (u v : F)
    (hv : v ≠ 0) (hm : 0 < m) (hs : ∀ p : ℕ, p.Prime → p ∣ m → p ∣ k) :
    homogeneousCyclotomic (m * k) u v = homogeneousCyclotomic k (u ^ m) (v ^ m) := by
  have he := cyclotomic_expand_of_supported (R := F) hm hs
  have hd : (cyclotomic (m * k) F).natDegree = m * (cyclotomic k F).natDegree := by
    rw [← he, natDegree_expand, Nat.mul_comm]
  unfold homogeneousCyclotomic
  rw [eval_homogenize le_rfl _ (show ![u, v] 1 ≠ 0 by simpa using hv),
    eval_homogenize le_rfl _ (show ![u ^ m, v ^ m] 1 ≠ 0 by simpa using pow_ne_zero m hv), hd]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one]
  rw [← he, expand_eval, div_pow, pow_mul]

/-- The radical choice used when the core has some odd prime divisor. -/
theorem homogeneousCyclotomic_radical {F : Type*} [Field F] {n : ℕ} (u v : F)
    (hn : 0 < n) (hv : v ≠ 0) :
    let k := ∏ p ∈ n.primeFactors, p
    homogeneousCyclotomic n u v =
      homogeneousCyclotomic k (u ^ (n / k)) (v ^ (n / k)) := by
  dsimp only
  let k := ∏ p ∈ n.primeFactors, p
  let m := n / k
  change homogeneousCyclotomic n u v = homogeneousCyclotomic k (u ^ m) (v ^ m)
  have he : m * k = n := Nat.div_mul_cancel (Nat.prod_primeFactors_dvd n)
  have hm : 0 < m := Nat.pos_of_mul_pos_right (he.symm ▸ hn)
  have hs : ∀ p : ℕ, p.Prime → p ∣ m → p ∣ k := by
    intro p hp hpdiv
    apply Finset.dvd_prod_of_mem id
    exact hp.mem_primeFactors (he ▸ dvd_mul_of_dvd_left hpdiv k) hn.ne'
  rw [← he]
  exact homogeneousCyclotomic_compress u v hv hm hs

/-- The core is 4 for each atom index supported on the prime 2. -/
theorem homogeneousCyclotomic_two_power {F : Type*} [Field F] (n : ℕ) (u v : F)
    (hv : v ≠ 0) :
    homogeneousCyclotomic (2 ^ (n + 2)) u v =
      homogeneousCyclotomic 4 (u ^ (2 ^ n)) (v ^ (2 ^ n)) := by
  rw [pow_add, show (2 : ℕ) ^ 2 = 4 by decide]
  apply homogeneousCyclotomic_compress u v hv (Nat.pow_pos (by decide))
  intro p hp hd
  exact (hp.dvd_of_dvd_pow hd).trans (show (2 : ℕ) ∣ 4 by decide)


private theorem homogeneousCyclotomic_eq_prod {k : ℕ} (hk : 0 < k) (u v : ℂ)
    (hv : v ≠ 0) :
    homogeneousCyclotomic k u v = ∏ ζ ∈ primitiveRoots k ℂ, (u - ζ * v) := by
  classical
  unfold homogeneousCyclotomic
  rw [eval_homogenize le_rfl _ (show ![u, v] 1 ≠ 0 by simpa using hv)]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one]
  rw [natDegree_cyclotomic, cyclotomic_eq_prod_X_sub_primitiveRoots
    (Complex.isPrimitiveRoot_exp k hk.ne'), eval_prod, ← Complex.card_primitiveRoots k,
    ← Finset.prod_const, ← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro ζ hζ
  simp only [eval_sub, eval_X, eval_C]
  field_simp

/-- Changing the sign of the imaginary square root switches the two inputs. -/
theorem homogeneousCyclotomic_swap {k : ℕ} (hk : 1 < k) (u v : ℂ)
    (hu : u ≠ 0) (hv : v ≠ 0) :
    homogeneousCyclotomic k v u = homogeneousCyclotomic k u v := by
  classical
  have hkpos : 0 < k := by omega
  rw [homogeneousCyclotomic_eq_prod hkpos v u hu, homogeneousCyclotomic_eq_prod hkpos u v hv]
  have hprod : ∏ ζ ∈ primitiveRoots k ℂ, -ζ = 1 := by
    have hc := cyclotomic_coeff_zero ℂ hk
    rw [coeff_zero_eq_eval_zero,
      cyclotomic_eq_prod_X_sub_primitiveRoots (Complex.isPrimitiveRoot_exp k hkpos.ne'),
      eval_prod] at hc
    simpa only [eval_sub, eval_X, eval_C, zero_sub] using hc
  calc
    _ = ∏ ζ ∈ primitiveRoots k ℂ, (-ζ) * (u - ζ⁻¹ * v) := by
      apply Finset.prod_congr rfl
      intro ζ hζ
      have hno := ((mem_primitiveRoots hkpos).mp hζ).ne_zero hkpos.ne'
      field_simp
      ring
    _ = ∏ ζ ∈ primitiveRoots k ℂ, (u - ζ⁻¹ * v) := by
      rw [Finset.prod_mul_distrib, hprod, one_mul]
    _ = _ := by
      refine Finset.prod_bij' (fun ζ _ => ζ⁻¹) (fun ζ _ => ζ⁻¹) ?_ ?_ ?_ ?_ ?_
      · exact fun ζ hζ => (mem_primitiveRoots hkpos).mpr ((mem_primitiveRoots hkpos).mp hζ).inv
      · exact fun ζ hζ => (mem_primitiveRoots hkpos).mpr ((mem_primitiveRoots hkpos).mp hζ).inv
      · simp
      · simp
      · simp

/-- Negating both inputs preserves the even-degree homogeneous atom. -/
theorem homogeneousCyclotomic_neg_neg {k : ℕ} (hk : 2 < k) (u v : ℂ) (hv : v ≠ 0) :
    homogeneousCyclotomic k (-u) (-v) = homogeneousCyclotomic k u v := by
  classical
  have hkpos : 0 < k := by omega
  rw [homogeneousCyclotomic_eq_prod hkpos (-u) (-v) (neg_ne_zero.mpr hv),
    homogeneousCyclotomic_eq_prod hkpos u v hv]
  calc
    _ = ∏ ζ ∈ primitiveRoots k ℂ, (-1 : ℂ) * (u - ζ * v) := by
      apply Finset.prod_congr rfl
      intro ζ hζ
      ring
    _ = _ := by
      rw [Finset.prod_mul_distrib, Finset.prod_const, Complex.card_primitiveRoots,
        (Nat.totient_even hk).neg_pow (1 : ℂ), one_pow, one_mul]

#print axioms cyclotomic_expand_of_supported
#print axioms homogeneousCyclotomic_compress
#print axioms homogeneousCyclotomic_radical
#print axioms homogeneousCyclotomic_two_power
#print axioms homogeneousCyclotomic_swap
#print axioms homogeneousCyclotomic_neg_neg

end ABCResearch.AtomCompression
