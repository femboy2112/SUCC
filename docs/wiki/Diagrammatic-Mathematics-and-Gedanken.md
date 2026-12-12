# Diagrammatic Mathematics and Gedanken

> *Status banner.* The notation here is **real mathematics**, not decoration — but what is **proved** is a **finite** tensor-contraction calculus, a single-character arithmetic path sum, and a regulated **Gaussian/Wick** calculus (all **PROVED-LOCAL**, the Gaussian sector independently re-derived in exact rational arithmetic). The **general compiler is OPEN/PROPOSED**. "Gedanken" is a **future project name only — no repository is created** by this work. π base-16 normality and RH remain **OPEN**.

---

## 1. Plain meaning

Observational SUCC wants to *draw* its constructions — operators, paired states, source orbits, perturbations — as diagrams whose wires and boxes carry rigorous meaning, so that a picture is a proof object rather than an analogy. The obvious danger is that attractive diagrams silently conflate different kinds of thing: a static response, a quantum amplitude, a probability and a time-ordered dynamics all "look like" boxes-and-wires. The project's answer is a discipline of **keeping three different diagram calculi strictly apart**, with no silent cast between them, and proving the one typing theorem that stops the most tempting illegal move. **Gedanken** is the proposed future home for this language — today a research note, not a tool.

## 2. Why it is necessary in the framework

The framework's core question (from `docs/FOUNDATIONS.md` §1) is *which morphisms between observation levels — physical carrier, causal record, semantic representation, mathematical structure, global report — are faithful, causal, regular, computable and justified.* A diagram is exactly a morphism between such levels, so a diagrammatic calculus is the natural language for the whole theory — provided every reduction states its own failure mode. That requirement is not an add-on; it is the project's single organizing criterion (the *fidelity criterion*, below), and the diagram discipline is where it is enforced most concretely.

## 3. How it differs from conventional use

String-diagram and tensor-network notation in physics is often used *compact-closed* and *dagger-compact*: cups and caps bend wires freely, and the dagger is the ambient involution. Observational SUCC departs on two points that turn out to be theorems, not conventions.

- **Scalar equality does not certify the marks.** A diagram here carries a *source family, exact seed, clock, conductor, ordered source labels, observation algebra, character/sign, normalization, reader and approximation budget*. Two diagrams can evaluate to the same scalar and still be different objects; a source-preserving rewrite additionally needs a map on marks and preservation of declared readouts.
- **The mirror is linear and product-reversing, not a dagger.** This blocks free wire-bending (§5) and is the formal reason a "Feynman diagram" reading is legal only in one sector (§6).

## 4. Rigorous definition / declared model — three calculi, kept apart

**(a) Finite tensor contraction (DG-01) — PROVED-LOCAL (sound, not complete).** A marked diagram has ordered boundary ports, typed wires with finite bases, and a tensor at each vertex over a commutative scalar ring. For fixed boundary labels $`b`$,

```math
\left[\left[D\right]\right](b) = \sum_{\text{internal labels}} \ \prod_{\text{vertices } v} T_v(\text{incident labels}).
```

Finite distributivity proves that gluing is contraction, disjoint union is tensor product, alternatives are sums, and replacing a subdiagram by an equal boundary tensor preserves every surrounding contraction. The executable `v0.1` checks dimensions, sorts, multiplicities and integer contraction; rational coefficients and character exponents are checked exactly. This is **PROVED-LOCAL** for the calculus and **TESTED** for the integer sublanguage. Full variance, complex and provenance typing are *proposed, not implemented*.

**(b) Authenticated arithmetic path sums (DG-02) — PROVED-LOCAL.** Reading the authenticated BBP source (see [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md)) as diagram vertices gives, for a horizon $`N`$ and modulus $`K`$, a sum that collapses — by Fourier orthogonality — to a *single deterministic character*:

```math
A_s = e_K\!\Bigl(16\,s\,P_1 + \sum_n j_n P_n\Bigr), \qquad P_n = l_n + 16\,P_{n+1}, \quad P_{N+1}=0.
```

Summing the carry variables first selects *one* path, not a statistical sample; these are **not** quantum amplitudes and **not** random histories, and setting the seed $`s=0`$ is *source data, not normalization*.

