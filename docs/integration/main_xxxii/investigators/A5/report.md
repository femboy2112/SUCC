# A5 report: RH family (Bibliotheca Alexandrina), main @ 58fc90ef

## Counts

- **claims.jsonl: 771 rows.**
  - 44 manual rows. Of these, 31 are read_full: ACUUM PA-01..06 plus REF; CHEBYSHEVI CH-01..08 plus OPEN; PERVENTIONIS PV-01..11; UZ-1/2; CI-07; ND-02; the external-RH record; the RH_PROVED registry row; the zetazero probe. The other 13 are read_statement (NM-07/08, MM-09, CW-05/20, FSW-03, AMW-06B, WB4-12, CFS-04, PDQ-08, and the rows taken from ledgers).
  - 727 machine_only rows from docs/math_memory/CLAIM_CATALOG.json. Filter: 64 RH-family namespaces, 734 rows in total, of which 7 were replaced by manual rows.
- **edges.jsonl: 32 edges.**
- **Independent rechecks** (scripts in /home/claude/scratch/A5):
  - exact: PA-05 pair, CH-03 rational bound, PV-01/02/07/09, ND-02 controls
  - float: CH-02, PV-05 Gram, d_N for N ≤ 20
  - every check agreed with the repository.

## Principal results

See rh_frontier.md.

- **Strongest unconditional first-window positivity found:** WB4-12, read at statement level. With 4 moment constraints at a = ½, the bound is Q > 0.020699‖f‖². WB4-index and WB4-LOW reduce the first window to the sign of the 4×4 shorted matrix S_4. Its sign is CFS-04, which is still OPEN and certified ambiguous.
- **December packets (#928):** these give clean RH-equivalent reformulations, each with correct, receipt-backed refutations of the tempting shortcuts:
  - PA-04/05: Weil–Bombieri Gram, Δ_m ≥ 0
  - CH-05..07: one-pin smoothed Chebyshev error
  - PV-03..06: Báez-Duarte reachability, with distances certified up to N = 200
- **Smallest open step:** CH-07's signed off-diagonal first-prime pair remainder.

## Status disagreements

No document claims SUCC proved RH. Every `RH_proved=True` site found is a negative-control mutation (docs/CLAIM_LEDGER.md:1390 agrees). The disagreements below are about wording and attribution.

1. **README.md:37 says "Completed Weil positivity / Riemann hypothesis | OPEN" without qualification.**
   - The line was last changed in Main XXIV, 2026-11-11, before the external proof was reported.
   - Three documents report an externally machine-checked proof: docs/ROADMAP.md:30, docs/CLAIM_LEDGER.md:108 and docs/RH_HANDOFF.md:3–24.
   - docs/FOUNDATIONS.md:218 ("RH remains open") is the same issue.
   - RH_HANDOFF's own reading rule says such lines are SUCC-route status, but the front-page row does not say so.
   - Recommendation: "SUCC-derived completed Weil positivity: OPEN; RH: externally reported proved (not SUCC)".
2. **External-proof wording varies across files:**
   - "publicly checkable machine-verified proof … certified" (RH_HANDOFF)
   - "external November 2026 Lean claim (unrefereed, not replayed here)" (main_xxxi/FRONTIER.md:85)
   - "verified external Alpöge–Claude argument" (2026-11-26/principia_intermedia/RH_ORACLE.md:3)
   - "CORROBORATED BY NAMED EXTERNAL REPORTS" (principia_intermedia_continuation/CLAIMS.md:47)

   These are not contradictions, but one canonical phrase is needed.
3. **Attribution gap: CLASSICAL results labelled "Disclosed" or "PROVED LOCAL" without a classical tag.** The repository disclaims priority in prose but not in the ledger column.
   - PV-10 is the necessity direction of Nyman–Beurling (classical).
   - PV-01 is the Franel–Landau GCD integral.
   - PA-05 is the generalized Schur complement criterion.
   - CH-05/06 is a Landau-type smoothed-PNT equivalence.
   - ND-02 has a Li/Keiper-like flavour.
4. **Handoff contract (RH_HANDOFF item 2):** three handoffs lack the literal line "RH PROVED: no". Each instead says "RH OPEN" or "RH remains open".
   - 2026-10-14-canonical-moment-schur.md
   - 2026-10-14-wild-embedding-Weil.md
   - 2026-10-15-apollo-source-first-interference.md
5. **PA namespace collision:** "PA-05" means two different claims.
   - In research/2026-12-14/principia_acuum it is the Schur innovation test.
   - In docs/principia_observatoris/06_succ_applications.md:216 it is a BBP error scale.
   - RH_HANDOFF and FRONTIER cite "PA" without a packet qualifier. The registry fqid scheme should be used.

## Gaps and unpaid assumptions

- **Imported and recorded (paid by citation):**
  - Weil/Bombieri positivity criterion (PA-04)
  - Báez-Duarte Thm 1.1, Burnol Thm 1.3, Bettin–Conrey–Farmer (PV-03)
  - Guinand–Weil explicit formula (PA-02, CI-07; normalization checked against Chirre–Gonçalves 2022)
  - Suzuki (Can. J. Math. 2025; arXiv:2606.09096v3), feeding FSW-01, CW-05 and WB4
  - Baker–Harman–Pintz (π spine only)
  - DLMF digamma remainders
  - Euler–Maclaurin remainder (FSW-05)
- **Unpaid inside the archive:**
  - The global sign itself: CW-20, FSW-RH, CFS-04, CH-OPEN and the PA-05 cofinal innovations. All are RH-equivalent or first-window statements.
  - CFS-08 (high-Legendre decay), marked CONJECTURED.
  - AMW-07's complement gap on real-source matrices.
  - The genuine primitive non-Euler comparator, UNVERIFIED in ACUUM, CHEBYSHEVI, NUMMI and MEMORIAE.
  - Rigorous replays of the SciPy/mpmath numerical diagnostics (exterior_transport, moving_pin, AMW-08). These are correctly labelled OBSERVED/TESTED.
- **Paid inside the archive:** PDQ-03/08 "source-conditional" budget → WB4-13; CFS-01's D_4 ⪰ K/50 → WB4-13 (Academic Main I).
- **Conditional on a hypothesis now externally reported false:** the off-line-zero branches ND-02 (R_* > 1), HM-06/07 and BR. These are flagged in RH_HANDOFF:22.

## Circularities

None found. PA-06 ⇔ MM-09 is explicitly an equivalence through RH, not a proof. RH-implies-X lemmas (CH-05 bound |C| ≤ Q(g,g)) are not used as premises.

## Bridges

The RH-equivalent criteria are logically equivalent to each other only through RH. No direct transport is proved between PA-05 Δ_m, the CH-07 mean square, PV d_N² and ND C_m. Such a transport would be a genuine new result.

## AGENTS rule 7 (construction inputs from zero positions)

No violation found. See rh_frontier.md §6.

## Recommended canonical destinations

- A single docs/RH_FRONTIER.md with three parts:
  1. an equivalence table (PA-04/05, CH-05..07, PV-03, ND-02, FSW-03, MM-09, NM-08)
  2. a paid/unpaid ledger
  3. the four open steps of rh_frontier.md §5
- The README row reworded as in disagreement 1.

## Open questions for maintainers

- Does the first-window S_4 at a = ½ lie beyond the support range already covered by Connes–Consani, arXiv:2006.13771? A5 recollects that it covers |x| ≤ (log 2)/2 < ½. This was not verified here.
- Should the certified PV distances be replayed in a stdlib-only verifier?
