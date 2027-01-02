import Std

/-! Integral signed-history normalizer, without Mathlib or extra axioms.
The input coordinate function must come from a checked arithmetic diagram.
This file proves the presentation and chronological transport, not the construction
of XXIX's actual comparison category nor any transcendence statement. -/
namespace CUCCNormalization

abbrev Vec (ι : Type) := ι → Int

def zero : Vec ι := fun _ => 0
def plus (v w : Vec ι) : Vec ι := fun i => v i + w i
def times (a : Int) (v : Vec ι) : Vec ι := fun i => a * v i

inductive Atom (ι : Type) where
  | marked (address : Nat) (coeff : Vec ι)
  | anchor (coeff : Vec ι)

def Atom.value : Atom ι → Vec ι
  | .marked _ v => v
  | .anchor v => v

def normal : List (Atom ι) → Vec ι
  | [] => zero
  | a :: h => plus a.value (normal h)

-- Elementary coend rewrites on a signed history, plus their equivalence closure.
-- Carried source records are kept externally, not erased from the input receipt.
inductive Law : List (Atom ι) → List (Atom ι) → Prop where
  | refl (h) : Law h h
  | symm : Law h k → Law k h
  | trans : Law h k → Law k l → Law h l
  | move (id : Nat) (v : Vec ι) (h) :
      Law (.marked id v :: h) (.anchor v :: h)
  | merge (v w : Vec ι) (h) :
      Law (.anchor v :: .anchor w :: h) (.anchor (plus v w) :: h)
  | neutral (h) : Law (.anchor zero :: h) h
  | cons (a : Atom ι) : Law h k → Law (a :: h) (a :: k)

theorem normal_sound (r : Law (ι := ι) h k) : normal h = normal k := by
  induction r with
  | refl => rfl
  | symm _ ih => exact ih.symm
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂
  | move => rfl
  | merge =>
      funext i
      simp [normal, Atom.value, plus, Int.add_assoc]
  | neutral =>
      funext i
      simp [normal, Atom.value, plus, zero]
  | cons _ _ ih => simp only [normal, ih]

theorem anchor_complete (h : List (Atom ι)) :
    Law h [.anchor (normal h)] := by
  induction h with
  | nil => exact Law.symm (Law.neutral [])
  | cons a h ih =>
      apply Law.trans (Law.cons a ih)
      cases a with
      | anchor v => exact Law.merge v (normal h) []
      | marked id v =>
          exact Law.trans (Law.move id v [.anchor (normal h)])
            (Law.merge v (normal h) [])

theorem normalization_iff (h k : List (Atom ι)) :
    Law h k ↔ normal h = normal k := by
  constructor
  · exact normal_sound
  · intro e
    exact Law.trans (anchor_complete h)
      (e ▸ Law.symm (anchor_complete k))

theorem terminal_zero_iff (h : List (Atom ι)) :
    Law h [] ↔ normal h = zero := normalization_iff h []

-- Morphisms m : V -> U are not chosen from equality of observed numbers:
-- they have to commute with every declared operator in the source diagram.
theorem matrix_coefficient_move {A V U : Type}
    (actV : A → V → V) (actU : A → U → U) (m : V → U)
    (h : ∀ a x, m (actV a x) = actU a (m x))
    (x : V) (ω : U → Int) :
    (fun a => ω (actU a (m x))) = (fun a => (ω ∘ m) (actV a x)) := by
  funext a
  exact congrArg ω (h a x).symm

-- Specialize m_x : A -> V, a |-> a*x to the unit of a unital action.
theorem regular_unit_normalization {A V : Type}
    (mul : A → A → A) (one : A) (action : A → V → V)
    (rightUnit : ∀ a, mul a one = a)
    (x : V) (ω : V → Int) :
    (fun a => ω (action (mul a one) x)) = (fun a => ω (action a x)) := by
  funext a
  rw [rightUnit]

def scaleAtom (c : Int) : Atom ι → Atom ι
  | .marked id v => .marked id (times c v)
  | .anchor v => .anchor (times c v)

def scale (c : Int) (h : List (Atom ι)) := h.map (scaleAtom c)

theorem normal_append (h k : List (Atom ι)) :
    normal (h ++ k) = plus (normal h) (normal k) := by
  induction h with
  | nil =>
      funext i
      simp [normal, zero, plus]
  | cons a h ih =>
      change plus a.value (normal (h ++ k)) = plus (plus a.value (normal h)) (normal k)
      rw [ih]
      funext i
      simp [plus, Int.add_assoc]

theorem normal_scale (c : Int) (h : List (Atom ι)) :
    normal (scale c h) = times c (normal h) := by
  induction h with
  | nil =>
      funext i
      simp [scale, normal, times, zero]
  | cons a h ih =>
      change plus (scaleAtom c a).value (normal (scale c h)) =
        times c (plus a.value (normal h))
      rw [ih]
      cases a <;> funext i <;>
        simp [scaleAtom, Atom.value, plus, times, Int.mul_add]

-- A finite sequence of (clock multiplier, input history).
-- The normalized recurrence uses exactly the same multipliers and origin.
def gammaHistory (seed : List (Atom ι)) :
    List (Int × List (Atom ι)) → List (Atom ι)
  | [] => seed
  | (c,h) :: t => gammaHistory (scale c seed ++ h) t

def gammaValue (seed : Vec ι) :
    List (Int × List (Atom ι)) → Vec ι
  | [] => seed
  | (c,h) :: t => gammaValue (plus (times c seed) (normal h)) t

theorem gamma_commutes (seed : List (Atom ι))
    (t : List (Int × List (Atom ι))) :
    normal (gammaHistory seed t) = gammaValue (normal seed) t := by
  induction t generalizing seed with
  | nil => rfl
  | cons a t ih =>
      rcases a with ⟨c,h⟩
      simp only [gammaHistory, gammaValue]
      rw [ih, normal_append, normal_scale]

-- Divisibility chart: original coordinates must be carried even when a residue
-- vanishes. A primitive Bezout certificate supplies a lawful integral section.
theorem bezout_section (p q a b x : Int) (certificate : p*a + q*b = 1) :
    p*(a*x) + q*(b*x) = x := by
  rw [← Int.mul_assoc, ← Int.mul_assoc, ← Int.add_mul, certificate, Int.one_mul]

theorem normalized_carry_zero (h : List (Atom ι)) :
    normal (h ++ scale (-1) [.anchor (normal h)]) = zero := by
  rw [normal_append, normal_scale]
  funext i
  simp [normal, Atom.value, plus, times, zero]
  omega

theorem normalized_carry_law (h : List (Atom ι)) :
    Law (h ++ scale (-1) [.anchor (normal h)]) [] :=
  (terminal_zero_iff _).2 (normalized_carry_zero h)

theorem nonunit_observer_collision :
    ((16 : Int) * 1) % 2 = ((16 : Int) * 0) % 2 ∧
    (1 : Int) % 2 ≠ (0 : Int) % 2 := by decide

#print axioms normalization_iff
#print axioms gamma_commutes
#print axioms matrix_coefficient_move
#print axioms bezout_section
#print axioms normalized_carry_law
#print axioms nonunit_observer_collision
end CUCCNormalization
