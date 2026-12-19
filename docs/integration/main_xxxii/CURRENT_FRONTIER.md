# CURRENT_FRONTIER — the strongest defensible frontier, reconstructed from the whole archive

Snapshot: main `58fc90ef` plus the 41 open PRs #933–#973 (tip `c5085e61`). Sources: investigators A3 (`work/A3/frontier.md`), A6 (`work/A6/pi_frontier.md`), A5 (`work/A5/rh_frontier.md`), A7 (`work/A7/collatz_frontier.md`, `ehhs_frontier.md`), B2 (`work/B2/verification.md`), and the reconciler receipts in `reconcile/`. Status words follow `SCHEMA.md`. Nothing here promotes a status; where this audit is stricter than a donor label, the reason is given.

One-line summary: **all four flagship problems (π base-16 normality, RH on the SUCC route, Collatz, physical EHHS readings) remain OPEN. The newest work (#959–#973) has reduced its own goal to one inequality, stated three times; that inequality is a sufficient condition for a consequence of normality, not a step on the proved normality spine.**

---

## 1. π / BBP normality

### 1.1 Proved, and load-bearing

| Result | Where | Audit |
|---|---|---|
| BBP zero-seeded clock `U_0=0, U_N=16U_{N−1}+r(N)`, `r(N)=4/(8N−7)−2/(8N−4)−1/(8N−3)−1/(8N−2)`; 2-adic extension `F`, `F(0)=0`, isometry of Z₂ | main DSI-1..4, BC-0 (`research/2026-11-15/bbp_circle_2adic_defect/THEOREMS.md:115-162`, 5e4828df) | ORIGINAL_PROVED; re-derived uncited as OC-01 (#960) and VC-01 (#963) |
| TARGET PS ⇔ base-16 normality of π | `docs/principia/PROOF_SPINE.md:96-98` | CONFIRMED both directions by B2 and A6; it is a positive-kernel restatement of Weyl's criterion (NEW_COMBINATION of classical facts). The spine's "conditional paper theorem" label refers to the spine resting on TARGET PS; the equivalence itself is proved. |
| P/Q carry reconstruction LC-01..04, small-force interval LC-03 (`0<r_P(n)<1/g_n`) | `research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md` | ORIGINAL_PROVED (B2 confirmed; gcd identities checked to n≤150) |
| MH-01 all-order even-step 2-adic valuation and the lag isometry | `research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md:5-46` | ORIGINAL_PROVED. A general restricted-power-series proof is on main. The reconciler checked its coefficient lemma exactly (`reconcile/mh01_coefficients_check.py`, i<60). B2 could only test finite cases and marked it COMPUTATIONAL_OBSERVATION; settled in DUET_RECONCILIATION.md §2.3. |
| SP1–SP3 selected-pair estimate with sharp constant 12−16 log 2 | `docs/principia/SELECTED_PAIR_ESTIMATE.md` | ORIGINAL_PROVED; saves only order B⁻²; the locked seed attains it |
| RP-01 Riesz amplification: persistent \|F_v\|≥ε forces `E_{B,L} ≥ B^{ε²/(16 log R)−o(1)}` | #971 `principia_rigiditatis_riesz_pascalis` | CONFIRMED by A3 and B2 line by line (lower-bound engine of every later gate) |
| Exact cross-resolution identities: martingale energy, HB-05, TA-2/3, LC-06, MX-1/3, BF-04 | main | ORIGINAL_PROVED, rechecked exactly by A6 |
| Main XXX boundary theorems XB-01..05 | main | Limits of method, not estimates |

### 1.2 The off-main frontier (#959–#973), exactly

Objects (A3 §1–2, MR-03/04 of #973):

```
C_{a,r,q,γ,β} = Σ_{i: a ≤ b(i) < a+r} Σ_{α: β_{i,α} ≡ β mod 2^q} s_α e(ω_{i,α})          (s_+=+1, s_−=−1)
U(r,q)        = (r B²)^{-1} Σ_{a∈Z} Σ_{γ∈Γ_L} Σ_{β mod 2^q} |C_{a,r,q,γ,β}|²                 (zero-padded windows)
M(r,q)        = U(2r,q) − U(r,q) − U(2r,q+1) + U(r,q+1)
E_{B,L}       = Σ_{q<q*} [ Σ_{j<J} M(r_j,q) + 2 M(r_J,q) ] + O(B^{δ−11/40} + B^{δ−1})            (MR-04, exact; verified)
```

Here b(i) is the prime-birth block of the source index, Γ_L the signed Riesz bank (|Γ_L| = 5^{L−1} ≤ B^δ), and the label β is the Mahler binary label of MR-01. The letter U is reused: this U(r,q) is unrelated to the BBP clock U_N.

Three equal descriptions of M (verified exactly by the reconciler on 200 random configurations, `reconcile/m_identity_check.py`):
1. sibling-cell cross-correlation across adjacent radial windows (A3, the MR-04 formula);
2. `M(r,q) = Ũ_σ(2r,q+1) − U(r,q+1)`, where Ũ_σ swaps the later half's bit-q label (A6), so `−U(r,q+1) ≤ M ≤ Ũ⁺`;
3. M takes both signs (63 of 200 exact toy cases negative; A3 found 24 of 56 real cells negative). A1's commuting-projection form, which would force M ≥ 0, does not apply because the windows slide.

Proved about M and the bank:
- **Exact identities**: MR-04 telescoping, terminal readout `2U(2r,0)−U(r,0)=E_{B,L}` for r ≥ D_B, RP-02, RP-05, LR-04/05, C1/C2.
- **Averaged and transverse cancellation** (every bound is a mean over an auxiliary direction, never the literal point): RP-03 (prime directions, O(B^{δ−1/2})), LR-03 (angular recharts), MR-02 (joint binary × prime reference), MANG/INC Galois-cell averages (#966–#967).
- **Literal (selected) sub-sums**: RP-05 near-block pairs O(B^{δ−11/40}); MR-03 deep binary levels O(B^{δ−1}); #968 fine-scale anti-contact.
- **Structure**: on a single arm the Mahler label's fibres at depth q are just i mod 2^q (any 2-adic isometry with Z(0)=0). The only new information from "arbitrarily high order" Mahler clocks is the cross-arm permutation σ = Z₋⁻¹∘Z₊ mod 2^q.
- **Scale**: the Riesz horizon needs B ≳ 10^{29} (word (1,1)) or B ≳ 10^{154} (word (3,2)). Every finite receipt tests identities, never the inequality.

### 1.3 The one open statement (selected coherent work bound)

> For each fixed legal Collatz word h (ℓ ≥ 2), each fixed v ≠ 0 and Riesz spacing k with 4kC > h, along expanding native active-window cohorts of the literal zero-seeded chronology:
> `E^{raw}_{B,L}(0) = Σ_{q<q*}[Σ_{j<J} M(r_j,q) + 2M(r_J,q)] + o(1) ≤ B^{o(1)}`.

- RP-05 (S^far), LR-05 (coherent radial deficit) and MR-04 (mixed flux) are **the same inequality**, each differing by already-bounded terms (A3, B2 independently). LR and MR are exact rewritings, not narrowings.
- What it would give: F_v → 0 for each fixed word and v (relative fixed-harmonic decay). What it would not give: π normality (the repo says so).
- **It is not on the proved spine.** TARGET PS is equivalent to normality; the bank bound is a sufficient condition for a *consequence* of normality, and involves joint two-progression frequencies up to about √B. No implication between the bank bound and normality is shown in either direction (A3, B2).

**Single most precise missing implication** (A3 §6, agreed by B2 and A6):
> From the literal P/Q integer carries c_n, k_n (LC-04) and the small-force interval (LC-03), which make j = 0 the unique admissible point in every transverse prime direction (RP-04), derive `E^{raw}_{B,L}(0) ≤ B^η` for every η > 0. In words: **turn uniqueness of the selected point (proved) into typicality of the selected point (open).**

### 1.4 The Stokes–CUCC request, audited

LR-05 and MR-04 ask for a potential V with `M(r,q) ≤ ∂_r∂_q V + B^{o(1)}` per cell and boundary values ≤ B^{o(1)}. U(r,q) is already an exact potential for M, and the discrete Stokes identity is just the MR-04 telescoping, whose boundary contains E_{B,L} itself. So "a potential exists" is equivalent to the bound and adds nothing. All content lies in requiring V to be **built from phase-independent arithmetic data** (LC-04 carries, Mahler/TF numerators, the small-force interval). The hostile controls fix what V must be sensitive to:
- MR-05 (same labels, decoupled phases, E = 4|Γ|): V must see the actual phases.
- LR-06 (common period-4 orbit on genuine edges): V must use π's non-periodic passport.
- C4 and AF-6 (finite rational force edits preserving any prefix and local marks): no finite-prefix or post-cut data suffices; LC-03 excludes those edits only quantitatively.
- SPH-08 (counterfeit with a flat potential, A6): the potential must use the four-pole forcing (its 2-adic valuations) and the carry coboundary δ_n.
- B2 toy models: averaged cancellation does not give selected cancellation (decoupled observer has E = 1 per coordinate), and a per-cell bound is not necessary (E = 0 exactly with single cells at +0.062).

Best-supported historical ingredients for such a V (A6 bridges B1–B13, A2 bridges B1–B6): MX-3 cubic flux `F(x,y)=(y−x)³/(x+y)` (only explicit historical potential; unsigned); BF-04 two-rate parallelogram; Pascal–Mahler `v₂(Δ^k r) = k−1+v₂(k!)`; carry coboundary `d_n = b_n+e_n+δ_n−16δ_{n−1}`; OCT-01 / PC-03 discrete Stokes and Hodge cycle bounds; MH-01/02 (turns same-arm sibling phases into the π orbit's autocorrelation at multipliers 16^ℓ−1 with an O(B⁻²) remainder, but gives no sign). None is proved to bound M. See THEOREM_COMPOSITION_ATLAS.md.

### 1.5 Smaller open rungs on main

R0 (binary digit changes of π have positive lower shell density), then (CH), then R1, then TARGET PS. Every route on main points to a digit-change **density** input as the minimal missing piece (A6). The 2026-12-15 gap map in this channel reached the same ordering.

---

## 2. Riemann Hypothesis (SUCC route)

- **No SUCC document claims RH proved; no construction uses nontrivial zero positions** (two calibration-only files read zeros; AGENTS.md rule 7 holds). `RH_PROVED: NO` is never contradicted (A5).
- **Strongest unconditional results**: CH-03, `Q(g,g) > ½‖g‖²` for supports within ±1/4096 (the known small-support regime); WB4-12, Q > 0.020699‖f‖² on the first window a = ½ once 4 moments vanish; PV-06 certified Báez-Duarte distances to N = 200. Off-main, CV-06 / AM-05 / RM-05 (#934) give computer-assisted Weil positivity across the first prime contacts (lengths ≈0.38, 1.11, 1.39); RM-05's 1e-14 margin is at float noise and needs interval re-certification (A1).
- **RH-equivalent criteria, not progress**: PA-04/05 (`Δ_m = c − b*K_m⁺b ≥ 0` **plus the range condition b_m ∈ ran K_m**, B2's correction), CH-05..07, PV-03, ND-02, FSW-03, MM-09, NM-08.
- **Refuted with receipts**: positivity shortcuts (synthetic pair, eigenvalue −½, Δ = −9/8; NM-07 artificial conductor), PV-11, PV-02, sparse dyadic sampling, UZ-2.
- **Smallest open steps**: (1) bound CH-07's signed off-diagonal first-prime pair remainder; (2) decide the 4×4 S₄ sign at a = ½ (CFS-04, certified ambiguous); (3) a source-side reason for Δ_m ≥ 0 along the PA-05 chain; (4) a genuine primitive non-Euler comparator (missing across the family).
- **External record**: main records an external machine-checked Lean proof of RH (RH_HANDOFF, ROADMAP:30, CLAIM_LEDGER:108). Not replayed by SUCC or this audit; wording across files is inconsistent ("certified", "claim", "verified", "corroborated"). README and FOUNDATIONS still say plain "OPEN" (fixed by batch B7 to "OPEN on the SUCC route").

## 3. Collatz

- **Strongest unconditional results are local obstructions**: join-depth bound s ≥ r+h+5 (sharp; ≥ r+h+6 for h ≥ 3) with no uniform pair of budgets certifying the lane (replay exact: 16,668 prefixes, 88 hits); first-hit wavefront certificate; exact denominator/rotation tests on parity words; RN-70/71 shadow transport and source-below gate; OR-01's sharp 5/6 contraction; OR-06 cycle-minimum interval (A7).
- **CP-05 backward-coverage lemma** ("Collatz for multiples of 3 ⇔ Collatz") is fully proved (rechecked to 200,000) but sits inside a row labelled OPEN (A4).
- **A.1 is equivalent to Collatz, both directions, and trivially so**: every orbit from n > 2 passes 8 → 4, so the exact-capture clause (or the SX gate at u = 8) already encodes the conjecture (A7, B2). The Main XXXI "primary moonshot" is therefore a restatement, not a smaller step.
- **SX-02's 89.22 / 2.21 / 8.57 % split** counts events after the orbit has already dropped below n (`exact_gate_probe.py:101-131`), so it does not measure the "growth wall" (A7).
- Off-main: CR-03, AR-04 rediscover Terras/Lagarias parity-vector results; HP-04 (#934) proves Collatz words commute iff they share a root, with a 2-adic commutator.

## 4. EHHS and physical readings

- Every nonzero physical conclusion driven by the Collatz source is vacuous unless some Collatz orbit diverges; a nontrivial cycle would not activate them either (A7).
- What survives regardless: scattering and all-pass theorems, the flywheel verdict, transport and clock-reach bounds, hidden-sector sum rules, an Einstein static universe solution (rederived), Galileo–Lorentz 1+1 results (wave defect −42/25 at v = 3/5 rechecked).
- "Lorentz boost" (LR-01) is the tautological tangent–cotangent pairing of diag(16^A, 16^C); "Einstein closure", "Maxwell backreaction", "photoemission", "atoms/isotopes/binding" (#956–#961) are interpretations; DY-06 (#957) is CONDITIONAL because every arithmetic-to-geometry coupling in it is a declared choice. The repo keeps ER=EPR, gravity-carrier and "perceptual Lorentz" readings as interpretation (AGENTS rule 3 respected).
- Open gaps: UL-05 per-mode transfer unwritten; FW-07 unstated hypothesis; NS-03 audited once; nonlinear remainders uncontrolled.

## 5. Foundations (CUCC)

The CUCC core of Dec 11–14 (CNJ-01, CP-03, DAEMONIS, UC-01) is a **rediscovery** of results kernel-checked in Lean on Oct 13–22 (`formal/EODCS_CausalDescent.lean:56,88,153`, `EODCS_NerodePlateau.lean:84`, `InstituteCausal.lean:36`, `FutureSafeForgetting.lean:46`, `RealityPin.lean:128`) and of O210–O222 (Oct 11). The December refinement bound |R|−1 is weaker than O582's n−b (Oct 13). Nothing is wrong; the citations are missing (batch B9 adds them). See MATHEMATICAL_GENEALOGY.md "Buried results".

## 6. Where effort would most plausibly pay

1. π: a digit-change density theorem for the literal orbit (R0), or a typicality statement for the selected point j = 0 that uses LC-03 quantitatively. Anything that also proves the MR-05/LR-06/C4/AF-6/SPH-08 controls is ruled out in advance.
2. RH: the CH-07 first-prime pair remainder sign; interval re-certification of RM-05.
3. Collatz: stop counting A.1 as a smaller step; the CP-05 reduction plus the local obstruction catalogue is the honest state.
4. Hygiene with real mathematical payoff: cite the October Lean layer from CUCC; label the ~120 correct-but-classical results CLASSICAL so the original results stand out.
