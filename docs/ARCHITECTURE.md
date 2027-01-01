# Architecture of Observational SUCC

## Category-first implementation route

The [Ascensio V implementation contract](ascensio/ASCENSIO_V.md#a-concrete-implementation-contract) ties these interfaces to source witnesses, signed carry and observed availability. The [live claim route](integration/ascensio_v/CLAIM_ROUTE.md) identifies the source of each active comparison.

| Contract | Code | Read together |
|---|---|---|
| Lawful instruments → beliefs → paths | [Operational Yoneda](../observational_succ/operational_yoneda_descent.py), [finite functors](../observational_succ/yoneda.py) | [AG-1–3](ascensio/README.md), [quotient proofs](../formal/Ascensio.lean) |
| Paths → signed zigzags → affine frames | [Reciprocal paths](../observational_succ/reciprocal_paths.py), [marked affine](../observational_succ/marked_affine.py) | [AX1–7](ascensio/AFFINE.md), [positive carry proofs](../formal/AscensioAffine.lean) |
| One event table → images → admissible transforms | [JointFamily and Gamma](../observational_succ/ascensio_observers.py) | [AO-1–5](ascensio/OBSERVERS.md) |
| Lifted action → Fourier coordinates | [Frequency and finite traces](../observational_succ/affine_spectrum.py) | [AS-1–4](ascensio/SPECTRUM.md) |
| Candidate contacts → cuts and costs | [Matching](../observational_succ/reciprocal_paths.py), [arithmetic certificates](../observational_succ/ascensio_frontiers.py) | [Selected paths](ascensio/FRONTIERS.md) |

Treat the marked journal as input to each observation. A reduced zigzag, a canonical cell or a spectral measure cannot be substituted back for that journal. [Replay and open obligations](ascensio/LEDGER.md).

## Implementation map for Main XXIX

The [typed contract](CUCC.md) fixes terminology. A useful computation carries the source version, actual event, allowed operation and domain, cutoff and clock, raw coordinates, orientation and transport, exclusions, uncertainty and evidence status through every layer. Use the [source passport](principia/SOURCE_PASSPORT.md) before composing two results.

| Layer | Entry | Check that can fail |
|---|---|---|
| Realization and reciprocal coordinates | [Native one-based radix tools](../observational_succ/reciprocal_succ_fucc.py) · [tests](../tests/test_reciprocal_succ_fucc.py) | Drop a remainder, relabel a prime or remove the origin |
| Compatible observations | [Context and CouplingSheet](../observational_succ/cucc.py) | Wrong basis, repeated world, incomplete law or virtual affine input |
| Error-limited repair | [ResidueGuard](../observational_succ/cucc_fellowship.py) | Admit an alias outside the promised interval or exceed the erasure budget |
| Programs with retained marks | [Instruction algebra](../observational_succ/cucc_instruction.py) | Merge colliding outputs, erase a branch index or consume a generator twice |
| Literal BBP | [Vacuum, rail and relative digit controls](../observational_succ/cucc_vacuum.py) | Change the force, omit the tail, refresh the common frame or erase the clock |
| Independent guards | [Boundary tests](../tests/test_cucc_boundaries.py) · [per-module tests](CUCC.md#implementation-map) | Replay in ordinary and optimized Python. Check mass, sign and real branch legality |
| Geometry and evolution | [Moving subspace and clock budget](GEOMETRY_FRONTIER.md) | Change the connection or hold support fixed while rotating the internal law |

These APIs are opt-in finite instruments. They accept mathematical source declarations. The caller still has to establish provenance and adequacy. A signed array, a probability law, a ket and a positive integer have distinct admissible operations. Physical field dynamics, automatic source authentication, a complete observer and infinite certificate coverage have no production implementation.

## Main XXX layer: the returning carrier (2026-12-14)

Main XXX adds research packets above the implementation map. It changes no module in that map. It integrates fourteen draft donor PRs (#912, #914–#926) and one new research packet, [PRINCIPIA REDITUS](../research/2026-12-14/principia_reditus/README.md). Every donor file is preserved byte for byte. The dossier is the directory `docs/integration/main_xxx/`: the [donor inventory](integration/main_xxx/DONORS.tsv) with heads, comparison commits and containment, its [checker](integration/main_xxx/verify.py), the [claim audit](integration/main_xxx/CLAIM_AUDIT.md) and the [errata](integration/main_xxx/errata/transductionis_channel_probe_rerun.json).

**Authority rule.** The [claim audit](integration/main_xxx/CLAIM_AUDIT.md) is authoritative for the status and wording of donor claims. Donor manuscripts are never edited, so cite a donor result together with its correction there. The audit found no audited donor proof wrong. Its defects are labels, receipts and namespaces. One receipt value is false: the TRANSDUCTIONIS `E16` certificate is too small by a factor of 100 ([rerun](integration/main_xxx/errata/transductionis_channel_probe_rerun.json)). The audits are same-model agents; agreement is a consistency check, not blind human review.

| Strand | Packets | Architectural position | Frontier document |
|---|---|---|---|
| Collatz and CUCC algebra | QUADRATURAE squares and CUCC descent (#915: [README](../research/2026-12-12/principia_quadraturae/README.md), [CUCC descent](../research/2026-12-12/principia_quadraturae/CUCC_DESCENT.md)); [GANDALF](../research/2026-12-13/principia_gandalf/README.md) (#921, GA-01–61); [NEGATIVORUM](../research/2026-12-13/principia_negativorum/README.md) (#922); [ROTATIONIS](../research/2026-12-13/principia_rotationis_collatz/README.md) (#923, RO-01–24); [MODULATIONIS](../research/2026-12-13/principia_modulationis/README.md) with [NEXUUM](../research/2026-12-13/principia_modulationis/nexuum/README.md), [RADICIS](../research/2026-12-13/principia_modulationis/radicis/README.md) and [CALORIS](../research/2026-12-13/principia_modulationis/caloris_relationalis/README.md) (#924); the cross-radix action calculus of [ACTIONIS](../research/2026-12-12/principia_actionis/README.md) (#912) and [CURVATURAE](../research/2026-12-12/principia_curvaturae/README.md) (#914); UNITATIS [UC](../research/2026-12-14/principia_unitatis_cucc/CUCC_FOUNDATIONS.md), [UA](../research/2026-12-14/principia_unitatis_cucc/OBJECTIVE_ALGEBRA.md) and [UC-J](../research/2026-12-14/principia_unitatis_cucc/COLLATZ.md) (#926); REDITUS [XC](../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) | Above the typed [CUCC contract](CUCC.md): arithmetic squares, the circle–line aperture, Chebyshev and winding dynamics, signed periodic shadows and the terminal joint quotient. Finite affine and variational models, not production code | [Collatz frontier](COLLATZ_FRONTIER.md) |
| BBP chronology | The chain [FIBONACCII RECURSIVA](../research/2026-12-12/principia_fibonacci_recursiva/README.md) (#916) → [VACUI](../research/2026-12-12/principia_vacui/README.md) (#917) → [HOLOGRAPHIAE](../research/2026-12-12/principia_holographiae_bbp/README.md) (#918) → [TRANSDUCTIONIS](../research/2026-12-12/principia_transductionis_bbp/README.md) (#919) → [BIFURCATIONIS](../research/2026-12-12/principia_bifurcationis_bbp/README.md) (#920); UNITATIS [UK and UZ](../research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md) (#926); REDITUS [XB](../research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) | On the literal zero-seeded BBP clock of the [vacuum and rail layer](../observational_succ/cucc_vacuum.py): screens, windows, half-clocks and seed discrimination along the actual chronology | [π normality frontier](PI_NORMALITY_FRONTIER.md) |
| EHHS/PONTIS chain | QUADRATURAE [PH](../research/2026-12-12/principia_quadraturae/PONTIS_HAAR_QUANTUM_SEAM.md), [HM](../research/2026-12-12/principia_quadraturae/HAAR_COVARIANT_MATTER.md), [PC](../research/2026-12-12/principia_quadraturae/PONTIS_QUANTUM_PHASE_NOISE.md), [EP](../research/2026-12-12/principia_quadraturae/PONTIS_THERMODYNAMIC_ENTROPY.md), [RP](../research/2026-12-12/principia_quadraturae/PONTIS_RETURN_AND_UNCERTAINTY.md) and [BR](../research/2026-12-12/principia_quadraturae/BACKREACTION_BRIDGE.md) (#915); PONTIS [DYNAMICA](../research/2026-12-13/principia_pontis_dynamica/README.md) and [VOLANI](../research/2026-12-13/principia_pontis_dynamica/FLYWHEEL_NOISE.md) (#925, PD-01–07, PV-01–06); UNITATIS [NS](../research/2026-12-14/principia_unitatis_cucc/NATIVE_RETURN_SPECTRUM.md), [UR](../research/2026-12-14/principia_unitatis_cucc/EHHS_RETARDED_RESPONSE.md), [FW](../research/2026-12-14/principia_unitatis_cucc/GRAVITATIONAL_FLYWHEEL.md), [UL](../research/2026-12-14/principia_unitatis_cucc/GENERALIZED_ENTROPY_LEDGER.md), [UT](../research/2026-12-14/principia_unitatis_cucc/ENTROPY_TOMOGRAPHY.md), [QI](../research/2026-12-14/principia_unitatis_cucc/QUANTUM_NOISE_INFLUENCE.md) and [RE](../research/2026-12-14/principia_unitatis_cucc/RELATIONAL_ER_EPR.md) (#926); REDITUS [XP](../research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md) | The geometry and evolution row of the implementation map, extended on paper from the native [PONTIS bridge](../research/2026-12-09/principia_pontis/NATIVE_BRIDGE.md). Fixed-background models with separate classical responses | [EHHS/PONTIS frontier](EHHS_PONTIS_FRONTIER.md) · [Geometry frontier](GEOMETRY_FRONTIER.md) |
| Zeta normalization rails | QUADRATURAE [ND](../research/2026-12-12/principia_quadraturae/NORMALIZATION_DEBT_HORIZON.md) (including ND-06–10), [ZR](../research/2026-12-12/principia_quadraturae/ZETA_REFLECTED_ANCHOR.md), [AA](../research/2026-12-12/principia_quadraturae/ANALYTIC_ACTIVATION_WAVEFRONT.md) and [RR](../research/2026-12-12/principia_quadraturae/RECURSIVE_CAUSAL_RECTANGLE.md) (#915) | Optional arithmetic stress tests beside the RH handoff, kept separate from the observer core | [RH handoff](RH_HANDOFF.md) |

### Preserved EHHS chain

The chain is preserved in this order: original marked arithmetic history → Haar residual → local covariant matter → HHI quantum preparation → mean stress → nonlinear Einstein evolution → quantum noise → constrained geometric response. The donors state it at PH-09 and HM-09, and the paid chain at PD-07. In the Main XXX [family map](integration/main_xxx/audits/donor_understand.json.gz) the stages are carried respectively by NEXUUM NX-01; HM-01/02, PH-01/02 and NX-03–05; HM-03 and PH-02; PH-03 and PC-02; PH-04/05 and EP-03; HM-03/05 and PD-01–04 (PH-07/08 give initial constraints only); PC-03/04/07/08 and RP-06/07; and PH-07/08, PC-05, EP-05 and RP-05, with UNITATIS UR as the constrained linear response. None of these links is a self-consistent semiclassical solution. HHI on a fixed background plus a separate classical solution does not make one.

**The source gate.** $W_E>0$ holds exactly when some positive Collatz history never repeats, that is, when a Collatz counterexample exists. Every nonzero PD, PV or RP physical conclusion is therefore conditional on $W_E f(c)>0$ and vacuous under the Collatz conjecture ([claim audit](integration/main_xxx/CLAIM_AUDIT.md#corrections-of-status-and-wording)). UNITATIS UR-13–17 (half then full charge) is a first-variation statement with no nonlinear remainder control, nontrivial only if $W_E f(c)>0$. UL-05 has a gap: the RP-02 transfer is asserted, not written. RE is matter-mode state tomography, not ER=EPR.

**REDITUS XP verdict on the flywheel hypothesis** (fixed native exterior, one massive species, HHI/KMS reference, linear time-invariant passive couplings). Ledger retention is PROVED (lossless return). Noise cancellation is REFUTED. Same-channel SNR gain is REFUTED. Variance reduction of a single observable survives only at a stated cost: interference nodes (XP-13) or lossy export (XP-12). Delay and dispersion survive. UNITATIS NS-03 proves $\delta'(k)=2\log(2k/B)+o(1)$, which is REDITUS XP-C1. Record it as proved in UNITATIS NS-03: a disclosed proof that one same-model audit found sound with caveats. XP-C1 stays labelled CONJECTURE inside REDITUS ([reconciliation](../research/2026-12-14/principia_reditus/RECONCILIATION.md)). Not claimed: a self-consistent semiclassical solution, mass calibration, physical ER=EPR, traversability or quantum gravity.

### Collatz and CUCC algebra: operative status

- XC-03 (PROVED; BOUNDARY): $V_j(3)\to 0$ iff $W_{\mathrm{bad}}=0$ iff every positive odd seed reaches 1. RO-24's next lamp is therefore a **criterion equivalent to positive Collatz**, not a reduction. XC-04 (PROVED, criterion): fixed-source pressure exclusion is equivalent to that seed being eventually periodic. RO-23's pressure gate is redundant with the winding gate.
- XC-C1 (CONJECTURE): the alias-tail limit $3^j A_j\to 2/(3\pi^2)$. Enclosures are certified for $j\le 13$; XC-08 derives the limit CONDITIONAL on FSM_4. XC-14 REFUTES the radix-four analogue of Tao's Prop. 1.14, and $\nu_\infty$ is singular. The requested coercive estimate failed; sign, integrality, drift and stabilisation separate positive integers from the controls.
- UNITATIS UC-J4, $W_{\mathrm{bad}}<0.000013121757$, is a PROVED-FINITE bound with no long-time content. UC-J's fixed-floor estimate is equivalent to Collatz (XC-03).
- The NEGATIVORUM moonshot verdict reads NOT SUPPORTED in its strong form; its identities remain PROVED LOCAL. GANDALF GA-57/59/61 are lattice-regularization and normalization identities valid for every $q=1$ anchor of either sign, and the "Hurwitz detector" of GA-58/61 and NV-07 is an exact relabeling of integrality. GA-19–22 are PROVED LOCAL conditional on the imported Bourgain–Chang theorem.
- Universal Collatz is OPEN. Rational periodic-word counts are not integer cycles.

The CUCC architecture is preserved. SUCC × FUCC ∼ CUCC. The objective observer is the formally completed CUCC relative to the lawful observation family. It is not omniscience, tractability, universal arithmetic convergence or physical spacetime. UNITATIS UC/UA supply the terminal joint quotient and objective algebra (DISCLOSED). The fellowship roles are Frodo (literal source and chronology), Sam (identity, history, ledgers), Smeagol (reciprocal and alternative routes), Gandalf (inverse Hamiltonian, Green action, brachistochrone, circle–line aperture, verification, exact closure) and Gollum (adversarial substitutes, false closure). The circle–line correspondence, arithmetic square, binary–ternary transport, Chebyshev dynamics, negative-zeta activation, Oily–Macaroni and EHHS are retained. [CUCC contract](CUCC.md)

### BBP chronology: operative status

- XB-01 (BOUNDARY): forcing-level arguments are seed-blind. XB-02 (PROVED / PROVED-FINITE): fixed rational mutations are harmless.
- XB-03 (CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020, $\mu(\pi)\le 7.103205334137$): the source-specific anti-locking bound $k_n^{(P)}(\pi/16)<41n+42P-41$.
- XB-05 (PROVED / BOUNDARY): the wall is a density statement such as the digit-change density (CH). The obstruction is kept: the authentic prime-complement CUCC diagonal must cancel on the actual zero-seeded chronology.
- UNITATIS UK-1 is conditional on the imported Bourgain–Chang theorem and is not source-specific; it holds for every seed. UK-3's rational seeds are shell-dependent near-coherent locks.
- π base-16 normality and TARGET PS are OPEN.

### RH status

The external RH status and the SUCC status are separate ([claim audit](integration/main_xxx/CLAIM_AUDIT.md#external-rh-status)). Externally, Alpöge's Lean proof (2026-11-20) is certified by the 2026-11-21 joint statement of the Lean FRO and the Mathlib Initiative. The community repository's Comparator check is public and its CI passes. It has not been refereed in human form, and SUCC did not replay it. In SUCC, `RH_PROVED` stays NO: no SUCC artifact proves RH. Historical "RH OPEN" lines describe the SUCC route at their time and are not relabeled. QUADRATURAE ND-04 is an RH-equivalent reformulation (criterion, not progress); RF-07 is a prime-free, small-lag band-contrast bound. Off-line-zero branches (ND-02, HM-06/07, BR) now have externally false hypotheses, if the formal proof stands, and are retained as conditional mathematics. A positive auxiliary Green form never yields completed Weil positivity.

### Identifier-collision rule

Principia identifiers are local to their manuscript. Main XXX renumbers none of them. Cite a colliding prefix with its packet path, for example `principia_gandalf GA-19` or `principia_unitatis_cucc NS-03`, and resolve it in the [registry](principia/REGISTRY.md) by origin, original path and line. The collisions recorded so far are GA (#921, #693, golden_aperture_fejer), AC (#912 and others), CV (#914, #872, #768), NS (#926, #657), FW (#926, #740), RE (#926, #801, #873) and UZ (#926, #417). REDITUS uses the previously unused prefixes XC, XP and XB.

## Earlier layers and interfaces

The additive [Principia Observatoris manuscript](principia_observatoris/README.md)
organizes the observer kernel and its current preservation/failure theorems.
Its [reference register](principia_observatoris/REFERENCE.md) separates lawful
quotients, target identification, executable access, calibrated geometry and
source adequacy. Existing modules and historical behavior remain unchanged.

**Source-faithful internal matrix successor (2026-10-25, draft stacked on
SGO #293):** a single external $n\mapsto n+1$ evolves a Hermitian
Fourier Gram by an exact rank-one source current, whose time
derivative is an authenticated Fejér relative-phase kernel. Its
frequency-ladder dual is a weighted Koopman shift with an essential
outgoing high-mode boundary. The BBP four-pole source has a
provably nonuniform n² twist and n³ time-difference band, forbidding
the jump from fixed Fourier-frequency convergence to uniform
frequency-carrier convergence. Walsh/Pascal cross-checks retain the
four-bit highest-order interaction. **No π normality or RH conclusion.**
[Exact math](../research/2026-10-25/SUCC_INTERNAL_MATRIX_WALK.md) ·
[claim authority](CLAIM_SUPPLEMENT_SUCC_INTERNAL_MATRIX.md).


**Signed gamma zero and bounded forward/backward orbit transport (2026-10-25,
stacked research):** A source-matched zero-total signed measure gives strict
positive higher BBP-versus-Gamma moment determinants in every degree; Euler
$\gamma$ is exactly the sum of eight $\mathrm{SUCC}^8$ residue carriers.
The authentic BBP source has complementary forward and bounded future Green
zero-relations. Their exact rational finitary certificates yield a uniform
$O_h(1)$ comparison between selected π and original rational-carrier Weyl
sums, without asserting any nontrivial cancellation. This adds explicit
boundary conditions and a signed source discriminator to the
[Contextual Zero Backbone](CONTEXTUAL_ZERO_BACKBONE.md), but **π normality
and RH remain OPEN**. [Full dossier](../research/2026-10-25/SIGNED_GAMMA_BBP_GREEN_COHERENCE.md) ·
[claim authority](CLAIM_SUPPLEMENT_SIGNED_GAMMA_BBP.md).


**Zero/one Gamma carrier and authentic BBP comparison (2026-10-25; staged on contextual-zero):** explicitly typed additive unit vs logarithmic unit, shifted Euler defect with unique infinity-normalization, positive Hausdorff moment transport, all-dimensional `4 H_Gamma <= H_BBP <= 30 H_Gamma`, and finite matched-jet positive source countermodels. [Dossier](../research/2026-10-25/GAMMA_ZERO_ONE_BBP_MOMENT_GEOMETRY.md) · [claims](CLAIM_SUPPLEMENT_GAMMA_ZERO_ONE_BRIDGE.md). This is a proved mathematical bridge between positive carriers, **not** a derived signed Weil source or π-normality theorem.

**Contextual-zero backbone (2026-10-25, staged research only):**
the observer begins at an incomplete source-indexed position, knows which
zero-relations the evidence actually supports, spends resources on licensed
measurements and actions, and plans toward a target. A typed chart can
transport a zero without transporting an inverse; current-belief truths
must not become universal laws; a proposed action never writes an actual
event. [Core definitions and limitations](CONTEXTUAL_ZERO_BACKBONE.md);
[finite theorem and hostile controls](../research/2026-10-25/CONTEXTUAL_ZERO_NAVIGATION_RECEIPT.md);
[CZB-01–12 claim supplement](CLAIM_SUPPLEMENT_CONTEXTUAL_ZERO_BACKBONE.md).
The backbone implementation depends on CZR #290 and is not yet merged.

**Source-faithful renormalization extension (2026-10-23).** A source action
must be transported with its future observation language and any unresolved
residue environment. Full carry decomposition is unitary; quotient-only and
uniform-block observations require a disclosed defect or memory kernel.
Exact Schur elimination repairs the calculated heat diffusivity defect.
Weighted log synthesis preserves genuine prime coefficients at a sharp
resolution cost, but has no completed-Weil sign authority.
[Maps, domains and preservation ledger](../research/2026-10-23/SOURCE_FAITHFUL_SYNTHESIS.md).

**Reality Pin research extension (2026-10-22).** Source-labelled operator
histories map to a boundary response, then to a canonical observable quotient.
The quotient preserves boundary Gram/return laws, not arbitrary physical node
identity. A known graph, edge signs and zero-forcing probe set supply a separate
coordinate-rigidity theorem. The actual arithmetic K has certified resolvent
prefix limits, while source action cutoffs retain their horizon defects.
Model-selection fibers and source/measurement authority remain distinct types;
the old H0 Gibbs state cannot be silently reused as equilibrium for K.
See [source maps and failure conditions](../research/2026-10-22/REALITY_PIN_SYNTHESIS.md)
and [RP claim authority](CLAIM_SUPPLEMENT_REALITY_PIN.md).

## Goal

**Keep the general observer/knowledge theory independent of RH.** Maintain a small, auditable core for causal actualization, computational syntax, proof authority and physically motivated finite quantum instruments. Preserve imported number-theoretic laboratories as optional applications rather than treating RH as axiomatic.

> **Academic navigation layer (2026-10-15).** The carrier-first front door is the [README](../README.md) → [Carrier Atlas](CARRIER_ATLAS.md), [Carrier Foundations Synthesis](../research/2026-10-15/SUCC_CARRIER_FOUNDATIONS_SYNTHESIS.md), [Observer & Proof Access](OBSERVER_PROOF_ACCESS.md), [Research Frontier](RESEARCH_FRONTIER_2026-10-15.md), [Dependency DAG](SUCC_RESEARCH_DEPENDENCY_DAG.md) and [Claim Index](CLAIM_INDEX.md). Consolidation record: [Academic Main integration audit](ACADEMIC_CARRIER_INTEGRATION_AUDIT_2026-10-15.md) (PRs #101–#131).

## Conceptual layers

| Layer | Mathematical responsibility | Modules |
| --- | --- | --- |
| Physical carrier and outcome semantics | Finite quantum states, instruments, causal records; exact stochastic readouts and distinguishability loss | quantum_records, operational_semantics |
| Contextual zero and goal-directed epistemic navigation | Certified finite-source zero laws versus belief-relative local relations, paid probes and lawful moves, model-valid adaptive goal policies, provenance-preserving history | coherent_zero_relations, contextual_zero_navigation |
| Field-relative causal events | Immutable journal, actualized versus pending observations, finite SUCC and contexts | core, engine, arithmetic |
| Semantic representation and observability | Probe families, Yoneda-style restriction, witnessed factorization paths and loss of distinguishability | phenomenology, yoneda, resource_probe, local_global, circle_transport |
| Ideal source-identification and model-relative access | Finite source-compatible version spaces, actualized probe histories, adversarial stationary access traps, conditional reconstruction and finite/omega/dark classification | ideal_frames, observer_traps |
| Absorbing frames and closure | Complete source-compatible fibers, shared exact probe predictions, finite Horn fixed points, constructive forcing and epi/physical access split | absorbing_frames, constructive_frontier |
| Finite communication | Target-specific sufficiency, causal access certificates and bit-minimal zero-error receiver-side-information coding | interobserver_channels |
| Knowledge-aided observer synchronization | Shared basis checks, source-attested local probe batches, strict epistemic catch-up and snapshot-only optimizations | knowledge_ladder |
| Relative delta and evolving proof language | Position-anchored path directions, nonredundant value choices, full knowledge/probe/reasoner signature, conservative concept upgrades and contextual probe-result proof checks | relative_delta |
| Cross-language exact calibration | Polynomial circle ring and Fourier angular reports, compatible tangential derivations and global one-form, orientation/chart scope, static-point versus path/winding probe aliases | circle_translation |
| Twin-observer field invariance | Same physical source/probes/reasoner, distinct investigation focus, exact common tangent translation, relative testimony and flat smooth-loop finite-jet adversary | twin_circle_observers |
| Proof-carrier coherence and dependency contraction | Typed original-versus-modified source readings, destructive probe transitions, minimal logical evidence supports, operational impossibility and positive repairs | probe_coherence |
| Basis-indexed relative boundary transport | Anchored sparse additive coefficient messages, noncommuting action paths, proof-certified value sharing, exact finite Fourier boundary inverse and finite-precision/source-class obstruction probes | basis_boundary_transport |
| Discrete SUCC integration and frame-aware jets | Shared versioned initial condition, exact finite first difference streams, Newton source-law jets, rational covariant frame derivatives and ordered affine prefix scans | succ_discrete_integration |
| Euler local/global transport at −1 | Prime Euler factors as rational continuation, prime-jet gap τ_{p,0}=p-1, noncommuting infinite product/analytic continuation, source-specific Γ reflection from convergent s=2 with exact tail and mutation controls | zeta_minus_one_transport |
| Residue-one p-adic place diagnostics | Local Euler factor 1/(1-p) as convergent Qp series and residue-one unit, compact-idelic norm nonreconstruction of infinity, factorial profinite limits, exact product-formula source comparison and weight-two p-adic zeta interpolation | residue_one_arch |
| SUCC modular clocks and Mahler interpolation | Odd-prime unit-clock period equals SUCC prime jet gap, p-adic Newton/Mahler finite difference reconstruction, Kummer Euler-corrected special-value congruences and torsion branch discontinuity | clock_mahler_interpolation |
| Variable-unit proto-SUCC and higher lift | One formal D-unit arrow, specialization D→d and d=1, p-local invertible unit frame conjugacy vs nonunit proper subclock, d(1−p) normalized affine discrepancy and Pascal finite jet recursion | proto_succ_variable_unit |
| Source-relative precision/proof transport | Genuine p-local modular quotient maps, exact v_p(d) digit budget, finite compatible-source claim factorization, independent source-transition truth and observational adequacy gates | precision_transport |
| Changing proof-support carrier and debt dynamics | Hidden source tape, observation records, changing active proof domain, asymmetric truth/refutation transport, source-relative debt recurrences, p-adic precision supply and finite/omega distinction | proof_backaction_debt |
| Noncommuting original-source proof paths | Typed finite Mealy interventions, append-only public outcome history versus privileged state audit, source-meaning commuting square, fiber-order sufficiency, poststate shadow no-go, coinductive future equivalence, oriented GF(2)^2 square/holonomy invariant claims | noncommuting_proof_transport, holonomy_proof_transport |
| Adaptive proof-policy synthesis and completion | Reachable finite belief sets of (original source,current carrier) pairs, actions admissible over every possible current state, original-target homogeneous terminals, least winning AND/OR fixed point, shortest worst-case policy witnesses and nonuniform/omega boundary | adaptive_proof_policy |
| Operational Yoneda and source-relative policy descent | Budget-graded finite category of actual belief/action/outcome paths; full and restricted representables; exact precomposition/context faithfulness condition; total source-claim coaction morphisms; goal-bisimulation ranks and explicit receiver-policy replay | operational_yoneda_descent |
| Arithmetic source-derived observer quotient | Actual integer quotient ring Z/p^r→Z/p^k, polynomial SUCC translation and genuine-prime FUCC dilation, source-invariant low-precision proof targets, hidden noncommuting address defect and independent exact prime-source metadata check | prime_clock_yoneda |
| Periodic observation with displacement witnesses | Finite residue graph retaining every true step, exact integrating potentials or translated closed walks, proof transport under source refinement, and finite exceptional attachments | periodic_path_certificates |
| Information under moving observer states | One finite joint probability law, exact conditional structure and frame bijections, shared transcript charges, conditional continuity and nested entropy rates | entropy_transport |
| Logical proof authority | First-order syntax, Gödel codes, checking finite proofs, finite two-counter program observations | observer_logic, godel_succ, observer_reflection |
| Ordinal/limit phenomena | Directed finite histories, formal omega reports, nonuniform limits, finite proof support | infinite_realization, ordinal_succ_report |
| Mathematical stress tests (optional) | Gamma/FUCC, Euler source, Hasse, Li, Suzuki/Weil, Lambert, certification | gamma_interferometer, gamma_succ_path, balanced_theta_li, hasse_theta_seam, dirichlet_lambert, lambert_succ, source_prime_certificates |

The mathematical subsystems have distinct domains and kinds of evidence. They are **not** a single already-proved functor from physical reality to theorems.

## Typed boundaries

**Observation → history:** the observed event must have a realizable outcome and a known instrument/source context. Prediction is a separate type of object. The finite quantum model stores both a reduced density matrix and immutable classical outcome records; the observer cannot retroactively rewrite them by reinterpreting the state.

**History → semantic model:** an update may reconstruct, compress or forget. A zero connected residual in an invertible arithmetic logarithm does not invalidate the original observation. An unrecoverable compression must disclose information loss.

**Semantic model → new probe access:** the preferred model and the set of *all* history-compatible candidates have different types. A stable favorite is not a completion certificate. A model-generated probe menu may leave a globally distinguishable source undiscovered forever, even with ideal exhaustive local observations. Separate globally absent probes, inaccessible-but-global probes, and accessible-but-never-scheduled probes; an externally forced probe must retain external provenance. The observer_traps module gives a finite exact iff theorem, not a cognitive/physical universality theorem.

**Semantic model → proof:** syntactic proof authority requires an explicit theory and checked derivation. External reflection axioms and infinitary omega rules are not inferred from the number of observations.

**Finite proof → ordinal completion:** a finitary proof from the union of an increasing chain of theories already uses only axioms from a finite stage. This is a classical theorem about finitary derivations, not a claim that all infinite truths are unprovable.

**Physical Hilbert metric → Weil geometry:** covariance positivity is available in quantum/statistical models, including fake arithmetic. Identification with the completed arithmetic Weil distribution is a separate RH-hard equation.

## Repository layout

- **observational_succ/** — installable Python package; imported code retains the pre-migration internal module boundaries, with a new real-qubit instrument example.
- **tests/** — original regression suite with mechanically translated package paths, plus native SUCC tests and historical source integrity checks.
- **scripts/** — reproducible probes and audit tools. Scripts may need optional mpmath.
- **docs/** — current conceptual architecture, claim status, roadmap and outbound research contracts.
- **handoffs/rh/** — reviewed, standalone RH exports; *not* automatically synchronized with the source RH repository.
- **provenance/origins/fuckingrh/** — 17 byte-identical founding documents. Treat as immutable historical context; some older prose legitimately references the original source path.
- **provenance/IMPORT_MANIFEST.json** — content-addressed map of source Git blobs to destination Git blobs, with declared mechanical transformations.
- **.github/workflows/ci.yml** — tested Python 3.10/3.13 matrix with full code and source verification.

## Research provenance and gates

The additive [NO-GHOST layer](../research/2026-10-13/NO_GHOST/INTEGRATION.md)
distinguishes legal private-path support, full joint law, and source-blind public
policy realization. `no_ghost` compiles finite declared source/occurrence kernels
and exact marginal/flow certificates; `no_ghost_coherence` checks chosen private
comparisons; `no_ghost_policy` retains public information sets through a finite
realization plan and independently replays the extracted policy. Its conditional
schedule-presentation descent requires complete constraints, authorized connected
charts, path coherence and restriction naturality. None of these operations
marks a merely possible trajectory as a performed event.

Claims should be labeled CLASSICAL, PROVED LOCAL, TESTED MODEL, HYPOTHESIS, UNVERIFIED or REFUTED and connected to a precise statement, author/source, proof or test, mutation controls and assumptions.

The mathematical **source of truth** is not merely a numerical plot. Finite negative claims require exact algebra or independently justified error enclosures. Even an impeccably rigorous prime-only interval is not a completed Gamma/Weil interval.

The quantum model is explicitly real two-dimensional and is not a neuroscience result, a general complex QFT model or an experimental verification of SUCC semantics.

## Direction of future change

We should gradually factor out a truly generic typed observer/record core from imported RH-specific arithmetic code. Do this by new adapters with equivalence tests—not a wholesale rewriting of the original import. Keep RH-specific tests as a deliberately difficult falsification environment for the theory.

For proposed diagrams, specify the precise functors/morphisms, domain of objects, continuity or topology, observational equivalence relation, and theorems about information preservation. Do not claim a commutative diagram because two paths look analogous.


## Certified observational-semantic contraction (native SUCC theorem)

The new operational_semantics module defines finite rational evidence laws and stochastic readouts mapping physical measurement outcomes to semantic labels. For every such readout C and any two evidence laws p and q, the exact total-variation contraction theorem holds:

```math
\mathrm{TV}(Cp,Cq)\le\mathrm{TV}(p,q).
```

This follows by triangle inequality and nonnegative stochastic row normalization; its executable certificate reports a rational before/after distance and slack. It does **not** say that all semantic inference is a stochastic map, nor that quantum measurement itself is classical after arbitrary interactions. The real-qubit Kraus instrument supplies explicit physical outcome distributions. A postprocessing channel can erase the observer's ability to distinguish two earlier hypotheses **without erasing the original source or the separate causal record**.

See [the dedicated research derivation](../research/2026-10-10/FINITE_SEMANTIC_DATA_PROCESSING.md) and native test_operational_semantics.py.

## The absorbing-model correction and Hard SUCC

The maximally faithful ideal working model is the **complete compatible source class**, not a favored source selected by a tie-breaking prior. It also includes all predictions shared by every compatible candidate and closure under justified inference. An older preferred-model trap remains useful as a calibrated bad-policy countermodel but is not an identity claim about the absorbing observer.

Mathematically separate four types: **actualized source event**, **model-invariant predicted outcome**, **epistemically generated probe** and **physically executable probe**. Contradictory evidence means check the source table, model class and rules; it does **not** refute classical excluded middle. A new probe can be generated by noncontradictory evidence and may be prevented from running by physical feasibility.

Finite Hard SUCC exhausts an exact finite rule/probe universe. For an infinite theoretical closure, Kleene's omega-limit fixed-point theorem requires monotonicity and omega continuity, or another separately proved limit mechanism. A monotone but non-omega-continuous observer closure may need omega+1. No physical infinity was executed.

A source- and report-preserving inter-observer completion requires a finite message, common decoding semantics, and trustworthy causal evidence. The exact full-frame message includes source-compatible lawful probe-acquisition replay, while a shorter target-only witness explicitly lacks that provenance. Finite-alphabet exact universal communication of arbitrary real constants is impossible by countability. For finite one-shot zero-error communication with receiver side information, the optimal fixed-length bit budget is derived from the confusability graph chromatic number, not from mere probe count.

See [the formal research memo](../research/2026-10-10/ABSORBING_HARD_SUCC_AND_TRANSMISSIBILITY.md) and claim ledger O55–O66. The finite implementations do not automatically transport to general neural, quantum, or RH settings.

## Proto-SUCC one level higher: a path of one variable D-unit

The primitive carrier transition is not a priori the coordinate numeral 1; it is `0→D` for a declared direction/unit symbol D, with `S_D(x)=x+D`. After n steps the universal position is nD; taking D=1 recovers integer successor. The formal model is a Z-module of coefficients in 1 and D, without supposing D has an inverse. A basis fixes what D means; the receiver's separate prior state determines any nonzero starting position.

For d a p-local unit, multiplication `C_d(x)=d*x` conjugates ordinary SUCC to `S_d` on the whole modular clock, so a change of unit is truly a reference-frame change. For nonunit d, its Z/p^r orbit has period p^r/gcd(d,p^r) and the full inverse map does not exist. The affine SUCC/FUCC relation `V_p S_d=S_(pd) V_p` yields INTEGER ADDRESS discrepancy d(1−p), normalized to 1−p only if d is invertible locally. Do not confuse this integer discrepancy with a scalar operator commutator.

The lifted state `(x,d,a)` admits `(x+d,d+a,a)`, whose iterates yield `x_n=x_0+nd_0+binom(n,2)a`; general finite jets evolve by the integer Pascal shift, with no modular division by factorials. A changing d can leave the unit group: `(0,1,4)→(1,5,4)` at p=5, mod25 turns a full 25-position step cycle into a 5-position subclock while retaining a lawful integer path. Frame-gauge validity is a typed condition on the carrier, not an assumed property of every SUCC update.

For first-difference evolution d_n=d0+n a, **all-time full-clock frame validity is equivalent to p∤d0 and p|a**. If acceleration a is a p-unit, the integer step trajectory inevitably crosses a nonunit at the finite index n≡−d0 a^-1 mod p. The mathematical path still exists; only the assumption of invertible gauge transport fails. This classifies all linear meta-SUCC unit-frame paths, not physical proof-support outcomes.

See [variable-unit proof and controls](../research/2026-10-11/PROTO_SUCC_VARIABLE_UNIT_LIFT.md), claims O156–O165. This is classical algebra and a SUCC architectural abstraction; deriving prime zeta measures, Gamma completion or completed Weil positivity remains unresolved.

## SUCC finite differences as the classical Mahler coordinate system

For odd p, the unit clock (Z/p^r Z)^× has period φ(p^r)=(p−1)p^(r−1), exactly the SUCC/FUCC prime jet gap p^r−p^(r−1). This is equality of arithmetic integers describing DIFFERENT clock domains: multiplicative unit residues versus additive addresses along nonunit p-powers. The equality does not itself establish the zeta Gamma factor.

Mahler's theorem extends the exact finite Newton SUCC basis: a continuous f:Z_p→Q_p has unique expansion f(x)=sum_j Delta^j f(0) binom(x,j), with p-adic coefficient convergence. For the integer source f_p(n)=(1−p)^n, jets (−p)^j reconstruct its local Euler factor f_p(−1)=Σp^j=1/(1−p), with EXACT p-adic error valuation j at truncation order j.

For zeta special values, the nontrivial content is Kummer's ARITHMETIC congruence: correct Euler-factor removal makes the nonexceptional even-weight values continuous along compatible multiplicative clock periods. Exact p=5 mod25 control distinguishes correct values 17,17 from uncorrected 2,17. A torsion source (−1)^n is not continuously interpolable on Z3, though it is on Z2, displaying why weight/Teichmüller branches are necessary. Tests are exact finite instantiations, while the universal existence and analytic p-adic measure theorems are classical IMPORTS.

Next layer is a source-aware, uniformly bounded projectively compatible p-adic distribution over unit-clock cylinder sets, whose verified moments reconstruct correct zeta/L data. This is not presently constructed; no new Weil positivity or RH theorem follows. See [Mahler clocks](../research/2026-10-11/MAHLER_SUCC_CLOCK_KUMMER.md), O149–O155.

## Residue-one local Euler units are not a scalar Archimedean valuation

For every prime p, the finite factor `(1-p)^-1` at s=-1 is genuinely `sum_k p^k` in Q_p; its exact geometric tail has valuation k, local value lies in `1+p Z_p` and local norm is 1. This is a GOOD local SUCC-jet model with its own topology, not ordinary convergence of the complex Euler product.

All these units form a non-diagonal idele with finite norms 1; the attached real component is not determined by multiplying those norms. The rational product formula applies to diagonal rational values and at -1/12 includes nonunit 2-adic and 3-adic valuations. The compact group of local residue-one units has no nontrivial continuous group hom to positive real magnitudes: any such hom image must be a compact subgroup, necessarily {1}. This limits *that proposed operation*, not global Fourier/Poisson or analytic continuation.

A construction `m!+1` converges to 1 at each fixed Q_p while diverging in the real absolute value; its prime divisors exceed m but the number can be composite. "Prime at infinity" is suggestive language, not a prime number constructed by limit.

For odd p, the relevant **weight-two Kubota–Leopoldt branch** satisfies `zeta_{p,wt2}(-1)=(1-p)zeta(-1)`, an imported theorem depending on Kummer congruences, p-adic measures and Teichmüller branch. The code only verifies exact rational special-value consequences and does not construct the analytic p-adic L-function. Tate global adelic zeta integrals provide actual finite Euler and Archimedean Gamma compatibility via Schwartz–Bruhat test functions and Poisson summation. This is the strongest established research comparison for SUCC. See [research dossier](../research/2026-10-11/RESIDUE_ONE_ADELES_AND_WEIGHT_TWO_INTERPOLATION.md), O140–O148.

## Source-specific local/global analytic transport

The local Euler factor `E_p(s)=(1-p^-s)^-1` is meromorphic and at s=-1 equals `-1/(p-1)`, the negative inverse first SUCC/FUCC prime return gap. **Continuing every local factor and multiplying finite prime cutoffs is NOT a lawful global continuation**: the partial products go to 0. The globally assembled zeta Euler product is initially defined only for Re(s)>1; its unique meromorphic continuation gives ζ(-1)=-1/12.

The correct arithmetic/Archimedean bridge is the **global zeta functional equation**, which transports ζ(-1) to `-ζ(2)/(2π²)`; ζ(2) has the authentic convergent Euler product. A cutoff through X admits the exact upper error `1/(12X)` using the integer telescoping majorant. This is a rigorous finite-prime-to-continued-value protocol, not execution of an infinite divergent walk or a literal physical holographic interface.

The p=2 factor deletion and fake-composite p=6 mutate the arithmetic source: blindly reusing the original Gamma multiplier becomes demonstrably wrong, even though each local rational factor remains individually meaningful. No unknown RH zero locations enter. The gap between locally valid pieces and globally valid compatibility is a **source/data/analytic-domain problem** requiring certified transport, not evidence of intrinsic mathematical unprovability. See [Euler local-global research](../research/2026-10-11/EULER_LOCAL_GLOBAL_MINUS_ONE_TRANSPORT.md), ledger O128–O135.

## Finite-difference SUCC and moving-frame reconstruction

The shared mathematical basis specifies which indices and operations mean what; B's last agreed coordinate *state* is the initial condition. A transmits first differences `Delta x_n=x_(n+1)-x_n`. B's knowledge-aided SUCC integrates these exactly by `x_n=x_0+sum_{k<n}Delta x_k`, recovering all intermediate stages from one message. A mere terminal net-difference loses intermediate path distinctions. An associative scan provides O(log N) parallel circuit dependency depth when all derivative inputs are already available; our code executes serially and has no claim of physical one-clock-step observation.

For ANY finite observed sequence, the complete initial forward jet of order N recovers all observed states through the finite Pascal binomial transform, with no polynomial assumption; this need not compress the message. Extension beyond the observed finite horizon requires further source assumptions.

When a separately justified global recurrence `Delta^(d+1)x_n=0` holds, the Newton binomial basis computes `x_n=sum_{r=0}^d binom(n,r)Delta^r x_0`. This is proof-induced path contraction: few initial differences and a sound law replace many intermediate state reports. Matching d+1 finite observations does not itself justify recurrence extrapolation; source-family membership and proof authority remain externally specified.

If local frames vary by invertible `F_n`, the correct connection is `U_n=F_(n+1)F_n^-1`; then the covariant finite difference is `y_(n+1)-U_n y_n=F_(n+1)Delta x_n`. Corresponding local SUCC changes are affine operators `(U_n,eta_n)`, composing associatively by `(V,zeta) ∘ (U,eta)=(VU,Veta+zeta)` but not necessarily commuting. Ordered path computation can still use a prefix scan; a changed coordinate frame must never be misidentified as source change.

Under a verified global degree-d source recurrence, the same maps also yield a **direct covariant Newton reconstruction** for any n: `y_n=(F_n F_0^-1)(y_0 + sum_r binom(n,r) F_0 Delta^r x_0)`. The receiver can calculate individual SUCC placements without replaying prior stages when it already knows the required target frame; a full finite covariant jet always inverts already observed path data without a recurrence. All such finite source-connected mathematical maps remain **pure-gauge/flat** when the `U_n` arise from globally supplied `F_n`. Nothing establishes physical curvature, nontrivial holonomy, a universal carrier-transmission theorem or a source-derived arithmetic RH positivity form. See [finite-difference SUCC](../research/2026-10-11/FINITE_DIFFERENCE_SUCC_INTEGRATION.md), ledger O118–O127.

## Shared indexed basis, noncommuting paths, and mathematical boundary encoding

For a finite-support countably indexed rational basis, A can transmit `((1,4,5),(1,1,1))` as **coordinates of a receiver-relative update** without transmitting its absolute source/model state. The common decoder must know the same mathematical basis and exact prior receiver anchor. A numerical coefficient is a magnitude; the numbered direction is a reference to the shared basis. Under linear addition coordinate updates commute; when they denote state-changing local operations, their causal order must be encoded and verified. The 1→4→5 translate/dilate/translate action yields a different endpoint than 4→1→5 even with the same multiset of values.

A separately certified law of the admissible source-delta class can allow B to infer several coordinate values from one communicated independent value. Source-class membership is an **external premise** to be verified; no physical source authentication or global shortest-bit claim comes from the packet itself.

Mathematical boundary experiment: the same coefficients give `F(z)=z+z^4+z^5`, with unit-circle mode evaluations. The inverse DFT recovers exactly degree<=5 sources from six sixth-root observations, but `z^6−1` is an unobservable alias when the source degree is not bounded. Exact radial evaluation remains invertible while finite-precision rounding can erase attenuated high modes. The appropriate invariant is **injectivity/stability on a declared source or code subspace**, not a rhetorical holographic horizon.

In RH the line Re(s)=1/2 is a symmetry axis inside an entire function's domain, not a physical/analytic event horizon. Exact full line values have holomorphic uniqueness; on-line zero locations alone fail for broader entire symmetric function families. The genuine zeta Euler, gamma, conductor/test-domain and Weil positivity constraints are absent from the toy boundary code, and no RH or AdS/CFT equivalence follows. See [basis-indexed research](../research/2026-10-11/BASIS_INDEXED_DELTAS_AND_BOUNDARY_ENCODING.md), O109–O117.

## Carrier modification versus source-faithful proof support

A state-changing probe may still yield meaningful *current-carrier* data while losing its lawful interpretation as evidence about the *initial source*. A proof certificate concerning the initial state needs correctly typed provenance through every carrier transition; a source-initial reading cannot be forged by re-labeling a modified-carrier event. This is a source-relative **probe-coherence horizon**, not a literal Riemann sphere, black-hole singularity, quantum holography, or logical impossibility theorem.

The exact two-bit model exposes a strict gap between a target's **inclusion-minimal logically sufficient primitive probe sets** and the sets that can be jointly actualized by one available physical carrier: original XOR requires both a and b, but either probe destroys the initial-state meaning of the other. Deterministic adaptive protocols are defeated by opposite-parity sources with identical complete future traces.

Independently validated mathematical lemmas can contract/re-route the dependency hypergraph: a=0 changes original parity support from {a,b} to {b}; a=b removes the empirical requirement. A second source preparation or nondestructive instrument also defeats the no-go. Consequently the horizon is a theorem of a specified source/probe/physical-resource contract—not a theorem that RH or any other mathematical statement lacks a proof.

See [Probe coherence horizon research](../research/2026-10-11/PROBE_COHERENCE_HORIZONS_AND_PROOF_SUPPORT.md), claims O102–O108. General proof categories, sheaf descent and source-derived arithmetic/Weil transport remain open.

## The strict twin-observer assumption

The polynomial specialist and trig specialist possess the SAME source field, SAME baseline interpreted mathematical knowledge, SAME empirical opportunities (position, tangent and time-indexed trajectory probes) and SAME reasoning capability. Specialization is an observation/proof *focus policy* selecting from an identical menu. It is not asymmetric instrumentation, access to different physical realities, or a license for observer-relative mathematical truth.

For shared source-faithful observation history and verified isomorphic semantic presentation, deterministic sound absorbing closure yields the same interpreted mathematical knowledge at each synchronized finite frame. Different names/formulas may denote the same truth. Different focus policies can yield different actualized evidence paths from identical starting opportunity sets; those fact deltas can be shared without the receiving observer claiming personal physical observation.

For constant-speed integer winding paths, both representations recover the winding k from one exact normalized tangent (x ydot−y xdot)/(2π)=theta_dot/(2π); the earlier omega-only identification result explicitly restricted its probes to point positions. Arbitrary smooth paths can instead conceal an extra winding between ANY finite set of position/tangent derivative-jet samples via a flat smooth-step insertion. Full actualized path knowledge, an available but not yet taken measurement, and a finite measurement record must not be conflated.

The twin test distinguishes semantic knowledge synchronization from identical sets of already-used one-shot instruments: one received tangent can align the source model, while a second reciprocal receipt may be needed to align future probe-exhaustion state. Causal ownership remains separate from mathematical truth. No universal physical or category-level theorem is established by these finite synthetic controls.

See [Twin observer field invariance](../research/2026-10-11/TWIN_OBSERVER_FIELD_INVARIANCE.md), ledger O95–O101.

## One phenomenon, two observer languages: scope-sensitive translation

With a shared point, scale, zero-angle anchor and orientation calibration, the polynomial circle x²+y²=1 and the trig point representation x=cosθ, y=sinθ are the same classical ring of polynomial-valued observables, with exact rational implementations of both directions. A translator can be a direct isomorphism for a restricted language or a span A→Obs(C)←B through a shared interpreted phenomenon.

This bridge does NOT transport an unwrapped phase, a path's winding number, a physical instrument, or an observer's causal history merely because it preserves polynomial identities. Rational stereographic coordinates have a missing chart point (-1,0); opposite orientations give equally correct circle polynomial identities but reverse winding sign; γ1 and γ5 have identical four cardinal time samples but different winding. Probe equivalence must therefore be certified at the correct observation *type*: static point functions versus time-indexed paths, orientations and homotopy invariants.

General observer-language functors require declared objects, morphisms, inference compatibility, probe translation, physical feasibility and appropriate limit/topology regularity. A successful finite test or coordinate-ring isomorphism alone does not establish categorical full faithfulness or RH positivity. The same integer-winding target on the same unit circle is finitely identifiable under a bounded winding prior, omega-only identifiable under an expanding countable rational-time probe menu, and permanently dark under a frozen finite probe menu. Thus the completion class belongs to the observer/source/probe/target contract rather than the circle object alone. See [Two languages, one circle](../research/2026-10-11/TWO_LANGUAGES_ONE_CIRCLE.md) and ledger O85–O94.

## Strong field placement as a relative knowledge object

A's and B's **independent past histories** may differ even while the absorbing knowledge, empirical access, reasoning engine and already measured probe/value sets match. Operational placement is a stronger signature than semantic snapshot but a weaker demand than literal identity of every past event owner's name. Deterministic single-use observation and identical reasoning imply an elementary future-step bisimulation under equal operational positions and a common actual source.

A **position-anchored** delta identifies the recipient's last known operational state and sends only sender-relative directions in the newly executable source-probe frontier plus non-deducible outcome-choice indices. Values already determined by all compatible sources need no additional value token. Replay preserves both receivers' independently sourced past and newly imported sender-origin testimony. The old strict-prefix relay remains available when literal shared causal-history alignment is required.

A source-verified, conservative **concept extension** may add a definable new probe to the shared mathematical language (XOR/AND/NOT over known binary responses), but it never creates a physical instrument or unknown source value. Frozen earlier contexts reject newer path/value packets until a checked semantic upgrade has occurred.

**Proof-shaped inference must not be confused with an observation.** A validated proof that every compatible source gives p-value y makes that probe result derivable. More generally a verified **target-decisive probe** proves that every possible p-output determines a single requested T-value; this can collapse the search for a suitable experiment without revealing which result reality will give. Physical one-step completion still requires a feasible instrument and a genuine source outcome. A mere available experiment tells neither actual value nor physical provenance; source-sensitive availability becomes evidence only when independently measured/authenticated.

An arbitrary infinite tower of individually finite messages does not guarantee a single finite exact message understood in the frozen initial basis. Particular finitely axiomatizable limits are exceptions, provided an independent mathematical proof and a fixed shared interpreter. See the [relative knowledge delta dossier](../research/2026-10-11/RELATIVE_DELTA_PROOF_SHAPES_AND_FROZEN_BASE.md), O76–O84. General categorical, continuous/physical and RH applications remain separate and UNVERIFIED.

## Two-observer knowledge transport versus physical observation

A sender's several legitimate local SUCC frames can be imported in one recipient K-SUCC **epistemic macro-step** if both share exact causal prefix, source/probe interpretation and closure rules. Transfer preserves the original observer attribution; it does not become a new physical observation by the receiver. Exact replay certifies only source-compatible, lawfully enabled paths against the *declared* world, not real physical authentication.

The **snapshot placement** (compatible source fiber, shared predictions, derived semantic facts and epistemic probe frontier) is weaker than **continuation placement** (all future behaviors can be matched). A minimal snapshot can omit a seemingly redundant causal event and thereby change the receiver's next local exploration. The strict recorder carries the full provenance-labeled batches and can preserve continuation under equal physical instrument feasibility, deterministic update rules and source outcomes.

Shared language hashes reject stale or changed basis and source versions. Genuine concurrent observers with overlapping, non-prefix evidence will require a new rebase and merge theorem; symbolic labels alone do not validate an epistemic translation across changed mathematical bases. An infinite ladder of finite successful squares is not a finite transmission of an arbitrary infinite result: the limit additionally requires verified topology/continuity, finite description/proof obligations and accounting for all transmission costs.

See [KNOWLEDGE_AIDED_SUCC_LADDER.md](../research/2026-10-10/KNOWLEDGE_AIDED_SUCC_LADDER.md). No general cognitive, quantum, category-level functor or arithmetic RH-sign theorem is being claimed.

## Model-dependent observation and source-relative certification

For a deterministic finite source model, the exact observer-trap machinery tracks the immutable outcome history, a compatible version space, a preferred semantic model, the model-conditioned menu of admissible probes, and an explicitly chosen scheduling rule. The toy observer can be internally stable but globally wrong. Observed causal records remain authoritative even if the preference changes.

The declared global probe universe and an externally supplied actual-source label allow a *laboratory* to certify access/scheduling/source blindness. An actual embedded observer does **not** acquire that external label by running the certification function. Any extension to physical instruments needs a separate physically feasible probe predicate and a source-independent selection mechanism.

A source-identification theorem from compatible-menu union is conditional on all unioned probes being executable. Absence of an effective convergence modulus is separate from structural infinity-stage uniqueness, and finite model classes cannot be genuinely omega-only identifiable under monotone exact observations.

See [model-dependent observer traps](../research/2026-10-10/MODEL_DEPENDENT_OBSERVER_TRAPS.md), [ideal frame completion](../research/2026-10-10/IDEAL_FRAME_COMPLETION_TRICHOTOMY.md), and claim ledger O39–O54. No source-to-Weil positivity or proof-theoretic completeness identification follows.


## Typed precision transport: what a valid observer arrow must carry

A nonzero primitive SUCC step d at prime p has p-adic order v. The full-source arrow from Z/p^r to Z/p^(r+v) lands in the **image subgroup** p^v Z/p^(r+v), not the full receiving carrier; the unit factor is invertible on its typed image. At insufficient output precision s the observation quotients the source through its first k=max(0,s-v) p-adic digits; at overlarge precision s>r+v no map from the declared quotient exists without supplying extra source information.

A claim table t on compatible source class X transports exactly when it is constant on each observation fiber. The minimum nonconstant-claim resolution is v+k_*(t,X), where k_* is the largest necessary source separation depth. The constructive decoder or counterexample pair is source- and basis-context-scoped; metadata has no independent authority. A real source-changing event requires the separate commuting semantic law t=t' o h **and** source-after observation factorization. Repairing a probe's digit budget cannot repair violated source truth.

These finite conditional theorems do not construct physically accessible resolution, an adelic/global functor, external provenance signatures or full RH Weil positivity. See [proof dossier](../research/2026-10-11/SOURCE_RELATIVE_PRECISION_TRANSPORT.md), tests/test_precision_transport.py and ledger O166-O174.


## Source-changing proof-support transport and moving frontiers

A source-indexed observation can *activate* a larger current support contract without rewriting previously measured latent source bits. The goal T_A = all first A hidden bits zero is source- and ACTIVE-CONTRACT-relative. For an extension A<=B, T_B implies T_A and NOT T_A implies NOT T_B, while T_A does NOT imply T_B when B>A without a verified additional source law. This is a genuine target/domain change in the model; it is NOT the same as falsehood of a fixed mathematical theorem.

Under one-bit-per-action and activation births alpha*K, pending support obeys D_n=D0-n+alpha*(n*K0+n*(n+1)/2). Along an all-zero source, any finite adaptive transcript is shared by a latent rival whose unobserved currently active bit is 1, so no sound finite POSITIVE certificate exists in this specified protocol. A read 1 can finitely refute. Frozen support closes and source-law/batch-probe repairs can change the verdict.

A separately modeled fixed claim on p-adic source clock has precision shortfall delta=v_p(d)+k_star-q. Knowledge-indexed valuation growth and matched resource growth hold delta constant; surplus supply catches up; fixed supply leads to eventual quadratic debt but can have an early decodable checkpoint. Materialized clocks are legal only within representative-independent output precision.

A finite-source support-descent certificate verifies T_A⇒T_B exactly when every candidate in the declared compatible X satisfying T_A also satisfies T_B. It returns a failing source word otherwise and separately labels vacuous implications. Compatible support arrows compose only under the same proven source class; a change of source class/intervention requires an independently verified transport map. This is an exact small indexed source calculus, not physical source attestation.

For an unchanged original source, proof-support precision must track the FULL RETAINED OBSERVATION HISTORY: joint fibers intersect, so the effective base-p depth is the maximum previously observed depth, not merely the current instrument's depth. A temporarily successful historical certificate persists even when the latest channel degenerates. Combining reports across destructive source changes requires an independent source-transport theorem, not a concatenation of untyped outputs.

An ideal pointwise omega union might clear every fixed obligation while |pending_n| tends to infinity. Neither the omega limit nor accelerating hypothetical timestamps constitute a finite mathematical proof or executable physical supertask. See research/2026-10-11/PROOF_BACKACTION_DEBT_ZENO.md and ledger O175-O184.


## Noncommuting proof transport: source change versus frame holonomy

A finite source instrument a:S⇀O_a×S returns a PUBLIC outcome while changing a HIDDEN carrier. An ordered sequence has immutable causal trace F_path and endpoint H_path. Source/target proof t factors through F_path iff t is constant on observed source fibers. The finer trace relation is partially ordered by kernel inclusion; two noncommuting paths can leave the same end carrier state while preserving different, mutually incomparable original evidence.

A decisive future-no-go is a pair of distinct original-source truths with IDENTICAL observable causal histories AND identical poststates. Any deterministic future adaptive observer confined to these state-dependent instruments thereafter sees identical traces. This is an actual protocol-relative source-shadow obstruction; it does not imply no alternate source, hardware or theorem could determine truth. The separate original-to-post predicate law t_before=t_after o H_path must hold to preserve claim meaning, regardless of observation resolution.

Finite source states admit a greatest observational bisimulation relative to the declared enabled-action menu and outcomes, computed by fixed-point pair deletion and cross-checked by an independent BFS separating sequence. Pairwise source separability under alternative first probes does not entail an adaptive single-carrier strategy deciding an original theorem; source destruction can make every initial choice erase a different distinguishing datum.

A second **actual noncommuting source-state** example uses reversible XOR shears: A:(a,b)→(a,a XOR b) observes old a; B:(a,b)→(a XOR b,b) observes old b. AB/BA do not agree on poststates, but each path's entire two-outcome report is injective on original sources. Forgetting the ordered action names destroys some original predicates (old a), while original parity remains the common second outcome. Correct full causal receipts repair this reversible route-blind compression. These are not the same maps as the destructive AB/BA pair, whose payload updates commute but observation histories do not.

An independent GL(2,F2) square uses oriented maps RU=V H, UR=H V and source-basis relative holonomy W=RU^{-1}UR. A SOURCE claim admits path-blind decoding iff t(Wx)=t(x) for every source. For nonflat order-three W, four of 16 Boolean predicates survive omission of path evidence; all 16 are recoverable when the correct path is retained. A flat control transports all 16 blindly. Unlike the source-shadow no-go this is fully reversible metadata loss, not an actual destructive measurement or quantum phase.

The program does not construct a combined physically faithful functor through genuine semantic/quantum instruments or an adelic/Gamma/RH identification. See [proof dossier](../research/2026-10-11/NONCOMMUTING_PROOF_TRANSPORT.md), claims O187–O199 and independent hostile tests.


## Exact finite adaptive proof planning: source/current distinguishability

The adaptive game tracks potential worlds (s_original,q_current) instead of silently assuming the currently observed carrier q remains the original source. Given a belief B and a source-indexed public instrument a, the next observed result o induces B_(a,o)={(s,h_a(q)):(s,q)∈B,o_a(q)=o}. A terminal belief has one target label t(s) across ALL its original-source candidates. The least fixed point W0={terminal beliefs}; W(n+1)=Wn∪{B:some action executes across the entire belief and EVERY report successor lies in Wn} exactly characterizes uniform finite adaptive policies on the declared finite source universe. The first winning rank is the optimal worst-case number of probes.

This protocol does not treat variations of physically enabled action menus as a free source-observation channel. The earlier finite_future_equivalence comparator explicitly exposes menus. Do not combine their behavior without adding actual menu reports to the policy's instrument model.

Source-shadow destructive parity is losing despite all INITIAL state pairs being individually separable by some action. A nondestructive A+B path wins in two, and a permitted genuine joint source read wins in one. In a second actual state-changing Q:(a,b)→(a,a XOR b) instrument, Q reports a and the remaining source parity moves to the current b coordinate; two conditional readers R0/R1 can recover it in one additional probe depending on reported a. An adaptive 2-probe strategy succeeds but exhaustive fixed 2-probe words fail. This is finite active experiment design, not a physical quantum speedup or new logical incompleteness result.

A deterministic strategy terminating in finitely many observations for each source in a FINITE source class necessarily has a finite worst-case bound (maximum over finitely many termination depths); no such general uniformity is implied for infinitely many possible sources or changing proof-support domains. See research/2026-10-11/NONCOMMUTING_PROOF_TRANSPORT.md §6a and ledger O203–O209.


## Yoneda becomes load-bearing only on genuinely lawful observation arrows

A finite source-indexed experimental carrier has legal action/outcome belief morphisms. The bounded category C_h consists of contexts (remaining budget, compatible original/current belief) and ALL composable lawful public event paths; it retains A-then-B vs B-then-A as distinct arrows when appropriate. Actual identity/composition/path membership are tested. Classical full Yoneda Y:C_h→[C_h^op,Set] is fully faithful; our code uses the existing SUCC natural-transform verifier, not a finite sample to "prove" universal Yoneda.

A restricted observer context J sees arrow f:a→b through precomposition with lawful contexts j→a. Restricted Yoneda detects ALL differences on the selected hom(a,b) iff each pair f≠g is split by at least one j∈J and lawful precursor h:j→a, with f∘h≠g∘h. Context-subset hitting-set tests are exact in the declared small category and never infer physical ability to reset to a lost precursor. Faithfulness and fullness of restricted Yoneda are SEPARATE, and neither gives actual source facts on its own.

A certified source morphism h from concrete to abstract experimental carriers must cover the declared abstract original-source class; pull back original-source targets; preserve instrument menus and public outcomes on every concrete state; and commute with every lawful state effect. These squares induce ONTO source/current belief maps and outcome branches. Consequently the two rooted finite adaptive proof games are goal-bisimilar and share the EXACT least winning rank (or both lose). The abstract optimal policy can be replayed using only the concrete actual reported results and a virtual abstract belief. The source map is a mathematical premise, not external source provenance attestation.

A duplicate hidden-state tag from 8 concrete to 4 abstract representations is intentionally NONINJECTIVE but passes the complete source/claim/action squares. Therefore conditional-parity source proof rank=2 is preserved in both. A destructive original XOR source carrier also remains losing after duplication. Genuine outcome/effect/target/source-image mutants cause the map validator to reject the whole transport, never to silently narrow the source class.

The same verified h also **induces an actual strict functor** between the bounded concrete and abstract free observation-history categories: context (n,B)↦(n,\bar hB), action/outcome generator (a,o)↦the uniquely matching abstract generator, arbitrary path↦composite path. The source map's claimed action/effect squares make these arrows legitimate; the generic SUCC finite functor checker independently checks identity and composition. No general fullness or faithfulness is assumed.

Endpoint-only reachability is a separate thin category with ONE arrow whenever ANY original lawful path exists. The canonical history-forgetting functor preserves composition but is NOT faithful on the two-action example: distinct A/B histories to the same postcontext collapse. This nonfaithful quotient is different from loss caused by restricting the family J of Yoneda probe contexts; full Yoneda itself has not failed. Neither one supplies actual physical access to source histories.

A separate finite GOAL-LABELED greatest bisimulation validates roots even across descriptions not presented with an explicit h; it preserves winning rank by induction on the AND/OR fixed-point stages. Without actual source map such a result is *behavioral*, not physical or arithmetic source equivalence. Two fields with identical zero/one-step report tables but different hidden effects distinguish at A→B and have proof ranks 2 versus no finite winning policy. No fixed horizon signatures can substitute for full continuation preservation.

See [mathematical dossier](../research/2026-10-11/OPERATIONAL_YONEDA_POLICY_DESCENT.md), O210–O222, and independently hostile tests. None of this creates the missing adelic Euler/Gamma source-to-Weil polarization for RH.


## Authentic modular SUCC/FUCC projection and source identity firewall

The map h:Z/p^r→Z/p^k (1≤k<r) is an independently derived surjective ring homomorphism, not a fitted finite source-table translator. It automatically intertwines integer shift S_d and dilation V_q for true prime q and preserves reports x mod p^k. These SOURCE-derived operators meet the exact source/claim/instrument-square obligations of the previously proved coalgebra descent theorem, inducing a real functor on finite lawful history categories. A quotient-invariant original-source target has exactly the same finite optimal proof rank at both resolutions. With the READ instrument present it is decided in one step; without it, no sequence of constant-output SHIFT/DILATE actions can reveal the original residue target.

The address-level discrepancy (S_d V_q−V_q S_d)(x)=d(1−q) can be nonzero modulo p^r but vanish modulo p^k. At p=2,r=2,k=1,d=1,q=3, the fine residual is 2 mod4 and the coarse residual is zero mod2. This is NOT scalar Hilbert operator curvature or a complex transported phase. The fine physical-state update order matters, but a coarse source-proof claim can remain fully recoverable. Thus full fine commutativity is not necessary for invariant quotient-target proof transport.

CAUTION: different true primes q and q' with q≡q' mod p^k induce identical coarse multiplication; p=2,k=1, q=3 and q'=5 are a precise hostile example. Therefore even exact observer-level behavioral equivalence does not certify SAME arithmetic jet/Euler provenance. A separate SOURCE signature gate checks the DECLARED p,d,q and resolution; it rejects changed q or d, plus composite q=6 via independent primality validation. It does not prove the declared source parameters were physically generated or externally authenticated.

See [exact modular source dossier](../research/2026-10-11/PRIME_CLOCK_YONEDA_ORIGIN.md), ledger O227–O235. Source-family compactness, p-adic analytic measures, Gamma completion, completed Weil positivity and RH remain open.

## Periodic path certificates and a common-law information budget

A residue observation of an integer lattice forgets its translate. The new periodic interface retains the actual displacement on every quotient dart, including self-loops and parallel edges. For a finite symmetric step alphabet over the torsion-free deck group Z^d, all lifted components are finite exactly when a vertex potential integrates every edge. Failure returns a finite closed word with nonzero translation. The positive object certifies all infinitely many translates through the proved lifting theorem; the negative object concerns the declared periodic source only.

The arithmetic adapter constructs the norm-avoiding Gaussian sieve from independently checked rational primes, accounts for both split factors, and restores the finite ramified, split and inert prime exceptions. It contracts the exact affected lifted components with their cardinalities to obtain a uniform prime-component upper bound. Graph digests bind a finite declaration; they do not authenticate external physical provenance. Cell/step limits yield unresolved outcomes. The all-step guarantee for prime-prefix search explicitly imports OpenAI's finite-sieve existence theorem.

The information interface keeps one source law, receiver context and update transcript explicit. It verifies rational probability normalization, conditional independence and deterministic dependence exactly. Entropy values are floating diagnostics; the general inequalities have separate written proofs. Shared information is charged once with a total-correlation correction. Conditional frame changes can incur two displacement entropies, and a four-atom mod-5 control shows the coefficient cannot generally be reduced. Conditional-entropy continuity depends only on the word alphabet, allowing the nested information telescope to avoid a residue-alphabet size estimate.

These modules connect the existing source/proof transport program to an actual arithmetic theorem. They do not identify mathematical sample resampling with physical carrier preparation. A nested family of leaking periodic models whose intersection is one point supplies a concrete boundary between limit observation and finite certification. See the [Gaussian proof dossier](../research/2026-10-12/GAUSSIAN_MOAT_SUCC.md), [T1–T5](../research/2026-10-12/ENTROPY_TRANSPORT_THEOREMS.md), and ledger O236–O250.


## Typed arithmetic holonomy versus diagonal observer-tower descent

The source-refinement arrow on periodic Gaussian sieves is a **path functor with true signed displacement**; the loop-voltage subgroup can be computed by a spanning-forest Hermite basis. The commuting refinement square preserves displacements, but a finite prime can kill one repeated escape motif without eliminating newly created detours. Never promote a zero *limit-intersection* of holonomy groups to a finite confining sieve.

The finite E-tower is a **different category**: fixed original-source class; nondestructive actual outcomes; immutable event-owner receipts; licensed climbing and diagonal downward edges; original-source compatible fibers; and source/target proof checks. Interleaving two legal reports commutes only under proved joint-source/nondestructive semantics. The base E may accept a target claim in one *epistemic* macro-update only after all causal prerequisite receipts and the verifiable goal certificate are present. Every relay and local observation remains work, and source ID/hash checks do not authenticate physical truth.

The voltage-tower adapter connects these tracks concretely: shard the **globally constructed** integer potential over all surviving residues, verify all outgoing source darts on each climbing node, and recheck coverage plus exact potential equations at E. Six verified shards cover 2,304 vertices and 4,356 edges for {5,13}, K=1. No locally generated all-K existence theorem, true multi-carrier stochastic functor, or physical speedup follows. See [research dossier](../research/2026-10-12/DIAGONAL_TOWER_AND_GAUSSIAN_HOLONOMY.md), O269–O284.


## Local proof-gluing and source-relative naturality

[Exact local-to-global dossier](../research/2026-10-12/LOCAL_GLOBAL_YONEDA_GLUE_2026-10-12.md): connected edge patches produce independent local integer or group-torsor sections. An overlap multigraph retains every intersection vertex; its additive 1-cochain is exact iff the patches glue. The multiplicative nonabelian version uses ordered products and right gauge constants. Both produce global sections or exact source holonomy obstructions. The regular torsor path groupoid provides a true naturality interface: represented point observations are not automatically a global natural transformation. At E, a replayable A/B diagonal receipt graph provides provenance inside the declared finite model, but is not cryptographic or empirical attestation. Future source-changing instruments require new Beck-Chevalley or equivalent base-change conditions; uniform Gaussian sieve existence remains outside this local theorem.


## Dual boundary E/E'' source and interface operator

Two observer towers on one declared source S are represented as increasing partitions; their maximal *shared deterministic* factor is the support-bipartite-graph component label, which differs from the **joint** source sigma-algebra. Exact left/right conditional projections need not commute, so receipt fusion uses the information join before deriving the original-source target. For harmonic weighted carrier halves, source/basis/version and boundary ownership are independently checked; the middle interface is solved by the SUM of the half DtN operators, verifying both field continuity and zero summed outward flux. The exact conditional-covariance identity gives strict positive correlation when both observers reconstruct a common nonconstant L² target accurately. A connected source does not automatically imply nonzero distant covariance; finite resistor and Markov chains supply negative controls. See [DB1–DB6](../research/2026-10-12/DUAL_BOUNDARY_OBSERVER_CORRELATION.md). These are classical mathematical constructions, not source authentication or Archimedean completion.


**Dual chart categorical test:** Algebraic P1 has two affine observers at z=0 and w=0 (z=infinity), with overlap Gm. The transition z^k defines O(k). Its source gluing complex has H0 equal global compatible Laurent modes 0..k and H1 equal unremovable modes k+1..-1, giving h0-h1=k+1. This explicitly models both true global reconstruction and genuine Cech obstruction, but no arithmetic prime-sourced transition or completed real-place Gamma. See [DB7](../research/2026-10-12/DUAL_BOUNDARY_OBSERVER_CORRELATION.md).


## Chaotic forward sources and epistemic inverse-tree reductions

For a deterministic source transition f:X->X, a tree of historical preimages f^-n(y) is an epistemic source-fiber construction, **not** 2^n actual parallel source states. At r=4 the logistic map admits a tent-conjugate binary inverse tree with exact 2^-n branch cylinders under a specific stationary source law. The equal-weight inverse transfer L is source-law-relative conditional expectation, not an invertible/homomorphic state functor: L(x²)-(Lx)²=(1-y)/4. It sends every fixed polynomial to its invariant mean in finite, degree-dependent tree depth, while a moving target U^n x obeys L^n U^n x=x and defeats rate-matched completion.

This is compatible with the shared-carrier SC1 factorization criterion (targets constant on report fibers) and dual E DB3 joint-receipt rule: chronological path and same-source terminal state jointly reconstruct the historical source, but neither does alone. Source metadata are not empirical authentication. Branch counts, observer communication, stored histories, precision and future predictability are not free. Exact proof: [chaotic observer tree CT1–CT7](../research/2026-10-12/CHAOTIC_SUCC_OBSERVER_TREE.md); tests in `tests/test_logistic_observer_tree.py`.
## Diagonal Q / adelic local-to-global completion

The canonical shared arithmetic source is the diagonal Q -> R x restricted-product Q_p, NOT a guessed common topological space or a prescribed matching probability distribution. Each rational state has exact normalized multiplicative and additive characters; source-relative SUCC translations and FUCC multiplications commute with every embedding. Ring-valued reduction mod p^k is licensed only on Z_p inputs; the Fourier permutation law for a multiplier m requires gcd(m,p^k)=1 (and prime provenance is an additional gate). Two-place E observers can combine exact rational interval and finite-p clock receipts to certify original-source claims relative to a bounded-height, prime-integral candidate class. In the absence of such a uniform bound, the rational q_n=M_n/(M_n^2+1) demonstrates real/selected-p convergence with escape to unobserved primes, while diagonal Q remains discrete in the full adele ring.

The standard factorizable Schwartz–Bruhat source Phi=exp(-pi x_inf^2) product_p 1_Zp, with suitable Haar and phase normalizations, has local Mellin factors pi^(-s/2)Gamma(s/2) and (1-p^-s)^-1. Classical theta Poisson plus Mellin and pole subtraction yields Lambda(s)=Lambda(1-s) (not RH). The real Gaussian is a declared test function; deriving a canonical arithmetic Weil-positive object from genuine source data remains entirely unverified. See [source dossier](../research/2026-10-12/DIAGONAL_ADELIC_ZETA_SOURCE.md), O333–O344.


## Dynamical observer Fourier: two different kinds of zero

Let finite quotient observers of ONE declared cyclic source receive fiber-pushforward readouts. Exact Fourier naturality transports a fine source's dual character spectrum to the coarser visible subgroup; the omitted spectrum has rational nonnegative energy and composes telescopically along legitimate finite refinement. A coarse null does not imply source zero. The receiver cannot infer true omitted energy without a source premise. Original-source linear claims are stable only relative to a separately justified claim sensitivity norm; a zero-energy or bounded-norm shortcut is refuted by explicit high-gain source predicates.

A distinct Archimedean *model-class* zero is a zero of an admissible alternative Mellin multiplier C_e(s), not necessarily of the canonical completed zeta. The positive Fourier-selfdual f_e family has the same authentic finite Euler factors, functional equation and pole residues for every e≥0. Exact quadratic arithmetic locates offcritical extra zeros for 4/5<e<1; canonical e=0 has no such multiplier zeros. An exact C(2) observation narrows the declared family, but physically authentic sourcing and uniqueness beyond positive Gaussian scale mixtures remain separate. Analytic persistence obeys local-uniform convergence and Hurwitz/Rouché, not finite-energy approximation alone.

See [DF/VZ dossier](../research/2026-10-12/DYNAMIC_FOURIER_VIRTUAL_ZERO_FRONTIER.md) and claim ledger O347–O356. This is **classical mathematics made into an explicit ObsSUCC source/proof interface**, not a new Fourier transform, a Tate thesis replacement, or a zeta/Weil positivity proof.


**Changing-source Fourier base-change:** a declared update U of the fine carrier descends to a coarse source-observer map A only when it preserves kernel(A). The induced V is uniquely defined on observation fibers, making the exact observation square commute. An invertible shear can expose a previously hidden frequency class, proving that neither unitarity nor abstract Fourier naturality makes a stale coarse model dynamically sufficient. See [DF5](../research/2026-10-12/DYNAMIC_FOURIER_VIRTUAL_ZERO_FRONTIER.md). This is finite linear algebra, not a physically authenticated instrument or RH criterion.


## Shadow-SUCC/FUCC: original-source forms, global claim and analytic divisor descent

The shadow_source_inference module represents actual empirical reports by rational functionals on one declared original source; source/basis/epoch identity is mandatory but not externally authenticated. Shadow-SUCC accumulates constraints; Shadow-FUCC checks row-span claim factorization or returns a counterexample invisible source direction, with an exact contradiction witness for inconsistent data. Legitimate proof factorizations pull back along explicit carrier maps, but the converse is false and genuine physical changes need source-original claim/effect checks.

shadow_archimedean_tests separates the normalized positive Gaussian scale-mixture cone (moment gap = scale variance and a rigorous L1 bound) from the much larger strictly positive self-Fourier Schwartz source class (any finite Mellin/point probes allow an explicit Hermite-polynomial impostor). shadow_zero_divisor extracts the common divisor of two source-factorized test integrals with coprime auxiliary multipliers, yet proves no globally bounded two-shadow analytic decoder for prime scale pair 2/3 because the log-prime phases nearly align at unbounded heights. Classical Hermite, Tate and entire-function ideal theory, not a physically verified Archimedean gamma distribution or completed Weil positivity. See [Shadow SF1-SF9](../research/2026-10-12/SHADOW_SUCC_GLOBAL_INFERENCE.md).


**Constructive analytic E-gluing (SF7a):** E may receive full analytic shadow FUNCTIONS F1,F2 and coprime test multiplier maps C1,C2 without possessing their underlying global F. If C2*F1=C1*F2 as an analytic identity, the compatible quotients F1/C1 and F2/C2 glue to a unique global F. Finite rational polynomial certificates construct that F via exact Euclidean division, returning a nonzero cross-square defect when receipts disagree. The source identity, analytic domains and whole-function observations are premises, not a consequence of finitely many samples or an automatic RH proof.


**Finite-prime spectral source/debt firewall:** SF8+ proves a fixed finite family of true-prime Gaussian self-Fourier scale-pair shadow multipliers is exactly coprime yet has a joint lower frame bound of ZERO over the full critical line. The source phases t log p mod pi are dense in a finite torus by log-prime rational independence and Kronecker; any globally bounded algebraic two/multi-shadow inverse would contradict that. An operational E observer must declare height-limited domains, adaptive test-vector families or a stronger analytic topology before asserting stable zero transport. [SF8+](../research/2026-10-12/SHADOW_SUCC_GLOBAL_INFERENCE.md).


## Meta-SUCC: checkpoint fair enumeration, source-bound proofs and policy trees

The meta-observer is a COMPUTATIONAL layer above finite evidence-bearing E towers. It maintains a fixed declared original source and basis, accepts licensed immutable source event records, and searches proof orderings and action policies while preserving the original/current carrier distinction. For fixed sound ground Horn rules it replays exact proof DAGs and verifies order-independent least closure; separate finite source-world interpretation checks expose unsound rules, rather than accepting syntactic coherence as true physical origin. Each checkpoint searches finite action words and depth-bounded adaptive AND/OR policies, cross-verified with the independent finite belief fixed-point model.

Physical counterfactual branches are not measurements: mutually exclusive first actions require distinct declared source preparation leases or lawful reset, and even a lease token cannot attest real identical initial states. Pure finite-state controllers have ultimately periodic autonomous output; indefinite fair program enumeration uses paid unbounded external tape/tower memory. Ontological claims remain invariant under observationally indistinguishable public histories, even after all network computations. Static source-fiber separation, stochastic equivalence, lower state-dimension Hankel bounds and topological compactness criteria all yield CLASS-RELATIVE truths; none independently certifies external ontology or an RH global positivity. See [the checkpoint proofs](../research/2026-10-12/CARRIER_RELATIVE_META_SUCC_AND_DOVETAIL.md) and ledger O376–O394.

**Growing-theory checkpoint condition:** for theory versions T_n and receipts E_n, the `growing_theory_checkpoints` adapter accepts additive rules/axioms on the same declared source/basis and replays original event receipts at every checkpoint. Under sound fixed semantics this models expanding proof capabilities with exact finitary closure. Basis changes and rule deletions raise typed errors; compatibility is a separate, still missing base-change proof.


## Covariant perceptual frames over a common causal carrier (2026-10-12)

**Physical layer:** use exact 2+1 Lorentz frames only when the carrier truly has a Minkowski causal metric. Different observers' coordinate simultaneity cuts disagree solely on spacelike events relative to their shared anchor, but source-recipient evidence is the DAG of actual causal receipt events. A 3/5-velocity observer's clocks and an E-base coordinate clock count distinct rates of the SAME received events; this is not a physical psychology model.

**Semantic layer:** arbitrary reversible source-frame arrows need not commute; a forgotten path is permitted only for claims invariant under the generated holonomy action. Observational covariance O' U=R O, original-source truth preservation, and target-decodability via ker(O' U)⊆ker(t) are distinct proof obligations. Destructive interventions may preserve a commuting observation square while losing the original target. Full finite-set pullback is stronger than a commuting square and licenses the tested Beck–Chevalley equation for existential source evidence.

**Observer E layer:** the decision at a checkpoint is computed from source-compatible observations along ACTUAL causal ancestry. Temporal cut conventions cannot add a receipt; fair causal transmission of a finite authentic proof support yields agreement at eventually later LOCAL checkpoints without universal simultaneity. See [CV proof dossier](../research/2026-10-12/COVARIANT_PERCEPTUAL_MOMENTUM_AND_CAUSAL_DESCENT.md). Source attestation and actual physical interferometers remain out of scope.


## Field-relative environment-fitting proof objects

**Critical typing:** a single integer or ordinal closure rank does not certify a theorem about the original carrier. Source-relative field completion tracks independent (i) observational target factorization, (ii) global source realization of all empirical reports, (iii) locally generated graph holonomy/Čech gluing, (iv) actual lawful source-changing proof transport and adaptive instrument feasibility, and (v) external source provenance. `field_relative_closure.py` verifies target fibers and exact inconsistent report cores; `field_probe_repair.py` decides minimum static repairs (NOT executable policies); `field_context_descent.py` independently checks source, target and representation squares and voltage source loops; `field_environment_audit.py` keeps the axes separate at the E base; `field_limit_countermodels.py` provides finite witnesses for mathematically PROVED omega/regularity boundary examples; `field_analytic_shadow_countermodel.py` refuses finite jets/reflection as zero-location evidence. See [dossier](../research/2026-10-12/FIELD_RELATIVE_CLOSURE_AND_OBSTRUCTION_CALCULUS.md), ledger O411–O430. Neither the restricted Yoneda nor a flat source graph identifies a physical universe or supplies completed Weil positivity.

## Source-faithful chaotic observation quotient (new CQ adapter)

**Global carrier, not virtual branches:** C=[0,r/4] is a forward-invariant post-first-image carrier for 2<r<=4. For every strict r<4 a nonempty terminal interval has one lawful inverse branch and a phantom algebraic second root. The typed arrow `source -> inverse-fiber -> epistemic averaging` requires source-version, admissibility, and time-dependent probability law; polynomial root identities alone cannot certify an original-source claim.

**Different valid report morphisms:** For r=4 under the *derived* arcsine invariant law, finite m-symbol tent reports form an exact 2^m-state stochastic Markov observation process with Q_m^m rank one. This is not an autonomous deterministic finite factor of the underlying chaotic source: every window permits two different actual successors. A dual-E report pair at separation n has exact max(m-n,0) shared symbols/maximal common information; for n>=m their original-source report support has one connected component despite identical global dynamics models. The full n-event path channel costs n bits in a fixed-width zero-error model even when the terminal m-word costs only min(m,n) bits.

**State-changing original-source transport:** A rational finite logistic prior mu_t must be pushed through f_r before forming the lawful reverse K_t(x|y). K_t U_t=id on the next supported source, but U_t K_t is only a conditional-expectation projection; K_{n-1}...K_0 yields E[g(X_0)|X_n] with correctly ordered, source-dependent kernels. Branch and terminal receipts must admit a common actual original source to conclude a source-specific historical claim. This is classical probability and finite symbolic dynamics, not harmonic Schur reduction, instrument attestation, or RH. [Proof dossier and hostile tests](../research/2026-10-12/CHAOS_QUOTIENTS_SOURCE_DEBT.md).

## Source-relative chaotic E with nontrivial deterministic factor

This adapter upgrades preceding r=4 inverse-tree averaging and stochastic Markov windows to an **actual positive-entropy source with a nonconstant orderly E factor**. Use exact algebraic alpha, p(alpha)=0 and its postcritical Markov J interval. Build interval images from the original logistic f rather than an invented abstract tree. The physical source has a fixed endpoint z, so the binary period-two phase is not an everywhere-defined continuous factor on J: specify J*=J minus the countable union of boundary preimages, then phi f = 1-phi on J*. This is **source-domain relative factorization** (SC1), not state-space equality.

The 3×3 Markov graph supports at least two distinct level types: path existence M, and **selected** probability laws P(p). The source Markov topological entropy ln(sqrt2) is distinct from the chosen symbolic metric entropy H_binary(p)/2 and the phase's zero entropy. A source-law prior ablation proves deterministic phase and stationary-phase long-range coherence remain, while micro entropy varies and a p-endpoint law becomes micro-periodic. No identification of any P(p) with actual natural acim is made.

Dual E/E'' probes preserve raw covariance (-1)^lag/4; declare common orientation and lag parity before transporting to +1/4. Both raw and transported views, source/version, and missing microscopic history are explicit. Same-source points 2/5 and 3/5 merge after one true logistic step: joint phase+later coordinate cannot distinguish their initial identity. No physical receipt authentication or ex nihilo information recovery. Exact proof and controls: [Chaotic SUCC III / MC1–MC6](../research/2026-10-12/MISIUREWICZ_PHASE_CHAOTIC_QUOTIENT.md).

## Source-grounded historical model repair: the Maxwell/Lorentz test

New additive source modules galilean_lorentz_succ, relativistic_shadow_tower, and maxwell_transverse_shadow provide an exact mathematical 1+1 historical case study. They separate old-environment validity, failed principal-symbol covariance, independent source shadow measurements, global metric construction at E, geometric/time orientation, and dynamical proof transport through the repaired Lorentz frame. They also explicitly test an alternative Galilean moving-medium *source law*: a failed model square does not identify physical ontology. See [GL1–GL12](../research/2026-10-12/HISTORICAL_GALILEO_LORENTZ_SUCC_TRANSITION.md) and ledger O459–O471. No modification to historical provenance, no claim that the Python model authenticates real historical measurements.


## Typed model capsules and compositional bridge construction

`categorical_repair_synthesis.py` constructs finite observational coalgebra quotients, shortest separating words, conditional rational two-mode memory representations and source-exact Stieltjes alias countermodels. `categorical_model_bridges.py` adds context/basis/source typed model capsules, polynomial-degree-bounded all-frequency behavioral certificates, verified parallel/feedback contexts, hierarchical interface jets, electrical/thermal diffusion analogical adapters and an absorbing continuous-time Markov interface with a common source resolvent. `scripts/categorical_model_bridge_probe.py` reproduces exact receipts. A capsule stores the proof obligations and admissible contexts so ordinary E reasoning can treat its entire internal realization as one morphism; hidden interventions or new observational menus reopen the interface and can refute a former equivalence.

The implementation is a narrow, exact *instance* of classical categorical black-boxing, not a source-free universal functor or a new physical law. Unlike an empirical origin attestation, source/epoch/basis tags are typed consistency claims; cross-domain adapters transport the **mathematical law**, never physical source identity. [Research proof and negative controls](../research/2026-10-12/CATEGORICAL_MODEL_BRIDGES_AND_REPAIR_SYNTHESIS.md) O486–O503.


## Context-relative heuristics, black-box model families and evidential type separation

The `contextual_heuristics.py` layer is a finite exact Bayesian **hypothesis selector**, not the SUCC theorem checker. Each `ModelShape` has a context, structural feature tags, a declared code length and a target label. An exact `ModelProbe` supplies full source-relative conditional outcome laws and a resource cost; a `ProbeReceipt` has source/basis/epoch/event context. Bayesian conditioning is disallowed on a zero predictive denominator, and repeated noisy sources require an explicit conditional kernel; `heuristic_joint_noise.py` independently verifies it against a finite original-source latent law. Source identity metadata is not physical authenticity.

`HeuristicTower.expected_gini_gain()` measures the expected reduction in uncertainty about the *specific target*, not necessarily the full model identity. `observational_capsules()` groups indistinguishable model candidates, and `quotient_shape_prior()` avoids artificial confidence from cloned presentations within the declared probe menu. `heuristic_shape_learning.py` learns which feature-score schemes are fruitful from separate verified historical tasks without reusing one source twice. `heuristic_bridge_discovery.py` reuses the prior positive Stieltjes rational alias and law-level RC↔heat analogies. `heuristic_evidence_martingales.py` provides source-conditional likelihood-ratio wealth and an exact finite adaptive Ville audit, not a substitute for a deductive certificate. See [HS0–HS13](../research/2026-10-12/CONTEXTUAL_HEURISTIC_SUCC_AND_BAYESIAN_REPAIR.md). The source/proof/heuristic separation is mandatory even at arbitrarily high posterior confidence; false support-exhaustiveness or data independence may defeat statistical interpretation.

## Genetic model intersection and context-specific abstraction (GF0–GF12)

The categorical research stack now has an explicit **proposal/verification split** beyond Bayesian shape priors: `relational_model_genetics` represents a model capsule as one finite typed relation with original-source, epoch, basis, and contextual ports. An independently synthesized finite value bijection aligns differently named interface vocabularies only when its declared source-table obligations hold. FinSet pullback/natural join computes the exact relational fiber product and yields new projected theorem capsules with proof ancestry. Full source identity is *not* established by identical strings, nor is any synthetic table external empirical attestation.

`evolutionary_bridge_search` runs bounded, seeded genetic mutations/crossover over typed interface permutation and active-parent genes. Its fitness never grants proof status. The cross-composition verifier checks the exact source table and full joined row set, then can extract a previously absent relation. Small finite grammars also permit an exhaustive independent optimality audit. `genetic_obstruction_holonomy` reacts to incompatible cycles by deriving a nontrivial Z2 local-system/path-groupoid connection; it does not claim the contradictory scalar global section exists. `source_coupling_bounds` proves sharp Fréchet joint probability bounds and a 2x2 hidden-state rank lower bound, preventing two model-vibe priors from inventing independent evidence. The full theorem and adversarial suite is in GF0–GF12. New code is additive and has no RH, physical, or full general theory auto-invention authority.

## Causal observational descent, probe-language growth and exact source firewalls (EODCS II)

**State-changing source square:** A causal action is an exact, versioned U:S0→S1, with total reports q0:S0→O0 and q1:S1→O1. E may construct an observable map V:O0→O1 iff every q0-fiber has constant q1∘U. This is an iff relative to the observed image; source-table coverage/epoch/basis must be explicit. A failure emits s,t with q0(s)=q0(t) and q1(U(s))≠q1(U(t)). The coarsest mathematically sufficient refinement for ONE future report is the pair q*=(q0,q1∘U), not an asserted physical sensor. A proof about the **original** source is transported separately only after checking predicate preservation under U and reportability, not from the commutation of reports alone.

**Stationary observational ladder:** Given complete finite U:S→S and q:S→O, E generates legal probe expressions q∘U^t, compares word partitions P_h, stops at their first equality P_h=P_(h+1), and verifies source transition congruence. A nonempty finite carrier stabilizes in finitely many strict refinements; this is not an analytic/physical-infinity law. The prior full source and exact probe grammar are prerequisites. An exhaustive hitting-set oracle independently checks any claimed minimum-cost nonadaptive static probe basis; evolutionary/greedy proposals have no mathematical certification privilege. Physical reset availability and source-probe materialization remain separate **μ/probe availability** constraints.

**Multi-action closure and curvature:** In a finite source with typed action alphabet A, E's executable probe syntax is a finite word w∈A* followed by the report q. Stable output-preserving action congruence means all such words agree for each paired state; no model mutation confined to A* can create a discriminator. The two-path defect U_b∘U_a(s) versus U_a∘U_b(s) can be source-level nonzero but currently report-invisible. E searches shortest further legal action words before assigning immediate, delayed, or **toolkit-dark** status. This is groupoid/operational observation language, not independent evidence for a real physical curvature tensor. User-required κ/contact, φ/tool-relative indistinguishability, σ/source adequacy, μ/probe access, provenance and independence remain separate diagnostics.

**Proof placement:** Standalone Lean 4 modules EODCS_CausalDescent.lean and EODCS_ActionClosure.lean prove exact kernel-image transport, universal repaired pairs, lawful square composition, tree-holonomy fixedpoint equivalence, abstract deck descent, all-action-word darkness, and observational/source noncommutation implications. They do NOT machine-prove finite cardinal stabilization, minimal full graph cover, empirical source authenticity or source-derived Weil positivity. Each proof's exact SHA CI run must be verified before promoting its status; Python simulation and mathematical derivation are independent but nonempirical instruments.

See [CS1–CS10](../research/2026-10-13/EODCS_CAUSAL_NERODE_PROBE_GENESIS.md), claims O572–O594, and source-conditional [probe receipt](../scripts/eodcs_causal_probe.py).

**Global finite-plateau logical contract (CS11):** the Lean4 theorem `plateau_iff_complete_future_equivalence` requires the **complete** stationary source partition implication, not a sequence of sampled agreeing finite observations. It uses induction to discharge a mathematical universal quantifier over future times; no observer has executed infinitely many steps. **Partial state coverage (CS12):** `partial_causal_audit` returns `sample_consistent` separately from `globally_certified_from_sample`, and proposes (but does not execute) an omitted source-state probe. Only full coverage of a declared complete mathematical source class enables bounded certification. Exact receipts and genetic failures are frozen in CS13 and ledger O595–O598.

## Relational source-update support and tight modal envelopes (EODCS III)

**Source type:** R:S_before→nonempty subsets(S_after), old q and new r report maps, matching source-ID/basis/chronological epochs. It is explicitly a finite **possibility relation**, never a Bayesian/stochastic kernel. A precise report-level set-valued successor V exists iff every old-q fiber is constant for K_R(s)={r(t): t in R(s)}. Failed equality has an exact same-report/different-support witness. The canonical pair report (q,K_R) is the coarsest mathematical refinement preserving old and full successor support, without implying an available sensor.

**Without exact descent:** define MAY(o)=union over K_R(s) in old fiber q^-1(o) and COMMON(o)=intersection. They satisfy COMMON⊆K_R(s)⊆MAY for every hidden candidate s, and are respectively least sound upper/greatest sound lower approximations in the powerset order. Both bounds coincide for all realized o iff exact V descends; all these general theorems are Lean-kernel checked in formal/EODCS_RelationalChoice.lean. COMMON means "possible from every hidden state", **not** "every branch produces this report". A property is guaranteed in this declared source iff MAY is contained in the property set. Sample-incomplete sources cannot promote these statements to physical global truth.

**Independence/firewall:** equal possibility supports can still carry different normalized conditional probabilities, so neither empirical Bayesian evidence nor source-independent prior is synthesized. Versioned relational composition unions intermediate supports (not weights). See [RC1–RC8](../research/2026-10-13/EODCS_RELATIONAL_MODAL_ENVELOPES.md), ledger O599–O609. This is a typed mathematical successor-representation repair with no RH/Weil inference.

## VOYAGER — actual source versus ideal inverse-limit observer (draft PR #48)

**Source/policy surface:** a fully declared deterministic source S with authorized action monoid A* and readout q has canonical context trace $\Phi(s)(w)=q(U_w(s))$. Lawful source morphisms commute with complete traces, and trace-equality is preserved by each legal action. $S/\ker\Phi$ is the behavioral quotient; a source ID, actual event history, finite access budget, full model completeness and physical measurement remain separate proof obligations.

**Mathematical completion surface:** for each finite probe family F, define X_F as the true source-image F-reports and use restriction X_G→X_F. The compatible projective limit equals the subset of all formal full observation profiles matching some actual source on every finite F; for finite discrete output it is the product-topological closure of the trace image. A completed profile may have no ORIGINAL representative if $\Phi(S)$ is not closed. Lean checks finite-source refutation/realization and a strongly negative **arbitrary finite probe list** counterexample in the original eventual-zero stream source; the general topological closure theorem remains paper mathematics. Compactness/continuity (or a genuine bounded complete finite source) are distinct **σ/source-map adequacy** gates, not innate properties of an abstract report.

**Source complexity surface:** the binary pulse at times 2^k has every finite prefix generated by a finite machine, while no fixed finite deterministic source realizes the entire sequence (ultimately periodic finite-state traces versus constructive power-two gap). Under deterministic stationary source-law assumptions, observing the zero gap from time 2^k+1 to 2^(k+1) followed by a one forces **at least 2^k distinct original states**, Lean-verified by a no-repeat temporal injection. A finite observer may certify this lower bound while never completing the global infinite report. Finite-source cardinal N bounds the *number* of refuting probes, not their lengths, costs or physical availability.

**Observational geometry:** the exact dyadic first-difference ultrametric organizes finite prefix resolution; convergence in this metric must not be upgraded to original-source realization without a closed source image. TLICA contact/toolkit/provenance/identity diagnostics remain separate. No source-derived Weil positivity or RH theorem follows merely from any of these classical limits. See [V0–V10](../research/2026-10-13/VOYAGER_OBSERVATIONAL_PROFINITE_COMPLETION.md), ledger O610–O630.

**Adaptive no-go lamp:** Every finite set of observed binary head/shift coordinates has TWO explicit consistent full streams: one finite-tail-zero and one cofinite-tail-one. Lean proves this for arbitrary target profiles and probe schedules; a deterministic finite terminating adaptive policy can only react to such a finite transcript, and therefore cannot produce a decision correct on both tail classes. The separate simulator replays one identical policy path with both sources. This is a demonstrated **probe-closure boundary**, not a statement that analytic global claims are inherently unprovable, that source history was physically measured, or that the original carrier equals its projective completion. [V11–V12](../research/2026-10-13/VOYAGER_OBSERVATIONAL_PROFINITE_COMPLETION.md), O631–O637.

## Canonical source-indexed carrier — compatibility between all SUCC mathematics

The carrier, not a hypothetical new sheaf, is the architectural base. Its mathematical original labels S are fixed through an actual observation path; only its current stage C_h and retained receipt history change. A lawful action a is the typed joint instrument \`K_a:C_h→Prob(Receipt_a×C_(h+1))\`, with an actual availability predicate. An actual history h is represented by \`J_h(s,c)\` as an unnormalized original/current **subprobability**, retaining full path evidence; original claims are certified only when homogeneous over positive original support. Marginals alone generally lose original/current correlations.

The principal diagram for a source-backed quotient \`q_h:C_h→D_h\` is:

\`\`\`text
J_h(S,C_h) ------- actual K_a with receipt z -------> J_(h a z)(S,C_(h+1))
      | id_S × q_h                                      | id_S × q_(h+1)
      v                                                 v
q_h*J_h(S,D_h) --- descended full joint Kbar_a^z --> q_(h+1)*J_(h a z)(S,D_(h+1))
\`\`\`

It commutes for EVERY S-indexed prior iff enabledness and full joint row laws are constant on q_h fibers. This is a **law of transport over the carrier**, not a claim that q is itself a physical sensor. The normalized original posterior and raw receipt probability are both preserved under every valid finite composition. A failed square produces a precise kernel/enabledness witness and a coarsest mathematical one-step repair \`q*=(q,enabled,all joint signatures)\`; repeated stationary refinement yields the coarsest stable probabilistic observer.

**Compatibility layers:** deterministic F48 history support and probability-preserving C17 (fresh-root) stochastic histories are adapted in code; support-only EODCS relational shadows, category A06 repair/coreflection and VOYAGER topology are intended compatibility layers described in prose only (not yet wired as code adapters; status UNVERIFIED), alongside the actual carrier's physical-access constraints. Each retains its own hypotheses; a support projection is never silently inverted into weights, and original-provenance bookkeeping is never deleted in the name of a smaller current state. The source manifests, Lean proof scope and WIP swarm fences are in [carrier-first dossier](../research/2026-10-13/CARRIER_INDEXED_HISTORY_THEORY.md) and [Claude integration handoff](CARRIER_MAIN_INTEGRATION_HANDOFF.md).
## Cambrian extension: representation, realization and access

The [Cambrian integration report](CAMBRIAN_CAMPAIGN_2026-10-13.md) keeps three
independent contracts explicit. A source update must descend through the
chosen observation; compatible reports must be realized by an original
source history; and the source laws, probes, resets and resources used by
the derivation must be available. None of these contracts implies the others.

`cambrian_stochastic_transport` uses the joint next-report/receipt kernel,
with exact rational laws and explicit source charts, to preserve evidence
and Bayesian posteriors across changing carriers. `cambrian_c_geometry`
handles relational gluing and source histories; its standalone Lean theorem
requires finite initial and successor menus. Cluster modules are research
adapters with declared mathematical inputs, not empirical source authenticators.
The scalar kernel interface does not claim arbitrary noncommutative quantum
factorization or physical intervention equivalence.

## The operational triangle (formal apparatus, 2026-10-29)

Operation Main XV installs the **operational triangle** as SUCC's typed formal interface for
observational knowledge: a finite-path/source-update kernel `K`, a superposed endpoint field that
retains mass **and** the source posterior, and explicit observation/selection maps `O` (harmonic,
Gamma, logarithmic, geometric, signed-character, literal-carry). Path superposition commutes with
linear observers; normalization, logarithms, parity/primitive projection, posterior resetting, and
literal integer carries each carry a **separately accounted defect** — memory is not curvature.
The author's original Harmonic / Golden-ratio / Euler–Mascheroni triangle and Oily–Macaroni
(`Omega_OM = phi^{-1} - gamma`) are preserved as the rank-two (`r=2, theta=1`) specialization,
with their author provenance intact. This is a formal apparatus, **not** a universal physical law
or a proof of π normality / RH, both of which remain OPEN. Full interface:
[`OPERATIONAL_TRIANGLE.md`](OPERATIONAL_TRIANGLE.md); frontier dossiers in
`research/2026-10-29/operational_triangle_frontier/`.

## Main XXXI pointer

Main XXXI adds no code and changes no implementation layer above; the donors (#928/#929/#930) and the integration research packet are additive under `research/`, and the `formal/` Lean tree is byte-identical to Main XXX. The required validation (provenance, the full unittest suite, the observer-foundations and ordinal probes) is unchanged and is recorded in the [Main XXXI validation receipts](integration/main_xxxi/VALIDATION.md). Donor statuses are read through the [Main XXXI claim audit](integration/main_xxxi/CLAIM_AUDIT.md).

## Main XXXII pointer

Main XXXII, *Bibliotheca Alexandrina*, adds no code and changes no implementation layer above. It is an accession wave: 79 open draft donor PRs — wave 1 #933–#973 (41 PRs, 59 packets) and wave 2 #976–#1013 (38 PRs, 45 packets) — are merged onto Main XXXI with every donor file preserved byte for byte; `comm` loss on the registries (`docs/principia/SOURCES.tsv`, `PACKETS.md`, `SOURCE_INDEX.jsonl`) is 0. Every required gate (provenance, the full unittest suite, the observer-foundations and ordinal probes, math-memory graph, registry check, catalog check) is rc=0 on the delivered tree; full-suite result is recorded in [`integration/main_xxxii/validation/`](integration/main_xxxii/validation/) and the wave-2 extension is in [`integration/main_xxxii/WAVE_2_EXTENSION.md`](integration/main_xxxii/WAVE_2_EXTENSION.md). Donor statuses are read through the [Main XXXII claim audit](integration/main_xxxii/CLAIM_AUDIT.md) (authoritative for wave 1) and the [wave-2 extension](integration/main_xxxii/WAVE_2_EXTENSION.md) (which records three audit rounds covering 45/45 wave-2 packets; the full per-packet deep audit is [`investigators/wave2/deep_audit.{json,md}`](integration/main_xxxii/investigators/wave2/)). Across 349 extracted claims from wave 2, no packet labels a proof of universal Collatz, π base-16 normality or the Riemann hypothesis; no construction uses a nontrivial Riemann zero position; every `PROVED`-labelled claim carries a proof pointer; every packet has an honest boundary section. No status is promoted. `RH_PROVED` stays NO. The B14 discoverability restructure specified in [`integration/main_xxxii/MAIN_ARCHITECTURE.md`](integration/main_xxxii/MAIN_ARCHITECTURE.md) is split into two phases: this commit executes **Phase 1 — additive seed** ([`scripts/math_guard.py`](../scripts/math_guard.py) vendored from SMPTeX, [`docs/frontiers/`](frontiers/) and [`docs/status/`](status/) seed directories with `STATUS.json` schema and the five flagship headlines filled in by the current wave) — no file is moved, no existing link breaks; Phase 2 (mass archive moves, status generator, lint gate, RH vocabulary rollout) is deferred to a separate authorization.
