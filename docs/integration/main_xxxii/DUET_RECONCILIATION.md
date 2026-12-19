# DUET_RECONCILIATION — independent findings, disagreements and how they were settled

## 1. How the Duet ran

The dossier asked for two independent investigators. Because the corpus is large (17,270 files on main, 59 off-main packets, about 2,250 registered claim rows), each role ran as a team of parallel subagents that never read one another's output. The reconciler (the thread session) then compared them and settled differences with its own exact checks.

| Role | Investigator | Scope | Output |
|---|---|---|---|
| A, mathematical archaeologist | A1 | #934 (incl. 8-commit tail), #935–#943, #945, #944 | 259 claims, 126 edges, 97 rechecks |
| A | A2 | #946–#958, #933 | 162 claims, 109 edges, ~96 rechecks (25 by script) |
| A | A3 | #959–#973 and the frontier deep dive | 106 claims, 162 edges, 40 rechecks |
| A | A4 | foundations and genealogy on main | 75 claims, 43 edges, genealogy, dictionary |
| A | A5 | RH program on main | 44 read + 727 catalog rows, 32 edges |
| A | A6 | π/BBP normality on main | 61 claims, 31 edges, 24 rechecks |
| A | A7 | Collatz, EHHS, Oct side commits, lost files | 113 claims, 70 edges, 47 rechecks |
| B, provenance and integration archaeologist | B1 | provenance infrastructure, collisions, merge order, PR accounting, validation inventory | report, collisions, PR accounting, link check |
| B | B2 | **independent second reading** of the load-bearing claims (#970–#973, M(r,q), the three top-of-spine equivalences, five spine claims) | 29 claims, 11 edges, receipts s1–s8 |
| B | B3 | wiki, entrypoints, AI retrieval | wiki audit, 48-statement sample, retrieval audit, architecture inputs |

All raw outputs are preserved unchanged under `investigators/` in this packet.

## 2. Discrepancies and resolutions

### 2.1 What M(r,q) is (A1 vs A3 vs A6)
- A1 (own algebra): if U(r,q) = ⟨f, Π_r Σ_q f⟩ with commuting monotone projections, then M = ‖(Π_{2r}−Π_r)(Σ_q−Σ_{q+1})f‖² ≥ 0, so negative M can only come from non-commutation. A1 flagged that the frontier's U was not shown to have this form.
- A3: M is the cross-correlation of sibling binary cells across adjacent radial windows; it takes both signs.
- A6: `M(r,q) = Ũ_σ(2r,q+1) − U(r,q+1)`, a difference of two nonnegative energies.
- **Resolution.** The reconciler derived A3's and A6's forms from the definition and checked both exactly on 200 random integer configurations with sliding, zero-padded windows: all agree, and M < 0 in 63 cases (`reconcile/m_identity_check.py`, `.out`). The sliding windows are not a projection family, so A1's sign conclusion does not apply. A1's observation survives in a corrected form: any argument for a sign of M must exploit structure beyond window geometry.

### 2.2 Status of C3 (#970): A3 CLASSICAL vs B2 ORIGINAL_PROVED
Both confirm the proof. C3 is van der Corput's inequality. **Resolution: CLASSICAL** (correct proof of known mathematics).

### 2.3 MR-01 and RP-04: A3 ORIGINAL_PROVED vs B2 CONDITIONAL (on MH-01)
B2 could verify MH-01/TF-01 only on about 1,100 exact finite cases and could not check its general proof, so it marked the dependants CONDITIONAL. The reconciler read MH-01 on main (`research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md:5-46`): it is an all-order restricted-power-series argument, not an extrapolation. Its load-bearing coefficient lemma (Taylor coefficients `a_i = 2^{i−1}+2^{2i−1}+8^i(3^{−i−1}−4·7^{−i−1})`, `v₂(a_i)=i−1`, constant 16/21, translates gaining valuation) was checked exactly for i < 60 and translates j ≤ 6 (`reconcile/mh01_coefficients_check.py`). The step to the rational U uses BC-0/3a, proved on main. **Resolution: ORIGINAL_PROVED**, with the dependency on BC-0/3a recorded. MH-01 has no Lean formalization; that is a recommended next formal target, not a status gap.

### 2.4 RP-01: A3 NEW_COMBINATION vs B2 ORIGINAL_PROVED
Both confirm correctness line by line. The method (Riesz product plus Parseval) is classical; the bank and the application are new. **Resolution: NEW_COMBINATION.**

### 2.5 Five Hilbert supplement rows: A4 read vs A5 catalog-only
HC-05, HZ-05, HZ-11 (A4: CLASSICAL), HSC-06, HW-09 (A4: REFUTED, with receipts). A5 carried them only as catalog rows. **Resolution: A4's read verdicts.**

### 2.6 Lost files: A7 "nothing lost" vs B1 "restore"
A7: the substance of `scripts/bbp_minimal_path_probe.py` (1e58c623) and `scripts/mobius_matrix_probe.py` (1d5df450) survives under renamed paths (2-line and 6-line diffs; the mobius engine is byte-identical); the consolidation manifest (6283ff68) holds no mathematics. B1: the exact blobs are in no tree on main, and live docs still link to them, so the links dangle. Both are right. **Resolution: restore the four blobs under `docs/integration/main_xxvii/historical/tree/` (batch B1.3), the existing archive convention.** No mathematics changes.

### 2.7 Proof Forge III lanes
The reconciler's merge simulation showed each lane conflicts with a same-path file on main. A7 showed each lane is byte-identical to the commit that integrated it (a104ae90, 5e02e555), which main later corrected (including a Goldbach P = 2 bug and a misattributed BBLT identity). **Resolution: superseded; keep the branches; no import.**

### 2.8 Size of the #934 tail
The reconciler's first note said 7 commits; B1 counted 8 (320a0b24..40399ba0 inclusive). **Resolution: 8.** The 75-commit total (52 + 8 + 7 + 1 + 7) is exact.

### 2.9 TARGET PS: "equivalence PROVED" (wiki) vs "conditional paper theorem" (PROOF_SPINE.md:17)
B2 and A6 both confirm the equivalence in both directions. **Resolution: the equivalence is proved;** the spine's label describes the spine's dependence on TARGET PS. The wording is ambiguous and is listed for the maintainer (UNRESOLVED_QUESTIONS.md Q5).

### 2.10 Do LR (#972) and MR (#973) narrow the open problem?
The packets' NEXT sections say MR is "more localized" than LR, which narrows RP. A3 and B2, independently, find RP-05, LR-05 and MR-04 equivalent up to already-bounded terms. **Audit verdict: equivalent restatements.** The donor wording is unchanged; the overlay records the disagreement (CLAIM_AUDIT.md).

### 2.11 Self-corrections inside a lane
A6 first flagged the growth exponents 13/24, 13/48, 13/96, 13/240 as inconsistent, then found they agree after per-packet resolution scaling and withdrew the flag. Recorded here so the withdrawn flag is not resurrected.

## 3. Where independent readings agreed (strongest confidence)

- #970–#973 main theorems: confirmed by A3 and B2 separately (C1, C2, C4, RP-02/03/05/06, LR-03, LR-06, MR-02, MR-05). MR-04's identity: confirmed by A3 (double precision, six real cases), B2 (exact, random configurations) and the reconciler (exact).
- TARGET PS ⇔ normality: A6 and B2.
- A.1 ⇔ Collatz, trivially: A7 and B2.
- Off-main packets re-derive main results without citation: A1 (side tail vs stack), A2 (#933 vs stack), A3 (BC-0, DSI), A4 (Lean CUCC layer).
- No REFUTED or INVALID proof among the off-main packets' positive claims; every rechecked identity held (A1, A2, A3, B2).

## 4. Disagreements left open

| Item | Positions | Why open | Where |
|---|---|---|---|
| RM-05 positivity margin (#934) | A1: proof structure fine, 1e-14 gap at float noise | needs interval arithmetic (mpmath not installed here) | UNRESOLVED Q8 |
| External Lean RH record | A4: UNCHECKED; A5: public papers consistent, not replayed; B3: framing issue | not replayable in this audit | UNRESOLVED Q4 |
| TF vs TA duplicate packets | B1, A1: both kept, same title | maintainer choice | UNRESOLVED Q2 |
| 2 wiki MISMATCH rows | B3 | wiki edit is outward-facing | WIKI_ARCHITECTURE.md §4 |

## 5. Independence safeguards actually used
- Each investigator wrote only to its own `work/<name>/` directory and was told not to read the others; none of the reports cites another lane.
- B2 received the claims to examine, not A3's conclusions; B2 ran before A3's frontier file existed.
- Every settlement above rests on a receipt: a script with output, a line citation, or both.
