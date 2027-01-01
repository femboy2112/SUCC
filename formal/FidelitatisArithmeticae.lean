/-! First, deliberately small kernel of the proposed SUCC reconstruction.
    The arithmetic lifting premises are NOT asserted or proved here. -/
namespace FidelitatisArithmeticae

universe u v w i

def Joint {R : Type u} {S : Type v} {F : Type w}
    (s : R → S) (f : R → F) (r : R) : S × F := (s r, f r)

def CommonWitness {R : Type u} {S : Type v} {F : Type w}
    (s : R → S) (f : R → F) (a : S) (b : F) : Prop :=
  ∃ r, s r = a ∧ f r = b

theorem joint_iff_witness {R : Type u} {S : Type v} {F : Type w}
    (s : R → S) (f : R → F) (a : S) (b : F) :
    (∃ r, Joint s f r = (a, b)) ↔ CommonWitness s f a b := by
  constructor
  · intro h
    obtain ⟨r, hr⟩ := h
    exact ⟨r, congrArg Prod.fst hr, congrArg Prod.snd hr⟩
  · intro h
    obtain ⟨r, hs, hf⟩ := h
    change ∃ r, (s r, f r) = (a, b)
    refine ⟨r, ?_⟩
    rw [hs, hf]

theorem marginals_not_joint :
    (∃ r : Bool, r = false) ∧
    (∃ r : Bool, r = true) ∧
    ¬ CommonWitness (fun r : Bool => r) (fun r : Bool => r) false true := by
  refine ⟨⟨false, rfl⟩, ⟨true, rfl⟩, ?_⟩
  intro h
  obtain ⟨r, hs, hf⟩ := h
  have hft : false = true := hs.symm.trans hf
  cases hft

def Faithful {A : Type u} {B : Type v} (eval : A → B) : Prop :=
  ∀ a b, eval a = eval b → a = b

def ReflectsZero {A : Type u} {B : Type v}
    (eval : A → B) (za : A) (zb : B) : Prop :=
  ∀ a, eval a = zb → a = za

def Matching {A : Type u} {B : Type v} {C : Type w} {I : Type i}
    (eval : A → B) (probe : I → A → C) (zb : B) (zc : C) : Prop :=
  ∀ a, eval a = zb → ∀ j, probe j a = zc

def Separating {A : Type u} {C : Type w} {I : Type i}
    (probe : I → A → C) (za : A) (zc : C) : Prop :=
  ∀ a, (∀ j, probe j a = zc) → a = za

-- Kernel reflection is a consequence of BOTH substantive obligations.
theorem matching_separation_reflects_zero
    {A : Type u} {B : Type v} {C : Type w} {I : Type i}
    (eval : A → B) (probe : I → A → C) (za : A) (zb : B) (zc : C)
    (hm : Matching eval probe zb zc) (hs : Separating probe za zc) :
    ReflectsZero eval za zb :=
  fun a ha => hs a (hm a ha)

-- With zero-preserving probes and separation, matching is exactly as
-- strong as numerical zero reflection. No arithmetic theorem is proved
-- by merely naming the matching premise.
theorem matching_iff_reflects_zero
    {A : Type u} {B : Type v} {C : Type w} {I : Type i}
    (eval : A → B) (probe : I → A → C) (za : A) (zb : B) (zc : C)
    (hz : ∀ j, probe j za = zc)
    (hs : Separating probe za zc) :
    Matching eval probe zb zc ↔ ReflectsZero eval za zb := by
  constructor
  · intro hm
    exact matching_separation_reflects_zero eval probe za zb zc hm hs
  · intro hr a ha j
    have he : a = za := hr a ha
    rw [he]
    exact hz j

theorem faithful_reflects_zero {A : Type u} {B : Type v}
    (eval : A → B) (za : A) (zb : B)
    (hf : Faithful eval) (hz : eval za = zb) :
    ReflectsZero eval za zb :=
  fun a ha => hf a za (ha.trans hz.symm)

-- A complete structural family can coexist with a collapsed evaluation.
def BoolProbe (_ : Unit) (a : Bool) : Bool := a

theorem structural_probe_separates : Separating BoolProbe false false :=
  fun a h => h ()

theorem collapsed_evaluation_not_matching :
    ¬ Matching (fun _ : Bool => false) BoolProbe false false := by
  intro h
  have htf : true = false := h true rfl ()
  cases htf

theorem collapsed_evaluation_not_reflecting :
    ¬ ReflectsZero (fun _ : Bool => false) false false := by
  intro h
  have htf : true = false := h true rfl
  cases htf

#print axioms joint_iff_witness
#print axioms marginals_not_joint
#print axioms matching_separation_reflects_zero
#print axioms matching_iff_reflects_zero
#print axioms faithful_reflects_zero
#print axioms structural_probe_separates
#print axioms collapsed_evaluation_not_matching
#print axioms collapsed_evaluation_not_reflecting

end FidelitatisArithmeticae
