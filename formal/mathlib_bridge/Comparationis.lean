/-
COMPARATIONIS: exact observer defect accounting in a finite or formal
coefficient chart. No assertion about arithmetic comparison faithfulness.
-/
import Mathlib.Algebra.CharP.Basic
import Mathlib.Data.Nat.Cast.Basic
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic

namespace SUCC.Comparationis

/-- The integer observer's visible digit and complementary carry. -/
def digitLedger (m x : ℕ) : ℕ × ℕ := (x % m, x / m)

def restore (m : ℕ) (a : ℕ × ℕ) : ℕ := a.1 + m * a.2

theorem digit_restore (m x : ℕ) : restore m (digitLedger m x) = x := by
  exact Nat.mod_add_div x m

theorem digit_ledger_injective (m : ℕ) : Function.Injective (digitLedger m) := by
  intro x y h
  have hh := congrArg (restore m) h
  simpa only [digit_restore] using hh

theorem digit_collision (m : ℕ) (hm : 0 < m) :
    0 % m = m % m ∧ (0 : ℕ) ≠ m := by
  constructor
  · simp
  · omega

/-- The coefficient of z^n in z du/dz, not the normalized logarithm. -/
def eulerD {K : Type*} [Semiring K] (u : ℕ → K) (n : ℕ) : K :=
  (n : K) * u n

section PrimeObserver
variable {K : Type*} [Field K] (p : ℕ) [CharP K p]

/-- Exact invisible kernel: degrees divisible by the characteristic.
    In a field of positive characteristic p, non-p-divisible degrees
    retain their coefficients. Applies to every formal coefficient. -/
theorem invisible_iff (u : ℕ → K) :
    (∀ n, eulerD u n = 0) ↔ (∀ n, ¬ p ∣ n → u n = 0) := by
  constructor
  · intro h n hn
    have hc : (n : K) ≠ 0 := by
      intro hz
      exact hn ((CharP.cast_eq_zero_iff K p n).mp hz)
    have hn' : (n : K) * u n = 0 := h n
    exact (mul_eq_zero.mp hn').resolve_left hc
  · intro h n
    by_cases hn : p ∣ n
    · have hc : (n : K) = 0 := (CharP.cast_eq_zero_iff K p n).mpr hn
      simp [eulerD, hc]
    · simp [eulerD, h n hn]

/-- Substitution z -> z^p at the level of all coefficient arrays. -/
def expand (v : ℕ → K) (n : ℕ) : K :=
  if p ∣ n then v (n / p) else 0

theorem expanded_invisible (v : ℕ → K) :
    ∀ n, eulerD (expand p v) n = 0 := by
  apply (invisible_iff p _).mpr
  intro n hn
  simp [expand, hn]

theorem invisible_expands (u : ℕ → K) (h : ∀ n, eulerD u n = 0) :
    expand p (fun j => u (p*j)) = u := by
  funext n
  by_cases hn : p ∣ n
  · have he : p * (n / p) = n := by
      rw [Nat.mul_comm, Nat.div_mul_cancel hn]
    simp [expand, hn, he]
  · have hzero := (invisible_iff p u).mp h n hn
    simp [expand, hn, hzero]

theorem hidden_signal :
    ∃ u : ℕ → K, (∀ n, eulerD u n = 0) ∧ u p = 1 ∧ u 0 = 1 := by
  let u : ℕ → K := fun n => if n = 0 ∨ n = p then 1 else 0
  refine ⟨u, ?_, ?_, ?_⟩
  · apply (invisible_iff p u).mpr
    intro n hn
    have hn0 : n ≠ 0 := by
      intro hn0
      subst n
      exact hn (dvd_zero p)
    have hnp : n ≠ p := by
      intro hnp
      subst n
      exact hn (dvd_refl p)
    simp [u, hn0, hnp]
  · simp [u]
  · simp [u]

end PrimeObserver

/-- The completed native H=2E collapses completely in characteristic two.
    Keep E separately; its reduction need not be zero. -/
theorem two_blinds_native {K : Type*} [Field K] [CharP K 2] (e : ℕ → K) :
    ∀ n, (2 : K) * e n = 0 := by
  have h : (2 : K) = 0 := (CharP.cast_eq_zero_iff K 2 2).mpr (dvd_refl 2)
  intro n
  rw [h, zero_mul]

/-- Fiber equality for two transformations on one marked source. -/
theorem common_ledger_faithful {S V C : Type*} (visible : S → V)
    (carry : S → C)
    (h : ∀ x y, visible x = visible y → carry x = carry y → x = y) :
    Function.Injective (fun x => (visible x, carry x)) := by
  intro x y he
  exact h x y (congrArg Prod.fst he) (congrArg Prod.snd he)

section CarryCocycle

variable {G Q : Type*} [CommGroup G] [CommGroup Q]

-- A chosen comparison section need not respect multiplication. The precise
-- difference is the complementary group-valued carry.
def correction (s : Q → G) (a b : Q) : G :=
  s a * s b * (s (a*b))⁻¹

theorem correction_kernel (q : G →* Q) (s : Q → G)
    (hs : ∀ a, q (s a) = a) (a b : Q) :
    q (correction s a b) = 1 := by
  simp only [correction, map_mul, map_inv, hs]
  group

theorem correction_cocycle (s : Q → G) (a b c : Q) :
    correction s a b * correction s (a*b) c =
      correction s b c * correction s a (b*c) := by
  unfold correction
  rw [mul_assoc a b c]
  calc
    _ = (s a * s b * s c * (s (a*(b*c)))⁻¹) *
          ((s (a*b))⁻¹ * s (a*b)) := by ac_rfl
    _ = (s a * s b * s c * (s (a*(b*c)))⁻¹) *
          ((s (b*c))⁻¹ * s (b*c)) := by simp
    _ = _ := by ac_rfl

end CarryCocycle

#print axioms digit_restore
#print axioms digit_ledger_injective
#print axioms digit_collision
#print axioms invisible_iff
#print axioms expanded_invisible
#print axioms invisible_expands
#print axioms hidden_signal
#print axioms two_blinds_native
#print axioms common_ledger_faithful
#print axioms correction_kernel
#print axioms correction_cocycle

end SUCC.Comparationis
