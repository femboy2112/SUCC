# Bookset Volume II — From Genesis to the Proof Spine

*PRINCIPIA reading path — Part 3 of 10. ← Previous: [Part 2 · Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 4 · The Gamma-Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md) →*

Volume I ended with a vertical slice: the two independent forges had each re-derived the source-relative observation kernel, and Tenacious D had proved the rooted-descent bridge joining them. The earned central statement was SUCC's existing target-descent theorem — a target is determined by a record exactly when it is constant on the surviving source class — which the authors were careful to flag as "not a new discovery" and "a single first vertical slice, not six completed treatises." What Volume I did **not** supply was the thing the whole programme is pointed at: a signed arithmetic estimate on the actual execution of the zero-seeded Bailey–Borwein–Plouffe (BBP) source for $`\pi`$.

Volume II is the story of the next fourteen months of manuscripts — Genesis, Intermedia, Reflexiva, the four Curvatura dossiers, the large Interferentia spectral sequence, and the Talisman quintet — and of how they are assembled, step by step, into the single document `docs/principia/PROOF_SPINE.md`. The volume ends exactly where the programme honestly stands: at **TARGET PS**, an OPEN arithmetic inequality that the proof spine shows to be necessary and sufficient for base-16 normality of $`\pi`$, and at **SP3**, a sharp but insufficient partial result. Nothing in this volume closes $`\pi`$, and nothing in it touches the separately fenced Riemann program.

