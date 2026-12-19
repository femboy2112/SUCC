# A3 report: stack packets #959–#973 (open, unmerged)

Worktree `/home/claude/wt/tip973` at `c5085e61ec`. All 15 in-scope MANUSCRIPT.md files were read in full (6,574 lines). The registry holds 106 claims and 162 edges: `claims.jsonl`, `edges.jsonl`. Coverage is in `coverage.json`. The frontier deep dive is in `frontier.md`.

I did not execute the repository's tests or probes: the worktrees are read-only and sympy is not installed. Load-bearing arithmetic was rechecked with independent stdlib/`fractions` code in `/home/claude/scratch/A3/` (40 claims rechecked).

Audited-status tally:

| Status | Count |
|---|---|
| ORIGINAL_PROVED | 62 |
| CLASSICAL | 13 |
| CONJECTURE | 9 |
| CONDITIONAL | 8 |
| REDISCOVERY | 5 |
| PROPOSED_ROUTE | 4 |
| NEW_COMBINATION | 3 |
| PHYSICAL_INTERPRETATION | 2 |

There are 18 status disagreements, listed below. Claim IDs such as MANG-*, INC-*, AF-3..6, *-OPEN, *-DARK and *-CONJ are my labels for unnumbered sections.

## 1. Principal results, with exact rechecks

