# A7 · Collatz frontier reconstruction (main 58fc90ef)

Sources: `docs/COLLATZ_FRONTIER.md` (read in full), `docs/integration/main_xxxi/FRONTIER.md` §A, RENORMALIZATIONIS RN-01–07 and RN-68–74, SYNTHESIS XXXI SX-01–04 (with `exact_gate_probe.py`), ORBITARUM OR-01–07. Donor manuscripts (DIAGONALIS, FOLIORUM, GANDALF, ROTATIONIS, NEGATIVORUM, REDITUS XC, Oily-Macaroni) were read only at statement level, through the frontier's reconciled text. Claim IDs are `collatz-frontier:*` in `claims.jsonl`.

**Headline status:** the Collatz conjecture is OPEN. The repo nowhere claims otherwise, and it labels its criteria as criteria (with one exception, A.1, below).

## 1. Strongest proved statements (unconditional, local)

| Result | What it actually gives | A7 recheck |
|---|---|---|
| CP-05, FO-01–04 (reductions) | Collatz ⇔ convergence on multiples of 3 ⇔ convergence on L = {12j+3}. These are CLASSICAL (Monks sufficiency), and the repo credits them. | exact, n<3000 / odd x<2000 |
| Record theorem (Main XXIX) | Infinitely many terminating lane records exist, so DG-101 one-step joining plus finitely many base cases misses infinitely many terminating members. | τ(n)=K seeds K=2..8 |
| Join-depth bound | s > r+h; sharp form s ≥ r+h+5, and ≥ r+h+6 once h ≥ 3. Equality witnesses: 1731/1215 (an arithmetic progression), 6219/5823, 75195/62591. | replay reproduced: 16668 prefixes, 88 hits |
| Fixed-depth excess → ∞; fixed-budget defeat | No uniform pair of budgets (r ≤ R, s ≤ H) certifies the lane. The proof allows hypothetical cycles. | construction checked for R,H ≤ 4 |
| DI common clock | Residue reachability at length 2L+3s with exactly L+s odd steps, L = O(log² m). | proof read; short_tail.py not rerun |
| First-hit wavefront | (1435243/2919041)·1.33^{n−4} ≤ #S_n ≤ 2811436·1.335^n, and dim_H K ∈ [log2 1.33, log2 1.335]. | `clock_weights.py` rerun from a scratch copy: slacks 148869 and 67, 4/3 mutation rejected |
| Clock identity / debt counts / port swaps (CY, DG-122–127) | Exact counts. | port_counts: 147 events → 97 pairs |
| Decoder rings DG-129 | The obstruction class has order q = \|Δ\|/gcd(Δ,B), which is the reduced denominator of the cycle point. This packages the classical cycle equation. | 1805/5320, 95 vs 361, DG-130 correction |
| Rotation, repetition, carry and aperture tests (DG-135–148) | Exact gcd and denominator tests on marked periodic words. The repetition test gives q>1 when 8(r−1) ≥ 11t. Two translated windows recover q at any nonperiod. | rotation identity on 3000 random words; 00111, 101000/000011 (q=55), 00011110 (5,7) |
| RN-03/04/06 | Block compiler. A least bad seed is ≡ 3 or 7 mod 12. Mersenne sources 2^r−1 are expanding and endpoint-minimal, so uniform one-block descent is REFUTED. | n<20001; s=1 (odd r) and s=2+v2(r) (even r) |
| RN-68–71 | Two-sided Chebyshev/2-adic comparison. Height-weighted gap u·E(u) ≥ 2/9. Exact shadow transport (4). Compression exponent γ = 1−(log2 3)/2. Sound source-below gate (6). | (4) vs iteration for all u<2·10^5; u=107 control; gate along orbits n<3000 |
| SX-01 | Exact-transport gate. It is immediate (the closed form *is* the orbit value). | witness n=3, u=8 |
| OR-01 | Over a central segment, x_{2k} ≤ (5/6)x_0 for x_0>2. The bound is sharp (6→3→5). | x_0<3000; the 31 control (67, 39) |
| OR-04/06 | Integer cycles at (n,k) are counted by Tr(Π0 E_ℓ), which repackages the classical D\|c(w). A nontrivial cycle's minimum m satisfies m ≡ 7, 11 mod 12 and L ≤ m ≤ U. Candidate rows lie within O(log n) of the critical slope. | L,U for all six tabled nodes; 19/5 cycle; word 110000 → 1/11 |
| Affine signal, GA-31–34 Chebyshev compiler, GA-40–42 operator bank | Exact representations, not speedups. | GA-31/32 polynomial identities n ≤ 5; x=7 boost counterexample |
| NV-08–10 | Sign-resolved rational periodic counts and the C₊ enclosure. The identity Z₊Z₋ = (1−z)/(1−2z) is immediate from N⁺+N⁻ = 2^L−1. | 97/100 bound exact for L<120; C₊ ≈ 0.1431576983 (float) lies inside the enclosure |
| XC-14 | The radix-four analogue of Tao 1.14 is false (entropy 0.7498 < log 3). This closes a route. It does not refute FSM_4. | entropy recomputed |

