# A6 report — π / BBP normality family (OPERATION BIBLIOTHECA ALEXANDRINA)

**Universe:** main at 58fc90ef. Off-main material was used only to define M(r,q): tip973, `research/2026-12-17/principia_rigiditatis_mahler_radialis/MANUSCRIPT.md`, MR-03/04.

**Outputs:**

- `claims.jsonl`: 61 claims
- `edges.jsonl`: 31 edges
- `coverage.json`
- `pi_frontier.md`: the frontier and the bridge table
- `checkpoint.md`

**Rechecks:** `/home/claude/scratch/A6/{check1,check_mx,check_riesz,check_pascal,check_swap}.py` and an inline SP1/SP2 derivative check. All pass.

## 1. Principal results (main)

1. **Source passport** (`proof_spine:BBP-SOURCE`). Exact; rechecked to n<60 against 400-digit π.
2. **TARGET PS ⇔ normality** (`proof_spine:PS-EQUIV`, PROOF_SPINE.md:74–80). This is the canonical criterion. The proof is sound at the level read: PSD primitive tent spectrum, BHP near-pair cost, radix shift, Weyl. TARGET PS itself is OPEN.
3. **SP1–SP3** (SELECTED_PAIR_ESTIMATE.md).
   - The derivative bounds 15/(32u³)≤−r′≤15/(4u³) and 0<r″≤45/(2u⁴) were rechecked exactly on 4000 rational points.
   - Σ(j−1)16^{−j}=1/225 was rechecked.
   - The SP3 constant 12−16 log 2 was rechecked. The displayed intermediate integrand (3−2u)u^{−2} is the Fubini-symmetrized form, not the inner integral, but the value is correct.
4. **#741 Riesz amplification** (SINGLE_RESIDUE_ENERGY.md). The telescoping identity was rechecked exactly, ‖P_j‖₂²=a^j was checked numerically, and the margin 2g−log a−13η²/24≥η²/12 was verified. It holds for every radix orbit. It is the lower-bound engine behind HB-7, TA-06, LC-7, the moving-resolution spine step 7, and off-main RP-01.
5. **Exact cross-resolution identities.**
   - 16-ary martingale energy (PI_BRANCH_CURRENT_FRONTIER_2026-11-03.md:13)
   - HB-05 (BRANCH_EXCESS.md)
   - TA-2/TA-3 (DUAL_VOLUME.md)
   - LC-06 Gram norm (SIGNED_INNOVATIONS.md)
   - MX-1/MX-3 (principia_incrementi/MIXED.md). The flux identity and D²≤17L were rechecked on random rationals.
6. **Main XXX boundary theorems.** These are no-go results, not estimates:
   - REDITUS XB-01–05. The XB-03 arithmetic was rechecked. The frontier's "k<41n+42P−41" equals the manuscript's "≤41n+42P−42".
   - UK-1–3.
   - GA-17/22.

## 2. Status disagreements

