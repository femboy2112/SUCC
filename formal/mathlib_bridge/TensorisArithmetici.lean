import Mathlib
/-! Exact finite interfaces for TENSORIS ARITHMETICI.
The arithmetic energy localization, leading ranks and period evaluation
are not asserted here. -/

namespace SUCC.TensorisArithmetici

/-- Primary and boundary reports are taken on a single source. -/
def block {V W Z B : Type*} [Add Z] (E : V → W) (S : V → Z)
    (d : B → Z) (v : V) (b : B) : W × Z :=
  (E v, S v + d b)

/-- A vertical fiber of the actual block: no independent choice of source. -/
theorem block_vertical_iff {V W Z B : Type*} [Zero W] [Add Z]
    (E : V → W) (S : V → Z) (d : B → Z) (z : Z) :
    (∃ v b, block E S d v b = (0, z)) ↔
      (∃ v b, E v = 0 ∧ S v + d b = z) := by
  constructor
  · rintro ⟨v, b, h⟩
    exact ⟨v, b, congrArg Prod.fst h, congrArg Prod.snd h⟩
  · rintro ⟨v, b, hv, hb⟩
    exact ⟨v, b, Prod.ext hv hb⟩

/-- The residual is invisible iff every kernel input has a boundary witness. -/
def DefectZero {V W Z B : Type*} [Zero W] (E : V → W) (S : V → Z)
    (d : B → Z) : Prop := ∀ v, E v = 0 → ∃ b, S v = d b

theorem defect_quotient_iff {V W Z B Y : Type*} [Zero W] [Zero Y]
    (E : V → W) (S : V → Z) (d : B → Z) (q : Z → Y)
    (hq : ∀ z, q z = 0 ↔ ∃ b, z = d b) :
    DefectZero E S d ↔ ∀ v, E v = 0 → q (S v) = 0 := by
  constructor
  · intro h v hv
    exact (hq (S v)).mpr (h v hv)
  · intro h v hv
    exact (hq (S v)).mp (h v hv)

/-- Invertible source and carry relabeling; neither report can change source alone. -/
theorem defect_relabel_iff {V V' W Z B B' : Type*} [Zero W]
    (E : V → W) (S : V → Z) (d : B → Z) (A : V' ≃ V) (F : B' ≃ B) :
    DefectZero (E ∘ A) (S ∘ A) (d ∘ F) ↔ DefectZero E S d := by
  constructor
  · intro h v hv
    obtain ⟨b, hb⟩ := h (A.symm v) (by simpa only [Function.comp_apply, Equiv.apply_symm_apply] using hv)
    exact ⟨F b, by simpa only [Function.comp_apply, Equiv.apply_symm_apply] using hb⟩
  · intro h v hv
    obtain ⟨b, hb⟩ := h (A v) hv
    exact ⟨F.symm b, by simpa only [Function.comp_apply, Equiv.apply_symm_apply] using hb⟩

section Additive
variable {V W Z B : Type*} [AddCommGroup V] [AddCommGroup W]
  [AddCommGroup Z] [AddCommGroup B]

/-- Row shear in the operand and column shear in the boundary:
the changed boundary variable is carried, not discarded. -/
theorem block_shear (E : V →+ W) (S : V →+ Z) (d : B →+ Z)
    (L : W →+ Z) (H : V →+ B) (v : V) (b : B) :
    block E (fun x => S x + L (E x) + d (H x)) d v (b - H v) =
      (E v, S v + d b + L (E v)) := by
  unfold block
  apply Prod.ext
  · rfl
  · simp only [map_sub]
    abel

