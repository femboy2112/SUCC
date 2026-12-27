/-!
Ascensio. Equality in the lawful coequalizer and its observation by an ambient
carrier. This uses the quotient of an arbitrary directed edge relation.
A path in its symmetric closure does not certify a forward execution.
-/
namespace Ascensio

universe u v w
variable {X : Type u} {Y : Type v} {Z : Type w} (edge : X → X → Prop)

def projection : X → Quot edge := Quot.mk edge

def Invariant (f : X → Y) : Prop := ∀ x y, edge x y → f x = f y

def descend (f : X → Y) (hf : Invariant edge f) : Quot edge → Y :=
  Quot.lift f (fun {x y} h => hf x y h)

theorem unique (f : X → Y) (hf : Invariant edge f) (g : Quot edge → Y)
    (hg : ∀ x, g (projection edge x) = f x) : g = descend edge f hf := by
  funext q
  exact Quot.inductionOn q hg

/-- Lifting every ambient contact is equivalent to faithful component detection. -/
theorem detects (p : X → Z) (hp : Invariant edge p) :
    (∀ a b, descend edge p hp a = descend edge p hp b → a = b) ↔
    (∀ x y, p x = p y → projection edge x = projection edge y) := by
  constructor
  · intro inj x y e
    exact inj (projection edge x) (projection edge y) e
  · intro lift a b
    induction a using Quot.inductionOn with
    | _ x =>
      induction b using Quot.inductionOn with
      | _ y => exact lift x y

/-- An explicit invariant test separates every unfilled contact. -/
theorem distinguish (x y : X) :
    projection edge x ≠ projection edge y ↔
    ∃ test : X → Prop, Invariant edge test ∧ test x ∧ ¬ test y := by
  constructor
  · intro ne
    refine ⟨fun z => projection edge x = projection edge z, ?_, rfl, ne⟩
    intro a b h
    exact congrArg (fun q => projection edge x = q) (Quot.sound h)
  · rintro ⟨test, ht, tx, ny⟩ e
    have eq : test x = test y := congrArg (descend edge test ht) e
    exact ny (eq ▸ tx)

/-- A deterministic lawful map descends iff each generating pair is filled.
    Checking all pairs in the equivalence closure is unnecessary. -/
theorem generated_descent (step : X → X) :
    (∃ d : Quot edge → Quot edge, ∀ x, d (projection edge x) = projection edge (step x)) ↔
    (∀ x y, edge x y → projection edge (step x) = projection edge (step y)) := by
  constructor
  · rintro ⟨d, hd⟩ x y h
    rw [← hd, ← hd]
    exact congrArg d (Quot.sound h)
  · intro h
    exact ⟨descend edge (fun x => projection edge (step x)) h, fun _ => rfl⟩

/-- The one-sided arithmetic ray. Its first edge coequalizes 0 and 1.
    Propagation across all lawful generators is precisely total connectivity. -/
theorem ray (r : Nat → Nat → Prop) (root : projection r 0 = projection r 1) :
    (∀ x y, r x y → projection r (x+1) = projection r (y+1)) ↔
    (∀ n, projection r 0 = projection r n) := by
  constructor
  · intro h
    obtain ⟨d, hd⟩ := (generated_descent r Nat.succ).mpr h
    intro n
    induction n with
    | zero => rfl
    | succ k ih =>
      exact root.trans ((hd 0).symm.trans ((congrArg d ih).trans (hd k)))
  · intro h x y _
    exact (h (x+1)).symm.trans (h (y+1))

/-- Allow every index type, including an empty observation family. -/
theorem joint {I : Type v} {Report : I → Type w} (read : ∀ i, X → Report i) (x y : X) :
    projection (fun a b => ∀ i, read i a = read i b) x =
    projection (fun a b => ∀ i, read i a = read i b) y ↔
    ∀ i, read i x = read i y := by
  constructor
  · intro e i
    exact congrArg (descend (fun a b => ∀ j, read j a = read j b)
      (read i) (fun _ _ h => h i)) e
  · intro h
    exact Quot.sound (r := fun a b => ∀ j, read j a = read j b) h

inductive Walk (rel : X → X → Prop) (x : X) : X → Prop where
  | here : Walk rel x x
  | forward {a b} : Walk rel x a → rel a b → Walk rel x b
  | back {a b} : Walk rel x a → rel b a → Walk rel x b

theorem zigzag (x y : X) :
    projection edge x = projection edge y ↔ Walk edge x y := by
  constructor
  · intro e
    have h : Invariant edge (Walk edge x) := by
      intro a b r
      exact propext ⟨fun p => p.forward r, fun p => p.back r⟩
    have eq : Walk edge x x = Walk edge x y :=
      congrArg (descend edge (Walk edge x) h) e
    exact Eq.mp eq Walk.here
  · intro p
    induction p with
    | here => rfl
    | forward _ h ih => exact ih.trans (Quot.sound h)
    | back _ h ih => exact ih.trans (Quot.sound h).symm

end Ascensio