| Item | Repo says | A6 finding | Cite |
|---|---|---|---|
| GA-19/20 multi-prime equidistribution | donor: "unconditional selected result" | conditional on imported Bourgain–Chang (agrees with the Main XXX audit). The donor text is uncorrected, so the inconsistency persists on main. | research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md:41,225 vs docs/integration/main_xxx/CLAIM_AUDIT.md:42 |
| TRANSDUCTIONIS E16 receipt | RECEIPT.json certified_upper.E16 = 194958860407480499/469762048000000000000 | Too small by exactly a factor of 100 (A6 recomputed the ratio). The false certificate remains in the donor receipt; only the frontier flags it. | research/2026-12-12/principia_transductionis_bbp/RECEIPT.json; docs/integration/main_xxx/errata/transductionis_channel_probe_rerun.json |
| PS-EQUIV label | "Conditional paper theorem" | The equivalence is unconditional given classical imports; only TARGET PS is open. This is a wording issue only. | docs/principia/PROOF_SPINE.md:20 |
| Growth exponents under nonnormality | 13ε²/(24 log b) (#741), /(48 log b) (HB-7), /(96 log b) (TA-06), /(240 log b) (LC-7, spine) | **Consistent** (no disagreement): HB-7 gives q^{13ε²/(48 log b)} because its bank depth is l=½log₁₆q. Then q=B^{1/2} gives B^{13/96} (TA-06) and q=B^{1/5} gives B^{13/240} (LC-7, spine). A6 rechecked the arithmetic. The only recommendation is one table of these exponents. | PROOF_SPINE.md:102; SIGNED_INNOVATIONS.md LC-07; BRANCH_EXCESS.md HB-7 |

## 3. Duplicates and collisions

- **UK-2 and SP3.** UK-2 (#926) derives the locked-seed constant 3−4 log 2 by the same Riemann sum ∫∫|u^{−2}−v^{−2}| as XXVII-SP3. SP3's 12−16 log 2 is 4(3−4 log 2). UK-2 does not cite SP3.
- **DI-05 and the source passport.** DI-05 (#929, Main XXXI) re-derives the BBP tail bound and the Bailey–Crandall reduction. These are already the source passport (PROOF_SPINE §1).
- **Unrecorded bare-ID collisions.** These are not in the Main XXX collision paragraph (CLAIM_AUDIT.md:115) or in the namespace registry:
  - **HB:** #743 BRANCH_EXCESS HB-04–07 vs #918 HOLOGRAPHIAE BBP HB-01–06. PROOF_SPINE.md:18,102 cite "HB-06" in the #743 sense, while PI_NORMALITY_FRONTIER.md:13,58 use "HB-06" in the #918 sense. These are adjacent canonical documents with the same label and different theorems.
  - **BF:** principia_bifurcationis (2026-12-09) BF-01–03 vs #920 BF-01–15.
  - **PS:** #749 PS-01–05 (PROOF_SPINE) vs CLAIM_SUPPLEMENT_PRIME_SPHERE PS-01–09 (the only PS-* in CLAIM_CATALOG.json).
  - **OR:** observer_relative_return OR-01–05 (2026-11-04) vs the orbitarum/originis OR collision. The registry records only the latter pair.
- **Catalog gap.** `docs/math_memory/CLAIM_CATALOG.json` (2063 entries) contains no XB, GA (#921), UK, TD, HB, BF, LC, TA, MX, ZSC or LMF entries. The load-bearing π frontier is indexed only through docs/principia/SOURCE_INDEX.jsonl locators.

## 4. Gaps, unpaid assumptions and circularities

- **External imports.** Every Main XXX "selected" positive statement rests on external theorems that the authors and auditors did not re-open: Bourgain–Chang (PDF not re-opened, per the audit), Bourgain–Glibichuk–Konyagin (PE-06), Baker–Harman–Pintz, Mahler 1953, and Zeilberger–Zudilin.
- **GA-22 equivalence.** This makes the "localized obstruction" a restatement of TARGET PS. The frontier states this honestly. No circularity was found in the spine.
- **R0, R1 and (CH).** All remain open for π. All available routes need a *density* input, a point on which XB-05, UK-2/3 and the TCD dossier agree.
- **Finite receipts.** These are calibrations only. For example, the "16,000 consecutive clocks with neither crossing" and the 32,768 shells at tolerance 1/32 are OBSERVED, not evidence.

## 5. Bridges for the off-main obstruction M(r,q)

The full table with exact hypotheses is in pi_frontier.md §6. Key points:

- **New A6 identity, exactly verified.** M(r,q)=Ũ_σ(2r,q+1)−U(r,q+1)=(Ũ_σ⁺−Ũ_σ⁻)/2, where Ũ_σ is the doubled-window energy after XOR-swapping binary bit q in the later half-window (`a6_audit:MR-SWAP-FORM`). Consequences:
  - −U(r,q+1)≤M≤Ũ_σ⁺(2r,q+1).
  - The sought one-sided per-cell bound is a comparison between two **nonnegative** energies. This is amenable to the Gram and occupancy machinery of LC-06/MR-03.
  - Hypotheses: sliding windows at every integer a, with zero padding.
- **Only explicit historical potential.** MX-3's cubic flux F(x,y)=(y−x)³/(x+y) is the only explicit Stokes-type potential bounding a second difference. It is unsigned.
- **Constraints any Stokes-CUCC potential must meet.**
  - SPH-06 (discrete Poincaré lemma) and OCT-01/PC-03 (discrete Stokes, Hodge cycle bound) fix the exact bookkeeping.
  - SPH-08 (a flat-potential counterfeit) and XB-05/MR-05 show that any such potential must use the four-pole forcing. The source-specific tools available are the Pascal–Mahler 2-adic signatures (B10) and the carry coboundary δ_n (B11). Otherwise the counterfeits pass.
- **Two-rate tools.** BF-04's parallelogram and BF-05's nonlinear inverse, with BF-06 forbidding a linear inverse.
- **Paid clocks.** The OSP conductor-growth saving shows that prime-birth clocks are already paid.

## 6. Recommended canonical destinations

- The source facts (BBP-SOURCE, zero-seed recovery, Pascal–Mahler valuations, DI-05 de-duplicated) belong in docs/principia/SOURCE_PASSPORT.md.
- The cross-resolution identities (martingale energy, HB-05, TA-2/3, LC-06, MX-1/3, BF-04) belong in one "two-resolution identities" section of PROOF_SPINE or CUCC docs. This would also give the A6 swap form a home if MR merges.
- The exponent constants should be normalized in one table.
- The HB/BF/PS/OR collisions should be added to the Main XXX collision paragraph and the registry.

## 7. Open questions

1. Is Ũ_σ⁺(2r,q+1)−U(r,q+1)≤B^{o(1)} per cell on the literal P/Q history? Equivalently, does gluing adjacent radial histories after a bit-q sibling swap gain energy?
2. Can MX-3's flux be signed, i.e. made into a one-sided potential inequality for cross-window correlations?
3. Does a power inverse E_P≤C J^θ exist (XB-02; θ≤1/2 is forced)?
4. Is there a positive lower density of hex digit changes for π, that is (CH)?
