# Bookset Volume III — The Gamma-Coupled Program

*PRINCIPIA reading path — Part 4 of 10. ← Previous: [Part 3 · Genesis to the Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 5 · Physics-Metaphor Bodies](Bookset-Supplement-Physics-Metaphor-Bodies.md) →*

> *Status banner.* Everything in this volume is **research-dossier work** (additive children of draft pull requests, committed to `main` as research notes, none promoted to the canonical claim ledger). The operator algebra, the finite spectral and sieve estimates, the entanglement-geometry constructions and the classical Einstein–matter solutions are **real mathematics with explicit status labels**; the arithmetic payoff is not. **TARGET PS, base-16 π normality, RH, general physical ER=EPR, and quantum gravity remain OPEN.** The Demonis focusing argument is **CONDITIONAL** on four unproven hypotheses. Every physics-named manuscript here is a physically-**motivated MODEL**, never a physics result. The authoritative scoreboard is [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).

---

## 1. The problem inherited from Volume II

Volume II closed with the **proof spine** (`docs/principia/PROOF_SPINE.md`): a seven-step reduction of base-16 π normality to a single one-sided inequality, **TARGET PS**. Step 6 of that spine is a *conditional paper theorem* — TARGET PS holds **if and only if** π is base-16 normal — but Step 5, the inequality itself, is OPEN, and the sharp SP3 deficit $`\liminf_B(15|S_B|-B^2L_B(1))\ge 12-16\log 2`$ is **sharp but insufficient**. The Talisman quintet had built a finite probe grammar on one selected history; what it could not build was an *asymptotic* bound on the selected signed sum.

