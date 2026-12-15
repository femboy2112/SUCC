# What SUCC Has — and Has Not — Proved

> *The honest scoreboard. This page exists so no reader ever has to guess which parts of
> Observational SUCC are **proved**, which are **tested but not proved**, and which are **open
> dreams**. If a claim is not on the "has proved" side here, treat it as not proved — however
> exciting it sounds elsewhere. For the full per-item register with exact labels and references,
> see [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md). If this page ever
> disagrees with the [repository claim ledger](../../docs/CLAIM_LEDGER.md),
> the repository wins.*

---

## What changed with Main XXXI (2026-12-15)?

**In plain terms.** Main XXXI brought three more research packets (#928 NUMMI, #929 PONTIS EX CUCC, #930 RENORMALIZATIONIS) into the repository and added one new packet, PRINCIPIA SYNTHESIS XXXI. It proved several exact *local* statements. The sharpest is a new Collatz certificate that is strictly stronger than the previous one — it fires in more cases, including one the earlier gate could not reach — but it is still a *local* certificate, and universal Collatz, π normality, TARGET PS, physical ER=EPR and quantum gravity are exactly as open as before. SUCC still has no proof of RH; `RH_PROVED` stays NO.

**How the packets were checked.** Each donor file is kept byte for byte. A per-packet adversarial audit (one reviewer per packet, plus a verifier pass) returned zero overclaim or caution flags across all packets, and the five load-bearing central results were re-derived by hand. Every auditor was a same-model agent, so their agreement is a consistency check, not independent human review. The [Main XXXI claim audit](../../docs/integration/main_xxxi/CLAIM_AUDIT.md) is authoritative, and sixteen reused identifier prefixes are cited by packet path.

### What Main XXXI proved (with its boundary)

| Result | Label | Boundary |
|---|---|---|
| SX-01: exact-transport source-below gate $`T^r(u)<n`$ | PROVED LOCAL | Strictly dominates the RN-71 integer gate and extends to $`r=1`$ (0 violations across 10,566,359 events). A sharper *local* certificate; SX-04 refutes "fires for every $`n>2`$ at its first deep near-miss" |
| RN-01–74: block compiler, Chebyshev shadow, integer gate | PROVED LOCAL | RN-06 refutes universal one-block descent (Mersenne). Local descent is not descent below the source; the RN-20 root-only guard is kept |
| OR-01: central-node exact-two descent, $`5/6`$ contraction | PROVED LOCAL | Universal at central Pascal nodes only; $`31`$ never reaches the central line |
| OR-04/05: integer-cycle count via $`\Pi_0`$; Knight exclusion | PROVED LOCAL | Rational periodic-word counts are not integer cycles (the $`19/5`$ control). Uniform projector-vanishing OR-07 is OPEN |
| DI-05: BBP orbit equidistribution-equivalent to the π digit orbit | PROVED LOCAL (criterion) | The Weyl decay / entropy debt (CH) is OPEN; base-16 normality implies base-2 only |
| PA-04: completed-Weil / Yoneda pinbed | CONDITIONAL | Global positivity is equivalent to RH as a cofinal test, not a proof; PV-11 and the eigenvalue $`-1/2`$ pair are refuted controls |

### What Main XXXI did not prove

- **Universal Collatz — OPEN.** The new gate is a sharper *local* certificate. A proof that it fires below the source for *every* $`n>2`$ would close Collatz by strong induction; that proof is not given, and 2.21% of deep near-misses are local-only. Nontrivial positive cycles and divergent orbits stay open; OR-04's projector sees integer cycles but OR-07's uniform vanishing is open.
- **π base-16 normality — OPEN.** DI-05 matches the BBP source orbit to the π digit orbit, but the required density/decay input (CH) is still missing, and no normality follows from mixing, entropy or affinity.
- **RH — no SUCC proof.** `RH_PROVED` stays NO. PA-04 reduces RH to a cofinal positivity test; no completed-Weil positivity is inferred from a positive exterior form, and no zero positions enter any construction. The external machine-checked Lean proof is unchanged and was not replayed by SUCC.
- **Physical ER=EPR and quantum gravity — not claimed.** The #929 EHHS strand includes hard negative results (PX-01/09/10); no physical bridge, traversability, spacetime emergence or mass calibration is claimed.

---

## What changed with Main XXX (2026-12-14)?

**In plain terms.** Main XXX brought fourteen research packets into the repository and added one new packet, PRINCIPIA REDITUS. It proved several exact statements. Most of them say *where* a hard problem sits rather than solving it. Universal Collatz, π normality, TARGET PS, physical gravity and quantum gravity are as open as before. SUCC still has no proof of RH. Externally, RH now has a machine-checked proof, which SUCC did not replay.

**How the packets were checked.** The [Main XXX claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md) re-ran the donor probes and tried to refute the most load-bearing proofs. No audited donor proof was found wrong. The defects were labels, receipts and identifier collisions. One receipt value is false: the TRANSDUCTIONIS E16 certificate is too small by a factor of 100, and the [rerun](../../docs/integration/main_xxx/errata/transductionis_channel_probe_rerun.json) gives the correct value. Every auditor was a same-model agent, so their agreement is a consistency check, not independent human review. Donor files are never edited. Cite a donor result together with its correction in the claim audit.

### What Main XXX proved (with its boundary)

| Result | Label | Boundary |
|---|---|---|
| XC-01, XC-02: minimal-source characterization; $`U_j(M)=V_j(M)+A_j`$ exactly for $`M\in\{3,5,7\}`$ | PROVED | Fails for $`M=9`$ |
| XC-03: $`V_j(3)\to0`$ iff $`W_{\rm bad}=0`$ iff every positive odd seed reaches 1 | PROVED; BOUNDARY | A criterion equivalent to positive Collatz, not a reduction. ROTATIONIS RO-24's "genuine unsolved part" is the conjecture itself |
| XC-04: for one fixed positive seed, summable pressure iff the seed is eventually periodic | PROVED (criterion) | Cycle-blind. False for negative sources. RO-23's pressure gate is redundant with the winding gate |
| XC-14: the radix-four analogue of Tao's Prop. 1.14 is false | PROVED (route REFUTED) | The radix-four law $`\nu_\infty`$ is singular |
| RO-24 certificate; UNITATIS UC-J4 bound $`W_{\rm bad}<0.000013121757`$ | PROVED-FINITE | Calibrations with no long-time Collatz content |
| XP flywheel verdict | PROVED / REFUTED, by reading | Ledger retention PROVED (lossless). Noise cancellation REFUTED. Same-channel SNR gain REFUTED. Single-observable variance reduction survives only at a stated cost (XP-13 interference nodes, XP-12 lossy export). Delay and dispersion survive |
| UNITATIS NS-03: Wigner delay $`\delta'(k)=2\log(2k/B)+o(1)`$ | Proved in UNITATIS NS-03; disclosed proof, one same-model audit: sound with caveats | The same formula is REDITUS XP-C1, which stays labelled CONJECTURE in REDITUS |
| XB-01: forcing-level arguments are seed-blind | BOUNDARY (PROVED) | Finite observational data cannot certify normality |
| XB-02: fixed rational mutations are harmless | PROVED / PROVED-FINITE | No linear transfer exists for the masking family |
| XB-03: lock depth $`k_n^{(P)}<41n+42P-41`$ at the literal seed | CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020 | Linear in $`n`$. Normality needs density control |
| XB-05: the wall is a density statement such as (CH) | BOUNDARY (PROVED given named imports) | Every slowly growing lock bound is compatible with collapse |
| UNITATIS UC/UA: terminal joint quotient and objective algebra | DISCLOSED | Local mathematics in declared models |

The objective observer of CUCC is the formally completed CUCC relative to the lawful observation family. It is not omniscience, tractability, universal arithmetic convergence or physical spacetime ([CUCC contract](../../docs/CUCC.md)).

### What Main XXX did not prove

- **Universal Collatz — OPEN.** So are exclusion of nontrivial positive cycles and of divergent positive orbits. The alias-tail limit XC-C1, $`3^jA_j\to2/(3\pi^2)`$, is a CONJECTURE. Rigorous enclosures exist only for $`j\le13`$, and the limit is CONDITIONAL on the Fourier-decay hypothesis FSM_4 (XC-08). The coercive estimate REDITUS was asked for FAILED: what separates positive integers from the controls is sign, integrality, drift and stabilisation. Rational periodic-word counts are not integer cycles.
- **π base-16 normality and TARGET PS — OPEN.** The authentic prime-complement CUCC diagonal must still cancel on the actual zero-seeded chronology. UNITATIS UK-1 holds for every seed, so it is not source-specific. UK-3's rational seeds are shell-dependent near-coherent locks.
- **Physics from the EHHS/PONTIS chain — conditional or not claimed.** $`W_E>0`$ holds exactly when a Collatz counterexample exists. Every nonzero PD/PV/RP physical conclusion is conditional on $`W_Ef(c)>0`$ and vacuous under Collatz. No self-consistent semiclassical solution, mass calibration, physical ER=EPR, traversability or quantum gravity is claimed. UNITATIS RE is matter-mode state tomography, not ER=EPR.
- **RH — no SUCC proof.** `RH_PROVED` stays NO, meaning "not proved by a SUCC artifact". Externally, Levent Alpöge released a Lean proof on 2026-11-20. On 2026-11-21 the Lean FRO and the Mathlib Initiative certified the statement and proof of Mathlib's `RiemannHypothesis`. The community repository's Comparator check is public and its CI passes. It has not been refereed in human form, and SUCC did not replay it ([external RH status](../../docs/integration/main_xxx/CLAIM_AUDIT.md#external-rh-status)). Older "RH OPEN" lines describe the SUCC route at their time.

### Claims the audit relabeled downward

- NEGATIVORUM's "moonshot SURVIVES" is **NOT SUPPORTED** in its strong form. Its identities remain PROVED LOCAL.
- The "Hurwitz detector" of `principia_gandalf` GA-58/GA-61 and NV-07 is an exact relabeling of whether $`c/(A-B)`$ is an integer. It adds no discriminating power.
- `principia_gandalf` GA-19–22 are PROVED LOCAL *conditional on* the imported Bourgain–Chang theorem, not "unconditional".
- QUADRATURAE ND-04 is an RH-equivalent reformulation (criterion, not progress).

The full list is in the [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#corrections-of-status-and-wording).

---

## What changed with CUCC?

*Main XXIX summary, retained as written. Its RH sentence describes the SUCC route at that time; the current RH status is in the Main XXX section above.*

The observer can check whether different reports could arise from one source. [Volume IV](Bookset-Vol-IV-CUCC-and-the-Fellowship.md) gives the finite compatibility theorem and the definition of an objective observer relative to a complete family of observations. A particular implementation can still lack a separating instrument.

[Volume V](Bookset-Vol-V-Geometry-and-Observers.md) derives results in declared frames and model actions. Identifying those models with physical gravity remains open. [Volume VI](Bookset-Vol-VI-Collatz-and-Coverage.md) proves that positive multiples of three suffice for Collatz. Universal coverage is open. [Volume VII](Bookset-Vol-VII-Whiting-Out-and-Pi.md) separates generating π from proving its digit frequencies. The Riemann hypothesis remains independently open.

---

## How we grade a claim

Every claim in the repository wears one label, and we use the same ones here.

| Label | What it means |
|---|---|
| **CLASSICAL** | A standard, already-known theorem of mathematics, used as an ingredient. |
| **PROVED-LOCAL** | Proved *within stated hypotheses*, on paper, inside this project. Not machine-checked unless it also says so. |
| **TESTED** | Checked by a finite computation or probe. Evidence, **not** a proof — a finite check never settles an infinite statement. |
| **CONDITIONAL** | Proved *if* some other, still-unproved thing holds. The "if" is load-bearing. |
| **OPEN** | Not proved. A target, a conjecture, or a criterion equivalent to one. |
| **REFUTED** | Shown false — and kept on the record as a guardrail, not buried. |

The golden rule: a **criterion** that is *equivalent* to a hard problem is still **OPEN**.
Rephrasing "$`\pi`$ is normal" as "this other quantity is zero" is progress in *understanding*,
never a proof.

---

## What SUCC genuinely has (proved or classical)

**In plain terms.** A real, checkable toolkit and a large catalogue of exact finite results
about observers, carriers, and the arithmetic of the BBP digit machine.

- **A freestanding observer framework.** The finite-observer calculus, lawful carrier transport,
  and the "a thing is known by its probes" (Yoneda) organising language are
  **PROVED-LOCAL / CLASSICAL** internal mathematics, with machine-checked (Lean) cores for parts
  of the foundations.
- **Exact finite identities by the thousand.** The arithmetic of the four-pole, zero-seeded BBP
  recurrence — carry decoders, winding/forced-register entropy identities, Schur complements,
  Gauss-multiplication and Gamma-mirror identities — is **PROVED-LOCAL**, much of it
  independently re-derived and replayed.
- **A genuine operator algebra for the Gamma coupling.** The successor $`S`$, the multipliers
  $`V_p`$, their braid $`V_p S = S^{p} V_p`$, and the Gamma lift $`G=\mathrm{diag}(n!)`$ with its
  mirror are the **actual** operators — **PROVED-LOCAL**, re-checked on explicit finite matrices.
  No stochastic surrogate is substituted for them.
- **Two self-consistent classical models joined by a bridge.** On the geometry side, exact
  classical Einstein–matter solutions and a native Einstein–Rosen bridge are
  **PROVED-LOCAL / CLASSICAL** (paper proofs on declared domains).
- **Adversarial controls, kept as regression tests.** The "false-friend" countermodels — a
  deleted-winding lock, nonnormal families, changed-seed rotations — are **PROVED-LOCAL** and
  are the reason the project can tell a real result from a lucky one.
- **Equivalences (criteria) for normality.** Several exact statements of the form *"$`\pi`$ is
  base-16 normal **if and only if** [some cancellation / shared-information rate] vanishes."*
  These are **PROVED-LOCAL equivalences** — and, by the golden rule above, that leaves normality
  itself **OPEN**.

**The boundary.** All of the above are finite, classical, or paper-proved-within-hypotheses.
None of them, alone or together, proves $`\pi`$ normal, proves RH, or establishes a physical
quantum theory.

---

## The mandatory qualifications (preserve these exactly)

These boundary conditions are load-bearing. Each proved-local physics-flavoured result is fenced
exactly as the corpus fences it:

- **Gamma mirror identity — domain-exact.** It is exact **only on its declared state/operator
  domain**; it is a finite/local algebraic identity, not a physical vacuum-particle claim.
- **Entanglement-derived geometry — family-exact, not universal Einstein.** It is proved as
  **information geometry in specified finite families only**, explicitly *not* a universal
  identification with Einstein spacetime.
- **Native coupled matter system — classical.** It is a **classical** covariant field
  construction at finite regularization, not a derivation of all physical matter from the source.
- **Raw gravitational contrast — unresolved.** The selected-vs-dark metric difference
  ($`\sim10^{-13}`$) sits **below the stencil floor** ($`\sim2\times10^{-6}`$); it is numerically
  **unresolved**, not a measured gravitational effect.
- **Factorial unfolding — resources, not amplification.** It supplies **resources via explicitly
  paid entanglement/LOCC, NOT free computational amplification**; the naive full-fan version is
  REFUTED.
- **Demonis focusing theorem — conditional.** It is **CONDITIONAL** on a future-complete
  caustic-free ray and a uniform sensitivity constant that no mechanism supplies.
- **Selected sublinear entropy transport — OPEN.** The criterion is proved-local, but the
  sublinear transport **cost itself is OPEN**.
- **Source-selected winding — irreplaceable by an ensemble.** The entropy/mutual-information
  identities are proved-local, but the source-selected object **cannot be replaced by its
  reference/CRT ensemble**; maximal winding entropy is compatible with a locked nonnormal output.
- **Circuitus Vacui and Luminis — under their own hypotheses.** They hold only under their own
  stated hypotheses and claim **no** physical Maxwell demon, energy-from-information, ER=EPR, or
  quantum gravity.

---

## What SUCC does not have (open — do not believe otherwise)

**In plain terms.** Collatz, π normality, a SUCC route to RH and the proposed physical identifications remain open.

- **Collatz — OPEN.** Terminating seeds at every finite mixed aperture need not equal the prescribed integer.
- **Base-16 (and base-3) normality of $`\pi`$ — OPEN.** For base 16 the project gives one sharp,
  necessary-and-sufficient obligation, **TARGET PS**, an inequality on distant-block pairs of the BBP history. That reduction
  is a **paper theorem**; the inequality itself is **unproven**, and its weaker rungs R0/R1 are
  open too. The sharp sub-result SP3 is **sharp but insufficient** — a changed seed attains it.
- **The Riemann Hypothesis — SUCC route OPEN. Proved by SUCC: NO.** (For the external machine-checked proof, which SUCC did not replay, see the Main XXX section above.) The project describes the zeros and builds
  machinery around them, but the operator that would *prove* RH (the Connes-style "rabbit") is
  exactly the thing nobody has. It needs a source-derived completed Weil positivity form with
  mandatory fake-composite and non-Euler controls and no zero positions as inputs. Treat every
  RH-adjacent flourish as motivation, not result.
- **A general physical ER=EPR theorem — OPEN.** What exists is a **model-level correspondence**
  between sound mathematical constructions. Identifying their metrics, entropies and operator
  algebras by a source-faithful duality is **not** done; multipartite pairwise ER=EPR is REFUTED.
- **Quantum gravity / a quantized metric — NOT CLAIMED.** Every "quantum" construction here lives
  on a **fixed classical background**. A heading that reads like "quantizing gravity" (e.g. the
  #831 boundary-calibration note) is a **kinematic toy, explicitly not a quantization of
  Einstein's dynamical metric**.
- **"Diagrammatic mathematics" as a general system — OPEN.** What is proved is typed **finite**
  tensor contraction plus a Gaussian/Wick calculus. The **general compiler** is a *proposed*
  program, not an established result.

---

## The compact scoreboard

| SUCC **has** proved (or imported as classical) | SUCC has **not** proved |
|---|---|
| Reduction to odd multiples of three and the progression 12j + 3 | Universal Collatz convergence (**OPEN**) |
| Finite-observer calculus, carrier transport, Yoneda language (PROVED-LOCAL / CLASSICAL) | base-16 (and base-3) normality of $`\pi`$ (**OPEN**) |
| Thousands of exact BBP-source identities; carry decoders; winding/entropy identities (PROVED-LOCAL) | **TARGET PS** inequality for the zero seed (**OPEN**; only the equivalence is proved) |
| The Gamma operator algebra $`S,V_p,G`$ with braid $`V_pS=S^pV_p`$ (PROVED-LOCAL) | R0 / R1 and the (CH) ladder rungs (**OPEN** for $`\pi`$) |
| Weyl criterion: normality $`\iff \sum e(hx_t)=o(N)`$ (CLASSICAL equivalence) | A SUCC proof of the Riemann Hypothesis (SUCC route **OPEN** — "PROVED: NO"; external status in the Main XXX section) |
| TARGET PS $`\iff`$ normality — the equivalence only (CONDITIONAL theorem) | A general physical ER=EPR identification (**OPEN**) |
| SP3 deficit $`\ge 12-16\log2`$ — sharp but **insufficient** (PROVED-LOCAL) | Quantum gravity / a quantized metric (**NOT CLAIMED**) |
| Gamma mirror; entanglement-geometry; native matter; factorial unfolding — each **within its fence** (PROVED-LOCAL) | A general "diagrammatic mathematics" compiler (**OPEN**) |
| log moat normalizes to **$`1`$, not $`0`$** (PROVED-LOCAL) | Selected sublinear entropy transport cost (**OPEN**) |

---

## Things that were tried and **failed** — and we keep them

Good science keeps its tombstones visible. Among the recorded refutations: an off-critical
parity-sign law (indefinite), "label orthogonality $`\Rightarrow`$ normality," "dephasing by
fiat proves it," the naive full-fan factorial unfolding (trivial domain), and the attempt to
make a finite irreversible budget *part of the definition* of normality (it would exclude
legitimately normal histories). These **REFUTED** results are guardrails: they kill whole
families of tempting shortcuts.

---

## So why do all this, if the mountains are unclimbed?

Because the project's real subject is **how a finite observer earns knowledge at all** — and on
*that* question it has a genuine, rigorous, growing body of results. $`\pi`$-normality and RH are
the **crucibles** it forges tools against, not the definition of success. The honest "open" above
is not a failure report; it is the project refusing to lie to you about the hardest problems in
mathematics.

*See also: [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) ·
[The Pi Normality Program](The-Pi-Normality-Program.md) ·
[The Riemann Connection](The-Riemann-Connection.md) ·
[The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) ·
[Navigating the Research](Navigating-the-Research.md) ·
[repository claim ledger](../../docs/CLAIM_LEDGER.md).*
