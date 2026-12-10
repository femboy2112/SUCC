import Std

namespace CausalVacuum

/-- A common numerator divisor on a modulus where the lag sum is a unit. -/
theorem exteriorDivisor
    (modulus denominator lagSum left right inverse correction : Int)
    (unit : inverse * lagSum + modulus * correction = 1)
    (leftDivides : modulus ∣ denominator + lagSum * left)
    (rightDivides : modulus ∣ denominator + lagSum * right) :
    modulus ∣ left - right := by
  have dividesDiff := Int.dvd_sub leftDivides rightDivides
  have dividesLagDiff : modulus ∣ lagSum * (left - right) := by
    rw [Int.mul_sub]
    have identity :
        denominator + lagSum * left - (denominator + lagSum * right) =
          lagSum * left - lagSum * right := by omega
    exact identity ▸ dividesDiff
  have dividesUnitDiff : modulus ∣
      (inverse * lagSum + modulus * correction) * (left - right) := by
    rw [Int.add_mul, Int.mul_assoc, Int.mul_assoc]
    exact Int.dvd_add
      (Int.dvd_trans dividesLagDiff (Int.dvd_mul_left inverse _))
      (Int.dvd_mul_right _ _)
  simpa [unit] using dividesUnitDiff

/-- A residue class has at most one representative in an interval
of diameter strictly smaller than the modulus. -/
theorem distinctInShortInterval (modulus left right : Int)
    (positive : 0 < modulus)
    (lower : -modulus < left - right) (upper : left - right < modulus)
    (divides : modulus ∣ left - right) : left = right := by
  obtain ⟨k, hk⟩ := divides
  by_cases hplus : 0 < k
  · have km : 1 ≤ k := by omega
    have bound := Int.mul_le_mul_of_nonneg_left km (Int.le_of_lt positive)
    rw [Int.mul_one] at bound
    omega
  · by_cases hminus : k < 0
    · have km : k ≤ -1 := by omega
      have bound := Int.mul_le_mul_of_nonneg_left km (Int.le_of_lt positive)
      rw [Int.mul_neg, Int.mul_one] at bound
      omega
    · have zero : k = 0 := by omega
      rw [zero, Int.mul_zero] at hk
      omega

/-- On a frozen residue packet larger than two lag terms, congruence up to
sign implies an exact signed equality of those terms. -/
theorem frozenPacketComparison (modulus left right : Int)
    (positive : 0 < modulus)
    (leftPositive : 0 < left) (rightPositive : 0 < right)
    (small : left + right < modulus)
    (alias : modulus ∣ left - right ∨ modulus ∣ left + right) :
    left = right := by
  rcases alias with h | h
  · exact distinctInShortInterval modulus left right positive
      (by omega) (by omega) h
  · have equal := distinctInShortInterval modulus left (-right) positive
      (by omega) (by omega) (by simpa [Int.sub_neg] using h)
    omega

end CausalVacuum

#print axioms CausalVacuum.exteriorDivisor
#print axioms CausalVacuum.distinctInShortInterval
#print axioms CausalVacuum.frozenPacketComparison