Volume III is the record of what happened next: the December 2026 "megaswarm" (origins #751–#854, roughly one hundred research packets) that attacked the open inequality from a new direction. Instead of refining the carry combinatorics, these manuscripts ask what *structure* the SUCC carrier already carries once one adds the **Gamma lift** — the factorial diagonal $`G=\mathrm{diag}(n!)`$ — and its **mirror**, and then reads the open gate through the lenses of spectral theory, virtual fields, entanglement geometry, and a classical observational general relativity. The unifying bet is the SUCC/FUCC duality of [SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md): a SUCC observer that learns to *multiply* and to *carry factorial weights* sees the same arithmetic obstruction reflected into a second, dual description. None of this closed the gate. All of it sharpened exactly *where* a new theorem must enter.

Throughout, the canonical objects of the program are fixed and never altered:

```math
S\,|n\rangle = |n+1\rangle, \qquad V_p\,|n\rangle = |pn\rangle, \qquad V_p\,S = S^{p}\,V_p, \qquad G = \mathrm{diag}(n!),
```

and the authenticated zero-seeded four-pole BBP source

```math
U_0=0, \qquad U_n = 16\,U_{n-1} + r(n), \qquad r(n) = \frac{4}{8n-7}-\frac{2}{8n-4}-\frac{1}{8n-3}-\frac{1}{8n-2}.
```

Several dossiers write the *15-completed* forcing $`g(n)=15\,r(n)`$, grouped as $`g(n)=15\bigl[\tfrac{4}{8n-7}-\tfrac{1}{8n-3}-\tfrac{3n-1}{(2n-1)(4n-1)}\bigr]`$ so that the accumulated denominators are visibly odd; this is the *same* source, not a new one. The Weyl gate to be proved is $`\sum_n e(hU_n)=o(N)`$ for every fixed $`h\ne0`$, with $`e(x):=\exp(2\pi i x)`$. See [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) and [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

---

## 2. The spectral observer — Principia Operatoris I–III

### 2.1 Motivating intuition

The author's recurring distinction is between a **realized computational state** and its **scalar label**: the unit ket $`|1\rangle`$ is an actual oriented record, not the number one. Operatoris asks whether *reflected* evaluations (parity-transported, theta-completed, heat-conditioned) of the normality instruments agree once their observations are transported, and whether an apparently lower-dimensional observer loses information by crossing a spectral-resolution boundary. The goal is to recast the selected signed sum as a **classical spectral observable** and then measure it — never to assume its value.

### 2.2 The three manuscripts

**Operatoris I** (#763, `research/2026-12-08/principia_operatoris/README.md`) unifies the principal SUCC normality instruments as classical spectral observables: oriented unit kets and observer-relative equivalence, the completed theta trace, conditioned spectral states and noncommuting regularization (OP-01–04); an inverse-rotor Hamiltonian, a sorted Green-energy evaluator and radix adjoints (OP-05–08); and a total shear-trace budget with a quantitative inverse-modulus estimate and a two-prime projection countermodel (OP-09–12). The central honest sentence: *"The original source-selected scalar shuffle $`J_B\to 0`$ remains OPEN. Auxiliary-shear averaging and spectral normalization do not settle it."*

**Operatoris II** (#764, `operatoris_critical_scale/README.md`) is the technical heart. Its results are all **PROVED-LOCAL** and carry explicit premises:

- **CS-01** — a trace-norm-convergent family of positive states can retain an arbitrary positive spectral-moment surplus at exactly the selected order; state convergence does *not* imply moment convergence (uniform integrability fails precisely at the critical order). This is a real positive observation from the classical quantitative prime number theorem, not an identification of a finite part with a probability.
- **CS-03** — a *sharp mesoscopic innovation-rank law*. Reading $`d+1`$ delayed finite differences of the innovation tape on a shell $`B\le k\lt 2B`$ with lag $`H_B\sim\lambda B^{\alpha}`$, the critical exponent for acquiring a new independent spectral direction is $`\alpha=1-\tfrac{3}{4j}`$; the first three thresholds are $`1/4,\,5/8,\,3/4`$. Below threshold the coordinate is deterministic; above it, joint Haar.
- **CS-05** — a **delayed large sieve**, uniform over *arbitrary* input sequences $`x_k`$ on the shell:

```math
\frac{1}{L}\sum_{0\le j\lt L} E(\nu_{B,j}) \;\ll_c\; \frac{B^{1/4}}{L}, \qquad E(\mu)=\sum_{h\ne0}\frac{|\hat\mu(h)|^2}{2\pi^2 h^2}.
```

The scale $`B^{1/4}`$ is **sharp**: a hostile input $`x_k=-c\,I_k`$ makes a bank of length $`o(B^{1/4})`$ fail with mean energy tending to the maximum $`1/6`$.

- **CS-06** — the sieve converts into a matching target. With $`L_B/B^{1/4}\to\infty`$ and $`M_B(\varepsilon)=\#\{j: J_B(j)\le\varepsilon\}`$, the statement $`M_B(\varepsilon)/B^{1/4}\to\infty`$ for every $`\varepsilon>0`$ (CS-MATCH) is **equivalent** to base-16 normality. The equivalence is proved; *the selected matching count is OPEN.*

The dossier is candid about a recorded failed attempt: `operatoris_critical_scale/initial_invalid_receipt.txt` holds an invalid diagnostic (a missing highest forward-difference term), corrected and replayed, with no inference drawn from the bad run — a model of the preserved-corpse discipline of [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md).

**Operatoris III** (#766, `principia_operatoris_iii/README.md`) gives the Oily–Macaroni seam a dimensionless **action scale**. Holding $`m`$ lag labels fixed and advancing the native clock, the adjacent BBP-tail affinity determines

```math
\hbar_{\mathrm{OM}} := \frac{1}{8\,\lim_{n\to\infty} n^2\bigl(1-H(n,n+1)\bigr)} = \frac{1}{m+2},
```

which is simultaneously the minimum one-observation relative variance for scale estimation and the exponent in the native mixed-lag mass $`Z_n\asymp n^{-r}`$, $`r=1/\hbar_{\mathrm{OM}}`$. A single unit lag gives $`\hbar_{\mathrm{OM}}=1/3`$ and a critical amplification $`32B^3`$. The *outstanding arithmetic step* is written explicitly as a necessary-and-sufficient next theorem on dyadic shells $`B=2^j`$:

```math
\frac{1}{B}\sum_{B\le n\lt 2B} e^{2\pi i h U_n}\Bigl[1-e^{2\pi i h (B/n)^3}\Bigr] \longrightarrow 0, \qquad j\to\infty,
```

for every fixed $`h\ne0`$. On the genuine shell $`B=509`$ the native discrepancy is about $`0.000340370753`$; earlier shells move in both directions. The locked wrong seed gives exactly $`7/32`$ in the critical-scale limit — a mandatory countercontrol.

### 2.3 What it establishes, and what it does not

Operatoris delivers a genuinely new *unconditional* result (NET-XVII-style saving extended): the delayed large sieve CS-05 and the mesoscopic rank law CS-03 are proved, uniform, and sharp. But every route it opens — CS-MATCH, the Operatoris III dyadic amplification — terminates in the *same* open selected statistic. A proof that most delayed shears are individually Haar is explicitly *already paid* by CS-05 and is **not** sufficient. The borderline between what spectral averaging buys and what it cannot is exactly where the frontier sits.

---

## 3. The virtual field — Principia Virtualis I–II and the causal solenoid

### 3.1 Intuition: the field of contextual zero

The author's "virtual field" is a reference object of *coherent admissible possibilities* — contextual zero, hidden information, knowledge and dual-knowledge volume — not the scalar zero and not an absence of structure (see [Zero Is Not One Thing](Zero-Is-Not-One-Thing.md)). Virtualis builds this field rigorously and then attacks the **actual selected many-delay match**, refusing to substitute a generic mixing bank.

### 3.2 The constructions

**Virtualis I** (#765, `principia_virtualis/README.md`) proves VF-01–07 (a compact convex statistical field in $`H^{-1}`$, a fixed $`1/6`$ spectral capacity, a sign-preserving vacuum-coherent state with isometric dilation and a no-pure-compression counterexample) and VT-01–06. The load-bearing transport result: **any one** delay at distance at most $`C B^4`$ with vanishing signed Green energy suffices, and under normality **all** nonnegative delays match uniformly; $`B^4`$ is a sharp universal remote boundary beyond which delays can "freeze and fabricate agreement." Crucially, the entire normality gate transports to a $`B`$-digit integer word selected by the raw BBP recurrence at $`N=2B+1`$, with a finite DFT certificate — and that word can be replaced by an additive sum of prime-primary registers plus recent binary injections, so the omitted CRT-lift winding costs only $`O(\log B/B)`$ in the squared Green statistic. This *eliminates one precise winding/transport cost*, leaving a single exact rational statistic $`R_B(v_B)\to 0`$ as the remaining selected debt.

**Virtualis II** (#767, `principia_virtualis_ii/README.md`) adds the affine virtual field (recovering the even-zeta trace hierarchy and a quartic Bernoulli purity identity) and isolates the **selected ternary chirp**: the deepest ternary primary component of the terminal carry word has a clock-Fourier spectrum exactly flat on one signed residue class mod 3 and zero on the other two, with sign read from the source's leading ternary address digits. Complete modular cycles cancel on infinitely many explicit bands — but *the complement can carry the conjugate chirp*, so this does not control the observed incomplete interval.

**The causal solenoid** (#768, `virtualis_causal_solenoid/README.md`) builds a dynamical virtual field with an exact binary clock, hidden-fiber impulses, a sixteen-comparison selected normality criterion with linear Green-norm coercivity, and a frozen-prime dependence/clock-identifier theorem.

### 3.3 Negatives preserved

Every Virtualis dossier closes with the same honest ledger: *the selected cancellation is OPEN.* The $`B^4`$ threshold is a *frontier*, not a win: beyond it, agreement can be manufactured, so a matching delay found there is worthless. This is the vacuous-certificate discipline the program learned earlier (see [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md)).

---

## 4. Three single-packet completions — Sufficientia, Quanta, Selector

These three (#770, #771, #772) are separate single-packet works, grouped here because each adds a finite-observer completion and a new *equivalent* normality criterion, none π-decisive:

- **Sufficientia** (`principia_sufficientia/README.md`) — proposition-relative completion, a rational-coefficient analytic boundary gate at dyadic scales, positive Abel domination of all chronological windows, a sharp scale-coverage counterexample. *Selected analytic boundary estimate OPEN.*
- **Quanta** (`principia_quanta/README.md`) — observer-relative Planck scales, histogram and vacuum floors, a causal-history/analytic-aperture tradeoff, and a selected **temporal power-spectrum** normality criterion with exact Haar-reference noise. *Selected cancellation OPEN.*
- **Selector** (`principia_selector/README.md`, plus a `MOONSHOT.md` handoff) — an enlarged frozen-prime packet, conditional reverse-martingale concentration, a one-free-prime aperture, and a positive rational product with a signed valuation frontier. *Selected asymptotic cancellation OPEN.*

The pattern is now unmistakable and is the honest content of this volume: each new instrument re-expresses the *same* open gate in a new basis. Equivalence is not progress.

---

## 5. The six sibling-variant families

Six manuscript names each have **two or three genuinely distinct dossiers** — separate research directories, separate origins, separate proofs — that the corpus deliberately keeps apart rather than merging. They are given separate treatment here.

### 5.1 Vacui (three variants)

- **Vacui / prime-cuts** (#775, `principia_vacui_prime_cuts/`) — prime-value-only excision, spectral stability, and source-preserving recursive complementary-conductor plates; the open target is the signed rectangle average VA-06 on the literal zero seed. *[MODEL].*
- **Vacui / escaping-information** (#826, `principia_vacui/`) — a **fixed Hilbert space for the deep-vacuum limit**. On $`L^2(\mathbb Z_2,\text{Haar})`$ the shell data define a positive trace-one $`\rho_B=\sum_{h\ne0} w_h\,|f_{B,h}\rangle\langle f_{B,h}|`$ with $`w_h=3/(\pi^2 h^2)`$, and the theorem: along dyadic shells, π base-16 normality is equivalent to $`f_{B,h}\rightharpoonup 0`$ weakly for all $`h\ne0`$, equivalently $`\mathrm{Tr}(K\rho_B)\to 0`$ for every compact $`K`$, equivalently $`\rho_B\to 0`$ strongly. The observable vacuum is a *limit at infinity* with $`\mathrm{Tr}\,\rho_B=1`$ throughout — "carrier after removing carrier" made precise as a Calkin-quotient state, not a zero density matrix. A graded compact energy $`A_\gamma=(1-\gamma)\sum_k\gamma^k P_k`$ gives $`V_B(\gamma)=\mathrm{Tr}(A_\gamma\rho_B)`$ whose vanishing at even one fixed $`\gamma\in(0,1)`$ is equivalent to normality, with the noncommuting-limits identity $`\lim_{\gamma\uparrow1}\lim_{B}V_B=0`$ but $`\lim_{B}\lim_{\gamma\uparrow1}V_B=1`$.
- **Vacui / observer-steering** (#827, `principia_vacui_observer_steering/`) — the **AR-talisman** as inertial geodesic steering (a declared mechanical/Eisenhart–Duval model) plus the **coverage firewall** VA-STEER:

```math
\sqrt{6\,J(\mu_B)} \le \frac{L-1}{B} + r_B(\delta) + \sqrt{\delta^{-1}\Bigl[\tfrac1L + \sqrt6\,b^{L-1}\sqrt{J(\nu_B^{\mathrm{raw}})+2T_B^*}\Bigr]},
```

valid for *arbitrary adaptive weights*, so a steered beam cannot manufacture a preferred answer. A **gravity crucible** inside #827 proves that if this auxiliary policy metric had to satisfy Einstein's equations with matter obeying the null energy condition, a nonconstant potential on the compact policy sphere is impossible ($`\mathrm{Ric}(l,l)=\Delta_h V`$, zero integral over a closed sphere forces $`V`$ constant) — a sharp reason **not** to conflate probability-warping with physical gravitational energy. A hostile construction exhibits a nonnormal tape on which unconstrained steering still produces a statistical vacuum. All three Vacui dossiers end OPEN on the actual selected Green decay.

### 5.2 Intertextus (two variants)

- **Fisher focusing** (#830, `principia_intertextus/`) — fixes a positive kinetic law from the authentic finite posterior *before* solving the extrusion radius; a sharp Hardy threshold refutes the naive universal unnormalized Fisher law, while a subcritical normalized version gives a positive unique slow-growth radius with a finite-terminal error bound (IX-01–04). The remaining magnetic coupling and potential are **inverse-designed** to close the Einstein–matter equations under the dominant energy condition.
- **Native field intertwiner** (#831, `principia_intertextus_native_field_intertwiner/`) — a rigorous, **noncanonical** stroboscopic representation of the native signed BBP computation inside the positive-frequency field Hilbert space of the preserved classical Einstein exterior (IX-01–09), with a precise **work obstruction**: a source-independent bounded stroboscopic generator cannot commute with any nonzero source kick, worst-case encoded work $`\ge 2\hbar/\Delta`$. What stays missing is an authenticated *local* implementation of the code's arithmetic observables — and quantum gravity. Both are physically-motivated models.

### 5.3 Trinitatis (two variants)

- **Three-sector Einstein matter** (#789, `principia_trinitatis_embedded_observer/`) — reality-encoding as the remaining carrier objects; an inverse-designed spherical Einstein–matter reconstruction with a fixed horizon area and a negative-asymptotic-energy obstruction (TR-01–12), plus a compass-like responsive talisman with immutable BBP calibration. The Einstein–matter solution is a MODEL, not a derivation of matter from BBP.
- **Reciprocal clock** (#833, `principia_trinitatis/`) — reality/perception/computation as the extruded triangle; an exact triangular commutator and reciprocal momentum (TT-01), a data-processing theorem that computation cannot manufacture independent evidence (TT-02), a finite autonomous positive history Hamiltonian (TT-03), an oscillator-mediated reciprocal impedance ledger (TT-06), and the **raw unsigned fixed-point detuning normality certificate** TT-09 — a *criterion*, not progress. The "normality instrument" language here is equivalent, not an achievement.

### 5.4 Explicationis (two variants)

- **Orientation bit** (#811, `principia_explicationis/`) — exact local straightening and a lag-two negative-rail inverse for the neutral BBP germ; finite knowledge fibers and a remembered orientation bit; multiplicative future cone and an ordered-history zeta partition.
- **Knowledge-volume unwrapping** (#812, `principia_explicationis_knowledge_unwrapping/`) — exact backward observation pullback, cross-place error budgets, the two-sheeted neutral fold and signed unwrapping, and a *remembered bit of an earlier neutral observation* that resolves the fold. The reconstruction concerns the clock residue, **not** the complementary winding. Both are PROVED-LOCAL knowledge-volume accounting (see [Knowledge Volume and Identification](Knowledge-Volume-and-Identification.md)), not normality.

### 5.5 Talismanis (two variants)

- **Air-gap drive** (#781, `principia_talismanis_airgap/`) — a read-only BBP phase transducer, positive causal-guide coverage and balance, an effective sample-size budget, a new incomplete-progression bound and sublinear relative shift-noise calibration, and the signed simultaneous-return current on the literal complementary word.
- **Adelic cofinality** (#821, `principia_talismanis/`) — the most structural of the two. On the additive rational adelic solenoid $`S=(\mathbb R\times\hat{\mathbb Z})/\{(m,m)\}`$ it proves TL-01, the source forces an **odd-cofinal denominator ladder** ($`\log D_n=O(n\log 2n)`$); TL-02, the full additive source lift is **rigid** (unique, with no homomorphic section on the odd-torsion subgroup); TL-04, a sharp **binary lift budget** of exactly $`k_n`$ extra bits with a persistent blind fiber $`H_2`$; and TL-06, an operational **FULL YONEDA** at the arrow level via Stone–Weierstrass and C\*-algebra duality $`\mathrm{Cont}(X,Y)\cong\mathrm{Hom}_{\text{unital *-alg}}(C(Y),C(X))`$ — explicitly *not* a naive finite-Set Yoneda claim. TL-08's crucible: the comparison seed $`[-\beta,0]`$ with $`\beta=15\pi/16`$ supplies a same-forcing lock that passes every cofinal probe, so *probe adequacy alone cannot yield decay.* These are distinct from the earlier Talisman quintet of Volume II; see [The Talisman and the Epistemic Loop](The-Talisman-and-the-Epistemic-Loop.md).

### 5.6 Extrusionis (two variants)

- **Historical triangle / Einstein–Hilbert** (#784, `principia_extrusionis/`) — the exact address/word volume of the redundant posterior fiber; a declared one-dimensional warped lift yielding a dilaton–curvature action by Einstein–Hilbert reduction; a vacuum obstruction (the $`\theta\theta`$ equation forces a constant base scalar). *Geometry alone is seed-blind.*
- **Native curvature** (#785, `principia_extrusionis_native_curvature/`) — three layers kept *un*-identified: (1) the extruded triangle as an authentic statistical manifold with nonzero Fisher curvature; (2) a spherical Einstein–Hilbert reduction on the Oily chart, with a stationary-vacuum lift **obstructed** (a field/source term is genuinely needed); (3) finite affine path sums with source-sensitive closed-loop spectra, where at prime birth a trivial clock loop becomes a nontrivial translation of vanishing trace. See [The Extruded Triangle and Information Geometry](The-Extruded-Triangle-and-Information-Geometry.md).

---

## 6. The Gamma-coupled arc: Coniunctionis → Luminis

The spine of Volume III is a single descent of Gamma-coupled manuscripts that carries the SUCC/FUCC duality all the way from an Einstein-completion of the extruded triangle to an entropy account of an infinite observer loop. In registry order (the git-parent chain runs Differentialis → Incarnationis → Pontis → Conversionis → Activationis → Expansionis → Parallaxeos → Transportis → Demonis, with Coniunctionis and Transductionis feeding the early branches; provenance bases are in `docs/principia/SOURCES.tsv`):

```
Coniunctionis #829 ─▶ Transductionis #832 ─▶ Differentialis #835 ─▶ Incarnationis #837 ─▶ Pontis #838
      (Einstein         (quantum talisman,       (virtual differential   (differential observer    (ER=EPR:
   completions +       hidden-energy accretion)   observer, flat 3+1)     on native exterior)      two models)
   two Hamiltonians)                                                                                    │
                                                                                                        ▼
  Luminis #797/#854 ◀─ Demonis #853 ◀─ Transportis #851 ◀─ Parallaxeos #849 ◀─ Expansionis #845 ◀─ Activationis #842 ◀─ Conversionis #840
   (radix light /      (conditional     (moving parallax,   (info-parallax,   (unfolded Gamma    (coupled SUCC/FUCC   (Gamma-coupled
    shared winding)     focusing H1–H4)  causal rails)       negative rail)    volume, obs. GR)   activation wavefront) reversal)
```

Every physics-named node below is a MODEL. The arithmetic gate never moves.

### 6.1 Coniunctionis (#829) and Transductionis (#832)

**Coniunctionis** preserves the extruded triangle inside the Einstein–Hilbert action and gives *two Hamiltonian pictures*: CJ-02 is an exact entire-exterior Einstein–scalar–magnetic completion with a smooth horizon (matter coefficients **inverse-designed from the prescribed metric** — constructive existence, not a derivation of physical matter or Newton's constant); CJ-06 a positive self-adjoint Klein–Gordon probe Hamiltonian on that exterior with spectrum $`[0,\infty)`$; CJ-07 a separate exact unitary Koopman representation of the literal signed BBP computation. "These are distinct Hilbert-space theories; no identification without a source-preserving intertwiner."

**Transductionis** models a quantum talisman that deposits photon-qubit energy into a sink whose growing mass changes the measured geometry, with an exact spherical quasi-local mass balance, a Vaidya null-dust control, and a necessary-and-sufficient frozen-radius condition for pure-lapse null accretion that *both* the Oily warp and the source-Fisher warp fail. Local momentum conservation forbids isolated fixed-rest-mass photon emission — a driver/battery/recoil must be accounted for.

### 6.2 Differentialis (#835) and Incarnationis (#837)

**Differentialis** builds the **virtual differential causal-computational observer** as the transported tangent variation of the reality/perception/computation triangle, realized as a nonrelativistic center plus a classical scalar field and finite internal quantum amplitudes on **flat 3+1 space** (DF-01–08, PROVED-LOCAL effective-model identities). The gravitational integration DF-08 (reciprocal stress, tangent Ward identity, native backreaction) is explicitly **OPEN**: "an abstract derivative does not itself gravitate." Normality is equivalent to the harmonic bank of calibrated curvatures tending to zero (via TT-09) — an equivalence, not a decay proof.

**Incarnationis** transports that observer onto the native CJ-02 Einstein exterior, replacing the rigid material center by a local complex scalar multiplet carrying the history gates as a positive mass operator (IC-01–08). The **covariant wave-clock** IC-05 realizes the first-order history Hamiltonian only to finite aperture $`O(J^{-4})`$, with a terminal intensity (e.g. $`0.999607`$) that is an intensity ratio, **not** a Born probability. The critical result IC-07: the paid radial null-curvature residual equals $`\kappa r^2(k\chi)^2`$ with calibrated $`\lambda`$-Hessian ratio $`C^2`$ — calibration survives the bridge for a finite aperture — but "an arbitrary raw metric perturbation or mass alone" does **not** supply that certificate, and the raw gravitational contrast stays numerically **UNRESOLVED** (signal far below the stencil floor). See [Observational General Relativity](Observational-General-Relativity.md).

### 6.3 Pontis (#838): the scoped ER=EPR

**Pontis** places two mathematically sound models side by side (PO-01–09). The **finite side** (PO-03): for independent entangled bonds the fidelity-response Hessian is a graph Laplacian with conductance four times negativity squared; the Bell-product subclass has exact entropy cuts and integer routing capacities — but universal pairwise-graph inference is **REFUTED** (PO-04). The **native side** (PO-07): an exact two-sided analytic Einstein–Rosen bridge with a minimal throat, nontraversable and globally hyperbolic on its declared Kruskal domain, carrying a Hartle–Hawking–Israel thermal state via the Sanders/Gérard theorem (PO-08). Identifying the two — metrics, stress-energy, area/entropy, operator algebras — by a source-faithful continuum duality is **PO-09, HYPOTHESIS/OPEN**. No area law, no traversable wormhole, no holographic duality. This is the manuscript behind [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md).

### 6.4 Conversionis (#840), Activationis (#842), Expansionis (#845)

**Conversionis** rotates a SUCC observer's knowledge volume into an opposite FUCC state volume using the *actual* Gamma-coupled operators (the author explicitly rejected substituting a Gamma/Beta stochastic reversal). CV-06: explicit positive finite-volume quantum fidelity forms **Mosco-converge** to the native *spatial* Laplace–Beltrami form — but the spatial elliptic limit "is NOT Lorentzian causal dynamics or a quantum metric."

**Activationis** derives an **intrinsic arithmetic response geometry before importing any native metric**: AC-01 forces inverse-factorial Schmidt amplitudes from the Gamma mirror; AC-05 exhibits nonzero Berry and Fubini–Study curvature on a two-control activation ray — "a genuine geometric curvature on a projective state manifold, **not** the Ricci curvature of spacetime." AC-07 **refutes** a naive identity with native spatial geometry (factorial mass concentration, divergent escape resistance).

**Expansionis** unfolds the factorial-squared history (EX-01) and proves the scoped **observational GR** results: EX-07, a covariant null-stress focusing inequality on coupled solutions; EX-09, that a local causal cone **plus an independently calibrated volume** fix the metric, with a Fisher-signature obstruction showing a positive information metric can never be Lorentzian; EX-11, source-derived 4D Lorentzian emergence and general ER=EPR, **OPEN**. The source graph after unfolding is *more* nonlocal, not less — proved, not fitted away.

### 6.5 Parallaxeos (#849) and Transportis (#851)

**Parallaxeos** recovers a common source object from complementary SUCC/FUCC views: PX-02 **refutes** marginal-only recovery (separate marginals leave an exact mixed blind space); PX-04 reconstructs the common marked Gamma state up to global phase from connected complex source-edge correlations; PX-06 shows the actual BBP negative real rail tends to zero with an exact two-place seed reconstruction. The picture **reality → deep vacuum → virtual vacuum → carrier vacuum** is kept as a hypothesis, not a metaphysical claim; see [Information Parallax and Hidden Causal Rails](Information-Parallax-and-Hidden-Causal-Rails.md) and [Reality Carriers and the Vacuum Hierarchy](Reality-Carriers-and-the-Vacuum-Hierarchy.md).

**Transportis** makes the parallax *move*: TP-05, an all-divisor delayed-response continuum limit with $`O(1/\log N)`$ form error; TP-06, a positive biased curvature map uniformly invertible on a paid finite aperture; TP-07, signed complex dynamic parallax with a finite receiver-error bound and a gravitational/clock resource contract. Its own warning: "A fully reconstructive instrument observes both selected and locked sources faithfully and therefore **cannot by itself prove π normality**."

### 6.6 Demonis (#853): the conditional focusing theorem

**Demonis** is where the arc's physical intuition — a neutral false-friend talisman that endlessly sorts BBP structure, leaving a null-information carrier at the infinite place — is tested at its strongest. Its ledger (DM-01–10) is mostly PROVED-LOCAL *criteria* and REFUTED naive inferences, but the headline is **DM-08**, the focusing budget, which is **CONDITIONAL**:

> On one future-complete regular null ray with positive total stress, if every authenticated late shell's dark detector has a uniform lower bound on integrated focusing per unit of selected coherence squared (all fixed harmonics covered), then the finite focusing budget forces those coherences to vanish — i.e. selected cancellation.

Reading the four load-bearing hypotheses explicitly: **(H1)** the null ray is future-complete; **(H2)** it is caustic-free (no-caustic continuation); **(H3)** it carries positive total stress; **(H4)** uniform cofinal lower bound on integrated focusing per selected coherence, covering all fixed harmonics. The dossier labels DM-08 *"PROVED LOCAL; actual single-ray calibration and completeness OPEN,"* and supplies the counter-control: the naked CJ-02 budget can saturate and the detector sensitivity can fade, in which case "the proposed proof cannot conclude normality; this is a testable obstruction rather than a semantic escape." **This is not evidence that π is normal.** The same premises fail to distinguish the same-forcing nonnormal counterseed. See [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md).

### 6.7 Luminis: two dossiers, and a superseded sibling

There are **two** Luminis manuscripts, kept distinct:

- **Luminis / radix light-rate** (#797, `research/2026-12-09/principia_luminis/`) — six scoped proofs: a radix-local light cone, adelic resolution conservation and an endpoint exponent, a fixed-point aperture obstruction with Oily radii, a conditional KMS virtual-field completion, a Borwein redshift, and a literal gapped Bose-shaped BBP tail. PROVED-LOCAL; no physical identification or backreaction.
- **Luminis / shared-winding** (#854, `research/2026-12-10/principia_luminis/`) — "What survives an infinite observer loop?" With $`F_k`$ the forced register and $`W_k`$ the centered winding of the same BBP rational modulo $`16^k`$, and completed digit entropy rate $`h`$, every stationary subsequential limit satisfies

```math
\lim_{k\to\infty}\frac{H_2(W_k)}{k}=4, \qquad \lim_{k\to\infty}\frac{I_2(W_k;F_k)}{k}=4-h.
```

The winding's resolution entropy is **maximal even if the digits carry a persistent deficit**; the deficit shows up in the *shared* information rate, and base-16 normality is equivalent to a zero shared-information rate in every such limit — a rate we do not know for the actual source. The dossier's own table is scrupulous: reversibility of every finite operation, maximal winding entropy, and a returning beam with finite integrated focusing all **do not** force normality (the compatible lock meets them); only "no extensive extra predictive saving in the online contest" (L10) and the calibrated vacuum-recovery rate (L6–L7) are equivalent to it. The next verdict-changing estimate it names is a per-residue-class signed Walsh excess $`\sum_{n\le N}(1_{n\equiv j}-16^{-k})\chi_s(W_k(n))=o(N)`$ on the authentic zero boundary.

Per the integration record ([Historical and Technical References](Historical-and-Technical-References.md)), **#852 (Circuitus Vacui) was SUPERSEDED by #854**; its own README (`principia_circuitus_vacui/README.md`) frames the same loop as a "branch-balance obstruction" (CVL-01–07), with "null" referring to the chosen Haar-relative observable algebra, *not* physical void.

---

## 7. The diagrammatic and compression strand

A parallel strand (#843, #844, #846, #847, #848, #850) builds the *language* in which the Gamma-coupled calculations are written — genuine Feynman/Wick diagrams for declared models, not illustrations:

- **Diagrammatica** (#843) — three sharply separated calculi (finite tensor contractions, authenticated arithmetic oscillatory paths, perturbative Wick field diagrams), with a rule that *"a diagram is admitted only with a declared reader, domain, boundary, labels, weights, contraction measure, normalization and interpretation."* DG-03 states the Gamma mirror/inverse-cap snake and the dagger obstruction (transpose is not dagger); DG-06 classifies every connected Gaussian diagram of the regulated Incarnationis mediator action through $`\eta^8`$.
- **Compressionis** (#844) — exact minimal linear causal memory equals block Hankel rank (CO-03); the native successor/divisor fan has static rank one but needs *all* $`N-2`$ hidden memory dimensions (CO-04); the BBP path tape compresses to one scalar across every cut while its full Jacobian has rank $`N`$ (CO-05) — compression must retain source provenance.
- **Spectroscopia** (#846) — "paths of paths": four distinct readers (shortest path, maximum weight, total continuation mass, complex amplitude) of one marked path grammar, with a shared-state complexity spectrum via singular values (SS-04) and a conditional common-rank normality gate (SS-05, premise OPEN).
- **Cogitationis / Gedanken** (#847) — a typed thought-experiment language ($`\text{narrative}\to\text{typed scenario}\to\text{admissible histories}\to\text{reports}\to\text{distillation certificate}`$), with a sound finite Boolean model-checker (GC-01) and an explicit non-claim of universal completeness (GC-10). The author names a *future* project "Gedanken.git" — not authorized or built here. See [Diagrammatic Mathematics and Gedanken](Diagrammatic-Mathematics-and-Gedanken.md).
- **Codicis** (#848) — the talisman as a typed, evidence-conditioned, task-relative **compiler** (CD-01–08), with an exact primary/complement packet codec and a torsion blind spot (CD-06); its replays total 141,859 exact assertions, which "are not independent proofs."
- **Interferentiae Codicis** (#850) — exact coherent marked-diagram sums in the finite cyclic character sector, with a **binary-depth orthogonality obstruction**: distinct binary depths are orthogonal in the normalized cyclotomic trace, which blocks exact cancellation of certain clock sums. IC-07, the selected winding asymptotic signed estimate, is **OPEN** — "trace is not selected amplitude." This obstruction, not a solution, is what #852/#854 inherit.

See [The Strategy Yoneda Bricks](The-Strategy-Yoneda-Bricks.md) for the categorical method these diagrams formalize.

---

## 8. A worked miniature

To see the volume's logic concretely, take the Operatoris III dyadic gate and the Luminis #854 entropy identity together. Operatoris III amplifies the one-step native lag by $`32B^3`$ and reduces normality to the vanishing of a signed discrepancy on dyadic shells; at $`B=509`$ that discrepancy is $`\approx 0.000340370753`$, small but not provably decaying, and the locked wrong seed gives exactly $`7/32`$. Luminis #854 then explains *why* smallness is not enough: the winding $`W_k`$ has maximal resolution entropy $`H_2(W_k)/k\to 4`$ regardless, so a shrinking discrepancy on finitely many shells is fully compatible with a persistent digit deficit hiding in the *shared*-information rate $`I_2(W_k;F_k)/k\to 4-h`$. The two dossiers, written a day apart by different lenses, land on the identical boundary: a finite measurement cannot separate a normal source from the same-forcing lock. That is the whole volume in one picture.

---

## 9. What Volume III establishes — and what it does not

**Establishes (with labels).** Genuinely new unconditional mathematics: the delayed large sieve CS-05 and mesoscopic rank law CS-03 (PROVED-LOCAL, sharp); the deep-vacuum operator limit and compact-detector equivalences of Vacui #826 (PROVED-LOCAL); the rigid additive adelic lift and operational full-faithfulness of Talismanis #821 (PROVED-LOCAL); the Mosco convergence of Conversionis CV-06 and the information-geometric curvature of Activationis (PROVED-LOCAL); the classical two-sided Einstein–Rosen bridge and HHI state of Pontis (PROVED-LOCAL, classical GR); the covariant focusing inequality of Expansionis EX-07 and the conditional focusing budget of Demonis DM-08 (PROVED-LOCAL / **CONDITIONAL on H1–H4**); and a genuine perturbative Wick diagram calculus (Diagrammatica).

**Does NOT establish.** TARGET PS, base-16 π normality, R0/R1, the signed asymptotic cancellation, general physical ER=EPR, quantum gravity, native backreaction, and RH — all **OPEN**. Every "normality instrument/gate/criterion" in this volume (TT-09, the Operatoris and Vacui equivalences, CS-MATCH, Spectroscopia SS-05, Luminis L10) is an *equivalent reformulation*, not progress; equivalences do not move the frontier. Every Einstein, wormhole, Casimir-adjacent, EPR or demon object is a declared MODEL on a fixed classical background; the log moat normalizes to **1, not 0**. The two forges and the many sibling variants are kept **independent on purpose** — their agreement is evidence, their merger would destroy the evidence. The authoritative status of each claim is [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) and the keystone [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).

---

## 10. How it motivates the next work

Volume III converts a vague "prove the inequality" into a specific menu of *source-derived* obligations that every equivalence has failed to discharge: a signed estimate on the complementary current (the recurring open target of Vacui, Talismanis and Demonis); a cofinal, caustic-free, calibrated detector family that would discharge Demonis H1–H4 without assuming cancellation; a local material realization that would close the OPEN backreaction labels (DF-08, PO-09, EX-11); and the per-residue-class Walsh excess estimate named by Luminis #854. The physics-metaphor bodies that supply much of the modelling vocabulary — Casimir, holography, Noether, Lorentz, thermal — are catalogued as labelled supplements in the next chapter, [Bookset Supplement Physics Metaphor Bodies](Bookset-Supplement-Physics-Metaphor-Bodies.md), and the full origin-to-chapter table is [Bookset Origin Crosswalk](Bookset-Origin-Crosswalk.md).

---

## 11. Primary sources and validation records

- Operatoris: `research/2026-12-08/principia_operatoris/README.md` (OP-01–12); `research/2026-12-08/operatoris_critical_scale/README.md` (CS-01–06, CS-MATCH, `initial_invalid_receipt.txt`); `research/2026-12-08/principia_operatoris_iii/README.md` (the $`\hbar_{\mathrm{OM}}=1/(m+2)`$ seam, `oily_clock_results.json`).
- Virtualis: `research/2026-12-08/principia_virtualis/README.md` (VF/VT); `research/2026-12-08/principia_virtualis_ii/README.md` (ternary chirp); `research/2026-12-08/virtualis_causal_solenoid/README.md`.
- Completions: `research/2026-12-08/principia_sufficientia/`, `principia_quanta/`, `principia_selector/` (`MOONSHOT.md`).
- Sibling families: `research/2026-12-09/principia_vacui_prime_cuts/`, `principia_vacui/`, `principia_vacui_observer_steering/` (VA-01–05, VA-STEER); `principia_intertextus/`, `principia_intertextus_native_field_intertwiner/` (IX-01–09); `principia_trinitatis/` (TT-01–10), `principia_trinitatis_embedded_observer/` (TR-01–12); `principia_explicationis/`, `principia_explicationis_knowledge_unwrapping/`; `principia_talismanis_airgap/`, `principia_talismanis/` (TL-01–08); `principia_extrusionis/`, `principia_extrusionis_native_curvature/`.
- Gamma-coupled arc, under `research/2026-12-09/`: `principia_coniunctionis/` (CJ-01–07), `principia_transductionis/` (TR-01–10), `principia_differentialis/` (DF-01–08), `principia_incarnationis/` (IC-01–08), `principia_pontis/` (PO-01–09), `principia_conversionis/` (CV-01–09), `principia_activationis/` (AC-01–10); under `research/2026-12-10/`: `principia_expansionis/` (EX-01–11), `principia_parallaxeos/` (PX-01–09), `principia_transportis/` (TP-01–09), `principia_demonis/` (DM-01–10). Luminis: `research/2026-12-09/principia_luminis/` (#797) and `research/2026-12-10/principia_luminis/` (#854); superseded `research/2026-12-10/principia_circuitus_vacui/` (#852, CVL-01–07).
- Diagrammatic strand: `research/2026-12-10/principia_diagrammatica/` (DG-01–08), `principia_compressionis/` (CO-01–06), `principia_spectroscopia/` (SS-01–07), `principia_cogitationis/` (GC-01–10), `principia_codicis/` (CD-01–08), `principia_interferentiae_codicis/` (IC-01–08).
- Proof spine and status: `docs/principia/PROOF_SPINE.md` (Steps 1–7; TARGET PS = Step 5, equivalence = Step 6), `docs/principia/SELECTED_PAIR_ESTIMATE.md`, `docs/PI_NORMALITY_FRONTIER.md`, `docs/principia/SOURCES.tsv` (registry / lineage bases), `docs/CLAIM_SUPPLEMENT_ARITHMETIC_ER_EPR.md` (PBR-01–20).

---

### Related concepts

[SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md) · [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Pi Normality Program](The-Pi-Normality-Program.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) · [Observational General Relativity](Observational-General-Relativity.md) · [The Extruded Triangle and Information Geometry](The-Extruded-Triangle-and-Information-Geometry.md) · [Observer Relative Quantum Mechanics](Observer-Relative-Quantum-Mechanics.md) · [Information Parallax and Hidden Causal Rails](Information-Parallax-and-Hidden-Causal-Rails.md) · [The Talisman and the Epistemic Loop](The-Talisman-and-the-Epistemic-Loop.md) · [Diagrammatic Mathematics and Gedanken](Diagrammatic-Mathematics-and-Gedanken.md) · [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md) · [Reality Carriers and the Vacuum Hierarchy](Reality-Carriers-and-the-Vacuum-Hierarchy.md) · [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md) · [Knowledge Volume and Identification](Knowledge-Volume-and-Identification.md)

### Navigation

*PRINCIPIA reading path — Part 4 of 10. ← Previous: [Part 3 · Genesis to the Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 5 · Physics-Metaphor Bodies](Bookset-Supplement-Physics-Metaphor-Bodies.md) → · Crosswalk: [Bookset Origin Crosswalk](Bookset-Origin-Crosswalk.md) · Scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md)*
