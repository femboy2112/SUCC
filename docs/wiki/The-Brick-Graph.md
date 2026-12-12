# The Brick-Graph

> **Technical frontier appendix to [The Strategy Yoneda Bricks](The-Strategy-Yoneda-Bricks.md).** π base-16 (and base-3) normality is **OPEN**; the Weyl gate is **UNPROVEN**; **RH is OPEN (RH proved: NO).** This appendix exhibits the concrete decomposition the strategy page describes in words. **It relocates the open problem to a single named gluing edge; it does not solve it.** No brick claims or assumes `o(N)`, normality, or Weil positivity.

---

## 1. Plain meaning

The strategy page argues that the right way to attack π-normality is not to throw oneself at the whole wall, but to lay *bricks* — many small, individually checkable statements about objects Observational SUCC has actually constructed — and then ask whether they **glue** into one global object. This appendix is the concrete graph: five atoms (A–E), each a real SUCC object carrying one small established theorem, wired together by gluing edges (the overlap/compatibility conditions). The appendix then names the single edge — the **wall edge** — where the difficulty is forced to re-manifest, and shows precisely why gluing there is equivalent to the full open cancellation, not weaker than it.

## 2. Why the framework needs it

The repository's own metatheory is "construct categorically, verify relationally, certify globally through lawful source interfaces," where *local witness availability, global compatibility, source realization, and proof authority are independent gates* (`README.md`). The brick-graph is the instrument that makes those gates visible for the π problem: passing the brick gate (every local theorem verified) is demonstrably **not** global compatibility, **not** having the real source, and **not** proof authority. By cornering the irreducible content into one gluing obstruction, the graph turns a 117-year monolith into a single attackable object — the honest value of decomposition, and its honest limit.

## 3. How this differs from conventional usage

In ordinary mathematics a "reduction" usually makes a problem easier. Here the vocabulary is deliberately inverted: decomposition **relocates** difficulty rather than removing it. Two framings are load-bearing and kept strictly separate from the author's motivating pictures ("circle = self-adjoint line," "primes as phases," "quantum tunnel," "oily-macaroni"), which are a descriptive brush, not lemmas (`scratchpad/provenance/ANALOGY_PROVENANCE_LEDGER.md`, Concepts 10–15):

- **Yoneda is a tautology.** It *recognizes* a natural isomorphism once one is woven from the ambient presheaf threads; it cannot *manufacture* one. The restricted finite-horizon agreement is established; the full equivalence **is** normality (Concept 14).
- **The gluing law is cohomological.** Local Čech/Yoneda bricks glue if and only if every overlap holonomy constraint vanishes — an obstruction class in $`\check H^1(\text{graph};\mathbb F_2)`$.

## 4. Rigorous definition — the gate and the gluing law

The gate the graph localizes (**OPEN, never promoted**): π base-16 normality is equivalent to

```math
S_N(h)=\sum_{n\le N} e(h U_n)=o(N)\quad\text{for all }h\neq 0,\qquad e(x):=e^{2\pi i x},
```

with the explicit source carrier $`U_0=0`$, $`U_{n+1}=16U_n+r(n{+}1)`$, $`r(x)=\tfrac{4}{8x-7}-\tfrac{2}{8x-4}-\tfrac{1}{8x-3}-\tfrac{1}{8x-2}`$. A modulus bound such as $`N-O(\log N)`$ — which normalizes to $1$, not $0$ — is **not** an `o(N)` / cancellation result.

The gluing law is the repository's own exact finite model (PR #27; `SUCC_META_GENERATIVE_CHOICE_DESCENT.md`, lines 199–222): a local datum $t$ lifts to a global section iff its class vanishes in degree one,

```math
\exists x:\ \delta x=t \quad\Longleftrightarrow\quad [t]=0\in \check H^1(G;\mathbb F_2) \quad\Longleftrightarrow\quad \bigoplus_{e\in\gamma} t_e=0 \ \text{ on every closed walk }\gamma.
```

An "odd loop" is a cycle in the brick-graph whose signs refuse to close up — a contradiction detectable only by walking the whole loop, never from any single brick.

## 5. The atoms (concrete SUCC objects, each with its small theorem)

