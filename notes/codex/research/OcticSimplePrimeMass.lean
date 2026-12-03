import Mathlib

/-! A primewise certificate for converting square- and cube-base
    estimates into a lower bound for primes of exact valuation one.
    This file takes no determinant estimate as a formalized theorem. -/
namespace OcticSimplePrimeMass

theorem exponent_bound (v : ℕ) :
    v ≤ (if v = 1 then 1 else 0) + 2 * (v / 2) + v / 3 := by
  split_ifs <;> omega

/-- Instantiate the finite set with the prime divisors of an integer and
    the exponents with its valuations. The result is a divisibility, which
    is stronger than the required size inequality. -/
theorem multiplicative_bound (s : Finset ℕ) (v : ℕ → ℕ) :
    (∏ p ∈ s, p ^ v p) ∣
      (∏ p ∈ s, p ^ (if v p = 1 then 1 else 0)) *
      (∏ p ∈ s, p ^ (v p / 2)) ^ 2 *
      (∏ p ∈ s, p ^ (v p / 3)) := by
  classical
  have he (p : ℕ) :
      p ^ v p ∣
        p ^ (if v p = 1 then 1 else 0) * (p ^ (v p / 2)) ^ 2 * p ^ (v p / 3) := by
    rw [← pow_mul, Nat.mul_comm (v p / 2) 2, ← pow_add, ← pow_add]
    exact pow_dvd_pow p (exponent_bound (v p))
  rw [← Finset.prod_pow, ← Finset.prod_mul_distrib, ← Finset.prod_mul_distrib]
  exact Finset.prod_dvd_prod_of_dvd _ _ fun p _ ↦ he p

theorem large_simple_prime_exponent :
    (8 : ℚ) - 2 * (631 / 200) - 317 / 200 = 21 / 200 := by norm_num

end OcticSimplePrimeMass