**(c) Regulated perturbation (Gaussian/Wick, DG-05/06) — PROVED-LOCAL / Verified.** On a declared finite Euclidean regulator with a positive-definite free operator $`K`$, completing the square yields an exact log-det + Schur effective action with all-order coefficients given by closed cycle/path traces (DG-WICK), independently re-derived in exact rational arithmetic.

**The firewall between them** is explicit in the dossier: static response, quantum amplitude, stochastic probability and retarded dynamics *must not be interchanged* — they have different readers, and a diagram legal in one calculus is not automatically legal in another. (`research/2026-12-10/principia_diagrammatica/PROOFS.md` DG-01, DG-02, DG-05/06.)

## 5. A simple worked example — the cup/cap non-invertibility theorem

Take the finite address space with $`G=\mathrm{diag}(n!)`$, the paired state $`C=\sum_n (1/n!)\,|n,n\rangle`$ and its normalization $`\Omega=C/\sqrt{Z}`$, $`Z=\mathrm{tr}(G^{-2})`$, with mirror $`M_G(A)=G^{-1}A^{\mathsf T}G`$. The "cup" $`C`$ corresponds to $`G^{-1}`$; its *algebraic* inverse cap has coefficients $`G`$, and both snake contractions give the identity. But for the normalized state the algebraic inverse cap is $`\sqrt{Z}\,G`$, while its *Hilbert-adjoint bra* is $`G^{-1}/\sqrt{Z}`$ — and the adjoint cap produces the density $`G^{-2}/Z`$, **not** the identity:

```math
\text{algebraic inverse cap} = \sqrt{Z}\,G, \qquad \text{adjoint cap} \ \longrightarrow\ \frac{G^{-2}}{Z} \neq I \quad (N\gt 1).
```

Therefore an arbitrary compact-dagger isotopy with the same weighted cup is **invalid**: the physical cap measures *overlap*, not the algebraic inverse. A mirror is linear and product-reversing, unlike the conjugate-linear dagger, so for $`N\gt 1`$ a matrix unit with unequal factorial weights rejects replacement by ordinary transpose or dagger. This is a genuine typing theorem — **PROVED-LOCAL** — that stops a tempting but wrong wire-bending move. (`research/2026-12-10/principia_diagrammatica/PROOFS.md` DG-03; the same object underlies [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md).)

## 6. Main established results (labeled) — the Gaussian-only "Feynman" answer

A natural dream is that these diagrams *are* Feynman diagrams, with the physics that implies. The project asks this out loud and answers it narrowly.

- **For the regulated, Euclidean, fixed-background, finite-dimensional Gaussian action, yes (PROVED-LOCAL / Verified).** From the inherited classical potential, completing the square gives the exact effective action

```math
S_{\mathrm{eff}} - S_Z = \tfrac12\log\frac{\det K_\eta}{\det K} - \frac{\eta^2}{2}\,J^{\mathsf T} K_\eta^{-1} J, \qquad K_\eta = K + \frac{\eta^2 D}{m^2},
```

whose coefficients are genuine Wick rules: a one-leg vertex weight $`-\eta J_i`$, a two-leg vertex weight $`-\eta^2 D_i/(2m^2)`$, half-edges paired by the propagator $`\Delta=K^{-1}`$, and every connected graph is a path or a cycle. The combinatorial multiplicities match the trace formula exactly for all orders.

- **But there is no continuation to physics.** There is **no** Lorentzian, retarded or time-ordered continuation, and **no** QED, photon, graviton or quantum-stress claim. "Feynman" here names a finite combinatorial identity on a fixed background, not quantum field theory; a causal in-in / retarded kernel is not generally a Euclidean or time-ordered covariance, and one must not analytically continue "by notation alone." (`research/2026-12-10/principia_diagrammatica/PROOFS.md` DG-06.)

- **The general theory exists and is executable (the fidelity criterion).** `docs/PROOF_MECHANISMS.md` organizes ten reusable proof *transducers* (M1…M10), each named with its hard ceiling, under one criterion: *a reduction is faithful iff its failure mode is observable at the target stage; an unobservable failure is a lossy quotient masquerading as an equivalence.* The `FieldClass(Source, Target, Tools)` label — SimpleField / IdealHardField / FuckedField / Unresolved — makes "cannot prove within this toolkit" categorically different from "impossible."

