/-!
AX1. The carry product on positive affine histories and its universal
extension from letters. Natural numbers hold exact unreduced numerators.
The relation below does not assert that a letter is executable.
-/
namespace Ascensio.Affine

structure Mark where
  H : Nat
  P : Nat
  C : Nat

def unit : Mark := ⟨1, 1, 0⟩

/-- Chronological concatenation. The later mark acts on the left as a map. -/
def sew (u v : Mark) : Mark :=
  ⟨v.H * u.H, u.P * v.P, v.H * u.C + u.P * v.C⟩

theorem left_unit (u : Mark) : sew unit u = u := by
  simp [unit, sew]

theorem right_unit (u : Mark) : sew u unit = u := by
  simp [unit, sew]

theorem assoc (u v w : Mark) : sew (sew u v) w = sew u (sew v w) := by
  simp [sew, Nat.mul_add, Nat.mul_assoc, Nat.add_assoc, Nat.mul_left_comm]

def relates (u : Mark) (x y : Nat) : Prop := u.P * y = u.H * x + u.C

theorem composition {u v : Mark} {x y z : Nat}
    (h : relates u x y) (k : relates v y z) : relates (sew u v) x z := by
  unfold relates at *
  change u.P * v.P * z = v.H * u.H * x + (v.H * u.C + u.P * v.C)
  rw [Nat.mul_assoc, k, Nat.mul_add, Nat.mul_left_comm u.P v.H, h]
  simp [Nat.mul_add, Nat.mul_assoc, Nat.add_assoc]

universe i
variable {A : Type i}

def fold (label : A → Mark) : List A → Mark
  | [] => unit
  | a :: rest => sew (label a) (fold label rest)

theorem singleton (label : A → Mark) (a : A) : fold label [a] = label a := by
  exact right_unit _

theorem concatenation (label : A → Mark) (u v : List A) :
    fold label (u ++ v) = sew (fold label u) (fold label v) := by
  induction u with
  | nil => exact (left_unit _).symm
  | cons a u ih => simp [fold, ih, assoc]

theorem unique (label : A → Mark) (f : List A → Mark) (h0 : f [] = unit)
    (h1 : ∀ a, f [a] = label a) (hs : ∀ u v, f (u ++ v) = sew (f u) (f v)) :
    f = fold label := by
  funext w
  induction w with
  | nil => exact h0
  | cons a w ih =>
    change f ([a] ++ w) = sew (label a) (fold label w)
    rw [hs, h1, ih]

/-- Formal letter, including a = 0. Accelerated valuation words use a ≥ 1. -/
def branch (a : Nat) : Mark := ⟨3, 2^a, 1⟩

theorem ranks (w : List Nat) :
    (fold branch w).H = 3^w.length ∧ (fold branch w).P = 2^w.sum := by
  induction w with
  | nil => simp [fold, unit]
  | cons a w ih =>
    simp [fold, sew, branch, ih.1, ih.2, Nat.pow_succ, Nat.pow_add]

theorem carry (u v : List Nat) :
    (fold branch (u ++ v)).C =
    3^v.length * (fold branch u).C + 2^u.sum * (fold branch v).C := by
  rw [concatenation]
  simp [sew, (ranks v).1, (ranks u).2]

/-- A certificate of exact odd-to-odd execution supplies more than a mark. -/
inductive Executes : List Nat → Nat → Nat → Prop where
  | nil (x : Nat) (odd : x % 2 = 1) : Executes [] x x
  | step {a x y z : Nat} {w : List Nat}
      (positive : 0 < a) (odd : x % 2 = 1) (eq : 2^a * y = 3*x+1)
      (rest : Executes w y z) : Executes (a :: w) x z

theorem replay {w : List Nat} {x y : Nat} (h : Executes w x y) :
    2^w.sum * y = 3^w.length * x + (fold branch w).C := by
  rw [← (ranks w).1, ← (ranks w).2]
  change relates (fold branch w) x y
  induction h with
  | nil => simp [relates, fold, unit]
  | step _ _ eq _ ih => exact composition (u := branch _) eq ih

def short : Bool → Mark
  | false => ⟨1, 2, 0⟩
  | true => ⟨3, 2, 1⟩

theorem zero_run (k : Nat) :
    fold short (List.replicate k false) = ⟨1, 2^k, 0⟩ := by
  induction k with
  | zero => simp [unit, fold]
  | succ k ih =>
    rw [List.replicate_succ]
    simp [fold, short, ih, sew, Nat.pow_succ, Nat.mul_comm]

def expand (w : List Nat) : List Bool :=
  w.flatMap (fun a => true :: List.replicate (a-1) false)

/-- Oily parity expansion commutes with the affine mark on positive words. -/
theorem expansion (w : List Nat) (h : ∀ a ∈ w, 0 < a) :
    fold short (expand w) = fold branch w := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    have hp : 0 < a := h a (by simp)
    have ht : ∀ b ∈ w, 0 < b := fun b hb => h b (by simp [hb])
    change fold short ((true :: List.replicate (a-1) false) ++ expand w) = _
    rw [concatenation, ih ht]
    cases a with
    | zero => exact (Nat.lt_irrefl 0 hp).elim
    | succ k =>
      have block : fold short (true :: List.replicate k false) = branch (k+1) := by
        simp [fold, zero_run, short, sew, branch, Nat.pow_succ, Nat.mul_comm]
      exact congrArg (fun m => sew m (fold branch w)) block

end Ascensio.Affine