/-- The actual kernel-to-quotient obstruction is unchanged by both shears. -/
theorem defect_shear_iff (E : V →+ W) (S : V →+ Z) (d : B →+ Z)
    (L : W →+ Z) (H : V →+ B) :
    DefectZero E (fun v => S v + L (E v) + d (H v)) d ↔ DefectZero E S d := by
  constructor
  · intro h v hv
    obtain ⟨b, hb⟩ := h v hv
    have hb' : S v + d (H v) = d b := by simpa only [hv, map_zero, add_zero] using hb
    refine ⟨b - H v, ?_⟩
    rw [map_sub, ← hb']
    abel
  · intro h v hv
    obtain ⟨b, hb⟩ := h v hv
    refine ⟨b + H v, ?_⟩
    change S v + L (E v) + d (H v) = d (b + H v)
    rw [hv, map_zero, add_zero, map_add, hb]

/-- The guard must cover the SAME operand kernel. This is the finite additive
analogue of the right inverse in XXIX archimedean:guard. -/
theorem guard_sum_zero {I Y : Type*} [Fintype I] [AddCommGroup Y]
    (D : V →+ Y) (E : V → W) (F R : I → V → V)
    (right : ∀ v, ∑ i, F i (R i v) = v)
    (closed : ∀ v, E v = 0 → ∀ i, E (R i v) = 0)
    (vanish : ∀ i x, E x = 0 → D (F i x) = 0)
    (v : V) (hv : E v = 0) : D v = 0 := by
  rw [← right v, map_sum]
  exact Finset.sum_eq_zero (fun i _ => vanish i (R i v) (closed v hv i))

end Additive

section Matrix
variable {K m n : Type*} [Field K] [Fintype m] [Fintype n]
  [DecidableEq n]

/-- Contravariant input metric is part of the tensor ledger. -/
def tensor (D : Matrix m n K) (G : Matrix n n K) : Matrix m m K :=
  D * G * D.transpose

/-- The Gram form is not invariant under naive source-basis changes;
transport its metric as well. B is the inverse of the input frame A. -/
theorem tensor_transport (D : Matrix m n K) (G : Matrix n n K)
    (C : Matrix m m K) (A B : Matrix n n K) (h : B * A = 1) :
    tensor (C * D * B) (A * G * A.transpose) =
      C * tensor D G * C.transpose := by
  have ht : A.transpose * B.transpose = 1 := by
    simpa only [Matrix.transpose_mul, Matrix.transpose_one] using congrArg Matrix.transpose h
  unfold tensor
  calc
    (C * D * B) * (A * G * A.transpose) * (C * D * B).transpose =
        C * D * (B * A) * G * (A.transpose * B.transpose) * D.transpose * C.transpose := by
          simp only [Matrix.transpose_mul, Matrix.mul_assoc]
    _ = C * (D * G * D.transpose) * C.transpose := by
          rw [h, ht]
          simp only [Matrix.mul_one, Matrix.mul_assoc, Matrix.one_mul]

end Matrix

section FiniteRank
variable {k V W Z B : Type*} [Field k]
  [AddCommGroup V] [Module k V] [FiniteDimensional k V]
  [AddCommGroup W] [Module k W] [FiniteDimensional k W]
  [AddCommGroup Z] [Module k Z] [FiniteDimensional k Z]
  [AddCommGroup B] [Module k B] [FiniteDimensional k B]

/-- Rank of a joint observation equals primary rank plus complementary
rank on the primary kernel. Proved by the two actual projections. -/
theorem pair_rank (f : V →ₗ[k] W) (g : V →ₗ[k] Z) :
    Module.finrank k (LinearMap.range (f.prod g)) =
      Module.finrank k (LinearMap.range f) +
        Module.finrank k (LinearMap.range (g.domRestrict (LinearMap.ker f))) := by
  let P := (LinearMap.fst k W Z).comp (LinearMap.range (f.prod g)).subtype
  let Q := (LinearMap.snd k W Z).comp
    ((LinearMap.range (f.prod g)).subtype.comp (LinearMap.ker P).subtype)
  have hp : LinearMap.range P = LinearMap.range f := by
    ext w
    constructor
    · rintro ⟨x, hx⟩
      obtain ⟨v, hv⟩ := x.property
      have h := congrArg Prod.fst hv
      change f v = (x : W × Z).1 at h
      change (x : W × Z).1 = w at hx
      exact ⟨v, h.trans hx⟩
    · rintro ⟨v, hv⟩
      exact ⟨⟨(f v, g v), ⟨v, rfl⟩⟩, hv⟩
  have hq : LinearMap.range Q = LinearMap.range (g.domRestrict (LinearMap.ker f)) := by
    ext z
    constructor
    · rintro ⟨x, hx⟩
      obtain ⟨v, hv⟩ := x.val.property
      have h := congrArg Prod.fst hv
      have hp0 : P x.val = 0 := x.property
      change (x.val : W × Z).1 = 0 at hp0
      change f v = (x.val : W × Z).1 at h
      have h' := congrArg Prod.snd hv
      change g v = (x.val : W × Z).2 at h'
      change (x.val : W × Z).2 = z at hx
      exact ⟨⟨v, h.trans hp0⟩, h'.trans hx⟩
    · rintro ⟨v, hv⟩
      let x : LinearMap.range (f.prod g) := ⟨(f v, g v), ⟨v, rfl⟩⟩
      exact ⟨⟨x, v.property⟩, hv⟩
  have hqi : Function.Injective Q := by
    intro x y h
    apply Subtype.ext
    apply Subtype.ext
    apply Prod.ext
    · have hx : P x.val = 0 := x.property
      have hy : P y.val = 0 := y.property
      exact hx.trans hy.symm
    · exact h
  have hd : Module.finrank k (LinearMap.range Q) + Module.finrank k (LinearMap.ker Q) =
      Module.finrank k (LinearMap.ker P) :=
    LinearMap.finrank_range_add_finrank_ker (K := k) (V := ↥(LinearMap.ker P)) Q
  rw [hq, LinearMap.ker_eq_bot.mpr hqi, Submodule.finrank_bot, add_zero] at hd
  have he : Module.finrank k (LinearMap.range P) + Module.finrank k (LinearMap.ker P) =
      Module.finrank k (LinearMap.range (f.prod g)) :=
    LinearMap.finrank_range_add_finrank_ker (K := k) (V := ↥(LinearMap.range (f.prod g))) P
  rw [hp, ← hd] at he
  exact he.symm

/-- Full finite-dimensional XXIX block rank, using the actual quotient by
the boundary image. No rank hypothesis is inserted for either vertical fiber. -/
theorem block_rank (E : V →ₗ[k] W) (S : V →ₗ[k] Z) (d : B →ₗ[k] Z) :
    Module.finrank k (LinearMap.range ((E.comp (LinearMap.fst k V B)).prod
      (S.comp (LinearMap.fst k V B) + d.comp (LinearMap.snd k V B)))) =
    Module.finrank k (LinearMap.range E) + Module.finrank k (LinearMap.range d) +
      Module.finrank k (LinearMap.range ((LinearMap.range d).mkQ.comp
        (S.domRestrict (LinearMap.ker E)))) := by
  let M := (E.comp (LinearMap.fst k V B)).prod
      (S.comp (LinearMap.fst k V B) + d.comp (LinearMap.snd k V B))
  let q := (LinearMap.range d).mkQ
  let P := (LinearMap.prodMap (LinearMap.id : W →ₗ[k] W) q).comp
      (LinearMap.range M).subtype
  let Q := (LinearMap.snd k W Z).comp
      ((LinearMap.range M).subtype.comp (LinearMap.ker P).subtype)
  have qdb (b : B) : q (d b) = 0 := by
    change d b ∈ LinearMap.ker q
    rw [show LinearMap.ker q = LinearMap.range d from Submodule.ker_mkQ _]
    exact ⟨b, rfl⟩
  have hp : LinearMap.range P = LinearMap.range (E.prod (q.comp S)) := by
    ext z
    constructor
    · rintro ⟨x, hx⟩
      obtain ⟨v, hv⟩ := x.property
      have hval : (x : W × Z) = (E v.1, S v.1 + d v.2) := hv.symm
      change ((x : W × Z).1, q (x : W × Z).2) = z at hx
      rw [hval] at hx
      simp only [map_add, qdb, add_zero] at hx
      exact ⟨v.1, hx⟩
    · rintro ⟨v, hv⟩
      refine ⟨⟨(E v, S v + d 0), ⟨(v, 0), rfl⟩⟩, ?_⟩
      change (E v, q (S v + d 0)) = z
      rw [map_zero, add_zero]
      exact hv
  have hq : LinearMap.range Q = LinearMap.range d := by
    ext z
    constructor
    · rintro ⟨x, hx⟩
      have h : P x.val = 0 := x.property
      have h2 := congrArg Prod.snd h
      change q (x.val : W × Z).2 = 0 at h2
      have hk : (x.val : W × Z).2 ∈ LinearMap.ker q := h2
      rw [show LinearMap.ker q = LinearMap.range d from Submodule.ker_mkQ _] at hk
      change (x.val : W × Z).2 = z at hx
      simpa only [hx] using hk
    · rintro ⟨b, hb⟩
      let x : LinearMap.range M := ⟨(0, d b), ⟨(0, b), by
        change (E 0, S 0 + d b) = (0, d b)
        simp⟩⟩
      have hx : x ∈ LinearMap.ker P := by
        change (0, q (d b)) = (0, 0)
        rw [qdb]
      exact ⟨⟨x, hx⟩, hb⟩
  have hqi : Function.Injective Q := by
    intro x y h
    apply Subtype.ext
    apply Subtype.ext
    apply Prod.ext
    · have hx := congrArg Prod.fst (show P x.val = 0 from x.property)
      have hy := congrArg Prod.fst (show P y.val = 0 from y.property)
      exact hx.trans hy.symm
    · exact h
  have hd : Module.finrank k (LinearMap.range Q) + Module.finrank k (LinearMap.ker Q) =
      Module.finrank k (LinearMap.ker P) :=
    LinearMap.finrank_range_add_finrank_ker (K := k) (V := ↥(LinearMap.ker P)) Q
  rw [hq, LinearMap.ker_eq_bot.mpr hqi, Submodule.finrank_bot, add_zero] at hd
  have he : Module.finrank k (LinearMap.range P) + Module.finrank k (LinearMap.ker P) =
      Module.finrank k (LinearMap.range M) :=
    LinearMap.finrank_range_add_finrank_ker (K := k) (V := ↥(LinearMap.range M)) P
  rw [hp, ← hd, pair_rank E (q.comp S)] at he
  change Module.finrank k (LinearMap.range E) +
      Module.finrank k (LinearMap.range (q.comp (S.domRestrict (LinearMap.ker E)))) +
      Module.finrank k (LinearMap.range d) = Module.finrank k (LinearMap.range M) at he
  change Module.finrank k (LinearMap.range M) = _
  omega

end FiniteRank

#print axioms pair_rank
#print axioms block_rank

/-- Exact arithmetic rank-budget transfer, with explicit base-row losses. -/
theorem residual_budget (e j d er jr dr le lj : ℕ)
    (hb : er + jr + dr ≤ e + j + d)
    (he : er + le = e) (hj : jr + lj = j) :
    dr ≤ d + le + lj := by omega

/-- The leading-rank contradiction requires equal base ranks, not just
a nonzero residual switch. This statement is conditional on the ranks. -/
theorem residual_zero (e j er jr dr : ℕ)
    (hb : er + jr + dr ≤ e + j) (he : er = e) (hj : jr = j) :
    dr = 0 := by omega

/-- A positive normalized residual gap cannot be paid by vanishing base losses. -/
theorem leading_gap (e j d er jr dr le lj : ℝ)
    (hb : er + jr + dr ≤ e + j + d)
    (he : er + le = e) (hj : jr + lj = j) :
    dr ≤ d + le + lj := by linarith

/-- Gram contraction is not a rank certificate over a residue field. -/
theorem isotropic_mod_five :
    (1 : ZMod 5)^2 + 2^2 = 0 ∧ (1 : ZMod 5) ≠ 0 := by decide

/-- Reflected degree-one common/relative channels, scalar coordinate check. -/
theorem reflected_gram_pair (t : ℚ) :
    (t + t)^2 = 4*t^2 ∧ (t - t)^2 = 0 := by constructor <;> ring

#print axioms block_vertical_iff
#print axioms defect_quotient_iff
#print axioms defect_relabel_iff
#print axioms block_shear
#print axioms defect_shear_iff
#print axioms guard_sum_zero
#print axioms tensor_transport
#print axioms residual_budget
#print axioms residual_zero
#print axioms leading_gap
#print axioms isotropic_mod_five
#print axioms reflected_gram_pair

end SUCC.TensorisArithmetici
