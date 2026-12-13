# Glossary and Notation

*Status: π base-16 normality is OPEN, π base-3 normality is OPEN, and RH is OPEN (RH PROVED: NO). This page defines the vocabulary and pins the notation; it proves nothing and promotes no status.*

This is the combined quick-reference entrance to the project. It has three parts:

1. **[Part 1 — Term glossary](#part-1--term-glossary)** collects the words you keep meeting across the wiki and pins each one down honestly, in plain terms, then math, then its exact status.
2. **[Part 2 — Symbol and notation table](#part-2--symbol-and-notation-table)** is a dedicated two-column reference for every symbol used in the technical pages, each with its status.
3. **[Part 3 — Canonical name box: TARGET PS](#part-3--canonical-name-box-target-ps)** separates the signed pair bound from two differently defined open estimates.

See also: [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) (the per-claim scoreboard) · [Historical and Technical References](Historical-and-Technical-References.md) (provenance and primary sources). The authoritative scoreboard for every status claim on this page is [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).

---

## Part 1 — Term glossary

### Coupled observer vocabulary

- **SUCC** tracks chronological realization. A lawful transition is possible. A recorded transition has a witness.
- **FUCC** is a specified reciprocal presentation. Reversing a relation, taking an adjoint and computing an inverse can yield different objects.
- **CUCC** is the realized compatibility relation. A marginal-null difference changes a joint report while keeping each separate report unchanged.
- **Objective observer** denotes the quotient by agreement on all lawful reports in a declared family.
- **Wavefront** means the events or distinctions first available at a given clock or depth. See [the three-clock example](Bookset-Vol-IV-CUCC-and-the-Fellowship.md).
- **Fellowship** assigns forward execution, memory, reciprocal search, compatibility checks and timely intervention to distinct roles. A **Ring** can be a coherent wrong-source lock.
- **Whiting out** means convergence toward a stated reference law for a stated observation. See [the uniform offset example](Bookset-Vol-VII-Whiting-Out-and-Pi.md).
- **Collatz certificate** records a finite legal positive path from the exact requested seed to 1. See [the address test](Bookset-Vol-VI-Collatz-and-Coverage.md).


**How to read an entry.** The load-bearing terms get three connected layers, in order:

1. **In plain terms** — the ordinary-language picture.
2. **The bridge** — the actual notation, with every symbol tied back to the picture, so the math reads as the skeleton of the intuition.
3. **The precise statement** — the rigorous version, its honest **status label**, and its **boundary** (what it does *not* establish).

Smaller or derived terms get a tight entry that still runs plain → math → status. Entries are alphabetical. The one simplification this project never permits is dumbing down a claim's epistemic status: an analogy may illuminate, but it may never imply more certainty than the label allows.

Status labels used throughout: **CLASSICAL**, **PROVED (LOCAL)**, **TESTED MODEL**, **HYPOTHESIS**, **CONDITIONAL**, **UNVERIFIED**, **OPEN**, **REFUTED** (see the *Status labels* entry).

---

### Absolute-modulus bound (vs. cancellation)

**In plain terms.** There are two very different ways a sum of wiggling terms can stay small. It can be *slightly* trimmed below its worst case because a few terms misalign — that is a modulus (size) bound. Or the terms can genuinely cancel, so the total is a tiny fraction of the number of terms — that is cancellation. The project has the first kind for the π orbit. It does **not** have the second, and the second is the one that matters.

**The bridge.** The proven result has the shape

```math
\Big\lvert \sum_{n\le N} e(hU_n)\Big\rvert  \le  N - \frac{1}{c} \big(\text{a term that grows like }\log N\big).
```

Here $`N`$ is the number of terms, and the subtracted piece grows only logarithmically. Divide by $`N`$: the right side tends to $`1`$. So even at best the normalized sum is pushed *just barely* under its ceiling.

**The precise statement.** On the authentic four-pole orbit, for all $`N\ge 1`$ and all nonzero integer $`h`$, $`\lvert S_N(h)\rvert \le N - \tfrac{1}{c}\max(0,\lfloor\log_8 N\rfloor - \cdots)`$; the documented constant was sharpened in stages $`1/1250 \to 1/29 \to 1/14`$ as of this writing, and the onset threshold (the $`J_0/J_1/J_2`$ of the successive versions) is proved to exist but is **not** numerically effective. **Status: PROVED (LOCAL), as a modulus upper bound only.** Boundary: this is $`N-O(\log N)`$, it normalizes to $`1`$, and it is **NOT** $`S_N(h)=o(N)`$. A size bound is not a cancellation result. See [PI_SELECTED_CATEGORICAL_FRONTIER.md §1–2](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md) and [The Pi Normality Program](The-Pi-Normality-Program.md).

### BBP — Bailey–Borwein–Plouffe base-16 spigot

**In plain terms.** BBP is a classical formula that lets you compute a chosen hexadecimal (base-16) digit of π without computing all the earlier ones. In this project it is the source of the exact recurrence whose orbit carries π's base-16 digits.

**The bridge.** The repository works with the single authentic BBP recurrence driving the orbit $`U_n`$ (see *Four-pole source*). The base-16 digits live in the fractional parts $`x_n=\lbrace U_n\rbrace `$.

**The precise statement.** The repository refers to this throughout as the "BBP recurrence"; the acronym expands to Bailey–Borwein–Plouffe in the classical literature. **Status: CLASSICAL** (the spigot formula). Boundary: having a digit-extraction formula tells you nothing about whether the digits are *equidistributed* — that is the open normality question, not the spigot. See [INDEX.md](../../docs/math_memory/INDEX.md).

### Carrier

**In plain terms.** A carrier is a whole mathematical world you work *inside* — the integers, the rationals, the complex numbers, the adeles — treated as one object rather than built element by element. The project's slogan is that the point is never "bigger sets" but building a lawful interface to a larger carrier out of smaller ones.

**The bridge.** Typical carriers form a chain,

```math
\mathbb{N} \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}(i) \to \mathbb{C}, \qquad \lbrace \mathbb{Z}/n\mathbb{Z}\rbrace  \to \widehat{\mathbb{Z}} \to \mathbb{A}_f \to \mathbb{A}_{\mathbb{Q}},
```

each arrow a specific admissible construction (group completion, localization, quotient, completion, product). The arrows are typed: a proper embedding is **not** an isomorphism, a dense inclusion is **not** an equality.

**The precise statement.** Every row of the carrier atlas is a construction with an explicit record of what is *preserved* and what is *lost*. **Status: CLASSICAL** for the arrows themselves (realized as exact finite charts). Boundary: a finite executable chart is not the full (often uncountable) carrier, and **no** carrier equivalence yields Weil positivity or bears on RH. See [CARRIER_ATLAS.md](../../docs/CARRIER_ATLAS.md) and [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md).

### Carrier reconstruction certificate

**In plain terms.** A certificate is the honest bookkeeping attached to a carrier construction: it names the comparison map, says exactly which structure survives the trip and which structure is only embedded or approximated, and labels the arrow's strength.

**The bridge.** For a construction $`S\rightsquigarrow T`$ with comparison map $`\iota`$, the certificate records `(map, strength, preserved, lost, status, evidence)` — e.g. $`\mathrm{Gr}(B(\mathbb N))\cong B(\mathbb Z)`$ is an isomorphism while $`\mathbb N\hookrightarrow\mathbb Z`$ is a *proper embedding*.

**The precise statement.** Certificates are generated from `edge_carrier_reconstruction.py::carrier_interface_contract()`, all arithmetic exact. **Status: CLASSICAL / finite-exact tested** per row. Boundary: an equivalence of *completed* objects does not mean the smaller sources were already equivalent, and the finite code certifies only its coded examples. See [CARRIER_ATLAS.md](../../docs/CARRIER_ATLAS.md).

### Colimit $`O_\omega`$ and the global report $`R_{\omega+1}`$

**In plain terms.** An observer records finitely many facts, then more, then more. If you imagine the whole compatible record "assembled at the limit," that ideal assembly is the colimit. Reading an invariant *off* that completed object — a theorem, a topology, a verdict — is a separate new act called the report. The crucial honesty: the limit is an idealization, not a machine that has actually run forever.

**The bridge.**

```math
O_0\to O_1\to\cdots,\qquad O_\omega=\mathrm{colim}_{n\lt \omega}O_n,\qquad R_{\omega+1}=\mathsf{Report}(O_\omega).
```

Each arrow adds one realized fact. $`O_\omega`$ glues all compatible records. The subscript $`\omega+1`$ marks that the report is a *new typed operation* sitting past the limit.

**The precise statement.** The colimit is an **ideal** colimit; it is **NOT** physical infinite elapsed computation. A matching classical fact: a finite proof from $`\bigcup_n T_n`$ already lives at some finite stage $`n`$ — a formal limit manufactures no new finitary proofs. **Status: CLASSICAL** (compactness). Boundary: the word "report" supplies no positivity and no theorem by itself; the $`\omega+1`$ report may require its own independently justified axioms, topology, or theorem. See [FOUNDATIONS.md §5](../../docs/FOUNDATIONS.md) and [The Finite Observer](The-Finite-Observer.md).

### CRT Plancherel energy $`E_{N,M}`$

**In plain terms.** This is an exact "energy" measured through a joint 2-adic / 3-adic clock (Chinese Remainder Theorem). If this energy shrinks along the right growing moduli, the normality gate closes. It is one of the sharpest reformulations of the open problem — and it is at least as hard as the gate.

**The bridge.** With modulus schedule $`M=16^k 3^L`$, the exact CRT Plancherel identity relates $`E_{N,M}`$ to the Weyl statistic; the target is decay of $`E_{N,M_N}`$ along admissible $`M_N=o(N)`$ for every fixed $`h\ne 0`$.

**Which schedule?** Fix a modulus. CRT energy decay at every fixed nonzero frequency is equivalent to base-16 normality. Existence of a single sufficiently slowly growing schedule $`M_N=3\cdot16^{j(N)}=o(N)`$ working for all of them is also equivalent. **Prescribing** a divergent schedule in advance asks for extra uniformity. A normal tape can fail that test. See [E2–E5](../../research/2026-10-27/PI_CRT_ENERGY_REFINEMENT_OBSTRUCTION.md). The selected decay for π remains open.

### Data-processing inequality

**In plain terms.** You cannot sharpen a distinction by processing data through a fixed, information-losing readout. Once two states have been pushed through the same lossy channel, telling them apart gets no easier — often harder. This is the project's clean example of a *proved* preservation/failure law about observation.

**The bridge.** For a finite stochastic readout $`C`$ and two distributions $`p,q`$,

```math
\mathrm{TV}(Cp,Cq) \le \mathrm{TV}(p,q),
```

where $`\mathrm{TV}`$ is total-variation distinguishability. The channel $`C`$ is the "processing"; the inequality says it never increases separability.

**The precise statement.** This is a genuine data-processing inequality, proved and independent of RH; the qubit example shows an X-basis instrument erasing a Z-basis distinction. **Status: CLASSICAL** (a proved inequality). Boundary: it does **not** assert human understanding is a Markov channel, nor that every semantic update loses information; its scope is a declared finite observation alphabet and channel. See [FOUNDATIONS.md §4](../../docs/FOUNDATIONS.md).

### $`e(x)`$ — the additive character

**In plain terms.** A compact way to write "wrap the real number $`x`$ once around the unit circle." It turns adding numbers into multiplying points on a circle, which is why it is the natural tool for measuring whether a sequence spreads evenly around the circle.

**The bridge.**

```math
e(x):=\exp(2\pi i x).
```

So $`e(x)`$ has modulus $`1`$, and $`e(\text{integer})=1`$: only the fractional part of $`x`$ matters, exactly the part that carries a base-16 digit.

**The precise statement.** Standard notation, fixed repository-wide. **Status: CLASSICAL** (definition). Boundary: none — it is a definition, and all cancellation claims built from it keep their own separate statuses. See [INDEX.md](../../docs/math_memory/INDEX.md).

### Euler defect $`\delta(x)`$

**In plain terms.** Stepping up by one unit means different things on a plain ruler and on a logarithmic ruler: $`x\to x+1`$ adds exactly $`1`$, but $`\log x\to\log(x+1)`$ adds slightly less. The gap between those two notions of "one step" is a small positive correction, and accumulating it is where the Euler–Mascheroni constant comes from.

**The bridge.**

```math
\delta(x)=\frac1x-\log \Big(1+\frac1x\Big) \gt  0.
```

The $`1/x`$ is the harmonic (plain-ruler) increment; the $`\log(1+1/x)`$ is the log-ruler increment; $`\delta(x)`$ is the source-typed discrepancy between them.

**The precise statement.** Accumulating $`\delta`$ over integer successors gives the translated Euler field $`E_1(x)=\log x-\psi(x)`$, equal to $`\gamma`$ at $`x=1`$, with $`E_1(x)-E_1(x+1)=\delta(x)`$ and the derivative identity $`-E_1'(1)=\zeta(2)-1`$ as a same-carrier bridge to the Basel value. **Status: CLASSICAL / research-stage framing** (the "zero/one carrier geometry"). Boundary: the normalized $`0/1`$ reference and its diagrams are mathematical constructs, **not** a proof of physical vacuum particles, and this does not assume RH or π normality. See [FOUNDATIONS.md §0b](../../docs/FOUNDATIONS.md).

### Euler–Mascheroni constant $`\gamma`$

**In plain terms.** The famous number measuring how far the harmonic sum $`1+\tfrac12+\cdots+\tfrac1n`$ runs ahead of $`\log n`$. In this project it plays the role of the *realized / logarithmic* counterpart in the genesis picture.

**The bridge.** $`\gamma=\lim_{n\to\infty}\big(\sum_{k=1}^n \tfrac1k-\log n\big)=E_1(1)`$, the accumulation of the Euler defect $`\delta`$.

**The precise statement.** **Status: CLASSICAL** (standard constant). Boundary: its appearance alongside $`\varphi^{-1}`$ in $`\Omega`$ is a *declared comparison within one chosen dynamical system*, not a canonical invariant of a bare circle. See the *Omega* entry and [TOPIC_ATLAS.md §Genesis](../../docs/math_memory/TOPIC_ATLAS.md).

### FieldClass — the proof-access triple

**In plain terms.** "How hard is this to know?" is not a property of a mathematical object alone. It depends on three things: what the lawful source is, what global answer you want, and which tools you are allowed. The project refuses to attach a difficulty label to an object in the abstract — it labels the whole triple.

**The bridge.**

```math
\mathrm{FieldClass}(\text{Source},\text{Target},\text{Tools})\in\lbrace \text{Simple},\ \text{IdealHard},\ \text{Fucked},\ \text{Unresolved}\rbrace .
```

- **SimpleField** — a verified finite program returns any requested finite coordinate.
- **IdealHardField** — provably exists/true, yet *provably* no computable selector for a witness (slowness alone does not count).
- **FuckedField** — a proved impossibility or non-identifiable fiber (nonexistence; toolkit non-identifiability; or a phantom source-map, quantifier order $`\forall N \exists z`$, not $`\exists z \forall N`$).
- **Unresolved** — none of the above is *proved*; "we currently cannot decide within this toolkit."

**The precise statement.** Definitions live in `field_limit_compactness.py`, with calibration examples for each class. **Status: PROVED** for the calibration examples; **Unresolved** is explicitly *not* a theorem of impossibility. Boundary: **RH is NOT classified** here — it is recorded `UNVERIFIED`, never labeled IdealHard/undecidable/Fucked. See [OBSERVER_PROOF_ACCESS.md](../../docs/OBSERVER_PROOF_ACCESS.md) and [Proof Access and Method](Proof-Access-and-Method.md).

### Firewall (the positivity firewall)

**In plain terms.** The single most important guardrail in the whole project. Many natural constructions produce *some* kind of positivity — a positive covariance, a positive Gram matrix, a commuting diagram. It is tempting to read that as the deep positivity (Weil positivity) that would settle RH. The firewall forbids that leap, because cheap, fake arithmetic sources reproduce the cheap positivity without being the real thing.

**The bridge.** An exponential-family normalizer $`Z(\theta)=\sum_n a(n)e^{\theta\cdot v(n)}`$ has Hessian

```math
\nabla^2\log Z=\mathrm{Cov}(v,v)\succeq 0,
```

automatically positive semidefinite — for authentic *and* counterfeit $`a(n)`$ alike. So $`\succeq 0`$ here carries no arithmetic news.

**The precise statement.** A positive Hilbert/measure/semantic covariance is **never** identified with the signed completed Weil form; that identification is a separate, missing, source-sensitive theorem. Weil-positivity shortcuts have been **REFUTED** with explicit negative certificates (e.g. the ζ Weil distribution is negative on a $`\log 2`$ bump). **Status of the firewall: enforced invariant.** Boundary: it blocks an overclaim; it does not itself prove or disprove positivity. See [FOUNDATIONS.md §4](../../docs/FOUNDATIONS.md), [CARRIER_ATLAS.md §5](../../docs/CARRIER_ATLAS.md).

### Four-pole source $`r(n)`$ and the orbit $`U_n`$

**In plain terms.** This is the *authentic* engine that generates π's base-16 digits — a specific recurrence with four simple fractions ("poles") per step, started from zero. "Authentic" is load-bearing: the whole program insists on using the real source, because fake look-alike sources behave differently and are how overclaims sneak in.

**The bridge.**

```math
r(n)=\frac{4}{8n-7}-\frac{2}{8n-4}-\frac{1}{8n-3}-\frac{1}{8n-2},\qquad U_0=0,\qquad U_{n+1}=16U_n+r(n+1).
```

The four fractions are the poles; $`U_{n+1}=16U_n+r(n+1)`$ is the $`\times 16`$ shift (one hex digit) plus the fresh source term; $`U_0=0`$ is the zero anchor. Unwrapped, $`U_n=16^{n-1}\pi - T_n`$, with $`T_n`$ the accumulated rational carry (the *Green tail*), so the fractional part $`x_n=\lbrace U_n\rbrace `$ holds the digits.

**The precise statement.** All $`U_n`$ are exact rationals; literal integer carries and the forcing conductor belong to the source, not to metadata. **Status: CLASSICAL** (the BBP recurrence). Boundary: $`U_n`$ is the **real** four-pole orbit — not an integer carry-recursion (for that the Weyl sum is trivially $`N`$). Changing the seed or the forcing produces non-normal counterfeits, which is exactly why they are used as controls. See [PI_SELECTED_CATEGORICAL_FRONTIER.md §0](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md).

### FUCC

**In plain terms.** SUCC is the additive move — take one step, $`x\mapsto x+1`$. FUCC is its multiplicative partner — rescale, $`x\mapsto a x`$. Where a successor *shifts* a position, FUCC *dilates* it, and the two together give the project's "successor / FUCC dynamics."

**The bridge.** In the core frame, the successor is `succ` ($`x\mapsto x+\text{step}`$) and the dilation is `scale` ($`x\mapsto a x`$), which rejects a zero multiplier (`"FUCC multiplier must be nonzero"`), i.e.

```math
\text{SUCC}:x\mapsto x+1,\qquad \text{FUCC}:x\mapsto a x,\ a\neq 0.
```

In modular carriers, an *inverse* FUCC needs $`\gcd(a,\text{modulus})=1`$ — a non-unit dilation has no single-valued inverse. On kets the prime dilation obeys the braid law $`V_p S = S^{p} V_p`$ (additive-vs-multiplicative duality).

**The precise statement.** Operationally, FUCC is the nonzero multiplicative scaling/dilation operation partnering the additive successor, implemented in `core.py::scale`. **Status: CLASSICAL** (exact arithmetic, finite tested). **UNVERIFIED:** the literal expansion of the acronym "FUCC" is not spelled out in the sources I read; only its operational meaning (nonzero-multiplier dilation) is confirmed. Boundary: it is an exact arithmetic interface, not a physical time device or a prime-distribution/RH result. See [core.py](../../observational_succ/core.py) and [README.md](../../README.md).

### Gate — the Weyl sum $`S_N(h)`$ and the normality criterion

**In plain terms.** This is "the whole game." Whether π is base-16 normal comes down to one question: do the signed circle-contributions of the digit orbit cancel out to something much smaller than their count? That single quantity is the gate. It is **unproven in either direction**.

**The bridge.** The gate is the signed Weyl sum

```math
\widehat S_N(h)=\sum_{n\le N} e(hU_n),
```

one complex number per frequency $`h`$. A proved transport step bounds the distance from the clean version by a constant,

```math
\Big\lvert \sum_{n\le N} e(h 16^{n-1}\pi)-\sum_{n\le N} e(hU_n)\Big\rvert \lt  \frac{119}{648} \lvert h\rvert,
```

so the carrier is normality-neutral and the orbit $`U_n`$ decides everything.

**The precise statement.** π is base-16 normal **iff** $`\widehat S_N(h)=o(N)`$ for every fixed nonzero integer $`h`$ (reduction proved, #293 / SGO-09). **Status of the reduction: PROVED (equivalence only).** **Status of the gate $`S_N(h)=o(N)`$: OPEN** — an *unproven required cancellation, not an existing bound*. Boundary: never say the gate is proved, likely, or nearly proved; the only estimate in hand for the signed sum is the absolute-modulus bound $`N-O(\log N)`$, which is not $`o(N)`$. See [PI_SELECTED_CATEGORICAL_FRONTIER.md §2](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md) and [The Pi Normality Program](The-Pi-Normality-Program.md).

### Golden lineages: $`\varphi^{-1}`$ vs $`\varphi^{-2}`$

**In plain terms.** Two different golden numbers show up in the project, from two different constructions, and it is tempting to fuse them. The discipline is to keep them apart: they are distinct lineages that happen to share one scalar value downstream, not one object seen twice.

**The bridge.**
- **Farey / Gauss lineage:** the all-ones continued fraction has fixed point $`\lambda=\varphi^{-1}`$.
- **Oily-packet lineage:** the probability generating function $`G(z)=1/(2-z)^2`$ has fixed point $`q^\ast=\varphi^{-2}`$.

**The precise statement.** The two are related by a `shares_value_with` edge only (equal $`\Omega`$ *value*), never `shares_source_with`. The Oily golden-centered coefficient $`-\tfrac{8}{27}(\varphi^{-1}-\gamma)`$ appears **only** under the specified external center $`q^\ast`$; centering the log observable at its own mean $`c=1-\gamma`$ makes it zero. **Status: PROVED (LOCAL)** for each lineage separately. Boundary: matching $`\Omega`$ across lineages is a shared scalar, **not** an isomorphism of sources and **not** a gauge-invariant intrinsic constant. See [TOPIC_ATLAS.md §Genesis](../../docs/math_memory/TOPIC_ATLAS.md).

### `is_cartesian` — the signed-transport firewall

**In plain terms.** When you coarsen or re-index an observation, signed quantities (amplitudes with phases) only transport correctly under a precise geometric condition on the square of maps involved. This is the *one* genuinely new positive categorical product of its research round — and it is a sharpening of a firewall, not a step toward RH.

**The bridge.** For a commuting Beck–Chevalley square, amplitude base change holds for *every* amplitude $`z`$ exactly when the square is cartesian:

```math
g^\ast(q_! z)=q'_! (g'^\ast z) \iff \text{the square is cartesian}.
```

"Cartesian" (a genuine pullback) is the exact condition; ghost/realization-faithfulness is only necessary.

**The precise statement.** Signed amplitude base change holds for all amplitudes **iff** the square is cartesian (classical finite-set / Mackey base change); realization-faithfulness is **necessary but not sufficient** — a redundant-realizer square passes the ghost firewall yet breaks signed transport with defect $`-e(1/3)`$. **Status: CLASSICAL** (new as a firewall sharpening, `introduces_new_theorem = False`). Boundary: the pushforward is gate-conservative and positivity-blind; it makes **no** progress on $`S_N(h)=o(N)`$, and a saving still needs a source-derived within-cell energy bound that category theory does not supply. See [signed_pushforward.py](../../observational_succ/signed_pushforward.py) and [CATEGORICAL_OBSERVER_ATLAS.md](../../docs/CATEGORICAL_OBSERVER_ATLAS.md).

### Little-o, $`o(N)`$

**In plain terms.** Shorthand for "grows strictly slower than $`N`$" — becomes negligible compared to $`N`$ as $`N`$ gets large. It is the difference between a sum that genuinely cancels and one that merely falls a hair below its ceiling.

**The bridge.** $`f(N)=o(N)`$ means $`f(N)/N\to 0`$ as $`N\to\infty`$. Contrast $`N-O(\log N)`$, whose ratio to $`N`$ tends to $`1`$, not $`0`$.

**The precise statement.** **Status: CLASSICAL** (standard asymptotic notation). Boundary: a bound of the form $`N-O(\log N)`$ is explicitly **not** $`o(N)`$ — this is exactly the gap between the proven modulus bound and the open gate. See [INDEX.md](../../docs/math_memory/INDEX.md).

### Normality (base $`b`$)

**In plain terms.** A number is normal in base $`b`$ if its digits are as evenly spread as random: every single digit, every pair, every finite block appears in the long run with exactly its fair frequency. Whether π is normal in any base is a famous open problem, and this project does not resolve it.

**The bridge.** Base-$`b`$ normality of $`x`$ is equidistribution of $`\lbrace b^{n}x\rbrace `$; by the reduction it is equivalent, for base 16, to the gate $`\widehat S_N(h)=o(N)`$ for all fixed $`h\neq 0`$.

**The precise statement.** **Status: OPEN** for π in base 16 and in base 3. Boundary: never say π is normal, probably normal, or nearly-normal in any base. Known certified-digit *computations* and the $`N-O(\log N)`$ modulus bound are not normality. See [TOPIC_ATLAS.md](../../docs/math_memory/TOPIC_ATLAS.md) and [The Pi Normality Program](The-Pi-Normality-Program.md).

### Observational SUCC (ObsSUCC)

**In plain terms.** The theory this whole repository is building: a freestanding account of how a *finite, embodied observer* comes to know mathematics by interacting, step by lawful step, with a source that carries the real law. It is a theory of knowledge-construction first; RH and π-normality are downstream *applications*, deliberately walled off from the core.

**The bridge.** The objects are source-labelled observation stages $`O_n`$, successor/FUCC dynamics on carriers, and typed morphisms between physical carrier, causal record, semantic representation, mathematical structure, and global report. The theory asks which morphisms are *faithful, causal, regular, computable and justified*.

**The precise statement.** **Status: HYPOTHESIS / research proposal** — "a proposal plus cited/classified mathematics, not a complete theory of cognition or a proof of RH." Boundary: it does **not** claim Hilbert space is "greater than" the integers, that human brains perform these computations, or that finite observations entail universal proofs. See [FOUNDATIONS.md](../../docs/FOUNDATIONS.md) and [What Is SUCC](What-Is-SUCC.md).

### Observer stage $`O_n`$

**In plain terms.** A snapshot of everything a finite observer has legitimately got after $`n`$ steps: the events it has actually seen, the journal of which source produced them, the context it is working in, and the probes still available. Moving to $`O_{n+1}`$ means appending one *realized* event — never a guessed future one.

**The bridge.**

```math
O_n=(\text{events through }n,\ \text{source journal},\ \text{field context},\ \text{admissible probes}).
```

The SUCC arrow $`O_n\to O_{n+1}`$ appends a realized event; representation changes may be invertible or lossy.

**The precise statement.** **Status: definitional (research frame).** Boundary: erasing a residual is not erasing the original observed fact; a source label or ideal membership is **not** evidence that an external physical process has occurred. See [FOUNDATIONS.md §2](../../docs/FOUNDATIONS.md) and [The Finite Observer](The-Finite-Observer.md).

### Omega, $`\Omega=\varphi^{-1}-\gamma`$

**In plain terms.** In the project's origin story, you take the golden ratio's reciprocal as the "ideal coherent path" and the Euler–Mascheroni constant as its "realized logarithmic" shadow; $`\Omega`$ is their difference, read as an ideal-versus-realized defect. This picture is motivating, not established.

**The bridge.**

```math
\Omega=\varphi^{-1}-\gamma,
```

where $`\varphi^{-1}`$ is the all-ones continued-fraction fixed point (ideal path) and $`\gamma`$ is the accumulated harmonic-vs-log discrepancy (realized shadow); numerically $`\Omega\approx0.0408`$.

**The precise statement.** $`\Omega`$ is a **declared same-dynamical-system comparison**, pinned to the Farey–Gauss realization. **Status: PROVED (LOCAL)** as a scalar identity within that system; the *interpretation* as an ideal/realized defect is **UNVERIFIED** (the genesis-intuition claim stays unverified). Boundary: $`\Omega`$ is **not** a canonical invariant of the bare circle, and sharing its value across lineages is not a common source. See [TOPIC_ATLAS.md §Genesis](../../docs/math_memory/TOPIC_ATLAS.md) and [The Genesis Intuition](The-Genesis-Intuition.md).

### Receipt rule

**In plain terms.** You are not allowed to kill an idea by assertion. To call something refuted you must *show* the body: a concrete counterexample, a cited theorem, an existing refuted entry, or a typed contradiction. No receipt, no refutation — the idea is parked as unverified with the blocking wall named.

**The bridge.** A refutation $`\Rightarrow`$ `REFUTED` requires a demonstrated receipt $`\in\lbrace `$counterexample, cited theorem, ledger REFUTED entry, typed contradiction$`\rbrace `$; otherwise the verdict is `UNVERIFIED` with the wall named.

**The precise statement.** **Status: enforced methodological constraint** (hard rule). Boundary: surviving a crucible is **not** a status promotion — an upgrade still costs an independent proof; numerical agreement alone never promotes a claim. See [METHOD.md](../../docs/METHOD.md).

### RH and Weil positivity

**In plain terms.** The Riemann Hypothesis, and the specific positivity statement (Weil's criterion) equivalent to it. The project connects to RH only as a careful application and is scrupulous that nothing here proves it. **RH PROVED: NO.**

**The bridge.** Weil's criterion recasts RH as positive-definiteness of a completed signed distribution $`W_{\mathrm{Weil}}=\Psi''`$ (see *Suzuki screw function*). The one conditional on record is the classical "if every anchored Gram is PSD, then RH follows" — a restatement, not a proof.

**The precise statement.** **Status: OPEN.** No SUCC construction in this repository yields Weil positivity or an RH proof; RH is never labeled IdealHard/undecidable/Fucked (`"RH_is_mathematically_unprovable": "NOT_ESTABLISHED"`). Boundary: **no nontrivial zero positions of ζ are used as construction inputs**; positivity without the original source plus completed Γ/pole/Weil domains does not count. See [OBSERVER_PROOF_ACCESS.md §4](../../docs/OBSERVER_PROOF_ACCESS.md), [CARRIER_ATLAS.md §5](../../docs/CARRIER_ATLAS.md), and [The Riemann Connection](The-Riemann-Connection.md).

### Source

**In plain terms.** The thing being observed — the entity that actually *carries the authentic law*. The observer never sees the source whole; it interacts with it through realized events. Keeping "the source" distinct from "the model of the source" is one of the deepest commitments of the theory.

**The bridge.** A source supplies a coordinate ring $`R`$ and, at each stage, an uncertainty fiber $`B`$ with justified zeros $`I(B)=\lbrace f\in R: f(s)=0\ \forall s\in B\rbrace `$; shrinking $`B`$ to $`B'\subseteq B`$ can only *justify more* identities, $`I(B)\subseteq I(B')`$.

**The precise statement.** **Status: definitional (research frame).** Boundary: a source label is a property of a triple, never intrinsic to an object (see *FieldClass*); the authentic source — not a convenient counterfeit — is what any success must be *forced by*. See [FOUNDATIONS.md §0](../../docs/FOUNDATIONS.md).

### Source-indexed transition

**In plain terms.** A single lawful step of the observer, stamped with *which source* produced the new fact. It is a successor move that appends one realized, source-labelled event — and the labeling is what lets honest composites be told apart from counterfeits.

**The bridge.** The arrow $`O_n\to O_{n+1}`$ appends a realized event. The arithmetic illustration uses the causal Dirichlet logarithm $`b=\log_\ast a`$: at independent primes $`p,q`$,

```math
b(pq)=a(pq)-a(p)a(q).
```

Genuine zeta data give $`b(6)=0`$ though $`a(6)=1`$ (explained by earlier channels); a counterfeit $`a(6)=2`$ gives $`b(6)=1`$.

**The precise statement.** **Status: definitional (research frame), with a CLASSICAL arithmetic illustration.** Boundary: a transition's source index records provenance; it is not a claim that a physical process occurred. See [FOUNDATIONS.md §2](../../docs/FOUNDATIONS.md).

### Status labels

**In plain terms.** Every meaningful claim in the repository wears a label that says *exactly how much you may trust it*. A reader must always be able to see whether a line is a theorem, a finite experiment, a hope, or a corpse.

**The bridge.** The vocabulary: **CLASSICAL** (established theorem), **PROVED (LOCAL)** (proved in a scoped setting), **TESTED MODEL** (finite-tested only, never a certificate), **HYPOTHESIS** (proposed), **CONDITIONAL** (true given stated unproved inputs), **UNVERIFIED** (not decidable here; wall named), **OPEN** (genuinely unsettled), **REFUTED** (killed with a receipt).

**The precise statement.** **Status: enforced labeling discipline** (AGENTS.md item 4; METHOD.md). Boundary: finite numerical precision is **never** a proof certificate unless backed by rigorous error bounds or sound interval arithmetic; surviving a test is not promotion. See [AGENTS.md](../../AGENTS.md) and [METHOD.md](../../docs/METHOD.md).

### Steelman–crucible–verdict

**In plain terms.** The project's method for handling any new idea, in three beats: first build the strongest *faithful* version of it (steelman — no strawman in heroic costume); then attack it where it is weakest with a real receipt (crucible); then write down a labeled verdict and its boundary. It is how intuition becomes something you may or may not trust.

**The bridge.** steelman (strongest faithful reading, with explicit objects/domains/hypotheses/quantifiers) $`\to`$ crucible (adversarial test + receipt) $`\to`$ verdict $`\in\lbrace `$SURVIVES at a label, FAILS with receipt$`\rbrace `$.

**The precise statement.** **Status: enforced methodology.** Boundary: a verdict of SURVIVES states what the claim buys, at what label, and what it does *not* establish; it is not a promotion. See [METHOD.md](../../docs/METHOD.md) and [Proof Access and Method](Proof-Access-and-Method.md).

### Suzuki screw function $`K_\Psi`$ and $`W_{\mathrm{Weil}}`$

**In plain terms.** The project's picture of relational cognition — comparing how *relations among* observations change — leads to a two-input "mixed second difference." Remarkably, the sharp classical object with the same shape is Suzuki's screw function, whose mixed second derivative is exactly the Weil distribution behind RH. The analogy is real; the hard positivity is not supplied by it.

**The bridge.**

```math
K_\Psi(t,u)=\Psi(t)+\Psi(u)-\Psi(t-u),\qquad \partial_t\partial_u K_\Psi=\Psi''(t-u)=W_{\mathrm{Weil}}(t-u)
```

as a distribution. The single-observer terms $`\Psi(t),\Psi(u)`$ cancel under the mixed difference, leaving the relational term $`\Psi(t-u)`$.

**The precise statement.** **Status: CLASSICAL** (the identity itself). Boundary: global positive-definiteness of the completed kernel is RH-equivalent and **not established**; do not confuse pointwise positive curvature with positive-definite correlations ($`\Psi(t)=t^4`$ has $`\Psi''\ge 0`$ yet an indefinite two-time Gram, determinant $`-192`$). See [FOUNDATIONS.md §3](../../docs/FOUNDATIONS.md) and [The Riemann Connection](The-Riemann-Connection.md).

---

## Part 2 — Symbol and notation table

This table pins every symbol used across the technical pages, in the exact form the repository uses it, with its exact status. Where a symbol names a claim rather than a definition, the claim's status label is attached. The authoritative scoreboard is [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md); this table never promotes a status beyond it. (Kets are written $`\lvert n\rangle`$ so the table's column separators stay unambiguous.)

### Operators and carrier dynamics

| Symbol | Meaning and status |
|---|---|
| $`S`$ | Successor / additive shift, $`S\,\lvert n\rangle=\lvert n+1\rangle`$. **DEFINITION.** |
| $`V_p`$ | Prime dilation, $`V_p\,\lvert n\rangle=\lvert pn\rangle`$. **DEFINITION.** |
| $`V_p S = S^{p} V_p`$ | Braid relation coupling dilation and successor (SUCC additive ↔ FUCC multiplicative duality). **PROVED-LOCAL** on the declared finite domain. |
| $`V_p S_d = S_{pd} V_p`$ | FUCC affine law (genuine-prime dilation). **PROVED-LOCAL.** |
| $`G=\mathrm{diag}(n!)`$ | Gamma seed / factorial diagonal. **DEFINITION.** |
| $`M_G(A)=(GAG^{-1})^{\mathsf T}`$ | Gamma mirror map. **PROVED-LOCAL** — exact on its declared state/operator domain only; not a universal identity. |

### Characters, the orbit, and the gate

| Symbol | Meaning and status |
|---|---|
| $`e(x):=\exp(2\pi i x)`$ | Additive character; only the fractional part of $`x`$ survives. **CLASSICAL** (definition). |
| $`r(n)=\tfrac{4}{8n-7}-\tfrac{2}{8n-4}-\tfrac{1}{8n-3}-\tfrac{1}{8n-2}`$ | Authenticated four-pole BBP source term. **DEFINITION** (CLASSICAL spigot). |
| $`U_n`$ | Orbit carrying π's base-16 digits: $`U_0=0`$, $`U_n=16U_{n-1}+r(n)`$; digits live in $`\lbrace U_n\rbrace`$. **CLASSICAL** (exact rational orbit). |
| $`T_n=\sum_{j\ge1}16^{-j}r(n+j)`$ | Green tail completing the orbit: $`U_n+T_n=16^{n}\pi/16`$. **CLASSICAL.** |
| $`S_N(h)=\sum_{n\le N} e(hU_n)`$ | Signed Weyl sum ("the gate"), one value per frequency $`h\neq0`$. **DEFINITION**; the required decay is OPEN (next row). |
| $`\sum_{t\le N} e(h x_t)=o(N)`$ | Weyl gate: base-16 normality $`\iff`$ this holds for every fixed $`h\neq0`$. **CLASSICAL equivalence**; the gate itself is **OPEN / UNPROVEN**. |
| log moat (coeff $`1/14`$) | Modulus bound $`\lvert S_N(h)\rvert\le N-\tfrac1c(\sim\log N)`$, constant sharpened $`1/1250\to1/29\to1/14`$. **PROVED-LOCAL** — normalizes to **1**, NOT to 0; it is not $`o(N)`$. |

### The open π frontier

| Symbol | Meaning and status |
|---|---|
| **TARGET PS** | For all $`\varepsilon>0`$ and large shells $`B`$: $`\sum_{(n,l)\in S_B}(1-16\,d_{n,l})_+ \le \lvert S_B\rvert/16 + \varepsilon B^2`$. **OPEN.** PROOF_SPINE Step 6 proves TARGET PS $`\iff`$ base-16 normality (the *equivalence* is a **CONDITIONAL** theorem; the *inequality* is unproved). See [Part 3](#part-3--canonical-name-box-target-ps). |
| SP3 deficit | $`\liminf_B(15\lvert S_B\rvert-B^2 L_B(1))\ge 12-16\log 2\approx0.909`$. **PROVED-LOCAL**, sharp but **INSUFFICIENT** (order $`B^{-2}`$ saving). |
| $`R_0`$ | $`\lbrace\limsup_B \mathrm{Re}\,W_B(1)<1\rbrace`$ — the weakest rung. **OPEN.** |
| $`R_1`$ | Next rung up the ladder; $`R_1\Rightarrow R_0`$. **OPEN.** |
| $`R_0 \Leftarrow R_1 \Leftarrow (\mathrm{CH}) \Leftarrow (\mathrm{CH}_k) \Leftarrow`$ normality | The signed ladder — every implication left-to-right is weaker; all rungs are **OPEN** for π. |
| $`E_{N,M_N}\to0`$ | CRT Plancherel decay on an admissible schedule. **OPEN**. |

### Genesis and carrier-defect constants

| Symbol | Meaning and status |
|---|---|
| $`\delta(x)=\tfrac1x-\log(1+\tfrac1x)`$ | Euler / zero-one carrier defect, accumulating to $`E_1(x)=\log x-\psi(x)`$. **CLASSICAL.** |
| $`\gamma`$ | Euler–Mascheroni constant, $`=E_1(1)`$. **CLASSICAL.** |
| $`\varphi^{-1}`$ | Reciprocal golden ratio; all-ones continued-fraction fixed point (ideal path). **CLASSICAL.** |
| $`\Omega=\varphi^{-1}-\gamma\approx0.0408`$ | Oily–Macaroni scalar in the declared Farey–Gauss carrier. **PROVED-LOCAL** as a scalar; the ideal-vs-realized *interpretation* is **UNVERIFIED** and the golden reference is a **CHOICE**. |

---

## Part 3 — Canonical name box: TARGET PS

Three different estimates occur in this literature. All remain **open**.

- **TARGET PS** is the distant-pair inequality at fixed width $`1/16`$. [Proof spine, steps 5 and 6](../../docs/principia/PROOF_SPINE.md) gives the equivalence to base-16 normality.
- **SCE-07** in [Route B of the earlier contract](../../docs/PI_FRONTIER_CONTRACT.md) asks for the prescribed real-cell collision estimate $`K_p(1)=p^{o(1)}`$ at scale $`c=2/5`$ on the stipulated good primes. [SCE-03 and SCE-07](../../research/2026-10-24/PI_SOURCE_COLLISION_ENTROPY.md) distinguish the sufficient implication from its converse by a normal sequence that fails the analogous scale condition.
- **CRT Plancherel energy** is indexed by a modulus schedule and a frequency. A sufficient decay statement and the distant-pair inequality have different hypotheses and observables.

## Where to go next

- [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) — the per-claim status scoreboard.
- [Historical and Technical References](Historical-and-Technical-References.md) — provenance, the research record, and primary sources.
- [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) — the keystone scoreboard every status claim must agree with.
- [What Is SUCC](What-Is-SUCC.md) — the theory these terms belong to, in one pass.
- [The Pi Normality Program](The-Pi-Normality-Program.md) — the gate, the orbit, and the single open estimate.
- [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) — the open ladder in full.
- [Proof Access and Method](Proof-Access-and-Method.md) — FieldClass, steelman–crucible–verdict, and the receipt rule in action.
