# Exporting genuine ObsSUCC results to RH repositories

## External RH status (checked 2026-12-14)

This section follows the [Main XXX claim audit](integration/main_xxx/CLAIM_AUDIT.md#external-rh-status) exactly and agrees with the UNITATIS status note in [`principia_unitatis_cucc` UZ](../research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md). It changes no SUCC claim and none of the handoff criteria below.

**What is externally reported.** On 2026-11-20 Levent Alpöge released a Lean formalization proving Mathlib's `RiemannHypothesis` and GRH for Dirichlet L-functions. Main XXX checked the primary sources on 2026-12-14.

- The repository [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) states five theorems in `src/Statements.lean`. Its `RiemannZetaZerosOnLine` says that every zero $s\ne1$ of `riemannZeta` that is not a trivial zero $-2(n+1)$ has real part $1/2$.
- Its Comparator setup checks the statements against a separate challenge file. It restricts axioms to `propext`, `Quot.sound` and `Classical.choice`, and it requires acceptance by both the Lean kernel and nanoda. The repository's main-branch workflow run at e25557aaf9 completed successfully.
- The [joint statement of the Lean FRO and the Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) of 2026-11-21 reads: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct".
- No refereed human-readable account had been published by 2026-12-14.

**External status.** RH has a publicly checkable machine-verified proof. The Lean FRO and the Mathlib Initiative certify it, its Comparator check is public and its CI passes. It has not yet been refereed in human form.

**What SUCC has not done.**

- **No replay.** Main XXX did not replay the Lean proof, the Comparator check or the CI run. The UNITATIS ledger's "external RH verification record" is read as an external report of a third-party machine check, not replayed here.
- **No contribution.** No SUCC result proves RH or contributes to the external proof. UNITATIS records the same: "Independent RH proof by SUCC in this packet — no."
- **No SUCC-derived Weil positivity.** Positivity of the full original completed Weil form from SUCC source inequalities is still missing and stays OPEN.

**How SUCC labels are read.**

- **`RH_PROVED` stays NO.** Every `RH_PROVED` field in this repository means "proved by this SUCC artifact". It correctly remains `NO`/`False`. Outbound handoffs keep the explicit line "RH PROVED: no" (item 2 below).
- **Historical "RH OPEN" lines are SUCC-route status.** Older "RH OPEN" lines, including those in dated dossiers and in the Main XXIX boundary below, describe the open status of the SUCC route at their time. They are not current external judgments. Do not mass-relabel them. The SUCC-internal programs (source-faithful Weil band, passive-response criterion, Cayley hierarchy) remain unproved routes. Their RH-equivalent criteria are criteria, not progress.
- **Off-line-zero branches are conditional mathematics.** Results conditional on an off-line zero now have hypotheses that are externally reported false, if the formal proof stands. They are retained as conditional mathematics, not deleted. Examples are the ND-02 energy reservoir in [NORMALIZATION_DEBT_HORIZON.md](../research/2026-12-12/principia_quadraturae/NORMALIZATION_DEBT_HORIZON.md), HM-06/07 in [HAAR_COVARIANT_MATTER.md](../research/2026-12-12/principia_quadraturae/HAAR_COVARIANT_MATTER.md) and the BR results in [BACKREACTION_BRIDGE.md](../research/2026-12-12/principia_quadraturae/BACKREACTION_BRIDGE.md).
- **Completed Weil positivity is never inferred from an auxiliary Green form.** A positive inverse Green operator, a positive auxiliary kernel or a positive projected norm is a different object from the signed completed Weil form. UZ-1 records why: the compensating differential filter inverts to convolution with $e^{-\lvert x\rvert/2}$. Inverting it on arbitrary compact data creates exponential tails and may leave the test class. So the positive inverse cannot replace the signed form.

**UNITATIS UZ-1–2 (DISCLOSED).** [BBP_AND_WEIL.md §L](../research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md) uses conductor one, actual prime powers and the classical completion, with no zero locations.

- UZ-1 is a pole-free local measurement. A compensated polarized reading at $a=\log n$ returns $-\Lambda(n)n^{-1/2}$ up to a positive archimedean remainder of order $\delta^5$. A fake weight $w$ at six changes the reading by exactly $-w/\sqrt6$.
- UZ-2 gives matched Euler and non-Euler completions in a varying-conductor family. Their initial jets coalesce, while the local contact separation is exactly $-\log N$. This refutes uniform stable reconstruction from initial jets across that family. It does not refute exact identifiability from the infinite source.

UZ is a local instrument with controls. It is not a positivity proof.

## Main XXIX boundary

Use [CUCC](CUCC.md) to compare two reports on the *same* genuine prime-power and Archimedean history. In particular, record conductor, phase, orientation, clock, tested domain and source versions before taking a kernel or discarding a mode. Prove equality of the resulting signed quadratic form with the completed Weil form on the required class, including every boundary term, and prove the needed sign there. Both the proposed identification from the observer geometry and the general positivity result remain **OPEN**. The positive norm of a projected state, an inverse Hamiltonian and a compatibility graph can all survive replacement of the prime alphabet by a counterfeit. Re-run the controls below before making a transfer.

Observational SUCC is a **source of independent mathematics**, not a satellite repo whose purpose is to solve RH. This protocol preserves that independence while allowing mathematically useful discoveries to travel to [femboy2112/FuckingRH](https://github.com/femboy2112/FuckingRH) and any other RH research repositories.

## When an RH handoff is justified

Prepare an outbound handoff only when a concrete lemma, construction, certificate, negative control or quantified obstruction makes a real difference to a specified RH proof obligation. An analogy, generic Hilbert positivity, a source-blind numerical fit, and a proof-equivalent reformulation are not automatically proof progress.

The handoff must state:

1. **A precise theorem or experimental statement**: objects, domains, parameters, hypotheses, quantifiers and sign/continuity conditions.
2. **Research status**: CLASSICAL / PROVED LOCAL / TESTED MODEL / HYPOTHESIS / UNVERIFIED / REFUTED, and a separate explicit line “RH PROVED: no” unless it truly is proved.
3. **Origin and authorship**: exact originating SUCC commit SHA, source paths and mathematical primary references.
4. **Construction method**: distinguish real Euler, fake source, proper conductor/Gamma, half-density, prime phase and all analytic boundary terms. **Do not read nontrivial zero locations during construction**.
5. **What changes**: whether the result is a new lemma, a necessary condition, a no-go, a certified finite evaluator or just a useful coordinate.
6. **Controls**: fake composite at 6, changed prime weight and log phase, wrong half-density, matched Euler/Hecke and non-Euler Davenport–Heilbronn when relevant, and a sufficient uncertainty/error specification.
7. **Reproduction**: zero-independent code, exact or rigorous interval certificates, independent numerical calibration and a reproducible CI link.
8. **Missing theorem**: what remains before a valid global Weil-positive conclusion would follow; no circular sign assumptions.

## Approval and versioning

Write the self-contained handoff in handoffs/rh/NNNN-title.md on a research branch. Link it from handoffs/rh/README.md and the claim ledger. A native SUCC PR should validate it. After review, open a **separate** issue or PR in the RH repo (or explicitly send the handoff) instead of silently pushing into an unrelated RH branch. The RH maintainer decides integration. If an RH branch uses the result, add a cross-link and exact source version here.

Do not merge RH’s unfinished experimental branches into the core ObsSUCC public API. Do not claim the new repository inherits RH’s theorem authority merely by having imported its laboratory code.

## Current first handoff

The first candidate is the rigorous **finite prime-side Suzuki interval** from source_prime_certificates.py: authentic Dirichlet-log prime wavefront, exact rational log/sqrt error enclosures and a strictly negative fake-six source delta. This is a **valid finite arithmetic source instrument**. It is **not** a completed Gamma/pole/Weil kernel and not an RH proof.

Read [the initial handoff](../handoffs/rh/2026-10-10-prime-source-certification.md) or use [the handoff template](../handoffs/rh/TEMPLATE.md).

## Main XXXI — positive reachability and the Yoneda pinbed

Main XXXI adds [NUMMI](../research/2026-12-14/principia_perventionis/THEOREMS.md) (#928, PV/PA/NM/MM/CH/FP). PV gives the positive Báez-Duarte / Nyman–Beurling reachability form with rigorous outward-integer enclosures of the finite distances (e.g. `N=200`: `0.00892072538346996 <= d_N^2 <= ...97`); PA shows the finite prime-deficit form is a compatible Yoneda section whose global positivity is EQUIVALENT to RH (Bombieri Thm 2), a cofinal **test**, not a solution. The off-line-zero witness is necessity-only; no completed Weil positivity is inferred from a positive auxiliary form, and no nontrivial zero positions are used as construction inputs. SUCC `RH_PROVED` stays **NO**, independent of the external November 2026 Lean claim (unrefereed, not replayed here). The signed source-complete first-prime cancellation is the open obligation. See the [Main XXXI frontier](integration/main_xxxi/FRONTIER.md#c-riemann-hypothesis-and-completed-zeta-928-pvpanmmmchfp).