### Atom A — Restricted divisibility representable (the finite probe horizon)
The representable presheaf $`y_{J_B}(n)=\mathrm{Hom}_C(-,n)\big|_{J_B}`$ on the divisibility poset $C$, restricted to a finite observer subcategory $`J_B=\{1,\dots,B\}`$. **Theorem Y1 (ESTABLISHED, DEMONSTRATED):** $`y_{J_B}(a)\cong y_{J_B}(b)\iff B\lt D(a,b)`$, with $`D(a,b)=\min_{p:\,v_p(a)\neq v_p(b)} p^{\,1+\min(v_p a,\,v_p b)}`$. A finite observer cannot separate two targets below its horizon; the natural iso is exact within $B$ and never promoted to global equivalence. File: `provenance/origins/fuckingrh/research/2026-10-10/CATEGORICAL_YONEDA_RESOURCE_FRONTIER.md` (Thm Y1, §1).

### Atom B — Real circle-torsion Pontryagin brick (the real-place character)
The finite clock $`G_m=\mathbb Z/m\mathbb Z`$ with dual $`\widehat{G_m}=\mathrm{Hom}(G_m,\mathbb R/\mathbb Z)`$, state-projection $`\pi_{n,m}`$ and character-inclusion $`\iota_{m,n}`$, and the evaluation square $`\langle\pi_{n,m}(k),j\rangle_m=\langle k,\iota_{m,n}(j)\rangle_n`$ in $`\mathbb R/\mathbb Z`$. **Theorem Y6 (ESTABLISHED for finite torsion duality):** an exact, rational-exact, zero-free finite-to-continuous (Pontryagin) coupling to the real circle; the square commutes on the nose; a wrong inclusion multiplier is caught by mutation tests. The lift to the Archimedean Schwartz/Mellin/Weil core is explicitly **UNVERIFIED**. This is where the *real* character $`e(hx)`$ of the gate lives — a different locally compact group from Atom C. File: `CATEGORICAL_YONEDA_RESOURCE_FRONTIER.md` (Thm Y6, §8).

### Atom C — BBP 2-adic odometer source clock (the specific source carrier)
$`U_n=\mathcal T^{\,n}(0)`$ with $`\mathcal T(y)=\Phi(\Phi^{-1}(y)+1)=16y+r(\Phi^{-1}(y)+1)`$ and $`\Phi(x)=\sum_{s\ge 0}16^s r(x-s)`$ on $`\mathbb Z_2\cong\mathbb Z_{16}`$. **Theorems (PAPER-PROVED):** (BW-1) $`C_{\mathrm{past}}=\Phi(0)=0`$ exactly in $`\mathbb Q_2`$, via 2-adic logarithms of roots of unity; (BW-2) $`\Phi(n)=U_n`$ for all $n$; (BW-3) every block of $`16^k`$ consecutive times hits each residue $`\bmod\,16^k`$ exactly once, so **every fixed 2-adic character cancels exactly over complete periods** (PC-8), and $`v_2(U_n-U_m)=v_2(n-m)`$. The source zero $`C_{\mathrm{past}}=0`$ distinguishes the specific four-pole BBP source from a near-twin (generic clock $`\neq`$ specific source). **Status: RESTRICTED-ESTABLISHED on the 2-adic character group only** — explicitly *not* the real-circle cancellation. Files: `research/2026-10-27/BBP_BINWINDOW_ZERO_BOUNDARY.md` (BW-1/2/3); `research/2026-10-27/POINTED_CIRCLE_SOLENOID_TWO_ADIC_CLOCK.md` (PC-7, PC-8).

### Atom D — Cut-chart seam gauge cocycle (the overlap/transition datum)
The solenoid cut seam $`(1,z)\sim(0,z+1)`$ on $`(\mathbb R\times\mathbb Z_{16})/\mathbb Z`$; the chart-defect coboundary $`c_{a,n+1}-c_{0,n+1}=d_{n+1}-16d_n`$ (PC-1/PC-2); the midpoint representation budget $`\le \pi|h|/(16M)`$ (PC-4). **Theorem:** the complete signed character $`e(hx_n)`$ is invariant under cut choice (PC-3); the seam defect is an **exact coboundary** — trivial in cohomology. This is the Čech-style transition function certifying that bricks agree on overlaps. **Status: ESTABLISHED, and explicitly "a gauge, not a free saving"** — it supplies no signed cancellation (PC-4, §2, §7.3). File: `POINTED_CIRCLE_SOLENOID_TWO_ADIC_CLOCK.md` (§2, PC-1..PC-4).

