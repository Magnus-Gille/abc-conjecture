import Mathlib

/-! Kernel-checked residue certificates for the first four prime exponents of
perfect powers in the dyadic orbit of (1,8,9). -/
namespace ABCResearch.OrbitSmallPowers

set_option maxRecDepth 10000
set_option maxHeartbeats 800000

private def step {R : Type} [Ring R] (s : R × R) : R × R :=
  (s.1 ^ 2, s.1 ^ 2 - 2 * s.2 ^ 2)

/-- At each step the first entry is `c` and the second is `d=a-b`. -/
def state (R : Type) [Ring R] : ℕ → R × R
  | 0 => (9, -7)
  | n+1 => step (state R n)

private theorem cast_state (p n : ℕ) :
    (((state ℤ n).1 : ZMod p), ((state ℤ n).2 : ZMod p)) = state (ZMod p) n := by
  induction n with
  | zero => norm_num [state]
  | succ n ih =>
    have h1 : ((state ℤ n).1 : ZMod p) = (state (ZMod p) n).1 := congrArg Prod.fst ih
    have h2 : ((state ℤ n).2 : ZMod p) = (state (ZMod p) n).2 := congrArg Prod.snd ih
    simp only [state, step, Int.cast_pow, Int.cast_sub, Int.cast_mul, Int.cast_ofNat]
    rw [h1, h2]

private theorem no_powers_at {p k n : ℕ}
    (hpow : ∀ x : ZMod p, (state (ZMod p) n).2 ≠ x ^ k ∧
      (state (ZMod p) n).2 ≠ -(x ^ k)) (x : ℤ) :
    (state ℤ n).2 ≠ x ^ k ∧ (state ℤ n).2 ≠ -(x ^ k) := by
  have he : ((state ℤ n).2 : ZMod p) = (state (ZMod p) n).2 :=
    congrArg Prod.snd (cast_state p n)
  have h := hpow (x : ZMod p)
  exact ⟨fun h' => h.1 (by simpa only [he, Int.cast_pow] using congrArg (Int.cast : ℤ → ZMod p) h'),
    fun h' => h.2 (by simpa only [he, Int.cast_pow, Int.cast_neg] using congrArg (Int.cast : ℤ → ZMod p) h')⟩

private theorem no_powers_from {p k start : ℕ} (cycle : List (ZMod p × ZMod p))
    (hstart : state (ZMod p) start ∈ cycle)
    (hstep : ∀ s ∈ cycle, step s ∈ cycle)
    (hpow : ∀ s ∈ cycle, ∀ x : ZMod p, s.2 ≠ x ^ k ∧ s.2 ≠ -(x ^ k))
    {n : ℕ} (hn : start ≤ n) (x : ℤ) :
    (state ℤ n).2 ≠ x ^ k ∧ (state ℤ n).2 ≠ -(x ^ k) := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
  have hw (m : ℕ) : state (ZMod p) (start + m) ∈ cycle := by
    induction m with
    | zero => simpa using hstart
    | succ m hm => exact hstep _ hm
  exact no_powers_at (hpow _ (hw m)) x

private theorem noSquare (n : ℕ) (x : ℤ) :
    (state ℤ n).2 ≠ x ^ 2 ∧ (state ℤ n).2 ≠ -(x ^ 2) := by
  apply no_powers_from (p := 5) (start := 0) [(4,3), (1,3)]
  · decide
  · intro s hs
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
    rcases hs with rfl | rfl <;> decide
  · intro s hs
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
    rcases hs with rfl | rfl <;> decide
  · exact Nat.zero_le _

private theorem noCube (n : ℕ) (x : ℤ) :
    (state ℤ n).2 ≠ x ^ 3 ∧ (state ℤ n).2 ≠ -(x ^ 3) := by
  by_cases hn : 1 ≤ n
  · apply no_powers_from (p := 7) (start := 1) [(4,4), (2,5), (4,3)]
    · decide
    · intro s hs
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
      rcases hs with rfl | rfl | rfl <;> decide
    · intro s hs
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
      rcases hs with rfl | rfl | rfl <;> decide
    · exact hn
  · have hzero : n = 0 := by omega
    subst n
    exact no_powers_at (p := 9) (by decide) x

private theorem noFifth (n : ℕ) (x : ℤ) :
    (state ℤ n).2 ≠ x ^ 5 ∧ (state ℤ n).2 ≠ -(x ^ 5) := by
  by_cases hn : 3 ≤ n
  · apply no_powers_from (p := 31) (start := 3) [(28,28), (9,22), (19,12), (20,11), (28,3)]
    · decide
    · intro s hs
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
      rcases hs with rfl | rfl | rfl | rfl | rfl <;> decide
    · intro s hs
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
      rcases hs with rfl | rfl | rfl | rfl | rfl <;> decide
    · exact hn
  · have hh : n = 0 ∨ n = 1 ∨ n = 2 := by omega
    rcases hh with rfl | rfl | rfl
    · exact no_powers_at (p := 31) (by decide) x
    · exact no_powers_at (p := 31) (by decide) x
    · exact no_powers_at (p := 61) (by decide) x

private theorem noSeventh (n : ℕ) (x : ℤ) :
    (state ℤ n).2 ≠ x ^ 7 ∧ (state ℤ n).2 ≠ -(x ^ 7) := by
  apply no_powers_from (p := 113) (start := 0)
    [(9,106), (81,96), (7,107), (49,90), (28,100), (106,107)]
  · decide
  · intro s hs
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
    rcases hs with rfl | rfl | rfl | rfl | rfl | rfl <;> decide
  · intro s hs
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hs
    rcases hs with rfl | rfl | rfl | rfl | rfl | rfl <;> decide
  · exact Nat.zero_le _

/-- The four small prime exponents are excluded for every depth. -/
theorem no_small_prime_power (n : ℕ) {k : ℕ}
    (hk : k = 2 ∨ k = 3 ∨ k = 5 ∨ k = 7) (x : ℤ) :
    (state ℤ n).2 ≠ x ^ k ∧ (state ℤ n).2 ≠ -(x ^ k) := by
  rcases hk with rfl | rfl | rfl | rfl
  · exact noSquare n x
  · exact noCube n x
  · exact noFifth n x
  · exact noSeventh n x

#print axioms no_small_prime_power
end ABCResearch.OrbitSmallPowers
