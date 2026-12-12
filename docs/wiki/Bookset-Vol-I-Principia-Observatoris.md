# Bookset Volume I — Principia Observatoris

*PRINCIPIA reading path — Part 2 of 10. ← Previous: [Part 1 · The Ancestral Root](Bookset-Vol-0-The-Ancestral-Root.md) · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 3 · Genesis to the Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) →*

This volume reconstructs the founding layer of the PRINCIPIA lineage: the manuscripts that first answer the question of what a finite, embodied observer can infer about a source it acts on. Its subtitle, as recorded in the repository, is *De Causis, Observatione et Cognitione* — "On causes, observation, and knowledge." Dated 2026-11-13, it is labelled in its own source as a *first foundational milestone* and a *working mathematical kernel for source-relative observation*, not a completed foundation of mathematics or a theory of physical ontology ([`docs/principia_observatoris/README.md`](../../docs/principia_observatoris/README.md)).

Volume I has four load-bearing parts, which this chapter takes in order:

1. **Leah's nine-section founding note** (origin #618) — the questions.
2. **The six Astra books**, *Principia Observatoris* proper (origin #619) — the first forge of answers.
3. **Fable's Second Forge** (origin #620) — an *independent* re-derivation of the central results.
4. **Tenacious D's two-forge synthesis** (origin #622) — the comparison of the two forges and the proof of a rooted-descent bridge joining them.

Two facts govern how the whole volume must be read, and they are stated by the manuscripts themselves. First, the six Astra books are **"a single first vertical slice, not six completed treatises."** Second, the earned central statement is **"SUCC's existing target-descent theorem, not a new discovery,"** with classical optimal-recovery antecedents. Nothing in this volume proves base-16 π normality, the Riemann Hypothesis, or any physical result; those remain OPEN (see [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) and [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md)).

---

## 1. The problem inherited from earlier work

Volume 0 left two things in place. The [ancestral-reachability criterion](Bookset-Vol-0-The-Ancestral-Root.md) (CLASSICAL, Frege via *Principia Mathematica* §90) tells us when one state can reach another along a lawful path, and supplies the counterexample showing that an observer quotient which forgets the *original* source can invent reachability that the source never had. The pre-Observatoris carrier bridges supply the BBP four-pole substrate and the successor/prime-dilation machinery (see [SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md), [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md)).

What was missing was a **kernel of observation itself**: a precise account of the difference between a carrier, a *possible* interaction, an *actually performed* record, an interpreted source model, and a proof — and of exactly what a finite observer can and cannot know by acting. The ancestral criterion answers "can this be reached?"; it does not answer "given what I actually recorded, which targets about the source are now pinned down, and at what unavoidable error?" Volume I is built to answer the second question.

---

## 2. The author's motivating intuition

The volume opens from Leah's proposal, recorded as a nine-section research note ([`research/2026-11-13/causal_relevance_proximity/RESEARCH_NOTE.md`](../../research/2026-11-13/causal_relevance_proximity/RESEARCH_NOTE.md), origin #618, a question-setting **DEFINITION**, not a theorem source). Its organizing slogan is a reversal of the usual order of explanation:

> For a specified carrier, observation horizon, instrument class and calibration, *closer* should mean *more causally relevant to the target observable*.

The intuition is that geometry should be an **output** of the observer's accessible causal couplings, not an input chart assumed in advance. One does not first declare two states "far apart" in a coordinate system and then explain why they are locally inseparable; one identifies the interventions and readouts that couple them and *derives* a proximity notion from those relations. The note is careful that this is a proposal for operational proximity, not a claim that spatial distance, signal speed, or all quantum phenomena collapse to one scalar.

The note's nine sections set the agenda the later books answer: what an observer is; what closeness is; what observation is; what knowledge is; what computational locality is; what "classical appearance" is; what a hidden horizon is; the difference between a finite falsification and a limit-only defect; and what observers can prove. Crucially, the note states that its proposed dependency chain is a **branching structure** — "arrows denote dependencies, not automatic implications." Neither geometry nor repeated observation automatically produces proof.

---

## 3. The mathematical language needed

The kernel is deliberately spare. Its ambient mathematics is ordinary set theory, with finite-dimensional linear algebra, probability, and finite-dimensional quantum instruments introduced only where explicitly declared. The core objects are:

- A **relational carrier** $`\mathcal{C}=(X,A,O,R)`$ with state set $`X\neq\varnothing`$, declared interventions $`A`$, typed output alphabets $`O`$, and a transition relation $`R\subseteq X\times A\times O\times X`$. A tuple $`(x,a,o,x')\in R`$ means intervention $`a`$ applied at $`x`$ *may* return $`o`$ and leave state $`x'`$. The relation carries no probability or amplitude; it is a *possibility interface*.
- A **possible execution**, a finite path through $`R`$, whose public transcript is the list of applied interventions and returned outputs.
- An **observer** $`\mathcal{O}=(M,m_0,\pi,\delta,\eta)`$: a memory set $`M`$, initial memory $`m_0`$, a policy $`\pi`$ choosing an intervention or stopping, an update $`\delta`$, and an interpretation/report map $`\eta`$. A *target* is required to discuss what the observer can determine; interaction itself needs none.
- For the sharp quantitative results, finite-dimensional **Hilbert carriers**: a linear observer is a surjection $`P:V\twoheadrightarrow W`$, and a target is a linear map $`F:V\to Z`$ into a normed space.

The decisive technical idea the kernel imports is the **symmetric hidden pair** from classical optimal recovery: if a hidden perturbation $`z`$ leaves the observer's data unchanged, then $`+z`$ and $`-z`$ are indistinguishable, and any predictor must pay for the spread between them.

---

## 4. The construction — the six Astra books (Forge 1)

*Principia Observatoris* proper (origin #619, PROVED-LOCAL, authored under the "Astra" campaign) is a sequence of six Latin-titled books. The README is explicit that they are **a single first vertical slice, not six completed treatises** — one coherent pass through the whole observer kernel, not six finished monographs.

| Book | What it delivers | Added premises |
|---|---|---|
| **I — De Fonte et Observatore** | Typed interactions; possible versus actual records; the observer/controller role; the exact action quotient and its countermodels | Sets and relations; determinism where used |
| **II — De Causis et Propinquitate** | The hidden-response obstruction; optimal prediction error; the smallest linear refinement; the adaptive-acquisition theorem; signed-defect composition; three operational geometries | Linear/Hilbert structure; calibrated probes or composable costs |
| **III — De Cognitione et Demonstratione** | Target descent; the policy-leaf criterion; the stochastic-sample obstruction; record monotonicity; multi-observer joins; finite proof support | A nonempty surviving model class; lawful policy or proof premises separately |
| **IV — De Limitibus et Defectibus** | Sharp finite-state and linear horizons; effective stability; hidden witnesses; completion and non-commuting counterexamples | An authenticated state-complexity bound; continuity and moduli where used |
| **V — De Geometria Emergente** | An exact commuting-algebra instrument quotient; adaptive transcript error; a finite calibration certificate; target non-disturbance; no-signalling | Outcome-wise closure, or a proved all-state error bound |
| **VI — De Applicationibus** | Existing SUCC interfaces; the source/provenance map; sharp authentic-BBP finite-rank discrimination and detection-precision bounds; the open signed frontier | Original source laws and the original zero seed; no replacement ensemble |

The books share one foundation, stated by the synthesis as **factorization through the actual experiment**: for a target value this is constancy over states admitting the same record; for a controlled process it is descent of each action's projected outcome and successor report; for a weighted-path observer it is equality after the specified valuation and start.

The two forges are **independent**. Astra is Forge 1. Fable's Second Forge (§6 below) re-derives the central results from the same founding note without reading any Astra definition, theorem, or proof. Tenacious D (§7) is the synthesis that compares them. The lineage is not a single collaboration; it is two separate derivations plus a bridge.

---

## 5. The principal equations, with every symbol explained

### 5.1 The exact action quotient (Book I)

The first structural theorem says precisely when an observation map can be pushed through a quotient of states without losing anything the observer's report and dynamics care about.

**PO-Q1 (exact quotient criterion; EXISTING CLASSICAL SUCC RESULT).** Let $`r:X\to Y`$ be a report and $`S_a:X\to 1+(X\times K)`$ a partial deterministic (Moore) step with exact cost labels in $`K`$ (the summand $`1`$ marks a blocked action). Let $`q:X\twoheadrightarrow\bar X`$ be a surjection. An exact quotient $`(\bar r,\bar S_a)`$ with

```math
r=\bar r\, q,\qquad (1+q\times\mathrm{id}_K)\,S_a=\bar S_a\, q
```

exists **if and only if** every pair $`x,x'`$ with $`q(x)=q(x')`$ has equal reports and equal projected partial step results for every action $`a`$. It is then unique on $`q(X)`$, and every successful quotient path lifts from *every* representative of its initial class with the same action word and cost sequence.

Here $`r`$ reports the current state; $`S_a`$ gives the next state and the charged cost, or marks the action blocked; $`q`$ is the proposed identification of states; and the two displayed equations say the report and the one-step dynamics descend to the quotient. The content is that endpoint agreement is *not* enough: the quotient must respect reports, costs, blocking, and successors fibre-by-fibre. The Python interface is [`observational_succ/future_safe_quotient.py`](../../observational_succ/future_safe_quotient.py); the Lean declarations include `fiber_safe_iff_descent` and `quotient_path_lifts_from_each_representative`.

### 5.2 The central statement — target descent and the hidden-fibre error (Books II–III)

The volume's keystone is the **target-descent / hidden-fibre error theorem**. It is flagged in the source as *"SUCC's existing target-descent theorem, not a new discovery."*

**CG-03 / central statement (EXISTING SUCC RESULT; classical optimal-recovery antecedents; PROVED-LOCAL).** Let $`V,W`$ be finite-dimensional real or complex Hilbert spaces, $`P:V\twoheadrightarrow W`$ a linear observer, and $`F:V\to Z`$ a linear target into a normed space. Then

```math
\inf_{g:W\to Z}\ \sup_{\|x\|\le 1}\ \|Fx-g(Px)\| \;=\; \|F|_{\ker P}\| .
```

Every symbol earns its place. $`P`$ is what the observer can read; $`\ker P`$ is the **hidden fibre**, the directions $`P`$ cannot see. $`F`$ is the quantity the observer wants. $`g`$ is *any* decoder of the data $`Px`$, including arbitrary nonlinear ones. The left side is the best achievable worst-case error over the unit ball of possible states. The right side, $`\|F|_{\ker P}\|`$, is the operator norm of $`F`$ *restricted to the hidden fibre* — the amount of the target that lives in exactly the directions the observer cannot resolve.

The reading is exact and unforgiving: a target is determined by a record precisely when it is **constant on the surviving source class** — equivalently, when $`F|_{\ker P}=0`$, so the right side is zero. Otherwise even a nonlinear predictor cannot defeat the unresolved symmetric fibre. The error is *attained* by the explicit linear predictor $`g_*(y)=FP^{\dagger}y`$, where $`P^{\dagger}`$ inverts $`P`$ on the orthogonal complement of $`\ker P`$. For a one-step dynamical target set $`F=PA`$,

```math
\inf_{B}\ \|PA-BP\| \;=\; \|K_A\|,\qquad K_A=(PA)|_{\ker P},\qquad B_*=PAP^{\dagger},
```

so the obstruction to an *observed dynamics* $`PA=BP`$ is a **map** $`K_A`$, not a scalar mismatch, and it vanishes exactly when $`A(\ker P)\subseteq\ker P`$ (Book II, CG-02).

### 5.3 The smallest linear refinement (Book II)

If a target does not descend, how many extra readout coordinates must be added? Book II (CG-04) answers: form the row spaces $`\mathcal{V}_k=\mathrm{span}\{\text{rows of }PA_w:|w|\le k\}`$ over action words $`w`$. The sequence stabilizes within $`\dim V-\mathrm{rank}\,P`$ stages, and the stable space is the smallest sufficient predictive representation. The theorem constructs the required *mathematical* representation; it **does not** manufacture an instrument that acquires the hidden coordinates. Acquisition is a separate access obligation.

### 5.4 Sharp finite discrimination against the BBP forcing (Book VI)

Specialized to the authenticated source, Book VI gives a sharp precision threshold. For the original BBP forcing, a stationary linear rival of dimension at most $`d`$ can match $`2d`$ consecutive values but never $`2d+1`$. More sharply, with $`H`$ the $`(d{+}1)`$-square source Hankel matrix of those $`2d{+}1`$ values and $`s=(1,-1,\dots,(-1)^d)^{\mathsf T}`$, the smallest attainable worst error over all such readouts is $`(s^{\mathsf T}H^{-1}s)^{-1}`$, attained by a rational rival that alternates its errors. The observer can thus *name* the precision at which every such rival is excluded and exhibit a rival at the boundary ([`research/2026-11-13/principia_observatoris/sharp_rival_radius.md`](../../research/2026-11-13/principia_observatoris/sharp_rival_radius.md)). These results concern **discrimination of the forcing law**; they give no estimate for the zero-seeded orbit's signed Fourier average. See [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md).

---

## 6. Theorems and hypotheses — Fable's Second Forge (Forge 2)

Fable's **Second Forge** (origin #620, PROVED-LOCAL) is an independent re-derivation of the finite-observer, geometry, and horizon results from the *same* founding note, kept deliberately separate from Astra. The independence is a protocol, not a slogan ([`research/2026-11-14/principia_observatoris_second_forge/PROVENANCE_AND_INDEPENDENCE.md`](../../research/2026-11-14/principia_observatoris_second_forge/PROVENANCE_AND_INDEPENDENCE.md)):

- **No contact with the Astra campaign.** No Astra definition, theorem, proof, branch, or message was read or used by the principal session or any delegated agent; each delegated brief carried the same prohibition.
- **The only shared input** is Leah's founding note (#618), read as a hypothesis source and never as a validation witness. The note was not modified.
- Existing SUCC material (the ancestral supplement, carrier-relative targets, future-safe quotient) is cited where used; no archival original was changed.

The forge produced its own labelled results — finite-observer theorems FO-1…FO-10, causal-geometry theorems CG-1…CG-13, finite-horizon theorems FH-1…FH-14 — subjected to two hostile referee seats with executable receipts. What counts as an **independent witness** is spelled out exactly: the principal investigator proved and Lean-formalized the quotient-geometry statements *before* the delegated geometer's report existed, and the geometer then re-proved the same statements on paper from a brief containing no proofs. "Two authors, two routes, one kernel check." What explicitly does **not** count: agents agreeing with a statement they were shown, tests in which one function computes both sides, and numerical agreement on sampled models — such cases are labelled only OBSERVED.

Mechanical checking is bounded and honestly scoped: `formal/ObservatorisQuantale.lean` compiled under Lean 4.14.0 core with 18 exported declarations depending on no axioms, two mutated statements rejected (receipt `receipts/lean-kernel.json`). A Lean compilation proves the *encoded* statements relative to their empty axiom dependencies; it does not show the encoding describes any physical or arithmetic source, and it certifies no Python implementation. The pull request is #620, **not merged, not tagged, not released**.

---

## 7. Enough derivation to see why it holds — the synthesis (Tenacious D)

The third manuscript, **Tenacious D** (origin #622, PROVED-LOCAL), compares the two forges' proofs and proves the bridge joining them ([`docs/principia_observatoris/SYNTHESIS.md`](../../docs/principia_observatoris/SYNTHESIS.md), [`research/2026-11-14/tenacious_d/UNIFIED_THEOREMS.md`](../../research/2026-11-14/tenacious_d/UNIFIED_THEOREMS.md)).

The heart of every quantitative statement in the volume is one short argument — the **symmetric-pair lower bound**. Take any hidden vector $`z\in\ker P`$ with $`\|z\|\le 1`$. The states $`+z`$ and $`-z`$ produce *identical* data $`Pz=0`$, so any decoder $`g`$ returns the same value $`g(0)`$ on both. By the triangle inequality,

```math
2\|Fz\| \;\le\; \|Fz-g(0)\| + \|{-}Fz-g(0)\|,
```

so at least one of the two errors is at least $`\|Fz\|`$. Taking the supremum over the hidden unit ball gives the lower bound $`\|F|_{\ker P}\|`$ for *every* $`g`$. For the matching upper bound, the linear predictor $`g_*(y)=FP^{\dagger}y`$ yields error $`Fx-g_*(Px)=F\Pi_{\ker P}x`$, whose norm is at most $`\|F|_{\ker P}\|\|x\|`$. The two bounds meet; the infimum is exactly $`\|F|_{\ker P}\|`$. The same translate-and-scale argument gives the prior-fibre and adaptive-acquisition refinements.

Tenacious D's register (TD1…TD7) records which conclusions survive which transformations. The invariances are intrinsic — the existence of a labelled lift survives faithful relabelling, a cycle gain survives consistent changes of node units — but a single scalar "closeness" cannot retain all of these distinctions at once. Its sharpest structural result is the **rooted-descent bridge**: full action/receipt/cost descent is equivalent to every decorated quotient path lifting from each representative, which is equivalent to rooted endpoint-language exactness, which is equivalent to rooted equality on single letters (TD1.1); and one fixed four-element unital quantale suffices while no smaller fixed algebra works for all such partial machines. The synthesis also distinguishes three genuinely different questions on a three-state chain — pooled path value, selected start, and all representatives — that no single quotient answers simultaneously.

---

## 8. Worked example and a diagram

### 8.1 The smallest informative hidden fibre

Let the state be $`(x_1,x_2)\in\mathbb{R}^2`$, the observer read only the first coordinate, $`P=\begin{pmatrix}1&0\end{pmatrix}`$, and the source act by

```math
A=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
```

The states $`(0,1)`$ and $`(0,-1)`$ have the *same* present readout $`0`$, but their next readouts are $`+1`$ and $`-1`$. The hidden-response map is $`K_A(0,z)=z`$, which is nonzero, so by CG-02 no function of the present readout alone predicts the next observation: the dynamics does **not** descend. By contrast, $`A=\mathrm{diag}(2,3)`$ descends to $`B=2`$ despite the second coordinate being completely unresolved — what matters is not whether a coordinate is hidden, but whether the *target* leaks into the hidden fibre.

### 8.2 The one-action chain (the synthesis example)

Consider the one-action chain $`u\to v\to t\to t`$, and report $`u,v`$ both as $`A`$ and $`t`$ as $`B`$. For the question "which reports are eventually reachable?" the quotient is exact: from either $`u`$ or $`v`$ the source eventually reaches both $`A`$ and $`B`$. But for the question "will the *next* report be $`B`$?" the fibre $`\{u,v\}`$ has incompatible answers — from $`v`$ the next report is $`B`$, from $`u`$ it is not. To answer the second target one must refine $`A`$, retain action timing, or supply a source law that excludes one state. This is exactly why PO-Q1 demands fibre-wise agreement of *successors*, not merely of eventual endpoints, and it is the operational face of Volume 0's warning that an endpoint-only quotient can invent reachability.

### 8.3 The founding chain as a branching diagram

Leah's note and the README both insist the dependency structure branches; arrows are dependencies, not implications.

```mermaid
flowchart TD
  C["Declared carrier and lawful instruments"] --> P["Possible experiments and response laws"]
  C --> R["Performed contact and retained record"]
  P --> E["Behavioral equivalence"]
  R --> S["Surviving source class"]
  E --> Q["Target descent"]
  S --> Q
  P --> A["Lawful access policy"]
  Q --> K["Conditional target identification"]
  A --> K
  P --> G["Calibrated operational geometry"]
  C --> L["Authenticated structural laws"]
  L --> T["Mathematical proof"]
  T --> K
```

Neither the geometry branch nor repeated observation produces the proof branch automatically; a record needs an external performed-event receipt, a geometry needs its own calibration, and a proof uses valid inference from premises.

---

## 9. Failed approaches, countermodels, and negative results

The volume keeps its corpses, as the method requires (see [Proof Access and Method](Proof-Access-and-Method.md)).

- **Endpoint-only quotients lose information.** For the unit-cost chain $`a\to b\to c`$ with $`q(a)=q(b)=A`$, $`q(c)=B`$, every representative of $`A`$ eventually reaches $`\{A,B\}`$, but $`B`$ needs two steps from $`a`$ and one from $`b`$. Endpoint agreement therefore discards time, cost, and traces — the existing counterexample **PAP-04**.
- **Signed cancellation destroys structural locality.** With edges $`x\to a=1`$, $`x\to b=1`$, $`a\to y=1`$, $`b\to y=-1`$, there are two length-two paths from $`x`$ to $`y`$ yet $`(A^2)_{yx}=0`$ and all later responses vanish (Book II, CG-09). The earliest-response relation is not even transitive. First-order endpoint response cannot reconstruct a signed internal graph without extra access or a no-cancellation hypothesis.
- **A perfect final readout does not certify faithful intermediate computation.** The telescoping identity CG-05 exhibits one-dimensional stages with step errors $`E_1=E_2=2`$ whose two-stage defect is exactly zero.
- **Adaptivity can beat every fixed schedule *outside* the full-ball prior.** Book II's CG-11 proves that for a full Hilbert unit-ball prior, total homogeneous actions, and a fixed linear target, the best adaptive policy equals the best *fixed* schedule, with the all-zero run furnishing the lower bound. But a seven-state symmetric non-convex prior **breaks** the conclusion: an adaptive policy achieves error zero while the best fixed schedule has error $`1/4`$. This refutes replacing the full-ball hypothesis by "any symmetric subset." The exact enumeration is in [`research/2026-11-13/principia_observatoris/adaptive_linear_probe.py`](../../research/2026-11-13/principia_observatoris/adaptive_linear_probe.py).
- **Pairwise agreement need not glue.** Book VII's continuation crucible: fibres $`\{a,b\},\{b,c\},\{a,c\}`$ have all pairwise intersections but no joint world. Pairwise compatibility cannot be glued by forgetting world identity.
- **Four conjectures of the Second Forge's principal investigator were refuted** by the delegated finite-observer agent, and the two hostile referee seats refuted eight further statements as stated (each repaired and each corpse retained).

---

## 10. What the volume establishes, and what it does not

**Establishes (all PROVED-LOCAL or CLASSICAL on their stated hypotheses):** a typed observation kernel separating carrier, record, model, and proof; the exact action-quotient criterion PO-Q1; the target-descent / hidden-fibre error theorem with its attaining predictor; the smallest linear predictive refinement; signed-defect telescoping; three distinct operational geometries; the full-ball adaptive-acquisition theorem with a finite rational obstruction certificate; sharp finite-rank discrimination against bounded-dimensional rivals of the BBP forcing; and — via Tenacious D — the rooted-descent bridge unifying two independently produced proof sets.

**Does not establish, and must never be read as establishing:**

- It is **not a new discovery.** The central statement is *SUCC's existing target-descent theorem*, with classical optimal-recovery and control-theory antecedents (Foucart–Liao, Bakhvalov–Smolyak, Kalman observability). **No scholarly priority is claimed.**
- The six books are **a single first vertical slice, not six completed treatises.**
- The two forges are **independent** derivations, not one collaboration; the synthesis compares them, it does not merge them.
- Determination from a nonempty surviving class is *semantic* identification. Determination by one lawful executable policy, and adequacy of the model to the intended source, are **separate obligations** — none follows from a large number of agreeing observations.
- Exact real readouts are an **oracle assumption**, not a finite-bit sensor claim; a finite action budget is not a finite information budget.
- A Lean kernel check certifies encoded statements relative to empty axioms only; it is not a physical or arithmetic adequacy proof.
- **No π normality, no RH.** The sharp rival results discriminate the forcing *law*; they give no estimate for the zero-seeded orbit's signed Fourier average. The arithmetic frontier still needs a *separate* original-zero-seed signed-cancellation estimate, and this volume supplies none. Base-16 π normality, RH, general physical ER=EPR, and quantum gravity all remain OPEN ([Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md), [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md)).

---

## 11. How it motivates the next volume

Volume I converts "what can a finite observer know?" into an exact representation theorem but leaves a sharp gap: it produces the *mathematical* coordinates a target needs without producing an *instrument* that acquires them, and it proves pairwise-available experiments need not be jointly executable. The README names the next theorem of greatest leverage — **executable predictive completion**: characterize the smallest jointly acquirable predictive sufficient statistic, with disturbance, reset, cost, and a certified tolerance, returning either a lawful policy or a finite obstruction certificate. That program, together with the causal-memory quotient that re-attaches the original source to the current state, is where [Volume II](Bookset-Vol-II-Genesis-to-Proof-Spine.md) begins — Genesis, Intermedia (Book VII continuation), Reflexiva, the Curvatura dossiers, the Interferentia spectral sequence, and the Talisman quintet that assembles the π proof spine and its OPEN **TARGET PS** criterion. See [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

---

## 12. Exact references — proofs, programs, validation records

**Manuscript sources (repository `main`):**

- [`docs/principia_observatoris/README.md`](../../docs/principia_observatoris/README.md) — the volume overview, books table, and the earned central statement.
- [`docs/principia_observatoris/01_source_observer.md`](../../docs/principia_observatoris/01_source_observer.md) … [`06_succ_applications.md`](../../docs/principia_observatoris/06_succ_applications.md) — Books I–VI.
- [`docs/principia_observatoris/07_observer_continuation.md`](../../docs/principia_observatoris/07_observer_continuation.md) — Book VII continuation (carried into Volume II).
- [`docs/principia_observatoris/SYNTHESIS.md`](../../docs/principia_observatoris/SYNTHESIS.md) — the two-forge synthesis.

**Founding note (#618):** [`research/2026-11-13/causal_relevance_proximity/RESEARCH_NOTE.md`](../../research/2026-11-13/causal_relevance_proximity/RESEARCH_NOTE.md).

**Astra round dossier (#619):** [`research/2026-11-13/principia_observatoris/`](../../research/2026-11-13/principia_observatoris) — including `sharp_rival_radius.md` and `adaptive_linear_probe.py`; validation in `VALIDATION.md`.

**Second Forge (#620):** [`research/2026-11-14/principia_observatoris_second_forge/THEOREM_FORGE.md`](../../research/2026-11-14/principia_observatoris_second_forge/THEOREM_FORGE.md) and [`PROVENANCE_AND_INDEPENDENCE.md`](../../research/2026-11-14/principia_observatoris_second_forge/PROVENANCE_AND_INDEPENDENCE.md); Lean `formal/ObservatorisQuantale.lean` (`scripts/check_observatoris_lean.py`, receipt `receipts/lean-kernel.json`).

**Tenacious D (#622):** [`research/2026-11-14/tenacious_d/UNIFIED_THEOREMS.md`](../../research/2026-11-14/tenacious_d/UNIFIED_THEOREMS.md), `PRINCIPIA_INTEGRATION.md`, `DESCENT_PROOFS.md`.

**Programs and existing SUCC interfaces:** [`observational_succ/future_safe_quotient.py`](../../observational_succ/future_safe_quotient.py), [`observational_succ/carrier_relative_targets.py`](../../observational_succ/carrier_relative_targets.py), `docs/CARRIER_RELATIVE_TARGETS.md`, `docs/CLAIM_SUPPLEMENT_PRINCIPIA_ANCESTRAL.md`.

**Origins in the registry:** #618, #619, #620, #622 in [`docs/principia/SOURCES.tsv`](../../docs/principia/SOURCES.tsv). None of the Observatoris draft PRs (#619 base, #620, #622) is merged, tagged, or released.

---

**Related concepts:** [The Finite Observer](The-Finite-Observer.md) · [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md) · [Knowledge Volume and Identification](Knowledge-Volume-and-Identification.md) · [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md) · [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md) · [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md) · [Proof Access and Method](Proof-Access-and-Method.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) · [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) · [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md)

*PRINCIPIA reading path — Part 2 of 10. ← Previous: [Part 1 · The Ancestral Root](Bookset-Vol-0-The-Ancestral-Root.md) · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 3 · Genesis to the Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) →*