- **CHM-04** (#959, `principia_chemiae/MANUSCRIPT.md:188`): the literal BBP rotor never has order 4, because every U_N has an odd denominator.
  - Rechecked for N<200, h≤5. U_1=47/15. The η signs are −1,1,1,−1,−1,1,…
- **OC-02..04** (#960): first ternary births N_a=(3^a+7)/8 (a even) or (3^a+1)/4 (a odd), with v3(U_{N_a})=−a; the 2-adic isometry of N_{2m}; the gap law at births.
  - Rechecked exactly for a≤7 (N≤547), with all pair and parity checks.
- **AQ-05** (#961): λ=4+√17; ord_{3^a}λ=8·3^{a−1}; η=λ^8 generates G_a.
  - Rechecked for a≤7, together with |G_a| and the 2-adic root of 17.
- **CR-PI** (#962): π+log5−2atan(1/2)=Σ16^{1−N}[4/(8N−7)−1/(8N−3)]. Rechecked in double precision.
- **CR-03..05** (#962): marked-word cylinders and the 4^β/16 and 25/36 weighted norms (rechecked).
- **VC-01** (#963): F(0)=Σ16^j r(−j)=0 in Z_2.
  - Rechecked as 0 mod 2^400. The mutated origin −c/15 and F(−1)=−1/21 also check.
  - Already on main; see §2.
- **AR-01** (#964): active ternary genealogy, with the 6 mod 9 tail.
  - Zero violations for N<821.
  - The AR-03 decoder and the N=58/59 tuples (3,23,+1,5,1) and (3,11,+1,0,5) reproduce exactly.
  - The frame bound AR-05 has minimum 1/7, attained at 3/14 and 11/14.
- **R1** (#965): d(x_N,z_N)<1/(40N²). Exact for N<150.
- **#966**: the Pascal identity L_n=n·lcm_j C(n−1,j); the T_E·P closed form (equal to the direct average for N<60); M0 (26 long-gap cases); M1 (all N<821).
- **I1** (#967): event-calendar recursion, exact on window a=5 for all k. **I5**: second divided-difference valuation exactly 5, in 200 of 200 random cases.
- **#968–#969**: AF-6 control value P(1/15)=14/15. Constants in O3 and O4 rechecked by hand.
- **#971–#973** (frontier): MR-04's mixed-flux identity, the terminal readout and the telescoping hold to 1e-14 in 6 cases. Also verified:
  - MR-01 isometry, zero failures;
  - MR-03 and RP-03 occupancy bounds, zero violations;
  - RP-02 kernel identity.

  Details are in `frontier.md` §2.

## 2. Status disagreements

| Claim | Repo label | My label | Reason |
|---|---|---|---|
| **VC-01** (#963:49) | "New theorem", PROVED | **REDISCOVERY** | Identical to main **BC-0** (`research/2026-11-15/bbp_circle_2adic_defect/THEOREMS.md:115-162`, commit 5e4828df): same proof and same F(−1)=−1/21. It in turn inherits DSI-1..4 (HBR-01, `research/2026-11-02/carrier_hbar_bridge`). |
| **OC-01** (#960:36) | PROVED | **REDISCOVERY** | The isometry of r, the series F, and U_N=F(N)−16^N F(0) are main DSI-1..4, `causal_lorentz_gluing/PROOFS.md:59-65`, and BC-3. |
| **CR-03** (#962) | PROVED | **REDISCOVERY** | Terras (1976) and Lagarias (1985) parity-vector cylinders. Uncited. |
| **AR-04** (#964) | DISCLOSED | **REDISCOVERY** | Recoding of the classical 2-adic conjugacy map (Lagarias; Bernstein). The "Yoneda" content is that isomorphic posets have equivalent presheaf categories. |
| **VC-02** (#963) | DISCLOSED | **REDISCOVERY / CLASSICAL** | Haar invariance of the 2-adic Collatz map. |
| CHM-01 | PROVED | CLASSICAL | Pólya/Riemann Φ kernel. |
| CHM-05 | PROVED | CLASSICAL | Flat gauge removal. |
| AQ-01 | PROVED LOCAL | CLASSICAL | Character projector. |
| AQ-04 | exact algebra | CLASSICAL | Splitting of 2 and 3 in Q(√17). |
| VC-04 | PROVED | CLASSICAL | Wold decomposition. |
| R4 | disclosed | CLASSICAL | Triangle-wave Fourier series. |
| MANG-1 | disclosed | CLASSICAL | Repo cites OEIS itself. |
| AF-4 | disclosed | CLASSICAL | Pinching channel. |
| O2 | disclosed | CLASSICAL | BBP enclosure. |
| O4 / O5 | disclosed | CLASSICAL | Hoeffding / Hausdorff metric bounds. |
| **C3** | disclosed | CLASSICAL | It **is** van der Corput's inequality. |
| LR-01 | PROVED LOCAL | CLASSICAL; "Lorentz" = PHYSICAL_INTERPRETATION | The O(2,2) "boost" is the tautological diag(D, D^{−T}) pairing. |

Conditional rather than unconditional: CHM-02/06/07, OC-06/07 and AQ-02/03 hold only under declared gauges or Hamiltonians. The repo mostly says so; I record them as CONDITIONAL.

## 3. Gaps, unpaid assumptions, finite results presented as universal

- I found no finite computation presented as a universal proof. All universal claims have paper proofs; receipts are calibrations. The repo states this in each VALIDATION file.
- **Vacuous finite scale.** The Riesz horizon L≥2 requires B≳10^{29} for word (1,1) and B≳10^{154} for word (3,2). C2's lag horizon is similarly enormous. Every finite #970–#973 bank test is at L=1, where Γ={0} and E=4|F_v|², or at artificial depth. The repo acknowledges this, but its summaries ("proved", "paid") read stronger than the finite evidence.
- **Imported inputs:**
  - PNT and Baker–Harman–Pintz (RP-05, MR-03);
  - MH-01 and TF-01 (main, paper proofs) for MR-01 and RP-04;
  - LC-01..04 (main) for the P/Q carries.

  Each is cited. None is re-proved in scope.
- **Conditional implications:**
  - R5: normality of π ⇒ cohort cancellation. Correct and labeled conditional.
  - O5 is conditional on its window schedule.

## 4. Circularities and duplicates

- **One frontier inequality is restated three times.** RP-05 (S^far), LR-05 (coherent deficit) and MR-04 (mixed flux) each equal E^{raw}_{B,L} up to paid o(1) terms. They are equivalent forms (edges marked `equivalent_to`).
- "Find a potential" (LR-05, MR-04) is equivalent to the bound itself: U(r,q) is an exact potential whose boundary contains E_B. This is not a circular proof, but the framing suggests progress that is not there.
- The same obstruction exists one level up: TR-04/TR-07 (#940), and main LC-07 / TARGET PS (`docs/principia/PROOF_SPINE.md:96`), which is proved equivalent to normality.
- **Mahler label redundancy.** Per arm, any isometric binary label fixing 0 has fibres equal to the index classes i mod 2^q. Only the cross-arm permutation Z_−^{-1}Z_+ carries information. Confirmed: identical M-tables for m=1 and m=3 on word (3,2).

## 5. Claim-ID collisions

Against `docs/CLAIM_NAMESPACE_REGISTRY.json` on main and against other packets:

| Stack ID | Collides with |
|---|---|
| **CR-** (#962) | Registry `TATE_CARRIER_WEIL_CR`; `research/2026-12-12/principia_quadraturae` CR-01..06 |
| **AR-** (#964) | Registry `ARITHMETIC_RESONANCE`; `2026-11-05/tau_saddle` AR-01 |
| **RP-** (#971) | Registry `REALITY_PIN`; `2026-12-14/principia_reditus/pontis` RP-01..04 |
| **VC-** (#963) | Main `2026-12-11/principia_vacui_compressi` VC-01..07 |
| **AQ-** (#961) | Stack #942 `principia_quanti_causalis` AQ-01..03 ("Weyl holonomy"), cited by #957 |
| **LC-** | Pre-existing collision cited side by side in LR (#972): talisman conductor LC-01..08 vs lorentz_clock_tiling LC-6..10 |
| Generic IDs R1–R5, M0–M2, I1–I6, A1–A2, O1–O5, C1–C4 | Many earlier uses across research/ |

Two further notes:
- Packet nicknames used as prefixes also collide, for example OR (registry `ORDINAL_RANKED_SUCC`) and CO.
- Symbol collision: U(r), U(r,q) (radial actions) vs U_N (the BBP clock). "C_N" is already flagged by the repo itself.

## 6. Bridges and equivalent results under different names

| Stack claim | Equivalent to |
|---|---|
| VC-01 / OC-01 | BC-0 / DSI (main) |
| CR-03 / AR-04 | Terras–Lagarias |
| C3 | van der Corput |
| RP-01 | Two-rate Riesz-product amplification, extending main HB/LC-07 (one-rate exponent 13ε²/(240 log b)) |
| RP-02 carries | LC-01..04 (main) |
| RP-03 | Two-rate extension of TR-03 (#940) |
| O3/O4 | Metric digit-block normality (Borel/Hoeffding) |
| R3 mixed rectangle (#965) | Early form of the mixed-curvature obstruction later formalized as M(r,q) |

## 7. Physical readings vs mathematics

Not derived by any proof in scope:
- atoms, isotopes, helium, binding energy, fine-structure α (#959–#961);
- "Lorentz", ER/EPR, Ward, "radial work", "dark record" (#968–#973).

The repo labels these as comparators or interpretations. I agree, and I classify them as PHYSICAL_INTERPRETATION (CHM-PHYS, OC-08, LR-01 naming).

## 8. Frontier

Full statement in `frontier.md` §§4–6.

**Strongest defensible statement.** For each fixed legal word, fixed v≠0 and spacing k:
- persistent |F_v|≥ε forces E_{B,L}≥B^{ε²/(16 log R)−o(1)};
- E_{B,L} equals the weighted signed mixed flux Σ_{q<q*}[Σ_{j<J}M(r_j,q)+2M(r_J,q)] up to O(B^{δ−11/40});
- every transverse, Galois, angular and joint average decays polynomially;
- near and deep selected parts are paid.

No sub-trivial bound on the selected E_{B,L} is known.

**Missing implication.** From the literal P/Q carries (LC-04) and the small-force interval (LC-03/RP-04), which make j=0 the *unique* admissible point, derive that this point is *typical* with respect to the decaying transverse averages: E^{raw}_{B,L}(0)≤B^{η} for every η>0.

**Caveats.**
- The bank bound involves joint two-progression frequencies. It is a sufficient condition for fixed-word relative decay, which normality implies (R5). No implication between the bank bound and normality is shown in either direction.
- Hostile controls MR-05, LR-06, C4 and AF-6 exclude any proof from labels, geometry, finite prefixes or post-cut forces.

## 9. Recommended canonical destinations

1. Merge the arithmetic results into a single BBP 2-/3-adic supplement:
   - OC-02..05, AR-01..03, I1, I5, M0/M1;
   - VC-01 and OC-01 as **citations** of BC-0/DSI, not new IDs.
2. Fold the frontier into `docs/principia/PROOF_SPINE.md` as a side branch: "two-rate relative-decay route", with RP-01, RP-05 ≡ LR-05 ≡ MR-04 as **one** open target and an explicit note that it is sufficient for relative decay, not equivalent to TARGET PS.
3. Put the physical-model packets (#959–#961 CHM/OC-06/07/AQ-02/03) in a physical-models appendix.
4. Before any merge, re-prefix the colliding namespaces (CR, AR, RP, VC, AQ, generic single-letter IDs) via the registry's FQID scheme.

## 10. Open questions for the maintainer

- Does base-16 normality of π imply E_{B,L}≤B^{o(1)} for the paired-arm bank? (The bank excludes same-shift joint frequencies, so this is unclear.)
- Can the cross-arm Mahler permutation σ_{m,q} be computed in closed form from MH-01 coefficients? That is the only new information in #973.
- Is there any quantitative form of LC-03 positivity that survives averaging, for example a lower bound on transverse distance in terms of carry height?
