# Main XXX claim audit

This audit covers the fourteen donor packets (#912, #914–#926) and the new Main XXX research packet. Every donor file is preserved byte for byte. [verify.py](verify.py) checks this against the integration commit. Where the audit found a defect, the correction is recorded here and in the [errata directory](errata/). The original manuscript and receipt are not edited.

**Method.** Each of eleven donor families was mapped by one reader. The reader read every manuscript in full and re-ran every probe. A second, independent auditor then tried to refute the six to ten most load-bearing proofs and re-ran two probes. Neither agent edited the tree. Both are same-model agents. Their agreement is a consistency check, not blind human review. The raw maps and audits were preserved locally during integration. This file records only verified conclusions.

## Verdict by family

| Family (PR) | Mapped results | Probe replay | Audit verdict |
|---|---|---|---|
| QUADRATURAE squares and CUCC (#915) | 76 | 19 exact, 3 without receipt | Sound. No proof gap in the ten audited proofs. Status-hygiene issues below |
| QUADRATURAE rails and kernels (#915) | audited from source | 2 exact reruns, 4 independent recomputations | Sound within declared scopes |
| QUADRATURAE EHHS/PONTIS (#915) | 92 | 20 exact, 4 within last-digit float noise | Sound. Scattering and QFT steps are compressed paper arguments. One documentation numeric error |
| PONTIS DYNAMICA / VOLANI (#925) | 17 | both scripts reproduce | Sound with caveats. Every nonzero physical conclusion is conditional on W_E f(c) > 0 |
| GANDALF (#921) | 61 (GA-01–61) | 15 exact | Sound. Labeling and namespace issues |
| ROTATIONIS (#923) | 24 (RO-01–24) | 6 exact | Sound. Two framing corrections for RO-23/24 |
| NEGATIVORUM (#922) | 16 | 5 exact | Identities sound. Moonshot verdict relabeled |
| MODULATIONIS, NEXUUM, RADICIS, CALORIS (#924) | 29 | 7 exact | Sound. Minor labeling issues |
| FIBONACCII RECURSIVA, VACUI (#916, #917) | 31 | 10 exact | Sound. Probe check counts overstated |
| HOLOGRAPHIAE, TRANSDUCTIONIS, BIFURCATIONIS (#918–#920) | 31 | 10 exact, 1 partial | Sound. **One false receipt value** |
| ACTIONIS, CURVATURAE (#912, #914) | 12 | 7 exact | Sound. Probe counts overstated |

No audited proof was found wrong. No firewall statement was breached. π base-16 normality, TARGET PS, universal Collatz, nontrivial cycle exclusion, physical ER=EPR, quantum gravity, a self-consistent semiclassical solution, traversability and completed Weil positivity all remain open in every packet. No packet identifies rational periodic-word counts with integer cycles.

## Corrections of status and wording

These are the operative readings in Main XXX. The donor text is unchanged. Cite the donor result together with this correction.

| Location | As written | Operative reading |
|---|---|---|
| ROTATIONIS RO-23, WINDING_PRESSURE.md, the W_E bound | Escape "requires repeated selection of exponentially sparse high-pressure cells". The bound adds the indicator of S_j(H) | For x ≤ H the pressure indicator is implied by the winding indicator 1[2^K_j ≤ 3^j x(j+1)], so it filters nothing. The pressure lower bound is the actual word's own reference mass. Every distinct finite prefix of every orbit satisfies it. RO-23 is a **necessary signature equivalent to the winding ledger**. The FM band factor is the only non-winding filter. The Haar sparsity bound 3^b_j(H)/6^j is above 1 until j = 292 (H = 63) and j = 455 (H = 8191) |
| ROTATIONIS RO-24, next lamp | "V_j remains the genuine unsolved part" | V_j(3) → 0 ⟺ W_bad = 0 ⟺ every positive odd seed reaches 1, since U_j(M) = V_j(M) + A_j exactly for M ∈ {3,5,7} (and fails for M = 9), U_j → W_bad and ω > 0. This is a **criterion equivalent to positive Collatz**, not a reduction. Proved as principia_reditus XC-02 and XC-03 (BOUNDARY) in [collatz/MANUSCRIPT.md](../../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) |
| ROTATIONIS RO-24, finite certificate | rigorous bound on the original response | Correct, and tail-dominated. The n > H tail contributes 2.4742e-5 of the 2.4788e-5 bound. Every odd x ≤ 8191 reaches 1 within 96 odd events. **PROVED-FINITE calibration** with no content beyond direct verification |
| ROTATIONIS RO-22 | TV lower bound | Correct asymptotically. The bound is negative for j ≤ 17 (reference) and j ≤ 69 (conditional source). The executed rows (j ≤ 6) do not exercise it |
| PONTIS PD-06, PV-03 headings, FLYWHEEL_NOISE.md line 80, RP-04 | "actual"/"authentic" divergence; "proves … the delayed-separation picture without presuming W_E > 0" | W_E > 0 holds exactly when some positive Collatz history never repeats, which is a Collatz counterexample. Under the Collatz conjecture W_E = 0, so PD-03/04/06, PV-03, RP-04's separation and RP-07 are **vacuous**. Read each as "conditional on W_E f(c) > 0" |
| PONTIS PD-02 ledger row | PROVED LOCAL | PROVED LOCAL (paper sketch), conditional on PH-02/07/08 and small α |
| RP-04 heading | "closing the full Hawking modular ledger" | closing the whole-wedge coherent-displacement energy and relative-entropy ledger. The cut-algebra modular flow stays OPEN (RP-05, EP-08) |
| PH-09 | "Einstein–Hilbert–Heisenberg–Schrödinger model" | fixed-background QFT model with a separate classical Einstein initial-constraint response. Not a semiclassical solution |
| NEGATIVORUM README verdict | "moonshot SURVIVES" | **NOT SUPPORTED** in its strong form. The four listed items are sign-blind: fractional negative anchors give the same shadows, the positive target t = 1 alone saturates finite support, the decoder inverts any periodic word, and the q² seam tests integrality in either sign. The identities remain PROVED LOCAL |
| GANDALF GA-57, GA-59, GA-61 | "negative periodic boundary is load-bearing"; ζ(−1) = −1/12 "source-derived" for negative cycles | lattice-regularization and normalization identities, valid for every q = 1 anchor of either sign (including the positive 1↔2 cycle) |
| GANDALF GA-58/GA-61 and NV-07 "Hurwitz detector" | exact discriminating instrument for integer cycles | an **exact relabeling** of whether c/(A − B) is an integer: the input α_k = j_k/q already contains q. No added discriminating power |
| GANDALF GA-19–22 | "unconditional" multi-prime estimate | PROVED LOCAL conditional on the imported Bourgain–Chang theorem (Thm 2.5) and PE-05/06. The PDF was not re-opened by the authors or the audit |
| GANDALF GA-07 heading | "general relativistic carrier" | flat Lorentz-form congruence carrier on Herm(n). No curvature |
| QUADRATURAE ND-04 | resource condition that "actually suffices" | an RH-equivalent trace-class reformulation (criterion, not progress) |
| QUADRATURAE RF-07 and commit 4dd3748b subject | "genuine local Weil positivity" | prime-free, small-lag, one-sided band-contrast bound |
| QUADRATURAE LIVE_FRONTIER_INDEX.md | "verified external Alpöge proof" | see [External RH status](#external-rh-status). The index is pinned at 678a4436 and omits the later RF, TG, ZR, AA, ND, RR, CS, BR and PONTIS documents |
| CALORIS CRL-05 | log-moment condition "not implied merely by the conjecture" | OPEN whether universal termination implies the log moment |
| RADICIS RD-03, NEXUUM NX-05 headings | "negative odd zeta apertures", "causal horizon", "energy" | The ζ factor cancels identically (tilted band moment). The "horizon" is an Abel-discount cutoff. No physical reading |
| FIBONACCII FR-20, FR-22 | "exact realization" of the author's reading | INTERPRETATION. The proved content is generic (mutual singularity; the fair sign of any symmetric law) |
| FIBONACCII FR-04 heading | "exact golden phase whitening" | exponentially fast whitening. Exact only in the limit |
| FIBONACCII FR-10, FR-15 | golden tree carries a Gamma "determinant" | a signed weighted Gamma product. The tree enumeration is a rearrangement with no load-bearing role |
| ACTIONIS AC-04 | "decisive" EPR discriminator | decisive only within the formal register model, for M ≥ 2 or at full recovery |

## PRINCIPIA UNITATIS (#926)

UNITATIS arrived after the other thirteen donors were merged. It was audited separately, in four families, each by one proof auditor and one refuter. Its fourteen probes were replayed with the packet's stated library versions (NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0) on Python 3.12.3. Twelve reproduce byte for byte. `native_delay.py` and `phase_coefficient.py` differ only in floating values, by at most 2.86e-11 and 8.47e-9; the packet's own cutoff sensitivities are 2.26e-4 and 4.47e-4 ([receipt](receipts/unitatis_tolerant_replay.out), [comparator](receipts/unitatis_tolerant_replay.py)). With the default Main XXX environment (SymPy 1.12) `ehhs_response.py` differs only in its recorded SymPy version string.

| Family | Verdicts (sound / with caveat / other) | Refuter |
|---|---|---|
| NS-01–10 return spectrum | 5 / 5 / 1 not checked (NS-04, imported layer) | Core SURVIVED. One sentence partially killed (NS-10, below) |
| UR-01–17 retarded response | 6 / 12 / 0 | SURVIVED |
| FW, UL, UT, QI, RE | 8 / 12 / 2 conditional-unlabeled (FW-06, QI-06), 1 gap (UL-05), 1 overclaim (probe fields) | SURVIVED for the mathematics. Probe overclaim partially confirmed |
| UC, UA, UC-J, UK, UZ | 10 / 6 / 1 not checked | SURVIVED |

No UNITATIS claim contradicts the blind REDITUS tracks. See the [reconciliation](../../../research/2026-12-14/principia_reditus/RECONCILIATION.md). NS-03 proves the Wigner-delay asymptotic that REDITUS holds only as CONJECTURE XP-C1. Main XXX records this as a disclosed proof found sound with caveats by one same-model audit. No status is promoted beyond that.

| Location | As written | Operative reading |
|---|---|---|
| REFLECTION_INVERSE.md:77, ledger NS-08–10 | "calibrated radial reflection alone identifies the native grade" | The $k \to \infty$ limit of the calibrated delay, with $\mu$ and the frequency scale known, determines $h$. No finite-band estimator or error bound is given. The refuter reproduced misidentification at finite $k$ ($d = 60$, $\mu = 0.1$: wrong grade at $k = 40$ and $k = 160$, correct at $k = 400$) |
| NATIVE_RETURN_SPECTRUM.md:30–33, REFLECTION_INVERSE.md:12 | phase constant $-\pi/2$ | Branch-relative: continuous log-gamma branch. It is $+3\pi/2$ in the Prüfer branch $\delta(0^+) = \pi$. Derivatives are unaffected |
| NS-01 | turning point "unique at high $k$" | Unique for every $k$, because the potential is strictly increasing (REDITUS XP-01) |
| Ledger NS-04–05 row | DISCLOSED | CONDITIONAL on the unaudited PH, EP, NX, HM and RP imports. Vacuous if $W_E = 0$ |
| EHHS_RETARDED_RESPONSE.md:3 and :293 (UR-08), TWO_WINDOW_RESPONSE.md:101 (UR-16) | "inherits the fixed quantum variance obstruction"; "REFUTED"; "refutes uniform full relaxation" | Conditional on PV-03's hypotheses including $W_E f(c) > 0$, which has no witness |
| Handoff line 39, ledger UR-13–17 | "a fixed sphere sees half and then full charge" | The first variation shows half then full charge. This is nontrivial only if $W_E f(c) > 0$, and there is no nonlinear remainder control over Killing time $\sim 2\log N_i$. UR-06's dwell constant inherits NS-03. `two_windows.py` tests discrete toy identities only |
| Ledger FW-03–07, QI rows; handoff item 4 | DISCLOSED | FW-06 is conditional on the NS-05 measure limits. FW-07's cofinal trial needs $W_E > 0$. QI-02/06 are CONDITIONAL on $W_E > 0$, PV-03 and $\epsilon_i \to 0$; QI-06's $\log^2$ growth comes from sharpening the smoothing $\epsilon_i \to 0$ |
| GRAVITATIONAL_FLYWHEEL.md:57 | "persistent mode on the native continuum" | A persistent atom of the compressed-bath memory kernel. No observable of the closed system persists |
| GENERALIZED_ENTROPY_LEDGER.md:119 (UL-05) | RP-02 "applies verbatim" for every $l$ | **Gap.** The $l$-dependent limit-point, Jost, incident-coefficient and Stone-kernel steps are asserted, not written. UL-05 is CONDITIONAL on that transfer |
| RELATIONAL_ER_EPR.md, ledger RE row | relational ER=EPR | Finite one-quantum-per-wing state tomography from $\kappa^2$-rescaled stress covariances in fixed-background linear response. It witnesses matter-mode entanglement, not gravitational entanglement. There is no geometric connection, traversability or topology. Joint records presuppose access to both causally disjoint exteriors |
| COLLATZ.md:181, ledger UC-J row | "an infinite continuation estimate at one fixed floor and source is still needed" | That estimate is **equivalent** to universal positive Collatz (REDITUS XC-03). UC-J1–J3 rest on the donor ballot estimate SV-1(4) |
| Handoff line 42, UC-J4 | $W_{\rm bad} < 0.000013121757$ | PROVED-FINITE rational bound for the RO-20 weights, using $\pi > 3$, the head certificate (all odd $x < 8192$ reach 1) and 7-step winding counts on 36 shells. It carries no long-time Collatz content |
| Ledger UK rows, handoff line 44 | "a wrong rational seed can preserve the good-prime bank" | Shell-dependent seeds (denominator $3^m \ge 16^{2B-1}B^4$). These are near-coherent locks that violate the anti-lock bound REDITUS XB-03 for $B \ge 22$. UK-1 is conditional on the imported Bourgain–Chang theorem and holds for every seed, so it is not source-specific. The TD-04 consequence in UK-3 is an import |
| Ledger line 54 | "external RH verification record" | External RH report: a third-party machine-check claim, not replayed here. SUCC `RH_PROVED` remains NO |
| flywheel_exact.py:31–32, verify_quantum_response.py:63–66, cut_ledger.py:40–41 | counted checks | `kms_line_ratios` and `dc_commutator_alias` are tautological asserts. `kernel_atom_weight` (1/2, which is correct) and `zero_cut_agreements` are not computed. They are not evidence |

## Receipt integrity

| Receipt or probe | Defect | Correction |
|---|---|---|
| principia_transductionis_bbp/RECEIPT.json, B = 16384, `certified_upper.E16` | **False certificate.** The stored value 194958860407480499/469762048000000000000 is too small by a factor of 100. It sits below the receipt's own E = 16 lower witness | The committed channel_probe.py (blob e45d248e) re-run in Main XXX (rc = 0) emits **194958860407480499/4697620480000000000 ≈ 0.0415016**. The full output is [errata/transductionis_channel_probe_rerun.json](errata/transductionis_channel_probe_rerun.json) (SHA-256 07b393ce…). All other fields of the receipt match. The README quotes only E = 1 and is unaffected |
| SPECTRAL_CURVATURE_PASSIVITY.md CS-07 | dimension-7 last pivot "about 3.2138e-6" | 3.2138e-5, as in passivity_receipt.json and its rerun. The error understated the margin |
| MODULATIONIS caloris README | "7.15e-28" | 7.14e-28 (receipt 7.141858e-28) |
| CHEBYSHEV_FM.md | "1.12e-15" | 1.11e-15 |

**Checks that cannot fail.** The following counted "controls" are algebraic identities true by construction. They remain in the scripts, but they are not evidence for the theorems they accompany:

- verify_pontis_flywheel.py: the periodic aperture check, the 20 fixed-energy scaling controls and the focusing slope check.
- phase_code_independent.py: the 54 coherent-mixture variance controls, whose per-mode moments are supplied by hand.
- screen_probe.py: the 10,026,972 p²-scaled transitions. Their forcing is built from the lemma's conclusion. The audit separately confirmed HB-01 by exact reduction of r(n) at B = 8192.
- echo_probe.mjs: 8,023 of the counted checks. Only the 113 anchor locks and 2,900 Green cases test anything.
- braid_probe.mjs: the 640,000 hexagon, Yang–Baxter and Weyl checks, which hold for any bicharacter.
- reflection_probe.mjs: 33,379 index checks.
- quaternion_probe.mjs: 127,490 phase checks.
- gamma_probe.py: the 46,356 quarter-turn checks, plus one asserted denominator out of five.
- sector_probe.py: the product-box factorizations.
- radicis/probe.py: the 12 RD-08 residual controls.
- action_probe.mjs: 264 distinct configurations out of 504, and 3,186 distinct variations out of 6,192.
- bridge_probe.mjs: 6 distinct delay trajectories, not 26.
- curvaturae probe.mjs: the curvature formula is not recomputed from vertex values.
- verify_action.py: a hard-coded count of 44 aliases. The value is correct, but it is not computed.

The underlying theorems rest on their paper proofs, which the audits re-derived.

## Identifier collisions

Principia identifiers are local to their manuscript. The [registry](../../principia/README.md) resolves them by origin, original path and line. Main XXX found reused bare prefixes with different meanings: GA (GANDALF #921 GA-01–61; abiogenesis GA-01–08 in the canonical ledger; golden_aperture_fejer GA-01–03, whose GA-03 is a π-normality equivalence), AC (ACTIONIS #912; INTERFERENTIA ACTIO; selected_orbit_final_pin) and CV (CURVATURAE #914; the earlier CURVATURAE #872; virtualis_causal_solenoid #768). UNITATIS (#926) adds four more reused prefixes: NS (#657), FW (#740), RE (#801, #873) and UZ (#417). None is renumbered. Cite these identifiers with their path, e.g. `principia_gandalf GA-19`. The examples in [CLAIM_NAMESPACE_REGISTRY.json](../../CLAIM_NAMESPACE_REGISTRY.json) record the collisions. The new Main XXX results use the previously unused prefixes XC, XP and XB.

## External RH status

On 2026-11-20 Levent Alpöge released a Lean formalization proving Mathlib's `RiemannHypothesis` and GRH for Dirichlet L-functions. Main XXX checked the primary sources on 2026-12-14:

- [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) states five theorems in `src/Statements.lean`. Its `RiemannZetaZerosOnLine` reads: every zero of `riemannZeta` other than −2(n+1) and s ≠ 1 has real part 1/2.
- Its Comparator setup checks the statements against a separate challenge file, restricts axioms to `propext`, `Quot.sound` and `Classical.choice`, and requires acceptance by both the Lean kernel and nanoda.
- The repository's main-branch workflow runs at e25557aaf9 completed successfully.

The [joint statement of the Lean FRO and the Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) of 2026-11-21 reads: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct". No refereed human-readable account had been published by 2026-12-14. **Main XXX did not replay the Lean proof.** The status of each label is:

- **External status:** RH has a publicly checkable machine-verified proof. It is certified by the Lean FRO and the Mathlib Initiative, its Comparator check is public and its CI passes. It has not yet been refereed in human form.
- **SUCC status:** no SUCC result proves RH or contributes to that proof. Every `RH_PROVED` field in this repository means "proved by this SUCC artifact" and correctly remains `NO`/`False`.
- Older "RH OPEN" lines in historical documents describe the open status of the SUCC route at their time. They are not current external judgments. The SUCC-internal programs (source-faithful Weil band, passive-response criterion, Cayley hierarchy) remain unproved routes. Their RH-equivalent criteria are criteria, not progress.
- **Off-line branches:** results conditional on an off-line zero (ND-02 energy reservoir, HM-06/07, BR) now have externally false hypotheses, if the formal proof stands. They are retained as conditional mathematics.
