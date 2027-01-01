import Mathlib.Tactic

/-! Scalar interfaces of LIMITIS ARITHMETICI, not the analytic integral or
arithmetic independence theorem. -/

namespace SUCC.LimitisArithmetici

variable {K : Type*} [Field K]

/-- Each source port change retains the opposite signed compensation. -/
theorem signed_transfer (x h d : K) :
    (x + d) + (h - d) = x + h := by ring

/-- Commuting one tick with a fractional block forces its scalar q-sum. -/
theorem forced_block (p q a : K) (hq : q ≠ 1)
    (h : a + p = 1 + q * a) : a = (1-p)/(1-q) := by
  have hn : 1-q ≠ 0 := sub_ne_zero.mpr (Ne.symm hq)
  apply (eq_div_iff hn).mpr
  linear_combination h

theorem qsum_cocycle (p r q : K) (hq : q ≠ 1) :
    (1-p)/(1-q) + p*((1-r)/(1-q)) = (1-p*r)/(1-q) := by
  have hn : 1-q ≠ 0 := sub_ne_zero.mpr (Ne.symm hq)
  field_simp [hn]
  <;> ring

/-- Affine coordinate change and contragredient covector transport. -/
theorem affine_pairing (a b d x y c : K) :
    (a-d*c) + b*x + d*(y+c) = a+b*x+d*y := by ring

theorem affine_composition (y c e : K) :
    (y+c)+e = y+(c+e) := by ring

theorem affine_inverse (y c : K) : (y+c)-c = y := by ring

/-- Shared pole-independent logarithmic jet cancels in an odd reflected row. -/
theorem odd_reflected_row (j m n : K) :
    (j + m) - (j + n) = m - n := by ring

/-- An even reflected row doubles the common jet and retains both shifts. -/
theorem even_reflected_row (j m n : K) :
    (j + m) + (j + n) = 2*j + m + n := by ring

#print axioms odd_reflected_row
#print axioms even_reflected_row
#print axioms signed_transfer
#print axioms forced_block
#print axioms qsum_cocycle
#print axioms affine_pairing
#print axioms affine_composition
#print axioms affine_inverse

end SUCC.LimitisArithmetici