### Atom E — Oily–Farey golden-γ defect (ideal vs realized)
$`\Omega=\lambda-\gamma`$, with $`\lambda=\varphi^{-1}=1/(1+\lambda)`$ the all-ones Gauss itinerary, realized as $`\Omega_N=x_N-E_N`$ on the shared Farey/Gauss continued-fraction carrier ($`E_N=H_N-\log(N+1)\to\gamma`$); Oily packet generating function $`G(z)=1/(2-z)^2`$ selecting $`q^\ast=\varphi^{-2}`$. **Theorem:** the same recursive arithmetic triangulation supplies both the ideal coherent path $\lambda$ and the realized logarithmic correction $\gamma$; their difference is a constant with certified finite bounds $`|\Omega_N-\Omega|\lt \tfrac1{F_{N+1}F_{N+2}}+\tfrac1{2N}`$ ($N=64$ proves $`\Omega\gt0`$). **Status: RESTRICTED-ESTABLISHED and explicitly not canonical** — "the choice of golden reference is not structural" (`research/2026-10-26/OILY_MACARONI_SOURCE_BRIDGE.md`, line 189); it does not identify a unique source from a finite prefix and does not pick out π. It decorates the graph with a defect constant; it does not force the gate. Files: `research/2026-10-27/FAREY_GAUSS_GOLDEN_GAMMA_GENESIS.md` (§2–4); `OILY_MACARONI_SOURCE_BRIDGE.md`. See [The Oily Macaroni Principle](The-Oily-Macaroni-Principle.md).

## 6. The edges (how the bricks glue — the overlap conditions)

```text
            Weyl functor-of-points (restricted)
        A ───────────────────────────────────── B
   finite probe                           real-place character  e(h·)
   horizon (Y1)                                  (Y6)
        │                                          │
        │                                          │   ★ WALL EDGE ★
   resource budget (D: π|h|/16M)       real ⟷ 2-adic mixed character
        │                                          │
        D ────── chart coboundary (PC-2) ───────── C
   seam gauge                           2-adic odometer source clock
   (PC-1..4)                               (BW-1/2/3, PC-7/8)
                                                   │
                                   shared CF/Gauss carrier (#340)
                                                   │
                                                   E
                                       Oily–Farey defect Ω = φ⁻¹ − γ
```

