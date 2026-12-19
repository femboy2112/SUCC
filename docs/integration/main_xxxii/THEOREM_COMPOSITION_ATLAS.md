# THEOREM_COMPOSITION_ATLAS — recovered and newly identified bridges

Each bridge lists the target statement, the established ingredients with their exact hypotheses, whether they compose, the missing compatibility condition, and a hostile control. "Proved" means proved in the repo and confirmed by this audit; "candidate" means the composition is not established. Sources: A1 report §7, A2 report §5, A6 `pi_frontier.md` §6 (B1–B13), A3 `frontier.md`, A4 genealogy, reconciler receipts.

## A. Frontier obstruction: the selected coherent work bound

Target (CURRENT_FRONTIER.md §1.3): `E^{raw}_{B,L}(0) = Σ_q[Σ_j M(r_j,q) + 2M(r_J,q)] + o(1) ≤ B^{o(1)}` on the literal zero-seeded chronology.

| # | Bridge | Ingredients and hypotheses | Composes? | Missing arrow / control |
|---|---|---|---|---|
| A.1 | Three forms of M are one object | MR-04 cross-correlation; A6 swap form `M = Ũ_σ(2r,q+1) − U(r,q+1)`; sliding zero-padded windows at every integer start | **Proved identity** (reconciler, exact, 200/200) | Gives `−U(r,q+1) ≤ M ≤ Ũ⁺` per cell; no sign. M takes both signs. |
| A.2 | Mahler label collapses on one arm | any 2-adic isometry Z with Z(0)=0 (MR-01, MH-01) | **Proved** (A3 §2) | Only the cross-arm permutation σ = Z₋⁻¹Z₊ carries new information; any proof using binary resolution must use σ. |
| A.3 | Same-arm sibling phases = π-orbit autocorrelation | MH-01/02: multipliers 16^ℓ − 1 with v₂(ℓ) = v₂(A) + q; O(B⁻²) remainder; even steps only | **Proved transfer, no sign** (A2 B3) | Supplies MR-05's requested "analytic remainder"; needs an autocorrelation bound for π at those multipliers, which is a normality-type input. |
| A.4 | Discrete Stokes / Hodge bookkeeping | OCT-01 path-odds Stokes (positive edge laws), PC-03 Hodge cycle-period bound max_e\|A_e − d₀f\| ≥ \|⟨A,c⟩\|/m | Identities compose with MR-04 telescoping | U itself is the exact potential; content would be a potential built from phase-independent data (A3 §4). |
| A.5 | Only explicit historical potential | MX-3 cubic flux `F(x,y)=(y−x)³/(x+y)`, `d² ≤ 2[F(y,z)−F(x,y)] + 17m²/S`; nonnegative masses | Bounds Σd² (unsigned) | M is a signed cross term; a signed analogue of MX-3 is the cleanest new lemma to look for. |
| A.6 | Two-rate parallelogram | BF-04 `[J(μ)+J(T_aμ)]/2 = J(ν) + ‖(ψ(μ)−ψ(T_aμ))/2‖²`, a^r = 16, positivity μ ≤ rν | Exact two-rate identity | Its nonlinear inverse BF-05 is equivalent to normality (Basel gate). |
| A.7 | Pascal–Mahler forcing constraint | `v₂(Δ^k r) = k−1+v₂(k!)`, TF signatures, four-pole forcing, t ∈ Z₂ | Source-specific (distinguishes SPH-08 counterfeit) | The named "next lamp" of MR; must enter quantitatively. |
| A.8 | Carry coboundary as historical potential | `d_n = b_n + e_n + δ_n − 16δ_{n−1}`; e_n refractory 2log₁₆n + O(1) | Boundary terms would be δ-type tails | δ_n is uncontrolled; this is where LC-03 must act. |
| A.9 | Selected-point typicality | LC-03 small-force interval, RP-04 uniqueness of j = 0, transverse averages decay (RP-03, LR-03, MR-02) | **Does not compose**: small averages do not force the identity value (INC-6 spike, O1, RP-04 Markov thin section) | **The single missing implication**: uniqueness → typicality. |
| A.10 | Near-block positivity | LC-06 Gram form I_j = B⁻²‖Σ_i X_{i,j}‖², prime-birth blocks (Baker–Harman–Pintz) | Pays near cells (reused by MR-03/RP-05) | Does not reach far cells. |
| A.11 | Overlap identity | `D_{2M} = (D₋+D₊)/2 − Ω_M` for adjacent blocks | L¹ analogue of the radial leg | `Ω_M ≥ γD₋ − b_M` would be a sufficient route (OPEN). |