## 2. Equivalences (criteria, not progress)

Each of the following is equivalent to Collatz, or to one of its two halves:
- the lane obligation;
- GA-44 (projector strong limit);
- RO-03/05 (Borel / trigamma Abel);
- XC-03 (V_j(3)→0);
- XC-04 (summable pressure ⇔ eventual periodicity, per seed);
- RN-69 (infimum of the height-weighted residual equals 0);
- GA-49/54;
- UA-05 (dipole cost);
- OR-07 (no nontrivial cycles);
- UC-J's fixed-floor estimate;
- the EHHS quantity W_E = 0 (no divergent orbit).

The repo labels each of these correctly as a criterion, with one exception:

**A7 finding: A.1 is a criterion, not a smaller rung.** `docs/integration/main_xxxi/FRONTIER.md:113` (and the Main XXXI section of COLLATZ_FRONTIER) names as the primary open obligation: "for every positive integer source n>2 some actual prefix satisfies exact capture or the source-below gate". As worded, this is **equivalent** to Collatz.
- For n>2, reaching {1,2} forces passage through 4, which is exact capture. The T-preimages are 4←8, 2←{4,1} and 1←{2,1/3}, so the orbit also passes 8, where T²(8)=2<n and the gate fires.
- Conversely, gate soundness plus strong induction gives Collatz.

A genuinely smaller rung would have to be a *quantitative* growth/deep-agreement estimate (for example a bound on the first firing time in terms of n) that is strictly weaker than finite stopping time for all n. Recorded as `collatz-frontier:A7-A1-EQUIV`, with status disagreement.

**A7 finding: the SX-02 shares are not the A.1 wall.** `exact_gate_probe.py:101–131` walks every orbit to 1 and counts every deep event, including those after the orbit has already fallen below n (where source-below firing is automatic). The 89.22% / 2.21% / 8.57% split therefore does not measure "the quantitative core of the RN-73 wall". The meaningful statistic is the first deep event before the stopping time.

## 3. Conditional results

| Result | Condition |
|---|---|
| UC-J1–J3 | SV-1 (4), a ballot estimate that is sketched and not replayed |
| XC-C1 | FSM_4 (via XC-08) |
| Main XXIX O1 strengthening | the Oily occupancy draft and BRIDGE hypotheses |
| OM-T7 (#883) | Tao, Proposition 1.14 |
| RO-03 | Pólya–Carlson (imported) |
| RO-17 / RO-14–18 Benford statements | hypothetical nonrepeating orbits |

## 4. Refuted routes, with receipts

| Refuted route | Receipt |
|---|---|
| One-step lane induction | record theorem |
| Uniform join budgets | budget defeat |
| Uniform one-block descent | RN-06 Mersenne family |
| Local descent as source descent | 27/31 → 2308 → 244 |
| r ≥ 6 always descends | u = 107 |
| First deep near-miss as a rank | SX-04 |
| Negative rapidity as descent | x = 7, word 11101001 |
| Derivative gap as capture | GA-34 |
| Density one as pointwise coverage | CD-01–07 |
| Radix-four Tao 1.14 | XC-14 |
| Coercive estimate | XC §4 |
| NEGATIVORUM strong verdict | sign-blind; reduces to D\|c |
| Hurwitz detector | relabels integrality |
| Pressure gate RO-23 | implied by the winding gate |
| Central descent as a convergence criterion | the integer 31 |
| Commutation forces full packets | rank-one J/n |
| Pigeonhole forces an integer cycle | 19/5 five-state cycle |
| All primitive words have full denominator | 110000 → 11 |

## 5. Smallest honest open steps (ranked)

1. **Cycles.** Exclude nonmechanical near-critical primitive words through the Π0 projector, or through canonical minima beyond OR-06's O(log n) band (OR-07). Any proposal must survive the denominator-11 and 19/5 controls.
2. **Divergence, quantitative.** Replace A.1 by a strictly weaker quantitative statement. One example: a bound on the first SX/RN-71 firing time, in terms of log n, for *some explicit positive-density* set of n not covered by classical density-one stopping time. Test it against the Mersenne and 27/31 controls and measure it with a first-event statistic, not the SX-02 all-event shares.
3. **FSM_4.** This decides XC-C1 only.
4. **SV-1 (4).** Replace the sketched estimate with a cited theorem or a replayed proof.
5. **Unreplayed certificates.** Regenerate the large Oily certificate vectors (OM-T1–6) and run DI short_tail.py independently.

## 6. Physical-interpretation hygiene

GA-43 "boost" and GA-07 "relativistic carrier" are auxiliary 1+1 Lorentz-form algebra, with no curvature, and the audit relabels them that way. MD/NX "energy" and "causal horizon" headings have no physical reading. The repo separates these correctly.