- **A — B (established finite agreement; OPEN extension).** Both are probe families $`\mathrm{Hom}(-,X)`$ — A the finite divisibility horizon, B the finite real-circle character horizon — glued as two restrictions of the Weyl criterion read as a functor of points. The overlap is a finite-horizon natural iso (**established**). The OPEN part is extending B's probe family from torsion/finite characters to **all** $`h\neq0`$ — that extension *is* the gate.
- **C — D (established, trivial holonomy).** D is literally C's transition function between cut charts; the overlap datum is the coboundary PC-2, whose class in $`\check H^1`$ is **zero**. Glues cleanly, carries no cancellation.
- **D — A (established).** The midpoint budget $`\pi|h|/16M`$ is a representation budget on the finite observer A, explicitly not a signed saving.
- **C — E (established, choice-dependent).** C and E share the recursive continued-fraction / Gauss carrier (PR #340 embeds Oily characters in the BBP logarithmic one-boundary). E measures an ideal-vs-realized defect on that carrier but is a **choice**, so it cannot force the real cancellation.
- **B — C (the WALL EDGE).** The real-circle character brick B and the 2-adic source clock C must agree on the **same** orbit $`U_n`$. The overlap is the real $`\leftrightarrow`$ 2-adic *mixed-character* comparison. This edge does **not** glue for free.

## 7. The predicted wall

The **B — C gluing edge** — the Archimedean (real-circle) $`\leftrightarrow`$ 2-adic place overlap — is where the Čech $`\check H^1(\text{graph};\mathbb F_2)`$ holonomy is predicted to **refuse to vanish**, and it is the single step that must carry the irreducible `o(N)` cancellation of the specific four-pole BBP source. The two neighbouring facts fence the prediction precisely: Atom C cancels *exactly* on the 2-adic character group (BW-3), while the gate demands cancellation on the *real* circle (Atom B). Everything else in the graph glues with trivial holonomy; the content concentrates on this one non-vanishing loop. **This is a relocation of the open problem, not a reduction of it** — gluing here is equivalent to the full gate, since the positive ingredient the bridge still requires is "an independent, non-circular Hodge-index / coercivity / energy inequality … or an explicit obstruction" (`CATEGORICAL_YONEDA_RESOURCE_FRONTIER.md`), which no brick supplies.

## 8. Limitations and counterexamples (the firewall ledger)

- π base-16/base-3 normality **OPEN**; the gate $`\forall h\neq0,\ \sum_{n\le N}e(hU_n)=o(N)`$ is **UNPROVEN**. $`N-O(\log N)`$ is a modulus bound, not `o(N)`.
- **RH proved: NO.** Function-field RH is a theorem (Weil/Deligne, genuine Frobenius spectrum + intersection positivity); number-field RH is not, and the analogy has not transferred (missing geometry over $`\mathrm{Spec}\,\mathbb Z`$). Connes' "RH $`\iff`$ positivity" is a reformulation, not a proof. See [The Riemann Connection](The-Riemann-Connection.md).
- Positive physical/semantic/Gram/spectral positivity is **not** completed Weil positivity. No brick constructs a positive Weil form (CY-6 UNVERIFIED).
- 2-adic Haar equidistribution + isometry + matching leading BBP decay + zero seed does **not** imply real-circle normality — **REFUTED** with exact receipt PC-9 ($`U_n^\ast`$ has real average $`\to 1`$). Borel measure-one normality is not progress; Champernowne/Copeland–Erdős are constructed-to-win, not natural constants.
- Yoneda is a **tautology**; the infinite realization object $`F_\infty`$ is terminal and ind-representable but **not finite-integer-representable** (`INFINITE_REALIZATION_LIMITS.md`) — the gap is exactly at the infinite probe. A diagram or analogy is not a theorem (`AGENTS.md`).
- A colimit / profinite / adelic completion is a limit **object**, not a completed infinite computation. "Quantum tunnel" is metaphor — ambient presheaf/coend leverage, no physics, no speedup, no ζ nontrivial-zero positions as inputs.

## 9. Related concepts and PRINCIPIA chapters

Parent article: [The Strategy Yoneda Bricks](The-Strategy-Yoneda-Bricks.md). Related: [The Pi Normality Program](The-Pi-Normality-Program.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) · [The Riemann Connection](The-Riemann-Connection.md) · [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md) · [The Oily Macaroni Principle](The-Oily-Macaroni-Principle.md) · [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).

PRINCIPIA chapters: the categorical decomposition belongs to the diagrammatic/compression strand of [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md).

## 10. Primary repository references

- `provenance/origins/fuckingrh/research/2026-10-10/CATEGORICAL_YONEDA_RESOURCE_FRONTIER.md` — Atoms A (Y1) and B (Y6); the missing coercivity/obstruction requirement.
- `research/2026-10-27/BBP_BINWINDOW_ZERO_BOUNDARY.md` — Atom C, BW-1/2/3, receipt PC-9.
- `research/2026-10-27/POINTED_CIRCLE_SOLENOID_TWO_ADIC_CLOCK.md` — Atoms C and D, PC-1..PC-8.
- `research/2026-10-27/FAREY_GAUSS_GOLDEN_GAMMA_GENESIS.md`, `research/2026-10-26/OILY_MACARONI_SOURCE_BRIDGE.md` — Atom E.
- `research/2026-10-19/SUCC_META_GENERATIVE_CHOICE_DESCENT.md` — the exact finite $`\check H^1(G;\mathbb F_2)`$ odd-loop gluing law.
- `README.md`, `AGENTS.md` — the independent-gates metatheory and the firewall discipline.
