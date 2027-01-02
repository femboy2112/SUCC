/-
GERMINIS: characteristic-zero formal coefficient coordinates.
Positive degree d = n+1 is addressed by n : Nat. The constant coefficient
of a normalized unit is implicitly 1; the constant log/Euler coefficient
is implicitly 0. This is not a claim about arithmetic comparison faithfulness.
-/
import Mathlib.Algebra.BigOperators.Ring
import Mathlib.Data.Nat.Cast.Field
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

open scoped BigOperators

namespace SUCC.Germinis

variable {K : Type*} [Field K] [CharZero K]

def scale (n : ℕ) : K := ((n + 1 : ℕ) : K)

theorem scale_ne_zero (n : ℕ) : (scale n : K) ≠ 0 := by
  unfold scale
  exact Nat.cast_ne_zero.mpr (Nat.succ_ne_zero n)

/-- Coefficient of degree n+1 in the product of the two positive parts. -/
def cross (u e : ℕ → K) (n : ℕ) : K :=
  ∑ k : Fin n, u k.val * e (n - 1 - k.val)

/-- D u = u e for a normalized formal unit and its positive Euler series. -/
def EulerRelation (u e : ℕ → K) : Prop :=
  ∀ n, scale n * u n = e n + cross u e n

/-- Solve the triangular equation for the logarithmic derivative. -/
noncomputable def unitToEuler (u : ℕ → K) (n : ℕ) : K :=
  scale n * u n - ∑ k : Fin n, u k.val * unitToEuler u (n - 1 - k.val)
termination_by n
decreasing_by
  have hk := k.isLt
  omega

/-- Solve the same equation in the other direction (formal exponential). -/
noncomputable def eulerToUnit (e : ℕ → K) (n : ℕ) : K :=
  (e n + ∑ k : Fin n, eulerToUnit e k.val * e (n - 1 - k.val)) / scale n
termination_by n
decreasing_by
  exact k.isLt

omit [CharZero K] in
theorem unitToEuler_relation (u : ℕ → K) : EulerRelation u (unitToEuler u) := by
  intro n
  have h : unitToEuler u n = scale n * u n - cross u (unitToEuler u) n := by
    unfold cross
    rw [unitToEuler]
  rw [h]
  ring

theorem eulerToUnit_relation (e : ℕ → K) : EulerRelation (eulerToUnit e) e := by
  intro n
  have h : eulerToUnit e n = (e n + cross (eulerToUnit e) e n) / scale n := by
    unfold cross
    rw [eulerToUnit]
  rw [h]
  field_simp [scale_ne_zero n]

omit [CharZero K] in
theorem euler_unique (u e f : ℕ → K)
    (he : EulerRelation u e) (hf : EulerRelation u f) : e = f := by
  funext n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    have hc : cross u e n = cross u f n := by
      unfold cross
      apply Finset.sum_congr rfl
      intro k _
      have hk := k.isLt
      rw [ih (n - 1 - k.val) (by omega)]
    have h1 := he n
    have h2 := hf n
    rw [hc] at h1
    exact add_right_cancel (h1.symm.trans h2)

theorem unit_unique (u v e : ℕ → K)
    (hu : EulerRelation u e) (hv : EulerRelation v e) : u = v := by
  funext n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    have hc : cross u e n = cross v e n := by
      unfold cross
      apply Finset.sum_congr rfl
      intro k _
      rw [ih k.val k.isLt]
    have h1 := hu n
    have h2 := hv n
    rw [hc] at h1
    exact mul_left_cancel₀ (scale_ne_zero n) (h1.trans h2.symm)

theorem euler_roundtrip (e : ℕ → K) : unitToEuler (eulerToUnit e) = e :=
  euler_unique _ _ _ (unitToEuler_relation _) (eulerToUnit_relation _)

theorem unit_roundtrip (u : ℕ → K) : eulerToUnit (unitToEuler u) = u :=
  unit_unique _ _ _ (eulerToUnit_relation _) (unitToEuler_relation _)

/-- Paper XXIX's positive logarithmic coefficients j_d. -/
noncomputable def paperLog (u : ℕ → K) : ℕ → K :=
  fun n => unitToEuler u n / scale n

noncomputable def unitOfPaper (j : ℕ → K) : ℕ → K :=
  eulerToUnit (fun n => scale n * j n)

theorem mul_div_scale (x : K) (n : ℕ) :
    scale n * (x / scale n) = x := by
  field_simp [scale_ne_zero n]

theorem div_mul_scale (x : K) (n : ℕ) :
    (scale n * x) / scale n = x := by
  field_simp [scale_ne_zero n]

theorem paper_roundtrip (j : ℕ → K) : paperLog (unitOfPaper j) = j := by
  funext n
  unfold paperLog unitOfPaper
  rw [euler_roundtrip]
  exact div_mul_scale (j n) n