## 7. Limitations and counterexamples

- **The general diagrammatic compiler is OPEN/PROPOSED.** Only dimension/sort/multiplicity/integer-contraction checking and exact rational-coefficient checking are implemented; full variance, complex and provenance typing are specified, not built. The honest headline is *"typed finite contraction and Gaussian/Wick calculus, proved; general diagrammatic mathematics, open."*
- **A diagram that erases marks can hide a defect.** DG-07 draws the selected-normality readout $`|W_{B,h}|^2 = N^{-2}\sum_{n,m}e\bigl(h(U_n-U_m)\bigr)`$ as a doubled contraction; the finite identity is proved, but the asymptotic selected cancellation is **OPEN**, and a same-forcing nonnormal seed ($`s=1/5-\pi/16`$, since $`16\equiv1\pmod 5`$) obeys the same propagation laws and generic rewrites yet is not normal. Seed averaging, omitted complementary winding, intensity-only tomography and fixed-width smoothing *erase decisive information*.
- **Scalar equality is not source equality.** A rewrite that preserves the evaluated scalar but not the marks is a lossy quotient, exactly the error the fidelity criterion forbids. This is the diagrammatic face of [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md).

## 8. Gedanken — a name for the future, not a repository

The project sketches a future home for this language, provisionally **Gedanken**: a domain-independent reasoning language that compiles a narrative into a typed scenario, admissible histories, legal interventions, reports, scoped derivations and a *distillation certificate*, using distinct types for event, observation, report, prediction, hypothesis, proof, evidence, chart and intervention. Its finite Boolean core (sound exhaustive model checking, countermodels, minimal-assumption cores, observer fibers, exact rational relativity and finite quantum controls) is implemented and tested.

What it is **not** is equally explicit. The dossiers state plainly that *Gedanken.git is the future intended repository, not created in this work*, and that no new repository, production compiler, dependency, external publication, merge or release is authorized. Universal completeness — automatic solution of arbitrary thought experiments — is **NOT claimed** (GC-10: undecidability and model-adequacy barriers); a model-internal derivation must never authenticate the actual carrier by itself. An independent audit of every branch for repository-creation or publishing commands found nothing. This wiki therefore treats Gedanken as a **PROPOSED/OPEN** research design. (`research/2026-12-10/principia_cogitationis/README.md`, `SEMANTICS.md`, `COMPILER.md`, GC-01…GC-10.)

## 9. Related concepts and PRINCIPIA chapters

Related concepts: [The Strategy Yoneda Bricks](The-Strategy-Yoneda-Bricks.md) · [The Brick Graph](The-Brick-Graph.md) · [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md) · [Proof Access and Method](Proof-Access-and-Method.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

PRINCIPIA chapters: [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md) (principia diagrammatica, cogitationis, compressionis — the diagrammatic/compression strand).

Status scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) · [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) · notation in [Glossary and Notation](Glossary-and-Notation.md).

## 10. Primary repository references

- `research/2026-12-10/principia_diagrammatica/PROOFS.md` — DG-01 (finite semantics), DG-02 (arithmetic path sums / single character $`A_s`$), DG-03 (Gamma cups/cap firewall), DG-05 (Gaussian reader), DG-06 (regulated Wick/Feynman), DG-07 (selected-normality readout); `VALIDATION.md` for executed probes and scope.
- `research/2026-12-10/principia_cogitationis/README.md`, `SEMANTICS.md`, `COMPILER.md` — Gedanken: GC-01…GC-10, the finite Boolean core, and the "future repository, not created" statement.
- `docs/PROOF_MECHANISMS.md` — the ten proof transducers M1…M10 with ceilings, the observer category, `FieldClass`, and the fidelity criterion.
- `docs/FOUNDATIONS.md` §1 — the five observation levels and the governing faithful-morphism question.
- `research/2026-11-01/feynman_source_paths/` — the earlier finite source-path diagnostics feeding DG-02/DG-06.
