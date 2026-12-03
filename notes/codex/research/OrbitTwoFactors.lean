import OrbitSmallPowers

/-! Factorization of each fixed-seed layer and two independent nonsquare tests. -/
namespace ABCResearch.OrbitTwoFactors

set_option maxRecDepth 15000
set_option maxHeartbeats 1500000

def double {R : Type} [CommRing R] (z : R × R) : R × R :=
  (z.1^2 - 2*z.2^2, 2*z.1*z.2)

def coefficients (R : Type) [CommRing R] : ℕ → R × R
  | 0 => (1, 1)
  | j+1 => double (coefficients R j)

def norm {R : Type} [CommRing R] (z : R × R) : R := z.1^2+2*z.2^2

def factors {R : Type} [CommRing R] (z : R × R) : R × R :=
  (norm z + 4*z.1*z.2, norm z - 4*z.1*z.2)

private theorem norm_double {R : Type} [CommRing R] (z : R × R) :
    norm (double z) = (norm z)^2 := by simp [norm, double]; ring

private theorem product_double {R : Type} [CommRing R] (z : R × R) :
    (factors (double z)).1 * (factors (double z)).2 =
      2*((factors z).1*(factors z).2)^2 - (norm z)^4 := by
  simp [norm, factors, double]; ring

/-- At every depth the absolute layer is the product of the two absolute factors. -/
theorem orbit_factorization (j : ℕ) :
    |(OrbitSmallPowers.state ℤ j).2| =
      |(factors (coefficients ℤ j)).1| * |(factors (coefficients ℤ j)).2| := by
  have inv (n : ℕ) : (OrbitSmallPowers.state ℤ n).1 = (norm (coefficients ℤ n))^2 ∧
      (OrbitSmallPowers.state ℤ n).2^2 =
        ((factors (coefficients ℤ n)).1 * (factors (coefficients ℤ n)).2)^2 := by
    induction n with
    | zero => decide
    | succ n ih =>
      change (OrbitSmallPowers.state ℤ n).1^2 = (norm (double (coefficients ℤ n)))^2 ∧
        ((OrbitSmallPowers.state ℤ n).1^2-2*(OrbitSmallPowers.state ℤ n).2^2)^2 =
        ((factors (double (coefficients ℤ n))).1*(factors (double (coefficients ℤ n))).2)^2
      rw [ih.1, ih.2, norm_double, product_double]
      constructor <;> ring
  rw [← abs_mul]
  exact ((sq_eq_sq_iff_abs_eq_abs _ _).mp (inv j).2)

private theorem reduce (p n : ℕ) :
    (((coefficients ℤ n).1 : ZMod p), ((coefficients ℤ n).2 : ZMod p)) =
      coefficients (ZMod p) n := by
  induction n with
  | zero => norm_num [coefficients]
  | succ n ih =>
    have h1 := congrArg Prod.fst ih
    have h2 := congrArg Prod.snd ih
    simp only [coefficients, double, Int.cast_pow, Int.cast_sub, Int.cast_mul, Int.cast_ofNat]
    rw [show ((coefficients ℤ n).1 : ZMod p) = (coefficients (ZMod p) n).1 from h1,
        show ((coefficients ℤ n).2 : ZMod p) = (coefficients (ZMod p) n).2 from h2]

private def cycle : List (ZMod 97 × ZMod 97) := [(17,56),(31,61),(18,96)]

private theorem in_cycle (n : ℕ) : coefficients (ZMod 97) (3+n) ∈ cycle := by
  induction n with
  | zero => decide
  | succ n ih =>
    change double (coefficients (ZMod 97) (3+n)) ∈ cycle
    generalize he : coefficients (ZMod 97) (3+n) = z at *
    simp only [cycle, List.mem_cons, List.not_mem_nil, or_false] at ih
    rcases ih with rfl | rfl | rfl <;> decide

private abbrev rejects {R : Type} [CommRing R] (z : R × R) (y : R) : Prop :=
  (factors z).1 ≠ y^2 ∧ (factors z).1 ≠ -(y^2) ∧
  (factors z).2 ≠ y^2 ∧ (factors z).2 ≠ -(y^2)

private theorem rejects97 (n : ℕ) (y : ZMod 97) :
    rejects (coefficients (ZMod 97) (3+n)) y := by
  have hi := in_cycle n
  generalize he : coefficients (ZMod 97) (3+n) = z at *
  simp only [cycle, List.mem_cons, List.not_mem_nil, or_false] at hi
  rcases hi with rfl | rfl | rfl <;> revert y <;> decide +revert

private theorem rejects_of_mod (p j : ℕ) (y : ℤ)
    (h : rejects (coefficients (ZMod p) j) (y : ZMod p)) :
    rejects (coefficients ℤ j) y := by
  rw [←reduce p j] at h
  simp only [rejects, factors, norm] at h ⊢
  rcases h with ⟨h₁,h₂,h₃,h₄⟩
  exact ⟨fun e => h₁ (by exact_mod_cast congrArg (Int.cast : ℤ → ZMod p) e),
    fun e => h₂ (by exact_mod_cast congrArg (Int.cast : ℤ → ZMod p) e),
    fun e => h₃ (by exact_mod_cast congrArg (Int.cast : ℤ → ZMod p) e),
    fun e => h₄ (by exact_mod_cast congrArg (Int.cast : ℤ → ZMod p) e)⟩

theorem both_factors_nonsquare (j : ℕ) (hj : 2 ≤ j) (y : ℤ) :
    (factors (coefficients ℤ j)).1 ≠ y^2 ∧ (factors (coefficients ℤ j)).1 ≠ -(y^2) ∧
    (factors (coefficients ℤ j)).2 ≠ y^2 ∧ (factors (coefficients ℤ j)).2 ≠ -(y^2) := by
  by_cases h3 : 3 ≤ j
  · obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le h3
    exact rejects_of_mod 97 _ y (rejects97 n _)
  · have : j = 2 := by omega
    subst j
    exact rejects_of_mod 13 _ y (by exact (by decide : ∀ a : ZMod 13,
      rejects (coefficients (ZMod 13) 2) a) _)

#print axioms orbit_factorization
#print axioms both_factors_nonsquare

end ABCResearch.OrbitTwoFactors
