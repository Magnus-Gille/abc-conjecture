import Mathlib.Tactic.Ring

/-! Finite arithmetic behind the ideal norm comparison for composite exponents.
An entry `(f,v)` represents a residue degree and a valuation at a prime ideal.
This file does not formalize ideal factorization or the affine counting theorem. -/
namespace PowerCoreArithmeticAudit

def weighted (F : ℕ → ℕ) : List (ℕ × ℕ) → ℕ
  | [] => 0
  | (f,v) :: rest => f * F v + weighted F rest

theorem exponent_decomposition (e : ℕ) (rows : List (ℕ × ℕ)) :
    weighted id rows = e * weighted (fun v => v / e) rows + weighted (fun v => v % e) rows := by
  induction rows with
  | nil => simp [weighted]
  | cons row rest ih =>
    obtain ⟨f,v⟩ := row
    simp only [weighted, id_eq]
    rw [ih]
    calc
      _ = f * (v % e + e * (v / e)) +
            (e * weighted (fun v => v / e) rest + weighted (fun v => v % e) rest) := by
        rw [Nat.mod_add_div]
      _ = _ := by ring

theorem ideal_remainder_agrees_modulo (e : ℕ) (rows : List (ℕ × ℕ)) :
    weighted id rows % e = weighted (fun v => v % e) rows % e := by
  rw [exponent_decomposition e rows, Nat.add_mod]
  simp

theorem ideal_remainder_bounded (e : ℕ) (he : 0 < e) (rows : List (ℕ × ℕ)) :
    weighted (fun v => v % e) rows ≤ (e - 1) * weighted (fun _ => 1) rows := by
  induction rows with
  | nil => simp [weighted]
  | cons row rest ih =>
    obtain ⟨f,v⟩ := row
    simp only [weighted, Nat.mul_one]
    have hv : v % e ≤ e - 1 := by have := Nat.mod_lt v he; omega
    calc
      _ ≤ f * (e - 1) + (e - 1) * weighted (fun _ => 1) rest :=
        Nat.add_le_add (Nat.mul_le_mul_left f hv) ih
      _ = _ := by ring

theorem rational_remainder_le_ideal (e : ℕ) (rows : List (ℕ × ℕ)) :
    weighted id rows % e ≤ weighted (fun v => v % e) rows := by
  rw [ideal_remainder_agrees_modulo]
  exact Nat.mod_le _ _

theorem degree_one_exact (e v : ℕ) :
    weighted id [(1,v)] % e = weighted (fun v => v % e) [(1,v)] := by
  simp [weighted]


/-- A gcd-one tuple of large valuations has a simple prime up to degree five. -/

theorem small_sum_gcd_one_has_one (l : List ℕ)
    (hp : ∀ v ∈ l, 0 < v) (hs : l.sum ≤ 4)
    (hg : l.foldr Nat.gcd 0 = 1) : 1 ∈ l := by
  by_contra hn
  have ht : ∀ v ∈ l, 2 ≤ v := by
    intro v hv
    have hp' := hp v hv
    by_contra h
    have : v = 1 := by omega
    exact hn (this ▸ hv)
  cases l with
  | nil => simp at hg
  | cons a as =>
    have ha : 2 ≤ a := ht _ (by simp)
    cases as with
    | nil => simp at hg; omega
    | cons b bs =>
      have hb : 2 ≤ b := ht _ (by simp)
      cases bs with
      | nil =>
        simp only [List.sum_cons, List.sum_nil, Nat.add_zero] at hs
        have : a = 2 ∧ b = 2 := by omega
        obtain ⟨rfl, rfl⟩ := this
        have hx : ([2, 2] : List ℕ).foldr Nat.gcd 0 ≠ 1 := by decide
        exact hx hg
      | cons c cs =>
        have hc : 2 ≤ c := ht _ (by simp)
        simp only [List.sum_cons] at hs
        omega
end PowerCoreArithmeticAudit