theorem paper_unit_roundtrip (u : ℕ → K) : unitOfPaper (paperLog u) = u := by
  unfold unitOfPaper paperLog
  have h : (fun n => scale n * (unitToEuler u n / scale n)) = unitToEuler u := by
    funext n
    exact mul_div_scale (unitToEuler u n) n
  rw [h, unit_roundtrip]

/-- Full retained Laurent chart: nonzero leading scalar is a unit.
    A formal Laurent germ is a z^r times its normalized unit. -/
abbrev LaurentChart (K : Type*) [Field K] := ℤ × Kˣ × (ℕ → K)

noncomputable def laurentToPaper (g : LaurentChart K) : LaurentChart K :=
  ⟨g.1, g.2.1, paperLog g.2.2⟩

noncomputable def paperToLaurent (g : LaurentChart K) : LaurentChart K :=
  ⟨g.1, g.2.1, unitOfPaper g.2.2⟩

theorem laurent_paper_roundtrip (g : LaurentChart K) :
    paperToLaurent (laurentToPaper g) = g := by
  rcases g with ⟨r, a, u⟩
  simp only [laurentToPaper, paperToLaurent, paper_unit_roundtrip]

theorem paper_laurent_roundtrip (g : LaurentChart K) :
    laurentToPaper (paperToLaurent g) = g := by
  rcases g with ⟨r, a, j⟩
  simp only [laurentToPaper, paperToLaurent, paper_roundtrip]

/- Geometric factor (1-x*z)^(-1): the unnormalized positive
    coefficient array and its Euler logarithmic derivative coincide. -/
omit [CharZero K] in
theorem geometric_relation (x : K) :
    EulerRelation (fun n => x ^ (n+1)) (fun n => x ^ (n+1)) := by
  intro n
  have hc : cross (fun k => x ^ (k+1)) (fun k => x ^ (k+1)) n =
      (n : K) * x ^ (n+1) := by
    unfold cross
    calc
      (∑ k : Fin n, x ^ (k.val+1) * x ^ ((n-1-k.val)+1)) =
          ∑ _k : Fin n, x ^ (n+1) := by
        apply Finset.sum_congr rfl
        intro k _
        rw [← pow_add]
        have hk := k.isLt
        congr 1
        omega
      _ = _ := by simp [nsmul_eq_mul]
  rw [hc]
  unfold scale
  rw [Nat.cast_succ]
  ring

omit [CharZero K] in
theorem geometric_paper (x : K) :
    paperLog (fun n => x ^ (n+1)) = (fun n => x ^ (n+1) / scale n) := by
  have he := euler_unique _ _ _ (unitToEuler_relation (fun n => x ^ (n+1)))
    (geometric_relation x)
  unfold paperLog
  rw [he]

/-- The native emission is twice the Euler derivative of the companion. -/
noncomputable def paperToNative (j : ℕ → K) : ℕ → K :=
  fun n => 2 * (scale n * j n)

noncomputable def nativeToPaper (h : ℕ → K) : ℕ → K :=
  fun n => h n / (2 * scale n)

theorem two_ne_zero' : (2 : K) ≠ 0 := by norm_num

