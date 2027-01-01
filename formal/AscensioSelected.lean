/-!
# Ascensio V finite controls

The two-report obstruction uses an explicit collision. The communication lemma
takes one representative per target outcome in a single receiver fiber. The
arithmetic theorem takes a signed carry inequality and a paid scale inequality
as inputs. Deriving them from the genuine Collatz history is the paper step.
-/
namespace AscensioSelected

theorem twoReportObstruction {R S F T : Type}
    (s : R → S) (f : R → F) (target : R → T) {left right : R}
    (hs : s left = s right) (hf : f left = f right)
    (different : target left ≠ target right) :
    ¬ ∃ decode : S × F → T, ∀ r, decode (s r, f r) = target r := by
  rintro ⟨decode, h⟩
  apply different
  rw [← h left, ← h right, hs, hf]

/-- Distinct target representatives in one old fiber require distinct symbols. -/
theorem auxiliaryInjective {R Report Target Symbol Index : Type}
    (observe : R → Report) (target : R → Target) (encode : R → Symbol)
    (decode : Report → Symbol → Target) (representative : Index → R) (c : Report)
    (sameReport : ∀ i, observe (representative i) = c)
    (differentTargets : ∀ i j, target (representative i) = target (representative j) → i = j)
    (correct : ∀ r, decode (observe r) (encode r) = target r) :
    ∀ i j, encode (representative i) = encode (representative j) → i = j := by
  intro i j h
  apply differentTargets
  rw [← correct (representative i), ← correct (representative j), sameReport, sameReport, h]

/-- The integer paid-return bound from its two explicit rational inequalities. -/
theorem paidReturnRankBound (r next numerator denominator : Nat)
    (scale : 16 * denominator ≤ 3 * numerator)
    (carry : (2 * next + 1) * numerator < (2 * r + 2) * denominator) :
    16 * next + 6 ≤ 3 * r := by
  have scaled : (16 * (2 * next + 1)) * denominator <
      (3 * (2 * r + 2)) * denominator := calc
    _ = (2 * next + 1) * (16 * denominator) := by ac_rfl
    _ ≤ (2 * next + 1) * (3 * numerator) := Nat.mul_le_mul_left _ scale
    _ = 3 * ((2 * next + 1) * numerator) := by ac_rfl
    _ < 3 * ((2 * r + 2) * denominator) := Nat.mul_lt_mul_of_pos_left carry (by decide)
    _ = _ := by ac_rfl
  have cancelled := Nat.lt_of_mul_lt_mul_right scaled
  omega

end AscensioSelected
