/-!
Two structural steps of ASC-F5. An observable may already be an equivalence
class modulo almost-everywhere equality. Analytic estimates and ergodicity
of the specific BBP clock are separate inputs.
-/
namespace Ascensio.Deck

universe u v

/-- The time pullback reflects constants. The deck pullback has only constant
    fixed points. Postcomposition by the radix commutes with pullback.
    A nontrivial deck rotation killed by the radix obstructs a joint lift. -/
theorem no_joint (O : Type u) (constant : O → Prop)
    (time deck radix rotation : O → O)
    (reflects : ∀ g, constant (time g) → constant g)
    (ergodic : ∀ g, deck g = g → constant g)
    (fixes : ∀ g, constant g → deck g = g)
    (natural : ∀ g, deck (radix g) = radix (deck g))
    (kills : ∀ g, radix (rotation g) = radix g)
    (free : ∀ g, rotation g ≠ g) :
    ¬ ∃ g, time g = radix g ∧ deck g = rotation g := by
  rintro ⟨g, ht, hd⟩
  have inv : deck (time g) = time g := by
    rw [ht, natural, hd, kills]
  exact free g (hd.symm.trans (fixes g (reflects g (ergodic (time g) inv))))

/-- A two-sheeted lift with the lower section identified. -/
structure Cover (X : Type u) (Y : Type v) where
  lower : X → Y
  other : Y → Y
  project : Y → X
  sectionLaw : ∀ x, project (lower x) = x
  involution : ∀ y, other (other y) = y
  same : ∀ y, project (other y) = project y
  sheets : ∀ y, y = lower (project y) ∨ y = other (lower (project y))

def iterate {X : Type u} (f : X → X) (x : X) : Nat → X
  | 0 => x
  | n + 1 => f (iterate f x n)

/-- A switch forces an actual simultaneous endpoint. The two clocks need
    only commute with projection and the exchange of the sheets. -/
theorem meeting {X : Type u} {Y : Type v} (c : Cover X Y)
    (lo : X → X) (hi : Y → Y)
    (proj : ∀ y, c.project (hi y) = lo (c.project y))
    (flip : ∀ y, hi (c.other y) = c.other (hi y))
    (x : X) (n : Nat)
    (switch : iterate hi (c.lower x) n ≠ c.lower (iterate lo x n)) :
    iterate hi (c.other (c.lower x)) n = c.lower (iterate lo x n) := by
  have hp : c.project (iterate hi (c.lower x) n) = iterate lo x n := by
    clear switch
    induction n with
    | zero => exact c.sectionLaw x
    | succ n ih => rw [iterate, proj, ih, iterate]
  have hf : iterate hi (c.other (c.lower x)) n = c.other (iterate hi (c.lower x) n) := by
    clear switch hp
    induction n with
    | zero => rfl
    | succ n ih => rw [iterate, ih, flip, iterate]
  have h := c.sheets (iterate hi (c.lower x) n)
  rw [hp] at h
  rw [hf, h.resolve_left switch, c.involution]

end Ascensio.Deck