theorem native_paper_roundtrip (j : ℕ → K) :
    nativeToPaper (paperToNative j) = j := by
  funext n
  unfold nativeToPaper paperToNative
  field_simp [scale_ne_zero n, two_ne_zero' (K := K)]
  ring

theorem paper_native_roundtrip (h : ℕ → K) :
    paperToNative (nativeToPaper h) = h := by
  funext n
  unfold nativeToPaper paperToNative
  field_simp [scale_ne_zero n, two_ne_zero' (K := K)]
  ring

theorem native_unit_intertwiner (u : ℕ → K) (n : ℕ) :
    paperToNative (paperLog u) n = 2 * unitToEuler u n := by
  unfold paperToNative paperLog
  rw [mul_div_scale]

noncomputable def laurentToNative (g : LaurentChart K) : LaurentChart K :=
  ⟨g.1, g.2.1, paperToNative (paperLog g.2.2)⟩

noncomputable def nativeToLaurent (g : LaurentChart K) : LaurentChart K :=
  ⟨g.1, g.2.1, unitOfPaper (nativeToPaper g.2.2)⟩

theorem laurent_native_roundtrip (g : LaurentChart K) :
    nativeToLaurent (laurentToNative g) = g := by
  rcases g with ⟨r, a, u⟩
  simp only [nativeToLaurent, laurentToNative, native_paper_roundtrip,
    paper_unit_roundtrip]

theorem native_laurent_roundtrip (g : LaurentChart K) :
    laurentToNative (nativeToLaurent g) = g := by
  rcases g with ⟨r, a, h⟩
  simp only [nativeToLaurent, laurentToNative, paper_roundtrip,
    paper_native_roundtrip]

noncomputable def laurentNativeEquiv : LaurentChart K ≃ LaurentChart K where
  toFun := laurentToNative
  invFun := nativeToLaurent
  left_inv := laurent_native_roundtrip
  right_inv := native_laurent_roundtrip

/-- The marked product is a product with the *same* immutable witness,
    not independent marginals. Scalar jets cannot invent that witness. -/
noncomputable def markedNativeEquiv (M : Type*) :
    (M × LaurentChart K) ≃ (M × LaurentChart K) where
  toFun := fun g => (g.1, laurentToNative g.2)
  invFun := fun g => (g.1, nativeToLaurent g.2)
  left_inv := by intro g; simp [laurent_native_roundtrip]
  right_inv := by intro g; simp [native_laurent_roundtrip]

theorem marked_witness_kept (M : Type*) (g : M × LaurentChart K) :
    (markedNativeEquiv M g).1 = g.1 := rfl

/-- The spectral eigenvalue of 2D+I on z^r; not the native JA generator. -/
def oddRail (r : ℤ) : ℤ := 2*r+1

theorem odd_rail_injective : Function.Injective oddRail := by
  intro a b h
  unfold oddRail at h
  omega

theorem odd_rail_range (m : ℤ) : (∃ r, oddRail r = m) ↔ m % 2 = 1 := by
  constructor
  · rintro ⟨r, hr⟩
    unfold oddRail at hr
    omega
  · intro hm
    refine ⟨m / 2, ?_⟩
    unfold oddRail
    omega

/-- z -> -z transports degree d by (-1)^d; scalar multiplication commutes. -/
noncomputable def reflect (j : ℕ → K) : ℕ → K :=
  fun n => (-1 : K) ^ (n+1) * j n

omit [CharZero K] in
theorem reflection_intertwines (j : ℕ → K) :
    paperToNative (reflect j) = reflect (paperToNative j) := by
  funext n
  unfold paperToNative reflect
  ring

def oddPart (j : ℕ → K) : ℕ → K := fun n =>
  if n % 2 = 0 then j n else 0
def evenPart (j : ℕ → K) : ℕ → K := fun n =>
  if n % 2 = 0 then 0 else j n

omit [CharZero K] in
theorem parity_recovers (j : ℕ → K) (n : ℕ) :
    oddPart j n + evenPart j n = j n := by
  unfold oddPart evenPart
  split <;> simp_all

def evenWitness : ℕ → K := fun n => if n = 1 then 1 else 0

theorem odd_part_loses_degree_two :
    oddPart (evenWitness (K := K)) = (fun _ => 0) ∧
    evenWitness (K := K) 1 ≠ 0 := by
  constructor
  · funext n
    by_cases hn : n = 1
    · subst n
      simp [oddPart]
    · simp [oddPart, evenWitness, hn]
  · simp [evenWitness]

/-- ES original signed Cayley emission. The orientation i is included
    in x_e=i*a_e, so the field-level statement needs no complex limit. -/
noncomputable def moment {m : ℕ} (x c : Fin m → K) (n : ℕ) : K :=
  ∑ k : Fin m, c k * x k ^ (n+1)

noncomputable def spectralPaper {m : ℕ} (x c : Fin m → K) : ℕ → K :=
  fun n => moment x c n / scale n

noncomputable def spectralNative {m : ℕ} (x c : Fin m → K) : ℕ → K :=
  fun n => 2 * moment x c n

theorem marked_spectrum_intertwiner {m : ℕ} (x c : Fin m → K) :
    paperToNative (spectralPaper x c) = spectralNative x c := by
  funext n
  unfold paperToNative spectralPaper spectralNative
  rw [mul_div_scale]

theorem marked_spectrum_inverse {m : ℕ} (x c : Fin m → K) :
    nativeToPaper (spectralNative x c) = spectralPaper x c := by
  rw [← marked_spectrum_intertwiner, native_paper_roundtrip]

/- Nonformal pointwise identity on the same marked Cayley atom. -/
omit [CharZero K] in
theorem cayley_atom (x : K) (h : 1 - x ≠ 0) :
    (1 + x) / (1 - x) - 1 = 2 * (x / (1 - x)) := by
  field_simp [h]
  ring

/- Laurent valuation at the seam is not part of the positive jet. -/
omit [CharZero K] in
theorem seam_kept (g : LaurentChart K) :
    (laurentToPaper g).1 = g.1 ∧ (laurentToPaper g).2.1 = g.2.1 :=
  ⟨rfl, rfl⟩

#print axioms unitToEuler_relation
#print axioms eulerToUnit_relation
#print axioms unit_roundtrip
#print axioms paper_roundtrip
#print axioms laurent_paper_roundtrip
#print axioms paper_laurent_roundtrip
#print axioms native_paper_roundtrip
#print axioms paper_native_roundtrip
#print axioms geometric_relation
#print axioms geometric_paper
#print axioms native_unit_intertwiner
#print axioms laurent_native_roundtrip
#print axioms native_laurent_roundtrip
#print axioms marked_witness_kept
#print axioms odd_rail_injective
#print axioms odd_rail_range
#print axioms reflection_intertwines
#print axioms parity_recovers
#print axioms odd_part_loses_degree_two
#print axioms marked_spectrum_intertwiner
#print axioms marked_spectrum_inverse
#print axioms cayley_atom

end SUCC.Germinis
