# Theorem Status and Open Problems

This guide groups results by proof status. For claim-level statements and variants follow the [source registry](../../docs/principia/REGISTRY.md).

For the readable scoreboard in prose, see [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).
If this page ever disagrees with the
[repository claim ledger](../../docs/CLAIM_LEDGER.md),
the repository wins.

## Main XXXI (2026-12-15)

Main XXXI integrated three donor PRs — #928 NUMMI, #929 PONTIS EX CUCC and #930 RENORMALIZATIONIS — and the new packet [PRINCIPIA SYNTHESIS XXXI](https://github.com/femboy2112/SUCC/blob/af1b2e90a3dfc84248dcc9fdcb0da464e1714eb8/research/2026-12-14/principia_synthesis_xxxi/README.md) (prefix SX) on top of Main XXX. Donor results are read through the [Main XXXI claim audit](../../docs/integration/main_xxxi/CLAIM_AUDIT.md), which is authoritative. A per-packet adversarial audit (one reviewer per packet) returned zero overclaim or caution flags. Sixteen reused prefixes are cited by packet path, for example `principia_gammae OR-01`, and never renumbered.

| Result | Status and boundary | Proof or counterexample |
|---|---|---|
| RN-71 integer source-below gate $`(n-2)^2 4^r>9u^2 3^r`$; block compiler | PROVED LOCAL. A local certificate, not a universal descent | [RENORMALIZATIONIS #930](https://github.com/femboy2112/SUCC/blob/0471cb4d51950b8d5555d2bf1195ee6fe053979d/research/2026-12-14/principia_renormalizationis/README.md) |
| RN-06 universal one-block descent | REFUTED: the Mersenne source $`2^r-1`$ expands | [#930](https://github.com/femboy2112/SUCC/blob/0471cb4d51950b8d5555d2bf1195ee6fe053979d/research/2026-12-14/principia_renormalizationis/README.md) |
| SX-01 exact-transport gate $`T^r(u)<n`$ | PROVED LOCAL. Strictly dominates RN-71 and extends to $`r=1`$; 0 dominance violations across 10,566,359 deep-shadow events. A sharper local certificate, not a convergence proof | [SYNTHESIS XXXI](https://github.com/femboy2112/SUCC/blob/af1b2e90a3dfc84248dcc9fdcb0da464e1714eb8/research/2026-12-14/principia_synthesis_xxxi/README.md) |
| SX-04 "source-below at first deep near-miss for every $`n>2`$" | REFUTED (local-only and Mersenne witnesses). SX-02: 2.21% of deep near-misses are local-only (OBSERVED, range-bounded) | [SYNTHESIS XXXI](https://github.com/femboy2112/SUCC/blob/af1b2e90a3dfc84248dcc9fdcb0da464e1714eb8/research/2026-12-14/principia_synthesis_xxxi/README.md) |
| OR-01 central-node exact-two descent; $`5/6`$ contraction | PROVED LOCAL, universal at central nodes. $`31`$ never reaches the central line, so this is not a convergence criterion | [PONTIS EX CUCC #929](https://github.com/femboy2112/SUCC/blob/49251839c47315893104befffb5d7512a16be336/research/2026-12-14/principia_gammae/README.md) |
| OR-04/05 integer-cycle count via $`\Pi_0`$; Knight exclusion | PROVED LOCAL. Rational periodic-word counts are NOT integer-cycle counts (the $`19/5`$ control). OR-07 uniform projector-vanishing OPEN | [#929](https://github.com/femboy2112/SUCC/blob/49251839c47315893104befffb5d7512a16be336/research/2026-12-14/principia_gammae/README.md) |
| DI-05 BBP orbit equidistribution-equivalent to the π base-16 digit orbit | PROVED LOCAL (criterion). The Weyl decay / entropy debt (CH, DI-07) is OPEN; no normality from mixing, entropy or affinity; base-16 implies base-2 only | [#929](https://github.com/femboy2112/SUCC/blob/49251839c47315893104befffb5d7512a16be336/research/2026-12-14/principia_gammae/README.md) |
| PA-04 completed-Weil / Yoneda pinbed | CONDITIONAL: global positivity EQUIVALENT to RH as a cofinal test (Bombieri Thm 2), not a proof. No completed-Weil positivity inferred from a positive exterior form; the eigenvalue $`-1/2`$ off-axis pair REFUTES "diagonal positivity implies RH" | [NUMMI #928](https://github.com/femboy2112/SUCC/blob/7a8510882ac040249ce7d2f66dd638e09ebc31ff/research/2026-12-14/principia_acuum/README.md) |
| PV-06 rigorous outward-integer distance enclosures; PV-11 | PROVED LOCAL. PV-11 REFUTES "innovations vanish at squareful $`n`$". Necessity-only off-line-zero witness; no zero positions as construction inputs | [#928](https://github.com/femboy2112/SUCC/blob/7a8510882ac040249ce7d2f66dd638e09ebc31ff/research/2026-12-14/principia_acuum/README.md) |
| PX-01/04/09/10 EHHS/ER=EPR | PROVED LOCAL / boundary / negative results. No physical ER=EPR, traversability, spacetime emergence or mass calibration; PX-04 REFUTES a universal fidelity/entropy exchange constant | [#929](https://github.com/femboy2112/SUCC/blob/49251839c47315893104befffb5d7512a16be336/research/2026-12-14/principia_gammae/README.md) |
| RH | SUCC `RH_PROVED` = NO, re-affirmed. The external machine-checked Lean proof is unchanged from Main XXX and was not replayed by SUCC | [claim audit](../../docs/integration/main_xxxi/CLAIM_AUDIT.md) |

Still OPEN after Main XXXI: universal Collatz, nontrivial positive cycle exclusion, π base-16 normality, TARGET PS, R0, R1, (CH), SUCC-derived completed Weil positivity, physical ER=EPR and quantum gravity. Main XXXI adds proved-local theorems, refuted controls and one sharper local Collatz certificate (SX-01); it promotes no headline status.

## Main XXX (2026-12-14)

Main XXX integrated fourteen donor PRs (#912, #914–#926) and the new packet [PRINCIPIA REDITUS](../../research/2026-12-14/principia_reditus/README.md) (prefixes XC, XP, XB). Donor results are read through the [Main XXX claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md), which is authoritative for their status and wording. No audited donor proof was found wrong. The defects were labels, receipts and identifier collisions. One receipt value is false: TRANSDUCTIONIS E16 is too small by a factor of 100 ([rerun](../../docs/integration/main_xxx/errata/transductionis_channel_probe_rerun.json)). All audits are same-model consistency checks, not independent human review. Reused prefixes are cited with their packet, for example `principia_gandalf GA-19` and `principia_unitatis_cucc NS-03`.

| Result | Status and boundary | Proof or counterexample |
|---|---|---|
| RO-24's lamp $`V_j(3)\to0`$ | XC-03: equivalent to $`W_{\rm bad}=0`$ and to every positive odd seed reaching 1. PROVED, but a criterion (BOUNDARY), not a reduction | [XC manuscript](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md), [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#corrections-of-status-and-wording) |
| Fixed-source pressure exclusion | XC-04: equivalent to that seed being eventually periodic. PROVED (criterion). RO-23's pressure gate is redundant with the winding gate | [XC manuscript](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) |
| Alias-tail limit $`3^jA_j\to2/(3\pi^2)`$ (XC-C1) | CONJECTURE. Rigorous enclosures for $`j\le13`$ only (XC-10). CONDITIONAL on FSM_4 (XC-08) | [XC manuscript](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) |
| Radix-four analogue of Tao's Prop. 1.14 | REFUTED (XC-14). $`\nu_\infty`$ is singular | [XC manuscript](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) |
| Coercive estimate for positive Collatz | FAILED. The separating ingredients are sign, integrality, drift and stabilisation | [XC manuscript §4](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) |
| RO-24 certificate; UNITATIS UC-J4 $`W_{\rm bad}<0.000013121757`$ | PROVED-FINITE calibrations with no long-time content. UC-J's "fixed-floor estimate" is equivalent to Collatz | [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#principia-unitatis-926) |
| NEGATIVORUM strong verdict; Hurwitz detector | NOT SUPPORTED; exact relabeling of integrality. Identities PROVED LOCAL | [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#corrections-of-status-and-wording) |
| PONTIS flywheel hypothesis | Ledger retention PROVED. Noise cancellation REFUTED. Same-channel SNR gain REFUTED. Single-observable variance reduction only at a stated cost (XP-13, XP-12). Delay and dispersion survive | [XP manuscript](../../research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md), [EHHS/PONTIS frontier §4](../../docs/EHHS_PONTIS_FRONTIER.md) |
| Wigner delay $`\delta'(k)=2\log(2k/B)+o(1)`$ | Proved in UNITATIS NS-03; disclosed proof, one same-model audit: sound with caveats. REDITUS XP-C1 stays CONJECTURE | [RECONCILIATION.md](../../research/2026-12-14/principia_reditus/RECONCILIATION.md) |
| Nonzero PD/PV/RP physical conclusions | CONDITIONAL on $`W_Ef(c)>0`$. $`W_E>0`$ iff a Collatz counterexample exists, so they are vacuous under Collatz | [EHHS/PONTIS frontier §2](../../docs/EHHS_PONTIS_FRONTIER.md) |
| UNITATIS UR-13–17 half-then-full charge; UL-05; RE | First variation only, no nonlinear remainder, nontrivial only if $`W_Ef(c)>0`$. UL-05 has a gap (RP-02 transfer asserted). RE is matter-mode state tomography, not ER=EPR | [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#principia-unitatis-926) |
| Forcing-level arguments on the BBP source | XB-01: seed-blind. BOUNDARY (PROVED) | [XB manuscript](../../research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) |
| Fixed rational mutations | XB-02: harmless. PROVED / PROVED-FINITE | [XB manuscript](../../research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) |
| Anti-locking $`k_n^{(P)}<41n+42P-41`$ | XB-03: CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020 ($`\mu(\pi)\le7.103205334137`$). Linear in $`n`$ | [XB manuscript](../../research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) |
| The wall for the resonant diagonal | XB-05: a density statement such as (CH) is needed. BOUNDARY | [XB manuscript](../../research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) |
| Prime-complement CUCC diagonal on the zero-seeded chronology | OPEN. Equivalent to selected equidistribution. UNITATIS UK-1 is not source-specific; UK-3's seeds are shell-dependent near-coherent locks | [π frontier](../../docs/PI_NORMALITY_FRONTIER.md) |
| Terminal joint quotient and objective algebra (UNITATIS UC/UA) | DISCLOSED. The objective observer is the formally completed CUCC relative to the lawful observation family, not omniscience or physical spacetime | [CUCC.md](../../docs/CUCC.md) |
| RH | SUCC: `RH_PROVED` = NO. External: machine-checked Lean proof (Alpöge, 2026-11-20), certified by the Lean FRO and the Mathlib Initiative (2026-11-21), Comparator check public, CI passing, not refereed in human form, not replayed by SUCC | [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#external-rh-status), [RH handoff](../../docs/RH_HANDOFF.md) |

Still OPEN after Main XXX: universal Collatz, nontrivial positive cycle exclusion, π base-16 normality, TARGET PS, R0, R1, (CH), SUCC-derived completed Weil positivity, a self-consistent semiclassical solution, physical ER=EPR and quantum gravity. Off-line-zero branches (ND-02, HM-06/07, BR) have externally false hypotheses if the formal RH proof stands; they are retained as conditional mathematics.

## Main XXIX

| Result | Status and boundary | Proof or counterexample |
|---|---|---|
| Marked converse and finite compatibility | PROVED-LOCAL for the declared relation. Reconstruction of a forgotten report can fail. | [CNJ-01](https://github.com/femboy2112/SUCC/blob/80c48200e527b3712a2237423114d060bee626a1/research/2026-12-11/principia_coniunctionis/README.md), [CP-01](https://github.com/femboy2112/SUCC/blob/7ac424c52d7d6e0c9c725d64b48117efa6541f06/research/2026-12-12/principia_completionis/README.md) |
| Objective CUCC | DEFINITION relative to the lawful observation family. Some consistent inverse-limit points have no source. | [CP-03](https://github.com/femboy2112/SUCC/blob/7ac424c52d7d6e0c9c725d64b48117efa6541f06/research/2026-12-12/principia_completionis/README.md) |
| Residue repair | PROVED-LOCAL with interval, coprime banks and error bounds. Identical aliases can pass every guard. | [FD-01](https://github.com/femboy2112/SUCC/blob/83b0656bae5f7a9359c884f1961b6e3fc34cbd5d/research/2026-12-11/principia_fidelitatis/README.md) |
| Affine uncertainty and relative curvature | PROVED-LOCAL on specified domains and preparations. Physical calibration OPEN. | [IN-01](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/README.md), [CV-02](https://github.com/femboy2112/SUCC/blob/ece554edb9102be76a539e2c1cdfd44ca6de1734/research/2026-12-11/principia_curvaturae/README.md) |
| Multiples of three suffice | PROVED-LOCAL for ordinary positive Collatz. Coverage OPEN. | [CP-05](https://github.com/femboy2112/SUCC/blob/7ac424c52d7d6e0c9c725d64b48117efa6541f06/research/2026-12-12/principia_completionis/README.md), [AF-02](https://github.com/femboy2112/SUCC/blob/9fa969be2145c3eb1f7350403654d9f68ca9686e/research/2026-12-12/principia_activationis_foliorum/README.md) |
| Lottery for π/16 | PROVED-LOCAL under fair input bits. Frequency law of the deterministic digits OPEN. | [V-01](https://github.com/femboy2112/SUCC/blob/f6cc4a2ed7eede857131338a15d3e6c5e1655678/research/2026-12-11/principia_sortitionis/README.md) |
| Slow complement on every shell | REFUTED in the good-prime setting by overlapping shells. Signed cancellation OPEN. | [π frontier](../../docs/PI_NORMALITY_FRONTIER.md) |

## How to read a status label

| Label | Meaning |
|---|---|
| **CLASSICAL** | Established mathematics, cited to a standard source, used as an ingredient. |
| **PROVED-LOCAL** | Proved inside SUCC on its stated domain and hypotheses, on paper. Machine-checked only where it also says so. |
| **CONDITIONAL** | Holds *if* a named premise holds; the premise is named and still unproved. |
| **TESTED** | Finite numerical or probe evidence only. Never a proof certificate for an infinite statement. |
| **CONJECTURED / OPEN** | Not proved: a target, a conjecture, or a criterion equivalent to one. |
| **REFUTED** | Killed by a receipt (counterexample or typed contradiction); kept on the record as a guardrail. |
| **DEFINITION / MODEL** | A declared object or framework, not a claim. |

The golden rule: a **criterion equivalent** to a hard problem is still **OPEN**. Restating
"$`\pi`$ is normal" as "this other quantity vanishes" is progress in understanding, never a proof.

The four headline targets stay **OPEN everywhere in SUCC, no exceptions**: base-16 (and base-3)
normality of $`\pi`$, a SUCC proof of the Riemann Hypothesis (`RH_PROVED` = NO), a general
physical ER=EPR identification, and quantum gravity. RH itself has an external machine-checked
proof that SUCC did not replay; see the Main XXX section above.

---

## Classical results (standard mathematics used as ingredients)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| Weyl criterion for normality | CLASSICAL equivalence | Base-16 normality of $`\alpha=\pi/16`$ is equivalent to $`S_N(h)=\sum_{t\le N} e(h x_t)=o(N)`$ for every fixed $`h\neq0`$ (where $`e(x):=\exp(2\pi i x)`$). States *what must be proved*; the trivial bound is $`\lvert S_N(h)\rvert\le N`$. Supplies **no** cancellation, and no surrogate sequence may replace $`x_t`$. | docs/PI_FRONTIER_CONTRACT.md 20–28 |
| Four-pole BBP evaluation | CLASSICAL | The completed-orbit identity $`U_n+T_n=16^{\,n}\pi/16`$ with positive tail $`0<T_n<r(n+1)/15`$ is classical BBP evaluation of the four-pole recurrence. Establishes the $`\pi`$ identification with source provenance; does **not** establish any statistics of the digits. | docs/PI_FRONTIER_CONTRACT.md 14–46 |
| Baker–Harman–Pintz prime-gap bound | CLASSICAL | Bounds the near-block omission cost in TARGET PS transport at $`O(B^{-11/40})`$. A cited input; establishes nothing about $`\pi`$ by itself. | docs/PI_NORMALITY_FRONTIER.md (transport) |
| Data-processing / semantic-loss inequality | CLASSICAL | $`\mathrm{TV}(Cp,Cq)\le \mathrm{TV}(p,q)`$ is a proved classical theorem underlying the finite-observer calculus. Does **not** prove any curvature or Weil positivity statement. | docs/FOUNDATIONS.md 107–116 |

---

## Source-specific PROVED-LOCAL results (on the actual BBP source)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| SP3 sharp deficit $`\ge 12-16\log 2`$ | PROVED-LOCAL | On the PS far mask, $`\liminf_B\,(15\lvert S_B\rvert - B^2 L_B(1))\ge 12-16\log 2\approx0.909>0`$; the locked seed $`-\pi/16`$ attains equality. **SHARP but INSUFFICIENT**: an order-$`B^{-2}`$ saving from the normalized maximum while the normalized far sum still tends to $`15`$. Does **not** imply TARGET PS, R0, R1, or normality. | docs/principia/SELECTED_PAIR_ESTIMATE.md §3 |
| SP1/SP2, MC-01/MC-02 partial estimates | PROVED-LOCAL | Lag-dependent near-coincidence counts (ultra-close pairs $`O(1/\log B)`$; tip concentrates to a moving rational tube up to $`O(\log\log B/\log B)`$ exceptions). Control only the tip scale $`h/B^3`$; do **not** pay the fixed-$`1/16`$-width comparison. The hostile seed $`-\pi/16`$ fits all drift/curvature data yet is nonnormal. | docs/principia/SELECTED_PAIR_ESTIMATE.md 13–70 |
| Necessary Diophantine cost (ZSC-01/02, LMF-03) | PROVED-LOCAL | A real saving at one mode on all large shells forces a restricted exponent strictly below $`1`$ at denominators $`16^m`$. **NECESSARY, not sufficient**: holds for every real seed, so proves nothing about $`\pi`$. An (unrefereed) $`\mu(\pi)=2`$ yields **no** saving; refereed record $`v_{16}(\pi)\le 6.1033`$. | docs/PI_NORMALITY_FRONTIER.md 421–444 |
| log moat (coefficient $`1/14`$) | PROVED-LOCAL | The carrier-defect moat normalizes to **$`1`$, not $`0`$** — it is not an $`o(N)`$ statement and does not close any rung. Current ladder of coefficients: $`1/1250\to1/29\to1/14`$. | Pi-Normality / docs/CLAIM_LEDGER.md |
| Source-selected winding (Luminis L2) | PROVED-LOCAL | For every stationary subsequential limit, $`H_2(W_k)/k\to4`$ and $`I_2(W_k;F_k)/k\to4-h`$; normality is equivalent to zero shared-information rate. The digit entropy rate $`h`$ for $`\pi`$ is **unknown**, so the equivalence stays OPEN; the selected member **cannot** be replaced by a CRT/reference ensemble. Maximal winding entropy is compatible with a fully locked nonnormal output. | research/2026-12-10/principia_luminis/README.md |

---

## Conditional theorems (hold only if a named premise holds)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| TARGET PS $`\iff`$ normality (Proof Spine Step 6) | CONDITIONAL theorem (equivalence PROVED, inequality OPEN) | Proves that the fixed-$`1/16`$-width signed inequality TARGET PS is **necessary and sufficient** for base-16 normality of $`\pi`$. The **equivalence** is a proved paper theorem; the **inequality itself is OPEN**. Do **not** report "SUCC reduced $`\pi`$ normality to one inequality" as though the inequality held. | docs/principia/PROOF_SPINE.md Step 6 (94–96) |
| Demonis focusing theorem (DM-08) | CONDITIONAL | Under H1–H4 (future-complete caustic-free null ray; uniform $`c_h>0`$; cofinal detector coverage; a positive dark detector), cofinal calibrated dark observations would imply selected signed cancellation (hence normality). Authoritatively **CONDITIONAL** despite its donor "PROVED LOCAL" heading: no mechanism makes $`c_h`$ shell-independent, and single-ray completeness is open. | docs/integration/main_xxviii/README.md 72–75 |
| Raw gravitational contrast (GR IC-07) | CONDITIONAL (UNRESOLVED) | A finite-strength all-mode normality-equivalence criterion, conditional on per-shell calibration. **NOT normality progress** and **not a measured gravitational effect**: the selected-vs-dark metric difference $`\sim10^{-13}`$ sits under a stencil floor $`\sim2\times10^{-6}`$. | docs/integration/main_xxviii/README.md 76–80 |
| Circuitus Vacui (CVL-01..07) and Luminis (L1..L16) | CONDITIONAL | A faithful infinite epistemic loop with a branch-balance obstruction, and its optical follow-up. Results hold only under their **own** stated hypotheses (L1–L9/L12–L16 PROVED-LOCAL given chosen encodings; the physical-reservoir/demon law L10–L11 CONDITIONAL; CVL-07 OPEN). Explicitly **no** physical Maxwell demon, no energy-from-information, no ER=EPR, no quantum gravity. | research/2026-12-10/principia_luminis/README.md; principia_circuitus_vacui/README.md |

---

## Exact finite constructions (declared objects and finite identities)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| Four-pole zero-seeded BBP source contract | DEFINITION | $`U_0=0`$, $`U_n=16U_{n-1}+r(n)`$ with $`r(n)=\tfrac{4}{8n-7}-\tfrac{2}{8n-4}-\tfrac{1}{8n-3}-\tfrac{1}{8n-2}`$. Established source contract. Seed, poles, literal carries and seam are **not** gauge-invariant; a subexponential coboundary (e.g. $`g(n)=2n^2`$) preserves the completed orbit but changes carries — the hypotheses cannot be silently transferred to a mutant. | docs/PI_FRONTIER_CONTRACT.md 14–46 |
| Gamma operator algebra | PROVED-LOCAL | The successor $`S\lvert n\rangle=\lvert n+1\rangle`$, multipliers $`V_p\lvert n\rangle=\lvert pn\rangle`$, braid $`V_pS=S^{p}V_p`$, and Gamma lift $`G=\mathrm{diag}(n!)`$ are the actual operators, re-checked on explicit finite matrices. No stochastic surrogate is substituted. A finite algebraic structure, not a step toward normality or RH. | docs/principia (Gamma algebra) |
| Gamma mirror identity (DM-05, AC-01) | PROVED-LOCAL | $`M_G(A)=(GAG^{-1})^{\mathsf T}`$ forces inverse-factorial Schmidt amplitudes / fixes a source Hamiltonian vacuum, **exactly on its declared state/operator domain only**. A finite/local algebraic identity, **not** a physical vacuum-particle claim and not a step toward $`\pi`$ or RH. | docs/principia/SOURCE_INDEX.jsonl AC-01, DM-05 |
| Entanglement-derived geometry (AC-04/05, EX-09) | PROVED-LOCAL | Hidden-activation / law-family quantum-Fisher structure induces an effective Schur/clique coupling and a causal-cone+volume relation **within specified finite families**. Proved as **information geometry**; explicitly "not spacetime". **NOT** a universal Einstein identification; a positive information metric is not asserted Lorentzian. | research/2026-12-10/principia_expansionis/README.md EX-09 |
| Native coupled matter system | PROVED-LOCAL (classical) | A local covariant classical Einstein–history-rail action with dynamical native ruler, positive stress, constraint-compatible Cauchy data, and optical recovery, at finite regularization. **Classical** field theory, **not** a derivation of all physical matter or the native metric from arithmetic. | docs/principia/SOURCE_INDEX.jsonl DM-06/07, EX-07 |
| Factorial unfolding (EX-01/EX-03) | PROVED-LOCAL | Exact factorial-squared history unfolding with forced multiplicity; recovers the Gamma reference by projection, yields a deterministic uniform macro Bell output with paid LOCC. Resources come from **explicitly supplied** entanglement and paid normalization — **NOT** free amplification or quantum speedup. | research/2026-12-10/principia_expansionis/README.md EX-01/03 |

---

## Numerical / TESTED observations (evidence, not certificates)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| Finite shell classifications and frozen extensions | TESTED | Finite source-shell counts (e.g. $`46{,}315`$ classifications; extensions frozen through $`131072/65536`$) agree with the expected statistics. **Finite evidence only** — never a certificate; does not make R0/R1/(CH) "nearly proved". | docs/PI_NORMALITY_FRONTIER.md |
| Finite hex-digit frequency agreement | TESTED | Observed digit-block frequencies of $`\pi`$ match predictions over the computed range. A finite check **does not** settle the infinite normality statement. | docs/PI_FRONTIER_CONTRACT.md |
| GR IC-07 gravitational-contrast measurement | TESTED (UNRESOLVED) | The selected-vs-dark metric difference $`\sim10^{-13}`$ is **below** the stencil floor $`\sim2\times10^{-6}`$; numerically unresolved. Not a measured effect. | docs/integration/main_xxviii/README.md 76–80 |

---

## Formally-checked results (narrow Lean kernel)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| Lean-checked ZSC / OSP finite declarations | PROVED-LOCAL (machine-checked, narrow) | A narrow set of ZSC statements and OSP finite declarations are machine-checked under a pinned mathlib. Kernel-checks exactly the finite declarations stated; **does not** extend to the open infinite obligations (TARGET PS, R0/R1, normality). | docs/PI_NORMALITY_FRONTIER.md (Lean scope) |

---

## Conjectures and physical interpretations (OPEN / MODEL)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| General physical ER=EPR identification | OPEN | A genuine gravitational entanglement–wormhole duality derived from the arithmetic source. All ER=EPR-shaped constructions are arithmetic/information-geometry analogies or classical toy models (EX-11, DM-10, AC-10, CR-09 all OPEN); no spacetime dynamics, gravitational bulk, no-signaling violation, or source-canonical metric. Multipartite pairwise ER=EPR is REFUTED. | docs/integration/main_xxviii/README.md 6–10 |
| Quantum gravity / quantized metric | OPEN | A source-derived quantized gravitational field. GR #831 IX-08 is authoritatively a **kinematic toy** with no constraint quantization; every "quantum" piece lives on a fixed classical background. No quantized metric is claimed. | docs/integration/main_xxviii/README.md 81–82 |
| Finite-observer foundations | MODEL | Contextual zero, the relational second derivative (Suzuki even screw function), finite quantum-instrument records, the semantic-loss inequality. A **proposal plus cited/classified mathematics**, not a complete theory of cognition and not a proof of RH. No claim that Hilbert $`\gt`$ integers or that human brains perform these computations. | docs/FOUNDATIONS.md 9, 107–116, 184–186 |

---

## Refuted shortcuts (kept as guardrails)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| Naive full-fan factorial unfolding (EX-04) | REFUTED | The naive infinite-counting-measure full-fan unfolding has trivial domain. Kills the "free amplification" reading of EX-01/03. | research/2026-12-10/principia_expansionis/README.md EX-04 |
| Off-critical parity-sign law | REFUTED | The proposed law is indefinite ($`Z=4\,\mathrm{Re}(E^2-O^2)`$). Kills a family of parity-based shortcuts. | docs/CLAIM_LEDGER.md (REFUTED) |
| "Label orthogonality $`\Rightarrow`$ normality" | REFUTED | A tempting dephasing-by-labels argument shown not to imply normality. | docs/CLAIM_LEDGER.md (REFUTED) |
| "Dephasing by fiat proves it" | REFUTED | Imposing dephasing by assumption does not prove cancellation. | docs/CLAIM_LEDGER.md (REFUTED) |
| Finite irreversible budget inside the definition | REFUTED | Making a finite irreversible budget part of the *definition* of normality would exclude legitimately normal histories. | docs/CLAIM_LEDGER.md (REFUTED) |
| Naive phase-blind geometry identity (AC-07) | REFUTED | A phase-blind information geometry cannot certify the selected source; the naive identity is flagged REFUTED. | docs/principia/SOURCE_INDEX.jsonl AC-07 |

---

## Open proof obligations (the frontier)

| Item | Status | What it does / does NOT establish | Primary ref |
|---|---|---|---|
| base-16 (and base-3) normality of $`\pi`$ | OPEN | Not proved in any form. Finite numerical agreement is **not** a certificate; a conditional criterion is **not** its hypothesis. Does not establish decimal/absolute normality or logical independence. | docs/CLAIM_LEDGER.md 6–13 |
| TARGET PS | OPEN | The fixed-$`1/16`$-width signed inequality $`\sum_{(n,l)\in S_B}(1-16\,d_{n,l})_+ \le \lvert S_B\rvert/16 + \varepsilon B^2`$ for the original zero seed. Proved **equivalent** to normality; the inequality itself is **OPEN**. A finite sweep certifies only individual shells. | docs/principia/PROOF_SPINE.md 94–96 |
| R1 (ladder rung) | OPEN | $`\limsup_B \lvert W_B(1)\rvert \lt 1`$; strictly between (CH) and R0; implies R0. The NIBBLE premise (#745) that would prove it is OPEN, and a periodic $`1/7`$ control passes the nibble gate. | docs/PI_NORMALITY_FRONTIER.md 396–405 |
| R0 (binary digit-change density) | OPEN | $`\limsup_B \mathrm{Re}\,W_B(1) \lt 1`$ — binary digit changes of $`\pi`$ have positive lower shell density; the **smallest** open rung, implied by R1. Its necessary restricted Diophantine exponent $`\lt 1`$ is itself open. | docs/PI_NORMALITY_FRONTIER.md 84–89, 396–405 |
| (CH) / (CH$`_k`$) ladder steps | OPEN | Intermediate rungs in $`\text{normality}\Rightarrow(\mathrm{CH}_k)\Rightarrow(\mathrm{CH})\Rightarrow R_1\Rightarrow R_0`$, every implication strict. All OPEN for $`\pi`$. | docs/PI_NORMALITY_FRONTIER.md 396–405 |
| Selected sublinear entropy transport (DM-02) | OPEN | An entropy-transport criterion for selected signed cancellation. The criterion and high-depth concentration are PROVED-LOCAL, but the **sublinear transport cost itself is OPEN**. DM-03 is proved equivalent to normality, not an independent decay. | research/2026-12-10/principia_demonis/README.md DM-02/03 |
| Riemann Hypothesis via a SUCC route | OPEN (SUCC route); `RH_PROVED` = NO | External status: machine-checked proof, not replayed by SUCC (Main XXX section). The SUCC route requires a source-derived **completed** prime-Archimedean Weil form (genuine prime powers, Gamma/pole terms, valid test domain, mandatory fake-composite and non-Euler controls, **no** nontrivial zero positions as inputs). Universal completed Weil positivity is unproved; no $`\pi`$-DAG arrow has RH as hypothesis or conclusion. Ordinary Hilbert positivity $`\neq`$ the signed Weil form. | docs/RH_HANDOFF.md |

---

*See also: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) ·
[The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) ·
[The Pi Normality Program](The-Pi-Normality-Program.md) ·
[The Riemann Connection](The-Riemann-Connection.md) ·
[Glossary and Notation](Glossary-and-Notation.md).*
