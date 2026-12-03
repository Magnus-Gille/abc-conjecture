import Mathlib

/-! Exact upper weights for the degree-eight fourth-power parameter cells.
    Only finite inequalities are certified, see abc_octic_fourth_power_audit.md
    for the geometric and analytic arguments. Units are 1/8000 for coordinate
    weights and 1/1000000 for counting exponents. -/
namespace OcticFourthParameters

def dimensionBound (paired : Bool) (u v j a : Nat) : Bool :=
  let t := 4 * u + v
  let d := if paired then (if j < 8 then v else u + v) else min u v
  if j = 1 then decide (a * 8000 ≥ u * 1000000)
  else if j = 9 then decide (a^9 * t^7 * 8000^9 ≥ (u*v)^8 * 1000000^9)
  else decide (a^j * t^(j-1) * d * 8000^j ≥ (u*v)^j * 1000000^j)

def certified (paired : Bool) (u v budget : Nat) (ws : List Nat) : Bool :=
  decide (ws.length = (if paired then 8 else 9)) &&
  (List.zip (List.range' 1 ws.length) ws).all
    (fun z => dimensionBound paired u v z.1 z.2) &&
  (ws.zip (ws.drop 1)).all (fun z => decide (z.1 ≥ z.2)) &&
  decide (ws.sum < budget)

-- Numerators for H, 8Ha, 8Hb on the common denominator 100^7.
def hilbertTerm (j : Nat) : Nat :=
  Nat.choose 8 j * Nat.choose 6 (j-1) * 4^(j-1)
def h : Nat := ((List.range' 1 7).map
  (fun j => hilbertTerm j * 29^j * 100^(7-j))).sum
def ha : Nat := ((List.range' 1 7).map
  (fun j => hilbertTerm j * (8-j) * 29^j * 100^(7-j))).sum
def hb : Nat := ((List.range' 1 7).map
  (fun j => hilbertTerm j * j * 29^(j-1) * 100^(8-j))).sum

theorem pairedDeterminants :
    33^7 * h * 200^8 > 350^7 * 100^7 * 63^8 ∧
    33^6 * min ha hb * 25^7 > 350^6 * 8 * 100^7 * 8^7 := by decide

-- Here total = 0.66 + max(6u, sum ws) + 8/1000000, with u=0.0525.
theorem pairedCount : certified true 420 3340 329992 [52500, 42824, 40012, 38676, 37897, 37385, 37024, 36216] = true ∧
    6 * 52500 < (329992 : Nat) := by decide

-- Extended paired range beginning at 197/200.
theorem pairedWideDeterminants :
    33^7 * h * 320000^8 > 350^7 * 100^7 * 101583^8 ∧
    33^6 * min ha hb * 35000^7 > 350^6 * 8 * 100^7 * 11287^7 := by decide

theorem pairedWideCount : certified true 420 3400 323792
    [52500, 42951, 40171, 38849, 38077, 37570, 37213, 36413] = true ∧ 6 * 52500 < (323792 : Nat) := by decide

-- Prime exponent between 27/25 and 109/100.
theorem global1 : certified false 1090 3680 998040
    [169373, 169373, 121397, 102775, 93003, 87010, 84931, 84931, 84931] = true := by decide

-- Prime exponent between 109/100 and 223/200.
theorem global2 : certified false 1115 3640 998040
    [168814, 168814, 121303, 102827, 93121, 87164, 85328, 85328, 85328] = true := by decide

-- Prime exponent between 223/200 and 23/20.
theorem global3 : certified false 1150 3540 998040
    [166323, 166323, 120032, 101970, 92464, 86625, 85233, 85233, 85233] = true := by decide

-- Prime exponent between 23/20 and 6/5.
theorem global4 : certified false 1200 3400 998040
    [162583, 162583, 118024, 100558, 91345, 85677, 84914, 84914, 84914] = true := by decide

-- Prime exponent between 6/5 and 13/10.
theorem global5 : certified false 1300 3200 998040
    [162500, 157360, 115302, 98698, 89907, 84788, 84788, 84788, 84788] = true := by decide

-- Prime exponent between 13/10 and 3/2.
theorem global6 : certified false 1500 2800 998040
    [187500, 144502, 107599, 92849, 84988, 82473, 82473, 82473, 82473] = true := by decide

-- Prime exponent between 3/2 and 2.
theorem global7 : certified false 2000 2000 998040
    [250000, 111804, 85499, 74768, 71499, 71499, 71499, 71499, 71499] = true := by decide

#print axioms pairedDeterminants
#print axioms pairedCount
#print axioms global7
end OcticFourthParameters