Throughout, the reader should hold one discipline fixed. These manuscripts are source-typed assemblies of classical finite, linear, and analytic deductions. "PROVED-LOCAL" (the dossiers' "PROVED PAPER") means a proof under explicit stated hypotheses — not kernel verification, not priority, not a referee, and never a numerical receipt mistaken for a certificate. The physics-flavoured vocabulary that appears later ("holonomy," "spectral," "energy") names mathematical instruments on a declared carrier, not physical measurements.

---

## 1. The problem inherited from Volume I

The target-descent theorem tells an observer **when** a quantity is recoverable from a record. It says nothing about the *frequencies* with which the record's values occur. For $`\pi`$ the whole question is a frequency question. Fix base $`b=16`$, write $`e(t)=\exp(2\pi i t)`$, and take the authenticated four-pole source and its zero register:

```math
r_P(n)=\frac{4}{8n-7}-\frac{2}{8n-4}-\frac{1}{8n-3}-\frac{1}{8n-2}
```

```math
U_0=0,\qquad U_n = b\,U_{n-1}+r_P(n),\qquad T_n=\sum_{j\ge 1} b^{-j}\,r_P(n+j)
```

The classical BBP evaluation gives the completion identity $`U_n+T_n=b^{n}\pi/16`$, with $`0\lt T_n\lt (8n+1)^{-2}`$. By Weyl's criterion, base-16 normality of $`\pi`$ is equivalent to the exponential-sum cancellation $`\sum_{t\le N} e(h\,x_t)=o(N)`$ for every fixed $`h\neq 0`$, where $`x_n=\{U_n\}`$ is the raw circle reading. This is an **equivalence**, not a theorem about $`\pi`$: it restates what must be proved. See [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) and [The Pi Normality Program](The-Pi-Normality-Program.md) for the source contract; `docs/PI_FRONTIER_CONTRACT.md` fixes the normalization.

The inherited gap, then, is this: Volume I's observation kernel must be extended with a quantitative, source-faithful account of how the record's values distribute, strong enough to decide the Weyl cancellation — and it must be done *without* substituting a random seed, a uniform residue, or any ensemble for the one genuine zero-seeded history. Volume II is the sustained attempt to build that account.

---

## 2. Genesis — keeping the source attached (origin #690)

### Motivating intuition

Astra's founding move in Volume I was to refuse to throw the source away. Genesis (`research/2026-11-24/principia_math_of_math/`) turns that refusal into a construction for "the mathematics of mathematics": an observer keeps the *original source* jointly with its current state and its transcript, and reasons about lawful futures through a quotient that never forgets where it started.

### The construction

The central object is the **causal-memory quotient**. On a finite marked source carrier, Moore/Nerode refinement stabilizes within $`N-1`$ rounds and yields the coarsest congruence compatible with both the target and the admitted futures (PGM-17). Source tensors and signed bilinear forms push forward through this quotient with explicit weights,

```math
\bar a = Q^{\mathsf T} a,\qquad \bar K = Q^{\mathsf T} K\, Q
```

so that every class-constant linear and bilinear test is preserved exactly (PGM-21, PGM-24, PGM-25). An exact "causal coupling" $`\Gamma_h`$ between original source and current state, together with the retained transcript, suffices for all target-conditioned lawful future response relations (PGM-16).

### What it establishes, and the negatives it records

Genesis also carries an elementary but load-bearing lower bound (PGM-04): a nonzero integer polynomial $`F`$ vanishing at $`0`$ and at $`b^{-j}`$ for $`1\le j\le d`$, with all Hasse-jet coefficients divisible by $`p^m`$, obeys

```math
\lVert F\rVert_1 \ge p^{m}\, b^{\,d(d+1)/2}.
```

This is checked against an independent SymPy oracle and controls for the degenerate cases ($`F=0`$, absent root, non-integral coefficient, false valuation, duplicated root).

The dossier is scrupulous about its ceiling. PGM-08 **REFUTES**, as an unrestricted implication, the hope that the arithmetic null-jet/carry towers automatically imply the CM/theta valuation gains or RH; the refutation receipts are a simple theta loss, a repeated-zero rank trap, and original-source countermodels. PGM-05 exhibits a full-rank report matrix with determinant $`1/N`$: rank is not norm, precision, or independent arithmetic multiplicity. And PGM-10 states plainly that Genesis proves neither RH, nor $`\pi`$ normality, nor the zero-seed all-shell inequality. The verdict-changing next proof it names — construct one nonzero actual CM theta-period map with growing inert-prime valuation and a matching Archimedean bound — is explicitly flagged as "even success there is not yet RH."

**References.** `CLAIMS.md` (PGM-01…38), `CAUSAL_MEMORY.md`, `COUPLING_MASS.md`; `docs/principia/README.md` line 33.

---

## 3. Intermedia — does the sequence of choices have a common source? (origins #691–692)

Volume I's Books closed at Book VI. Intermedia opens **Book VII**, `docs/principia_observatoris/07_observer_continuation.md`: given a sequence of observer choices, when do they glue to a single common source? The continuation retains a source witness, bonding maps, and a modulus, and the work specializes the real sign/moment seams and the arithmetic valuation to *two genuine BBP measures* (claims B1–B8), giving the first "two-place" treatment of the source.

The negatives are the content. **Pairwise compatibility can fail to glue** — mutual consistency of adjacent choices does not produce a global witness. And a sequence tending to a real cut can still retain a binary unit: a limit in the reals does not erase a $`2`$-adic marking. The lesson carried forward is procedural: always test the declared common denominator, the input measure, and the limiting topology before asserting a glued source. RH appears here only as an oracle used to stress the construction, never as a hypothesis.

**References.** `research/2026-11-26/principia_intermedia/BBP_TWO_PLACE.md`, `research/2026-11-26/principia_intermedia_continuation/THEOREMS.md`, `.../ARITHMETIC_PLACE_SEAM.md`.

---

## 4. Reflexiva and the Abiogenesis root (origins #693–694)

Reflexiva (#694) is built on **Grokking Abiogenesis** (#693): the latter's action-closure result supplies the finite observer, a "finite causal closure" that Reflexiva then puts to work. The question Reflexiva answers is twofold — when do finite certificate searches succeed under adapted hazards and lawful access, and which markings must *survive the round trip* from a discrete multiplicative source to its analytic dual and back.

Two negatives anchor the dossier: a transient walk may miss a reachable target, and keeping the same operations cannot escape an invariant span (you cannot leave a subspace with maps that preserve it). PRF-09 is explicitly conditioned on its convergence domain for the Gamma transport — the transport is not unconditional.

One result in this family was **REFUTED** and, per the volume's discipline, the corpse is kept rather than quietly deleted: **PRF-18** is recorded as refuted (see the auto-memory ledger for Operation Phoenix II). Preserving a refuted claim alongside its receipt is the steelman–crucible–verdict method in `docs/METHOD.md` working as intended; a reader auditing Reflexiva should expect to find the dead branch labelled, not hidden.

**References.** `research/2026-11-26/grokking_abiogenesis/RESEARCH_NOTE.md`, `research/2026-11-26/principia_reflexiva/NUCLEATION.md`, `.../DUAL_COMPLETION.md`, `.../CLAIMS.md`.

---

## 5. Curvatura I–IV — recovering what an observer fiber hides (origins #696–701)

### Intuition

The Curvatura dossiers ask whether *loops* in the action structure can recover distinctions that a single report fiber loses — the way a holonomy around a closed path records information a local reading misses. The mathematical realization is deliberately classical: discrete Hodge decomposition, action-word closure, and linear knowledge-volume accounting, assembled into a source-typed interface (`research/2026-12-02/principia_curvatura/THEOREMS.md`, PC-01…14).

### The constructions

**Action closure (PC-01).** For a finite carrier with present report $`q`$ and a family of total maps $`T_a`$, the depth-$`m`$ report kernel refines by

```math
R_{m+1}=R_m\cap\bigcap_a (T_a\times T_a)^{-1}R_m,\qquad R_*=\bigcap_m R_m,
```

stabilizing in at most $`\lvert X\rvert-\lvert q(X)\rvert`$ strict steps. Every strict refinement has a finite-depth witness — a pair agreeing through depth $`m`$ and disagreeing at $`m+1`$. This is the minimal predictive (Moore/Nerode) realization, and crucially **not** a claim that the whole counterfactual bank is jointly executable.

**Loop holonomy forces a split exactly when it splits a retained fiber (PC-02).** If a lawful loop $`\gamma`$ leaves the present report unchanged but changes some admitted future response, no exact $`q`$-state predictor exists; any predictor must separate $`x`$ from $`T_\gamma x`$. The calibration is the Heisenberg-style loop on $`\mathbb Z^3`$ with $`T_y`$ adding $`kx`$ to $`z`$: the loop $`x,y,x^{-1},y^{-1}`$ shifts $`z`$ by $`k`$, but **curvature alone forces no state change** unless a readout exposes $`z`$. The observation-relative split, not the curvature, is what forces the lift.

**Knowledge-volume increment (PC-04).** Dually, a new linear probe raises the report rank by exactly its nonzero response on the previously hidden directions,

```math
\dim K' - \dim K = \dim\mathrm{res}(L)=\dim N-\dim(N\cap\mathrm{ann}\,L),
```

and a response already visible adds new *proof structure* but zero rank. The accompanying order-curvature ideal (PC-05) shows the induced actions commute on the minimal quotient iff the commutator closure $`C_*`$ vanishes — with the explicit separation that **curvature-only closure is not universal predictive closure** (the single-shift counterexample has $`C_*=0`$ yet rank-2 $`K_*`$).

### The two distinct Curvatura III siblings

The crucible produced **two independent Curvatura III dossiers**, kept separate with their own proofs:

- **#698, the self-quotient (`research/2026-12-03/curvatura_self_quotient/THEOREMS.md`)** introduces a fixed-scale signed shell statistic — a "normality gate" at one scale (its SQ-07 fixed-stratum normality equivalence is the one Interferentia later inherits). It is a *criterion*, not progress on $`\pi`$: one-scale rigidity needs invariance, which is not supplied.
- **#699, quantitative boundaries / source defects (`research/2026-12-03/curvatura_source_defect/CLAIM_LEDGER.md`)** gives the prime-birth first-filtration accounting; its prime-birth transport leaves a *signed long-range term* that no local argument removes.

Keeping these two apart — rather than merging a visually similar pair — is a deliberate provenance choice; they answer different questions and carry different hostile cases.

### Ceiling

Curvatura recovers hidden *distinctions* and supplies the fixed-scale equivalence and the prime-birth mesh; it does not, at any point, bound the signed Fourier averages that normality needs. "Mutually exclusive instruments cannot supply a joint observation"; the fixed-scale gate is an equivalent reformulation, not an achievement. See [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md) and [Knowledge Volume and Identification](Knowledge-Volume-and-Identification.md).

---

## 6. Interferentia — the spectral sequence (origins #702–744)

Curvatura IV (#700) is the parent of the largest single block in the volume: the **Interferentia** spectral sequence, roughly forty-three packets compressed into one README row. Rather than one chapter per packet, the volume groups them by their internal sub-strands and reads them as a single quantitative-exclusion programme (`research/2026-12-05/principia_interferentia/THEOREMS.md`, PI-01…05).

### The sub-strands

- **HARMONICA / ACTIO** develop invariant primitive-ray energy and form transduction: how return-word entropy and signed time comparisons relate across authenticated path rewrites.
- **ZETA** is the "RH-shaped" analytic object (PI-05): for an invariant cluster law $`\mu`$ and a primitive frequency $`k`$ (with $`b\nmid k`$), the ray Dirichlet series

  ```math
  Z_{\mu,k}(s)=\sum_{v\ge 0}\lvert\hat\mu(k b^{v})\rvert^{2}\,b^{-vs}=\frac{\lvert\hat\mu(k)\rvert^{2}}{1-b^{-s}},\qquad \mathrm{Re}\,s\gt 0,
  ```

  so that $`\mu`$ is Haar **iff** every primitive-ray pole at $`s=0`$ is removable. The dossier states in its own words that this is "a concrete spectral-exclusion analogue, **not** an identification with the Riemann zeta function," and that the obstruction consists of poles of nonnegative ray energy, not zeta zeros. See [The Riemann Connection](The-Riemann-Connection.md) for why the resemblance is kept strictly at the level of analogy.
- **GEMINI** is the matched-rival strand (`interferentia_gemini/TWINS.md`): a constructed GEMINI twin survives on exactly the data the instrument retains, proving that "an exact hidden carrier can coexist with a biased observed law." It is the discipline that stops a passing instrument from being mistaken for a proof.
- **PATH-FIRST** (`interferentia_path_first/PATHS.md`) reorders the derivation to lead with the path quotient and complementary conductors, re-proving the signed comparisons along authenticated rewrites.

### The central inequality

The quantitative heart is a finite logarithmic amplification bound. With tent weights $`g_H(t)=(1-H\lVert t\rVert)_+`$ and $`E_B(H)=H\,J_B(H)`$ the energy expands exactly as

```math
E_B(H)=1+2\sum_{k\ge 1}\mathrm{sinc}^2\!\Big(\frac{\pi k}{H}\Big)\,\lvert W_V(k)\rvert^{2}\ \ge\ 1,
```

and a nonzero mode replicates across a logarithmic bank of frequencies $`h b^{v}`$. The consequence (PI-3) is a sufficient criterion: a moving-resolution cross-count

```math
C_{\mathrm{cross}}(B,H_B)=o\!\big(N^{2}\log_b(H_B)/H_B\big)\quad\text{for all }B\to\infty
```

would, through Weyl and the inherited SQ-07 equivalence, give base-16 normality. This is **TARGET PI**, a second *sufficient* route; its matching subpolynomial upper estimate is **OPEN**, and the finite counts in the receipt prove neither direction. The prime-birth mesh (PI-03) is what lets each local block "pay its own energy": $`\sum_j L_j^2\le L_{\max}N`$ and $`H_B L_{\max}\le N`$ bound the within-block contribution by one normalized unit.

### Ceiling

No Interferentia result proves normality. A matched GEMINI rival survives any fixed retained dataset; the ray-series poles are a reformulation of Haar-ness, not a demonstration that the authentic source avoids them.

---

## 7. The Talisman quintet — assembling the proof spine (origins #745–749)

The five Talisman packets are a *finite probe grammar* on one selected history. Each answers a different question, and together with persistent-mode #741 and horizon #743/#744 they are exactly the packets `docs/principia/PROOF_SPINE.md` cites step by step.

### The observer and the gedanken (TA-01–03)

`GEDANKEN.md` sets the stage: an objective/subjective observer pair on a common natural carrier, where "a BBP-form talisman makes relevant observations **constructible, rather than supplying their answers**." The talisman is "a portable typed probe compiler plus policy, **NOT an oracle** for the answer." Its target-directed acquisition theorem (TA-02) is a pointwise guarantee: for a finite candidate catalogue with target-disagreement potential $`D(C)`$ and probe splitting scores $`s_p(C)`$, an actual answer contracts the potential,

```math
D(C')\le D(C)-s_p(C),
```

and when the bank splits every live disagreeing pair the greedy probe gives geometric contraction $`D(C')\le(1-1/J)D(C)`$. The calibration is explicit about its limit: truncating the bank at depth $`2`$ leaves the uniform law and an order-$`3`$ periodic de Bruijn rival indistinguishable — "this is not an oracle for a true infinite BBP word law." The adaptive-weights theorem (TA-03) supplies a martingale inverse-propensity error certificate $`4/(\gamma B\varepsilon^2)`$, "not evidence for digit independence." See [The Talisman and the Epistemic Loop](The-Talisman-and-the-Epistemic-Loop.md) and [Diagrammatic Mathematics and Gedanken](Diagrammatic-Mathematics-and-Gedanken.md).

### The five packets and their spine roles

- **#745, the local deck** (`bbp_observer_talisman/`) supplies the weaker-rung NIBBLE gate: with $`p_B`$ the fraction of raw two-step returns in the middle half, $`1-\lvert W\rvert^2\ge p_B(1-2\pi\delta_B)/2-4/B`$, so $`\liminf_B p_B\gt 0`$ gives R1, then R0. A periodic $`1/7`$ return hits two of three ticks, so finite counts cannot certify the premise — **R1 and R0 remain OPEN**.
- **#746, dual volumes** gives the branch and refinement identities used in Step 3.
- **#747, the chronological conductor** (`principia_talisman_conductor/`) recovers the selected cofactor and its affine carry, including the first-clock integer correction (LC-01–10), with the explicit warning that substituting a uniform residue for the actual integer carry $`k_n`$ "changes the quantifier over source histories."
- **#748, the fresh signature** (`interferentia_talisman/`) is the second authentication method, using the $`2`$-adic valuation signature $`v_2(\Delta_2^m U_t)=2m-1+v_2(m!)`$ to single out the source law; it also exhibits low-height rivals that lose the signature at first departure (TF-01–05).
- **#749, the primitive signed sweep** (`principia_talisman_sweep/`) joins the pieces on a fixed mask (PS-01–05), and its validation records both signs of the far sum ($`q=1`$ donor values negative at $`B=31,67`$, positive at $`B=259,1021`$) — a finite calibration, never a certificate.

### The assembled kernel

Step 3 of the spine delivers the key positivity. For the tent kernel $`K_q(t)=F_{bq}(t)-F_q(bt)`$, the integrated full sum over the shell has an absolutely convergent, manifestly nonnegative spectrum,

```math
A_w(q)=\sum_{h:\,b\nmid h}\mathrm{sinc}^2\!\Big(\frac{\pi h}{bq}\Big)\,\Big\lvert B^{-1}\sum_{n\in I_B} e(h\,w_n)\Big\rvert^{2},
```

so the full energy is positive semidefinite — but **a masked sum can have either sign**, which is exactly where the difficulty lives. Step 4 then prices the omitted near pairs using the classical Baker–Harman–Pintz prime-gap theorem ($`M_B=O(B^{21/40})`$), giving transport that vanishes for $`q=o(B)`$.

---

## 8. The volume's terminus — TARGET PS (OPEN) and SP3 (sharp, insufficient)

Everything above distills to a single signed pair-count at the one fixed width $`1/16`$. On each integer shell one forms the cofactor distance $`d_{n,l}=\min(R_{n,l},H_l-R_{n,l})/H_l`$ and sets $`G_B=\sum_{(n,l)\in S_B}(1-b\,d_{n,l})_+`$, with the exact identity $`B^2L_B(1)=bG_B-\lvert S_B\rvert`$. The outstanding inequality is:

> **TARGET PS (OPEN).** For every $`\varepsilon\gt 0`$ there is $`B_0`$ such that for all integers $`B\ge B_0`$ the actual selected integer carries satisfy $`G_B\le \lvert S_B\rvert/16+\varepsilon B^2`$.

The signed inequality is the current all-shell criterion. Earlier collision and CRT-energy targets are listed separately in [Glossary and Notation](Glossary-and-Notation.md). **It is not proved in any form.** What *is* proved is the **equivalence** (Step 6, a conditional paper theorem): TARGET PS implies normality (sufficiency via the positive-semidefinite tent spectrum on modes $`b\nmid h`$ plus Weyl), and normality implies TARGET PS (necessity via summability of the fixed-width weights). A conditional theorem reducing normality to an unproved inequality is not a proof of normality — a point the sources repeat in capitals, and which the keystone scoreboard [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) enforces.

The strongest partial result is **SP3**, a sharp absolute deficit on the full far mask (`docs/principia/SELECTED_PAIR_ESTIMATE.md`):

```math
\liminf_{B\to\infty}\big(15\lvert S_B\rvert-B^2 L_B(1)\big)\ \ge\ 12-16\log 2\ \approx\ 0.909.
```

SP3 is **PROVED-LOCAL** and genuinely sharp — the hostile locked seed $`-\pi/16`$ **attains equality**. But it is **INSUFFICIENT**: it gives only an order-$`B^{-2}`$ saving from the normalized maximum, while the locked normalized far sum still tends to $`15`$. Because a forcing-only argument cannot distinguish the locked seed from the genuine one, SP3 shows that drift, curvature, and known-forcing arguments alone cannot close the gap. TARGET PS requires the tent integrated over its whole support $`d\lt 1/16`$, and that wider signed-occupation bound remains open. See [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) and [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md).

Two fences must be preserved. First, the signed ladder $`R_0\Leftarrow R_1\Leftarrow(\mathrm{CH})\Leftarrow(\mathrm{CH}_k)\Leftarrow`$ normality holds for *every* real number but proves nothing about $`\pi`$; for $`\pi`$ every rung is OPEN. Second, no arrow in this DAG has RH as a hypothesis or a conclusion — the separate Riemann program requires a source-derived completed Weil form with genuine prime powers, Gamma/pole terms, and a valid test domain, and it is itself OPEN with no normality consequence in either direction (`docs/RH_HANDOFF.md`).

---

## 9. What Volume II establishes, and what it does not

**Establishes.** A source-faithful chain of PROVED-LOCAL results — the causal-memory quotient (Genesis), the two-place continuation (Intermedia), the round-trip markings (Reflexiva/Abiogenesis), the holonomy and knowledge-volume machinery (Curvatura), the quantitative spectral-exclusion inequalities (Interferentia), and the finite probe grammar with its two authentication methods (Talisman) — assembled into a single proof spine whose Step 6 is a rigorous *equivalence* between an explicit arithmetic inequality and base-16 normality of $`\pi`$, plus the sharp SP3 deficit as the best current partial.

**Does not establish.** Base-16 normality of $`\pi`$ (OPEN), TARGET PS itself (OPEN), R0/R1 for $`\pi`$ (OPEN), and anything about RH (fenced, OPEN). The ZETA analogy is not the Riemann zeta function; the physics vocabulary names instruments, not physics. PRF-18 is REFUTED and kept as a corpse; PGM-08 refutes the unrestricted carry-tower-to-RH implication. Every result is local to its stated hypotheses, and no finite sweep certifies an all-shell statement.

## 10. How Volume II motivates Volume III

The terminus of this volume is a single, clearly stated arithmetic inequality that resists every forcing-only attack. [Volume III — The Gamma-Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md) takes up the Dec-8–10 megaswarm — Operatoris, Virtualis, Sufficientia, Quanta, Selector, the sibling-variant families, and the Coniunctionis→Luminis sequence — which approach the same wall from the Gamma-coupled SUCC/FUCC duality and from an array of physically-*motivated* models. None of them closes TARGET PS either; Volume III's job is to lay out what each new instrument can and cannot do against the inequality this volume has isolated.

---

**Related concepts.** [The Pi Normality Program](The-Pi-Normality-Program.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) · [The Talisman and the Epistemic Loop](The-Talisman-and-the-Epistemic-Loop.md) · [Knowledge Volume and Identification](Knowledge-Volume-and-Identification.md) · [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md) · [The Riemann Connection](The-Riemann-Connection.md) · [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md) · [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md)

**Exact repository references.** `docs/principia/PROOF_SPINE.md` (Step table lines 7–18; §1 clock/source; §2 one-translated-digit; §3 transport; §4 TARGET PS box line 94 and the proof of equivalence; §5 shortcuts and SP3 lines 118–122) · `docs/principia/SELECTED_PAIR_ESTIMATE.md` (SP3) · `docs/principia/README.md` (the later-works table) · `research/2026-11-24/principia_math_of_math/CLAIMS.md` (PGM-01…38), `CAUSAL_MEMORY.md`, `COUPLING_MASS.md` · `research/2026-11-26/principia_intermedia/BBP_TWO_PLACE.md`, `principia_intermedia_continuation/THEOREMS.md`, `ARITHMETIC_PLACE_SEAM.md` · `research/2026-11-26/grokking_abiogenesis/RESEARCH_NOTE.md`, `principia_reflexiva/NUCLEATION.md`, `DUAL_COMPLETION.md`, `CLAIMS.md` · `research/2026-12-02/principia_curvatura/THEOREMS.md`, `DISTRIBUTED_RECURSION.md`; `research/2026-12-03/curvatura_self_quotient/THEOREMS.md`, `curvatura_source_defect/CLAIM_LEDGER.md`, `curvatura_prime_birth_cancellation/CANCELLATION.md` · `research/2026-12-05/principia_interferentia/THEOREMS.md`, `research/2026-12-06/interferentia_gemini/TWINS.md`, `interferentia_path_first/PATHS.md` · `research/2026-12-07/principia_talisman/GEDANKEN.md`, `DUAL_VOLUME.md`, `principia_talisman_conductor/LOCAL_CONDUCTOR.md`, `SELECTION.md`, `interferentia_talisman/FRESH_RIGIDITY.md`, `SHADOWS.md`, `principia_talisman_sweep/PRIMITIVE_CARRY.md`, `VALIDATION.md`, `bbp_observer_talisman/NIBBLE.md`, `persistent_mode_boundaries/PRIMITIVE_COLLISIONS.md` · `docs/PI_FRONTIER_CONTRACT.md`, `docs/PI_NORMALITY_FRONTIER.md`, `docs/RH_HANDOFF.md`, `docs/CLAIM_LEDGER.md`.

*PRINCIPIA reading path — Part 3 of 10. ← Previous: [Part 2 · Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 4 · The Gamma-Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md) →*