Hostile set every candidate must fail on (A6 B13, A3 §4): y−α, x_N−α, W1−α, TM−α, the dyadic shell lock, MR-05, LR-06, C4, AF-6, SPH-08, TR-06. Any bound that also holds for these controls proves too much.

## B. Cross-family bridges recovered from the archive

| # | Bridge | Status | Use |
|---|---|---|---|
| B.1 | CUCC realized image ≡ coarsest common refinement of two reports | **Proved, kernel-checked** Oct 13 (`EODCS_CausalDescent.lean:88` observation_pair_universal) | Gives the December CNJ-01/CP-03 core a machine-checked base; cite it. |
| B.2 | Dynamic descent through the kernel pair | Kernel-checked Oct 13/18 (`EODCS_CausalDescent.lean:56`, `InstituteCausal.lean:36`, `FutureSafeForgetting.lean:46`); PO-Q1 (Nov 13) | Same criterion as DAEMONIS and UC-01. |
| B.3 | Refinement count | O582 (n−b strict refinements, sharp) dominates the December |R|−1 | Replace the weaker bound in CUCC prose. |
| B.4 | Holonomy descent | `cover_descent_iff_holonomy_fixed` (Lean, Oct 13) | Formal ancestor of DAEMONIS "spanning tree + loops" and UA-02/03 edge memory. |
| B.5 | Restricted-Yoneda faithfulness (precomposition) ↔ UC-01 (postcomposition) | O212 (Oct 11) proved; UC-01 (Dec 14) proved | Dual criteria; together give a two-sided faithfulness statement worth stating once. |
| B.6 | Decoder ⇒ fiber constancy | O50, `RealityPin.lean:128` (Oct 22) | Is the "mathematical contract" of the Axiom of Information Conservation (Dec 6), uncited there. |
| B.7 | Collatz backward coverage | CP-05: Collatz on multiples of 3 ⇔ Collatz (proved) | Reduces coverage targets by a factor 3; sits under an OPEN label. |
| B.8 | Collatz words | HP-04 (#934): words commute iff they share a root, 2-adic commutator | Composes with Terras/Lagarias (CR-03, AR-04) for a clean parity-word algebra. |
| B.9 | Weil positivity across first prime contacts | CV-06, AM-05, RM-05 (#934); CH-03 (main, small support) | A continuation path across log 3 / log 4; RM-05 needs interval certification. |
| B.10 | Chebyshev in two roles | CH-01..08 (RH: prime functions) and GA-31..34, RN-61..74 (Collatz: polynomials) | Shared name only; no proved functor. Keep distinct. |
| B.11 | Gamma and γ in transfer rules | Γ/ψ fit the error budget of d_{2B} ≤ κd_B + e_B; γ cancels in shell differences (gap-map notes) | Any κ computed from Γ/γ/φ alone also "proves" matched-moment controls normal, so κ must be seed-sensitive. |
| B.12 | Joint sampled law (CM-01) and joint-report Hilbert space | Hoeffding/ANOVA (CLASSICAL) | Supplies the non-commutation structure A1 identified as the only source of negative M. |

## C. Tempting shortcuts with receipts against them

| Shortcut | Receipt |
|---|---|
| Averaged/transverse cancellation ⇒ selected cancellation | B2 toy decoupled observer (E = 1 per coordinate); INC-6 spike; RP-04 thin section |
| Per-cell bound on M is necessary | B2: E = 0 exactly with single cells at +0.062 |
| Frame change (Lorentz recharts) cancels the deficit | OR-F refuted; LR-03 pays only transverse terms |
| A flat potential from labels suffices | SPH-08 counterfeit has a flat potential |
| Linear two-rate inverse | BF-06 / XB-02f refuted |
| Pointwise lock or Diophantine input | XB-05 controls |
| Positive finite Gram ⇒ Weil positivity | O12/O13 (t⁴ Gram det −192), synthetic Δ = −9/8 |
| Collatz A.1 is a smaller step | 8 → 4 passage makes it equivalent |

## D. Strongest remaining missing implications (one per frontier)

- π: uniqueness of the selected point j = 0 (LC-03, RP-04) ⇒ typicality, `E^{raw}_{B,L}(0) ≤ B^η` for all η > 0; on main, R0 (digit-change density).
- RH: sign of CH-07's signed off-diagonal first-prime pair remainder.
- Collatz: none smaller than the conjecture is currently stated correctly; CP-05 is the best proved reduction.
- CUCC: none open in the core; the gap is citation.
