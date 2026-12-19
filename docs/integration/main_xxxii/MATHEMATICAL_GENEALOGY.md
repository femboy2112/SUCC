# MATHEMATICAL_GENEALOGY — SUCC × FUCC ~ CUCC from its import to the open frontier

Eras 0–VIII are investigator A4's reconstruction from main's first-parent history (reproduced unchanged below, from `investigators/A4/genealogy.md`; terminology drift in `investigators/A4/dictionary.md`). Era IX, the off-main December stack, is added by the reconciler from investigators A1–A3 and B1.


Method: `git log --first-parent 58fc90ef` (47 commits: 3 founding commits plus 44 integration merges), merge messages, files added per merge (`research/`, `docs/CLAIM_SUPPLEMENT_*`), first-appearance search (`git log -S`) for key terms, and reading of the load-bearing foundational texts. Main has 6,599 commits. PR numbers come from merge messages or from the smallest PR whose head contains the originating commit (`/mnt/project-files/bibliotheca/raw/prs.json`). Raw scratch: `/home/claude/scratch/A4/{merges.txt,era_adds.txt,topic_signal.txt}`.

## Arc in one paragraph

The program was imported from an RH repository and first aimed at **RH**: the Suzuki screw kernel, the Weil distribution and the positivity firewall (Eras I–III). It turned to **π base-16 normality** through the BBP recurrence (Eras IV–VII), then to **Collatz** (Era VIII). Throughout, the *foundational* layer kept re-deriving one theorem, observational descent through the kernel pair of a report. It did so in the Oct 10 observer-trap note, in kernel-checked Lean on Oct 13 and Oct 18, in Principia Observatoris on Nov 13 and in the CUCC contract on Dec 11–14. Each time it got a new name and a new status label. File-topic counts per merge (added files whose path names the topic) show the shift: Weil/Suzuki/Tate/Schur peak at 179 (07806f30, Oct 16), π/BBP/Oily peak at 243 (a050f794, Dec 8), Collatz peaks at 159 (097d3e1f, Dec 12). Before Oct 14 Collatz is absent.

## Era 0 — Pre-history (before 2026-10-10)

- Source: `femboy2112/FuckingRH`, branch `aletheia/observational-succ-logic-foundations-2026-10-10`, commit `ba075348`, PR FuckingRH#23 (`provenance/IMPORT_MANIFEST.json`, 72 entries, archival files byte-identical, Python namespaced).
- Inherited objects: Suzuki screw kernel and its Weil identification, Gamma/Li/theta machinery, "shadow-SUCC" windows (`succ_shadow_window.py`, ddefcaef), and an additive SUCC step with a multiplicative "FUCC multiplier" (`observational_succ/core.py`, 40812dc7). The founding dossier is preserved unaltered at `provenance/origins/fuckingrh/research/2026-10-10/OBSERVATIONAL_SUCC_FOUNDATIONS.md`.

## Era I — Founding (2026-10-10 → 10-11)

Spine: `19656e98` (init) → `4de6d501` (research home, PRs #1–#5, 96 files) → `4a8e5817` (METHOD.md steelman–crucible–verdict) → `68b33157` (PRs #6–#22, 274 commits, 25→48 modules, 566 tests).

Discoveries, with originating commit and PR:
- Finite quantum instrument carrier with immutable causal records, O02–O04 (`4e95c4ce`, PR #1).
- Dirichlet-log connected coefficient b(pq)=a(pq)−a(p)a(q), with the "zero residual ≠ invalidation" refutation O07/O08 (FOUNDATIONS.md `95498384`).
- **Positivity firewall**: O12 (t⁴ Gram, det −192), O13 and O24 (fake a(6)=2 also gives PSD semantics). These became AGENTS.md item 6 and the METHOD.md worked example.
- Semantic data processing, TV(Cp,Cq)≤TV(p,q), O37 (`db4e5548`/`b024a486`). This was the first theorem in the repository.
- Ideal-frame trichotomy O39–O46 (`f5f5bf85`): flat germs, the factorial jet with no analytic realization, probe-relativity of identification.
- **Observer traps O44–O54** (`f2e084cd`, PR #6): history-equivalence lemma, the "kernel pair" E_S, union-separation criterion O51 and the |X|−1 switch bound O52. The note states explicitly that Yoneda faithfulness is an *open obligation*.
- Operational Yoneda policy descent and prime-clock Yoneda (PR #22, per START_HERE.md). Restricted-observer Yoneda was made operational here.

## Era II — Moonshot swarms and the birth of formal descent (10-12 → 10-13)

Spine: `7c8b59cf` (Gaussian moat and coverage calculus; O251–O268) → `2ffd90a5` (O269–O332, PRs #26–#31) → `52d2c02b` (O333–O471) → `6e0d88f1` (many-worlds/VOYAGER 48+12 swarm, carrier-indexed, NO-GHOST, Cambrian, EODCS; 824 files, 2132 tests).

Discoveries:
- Conditional Čech/Yoneda local→global gluing, PR #27 (`LOCAL_GLOBAL_YONEDA_GLUE_2026-10-12`), and source-fiber descent with countermodels, PR #28.
- Historical Galilean→Lorentz calibration (`52d2c02b`): the wave defect is 2v(v−2) = −42/25 at v=3/5, and the Maxwell principal-trace obstruction is −2v. Both were rechecked. CI asserts them.
- "Meta-SUCC" (a506d346), "carrier-indexed" (9d60f696), "TLICA" (b37e0d19) and "VOYAGER" (32f2328d) first appear.
- **First Lean kernel theorems, PR #46/#53/#54**:
  - `EODCS_CausalDescent.lean` (`d1b7d6a4`) contains `source_transport_iff_fiber_compatible`, **`observation_pair_universal`** (the coarsest common refinement of two reports) and `cover_descent_iff_holonomy_fixed`.
  - `EODCS_NerodePlateau.lean` (`5f8a0ae4`) proves the Nerode plateau.
  - Ledger O572–O594 (`fcb5301d`) includes **O582**: at most n−b strict refinements.
  - `EODCS_CarrierIndexed.lean` (`1a707be6`, PR #53) and `NoGhost.lean` (`c13b6146`, PR #54).
- Corrections with receipts: O236 relabelled EXTERNAL CLAIM; O294 demoted REFUTED→UNVERIFIED because it had no receipt (rule 11); a three-way O-ID collision was renumbered to O333–O471 (`52d2c02b` message).

## Era III — Weil, Hilbert and Schur academic consolidation (10-14 → 10-21)

Spine: `03db4420` Phoenix II (PRs #57–#99) → `02fc9f46` Academic Main I (#101–#131) → `07806f30` II (#133–#147) → `610efacf` III (#149–#151) → `4de86576` IV (#153–#182) → `455600a2` V (#184–#190) → `0e56e0ae` VI (#192–#198) → `b5f95910` VII (#200–#209) → `b116841f` VIII (#211–#218).

Discoveries:
- Completed/finite-source Weil, all-places zeta, the Hilbert–SUCC/Zeno/Weil atlases and Black Sun (Phoenix II). Collatz is first mentioned in `cba5cca8` (10-14).
- **Carrier Atlas** (`fc22d884`, 10-15), carrier→Tate→Weil, Apollo and ordinal-ranked SUCC (Main I).
- "SUCC × FUCC" as *additive successor × multiplicative dilation* (factorial `D_p(n)=(pn)!/(n!)^p`, Four-Body breakout, Main II–III). The signed S₄ = A₄ − R₄ sign stays OPEN.
- `InstituteCausal.lean` (`e42096ec`, PR #178) and `FutureSafeForgetting.lean` (`81684b4b`, PR #179). These are the kernel-checked exact quotient/descent criteria with partial steps, labels and costs (Main IV).
- Proof authority levels A/B/C/D and the admitted kernel attestation with one approved digest. Also the Mason–Stothers mathlib bridge (Main VII). Exterior ascent and the first π polygon normality receipt (Main VIII).
- Repair receipt: the xi log-derivative interval-rounding bug was fixed by `8e9fd88` (Main II message).

## Era IV — The π turn (10-22 → 10-26)

Spine: `e648df3e` coherent-main / Academic Main IX (#220–#265, 421 files) → `1e3a453e` Main X "π Gearbox" (#266–#287) → `6dd80730` Main XI Picasso→Principia (#305).

Discoveries:
- Duck Principle Lean (`09c9cc1d`, 10-21). Reality Pin Lean, `exact_decoder_requires_observable_invariance` (`909f882f`, PR #244). Reciprocal SUCC–FUCC transport with genuine-prime V_p (`84572ef0`, 10-22).
- The **first "Principia"**: `PrincipiaAncestral.lean` (`d7b5a5b9`, PR #263), the Frege ancestral and endpoint-exactness PAP-03.
- One authenticated BBP source (Gearbox), Euler–Mascheroni regulator, and Seinfeld SUCC, "the mathematical reach of nothing" (`82f4617e`, 10-25).
- Contextual Zero Backbone (`bfb378dc`, PR #291). Gamma zero/one bridge. **Categorical Observer Atlas** (`ec3f9ae8`). "Oily" (`c1f7cc83`, 10-26).

## Era V — Memory, operational triangle and carrier frontiers (10-28 → 11-01)

Spine: `8c42cc47` XII math memory (#342) → `b763ba8e` XIII (#306–#340) → `ec2fbe32` XIV (#344–#357) → `ac7303b2` (#365, Oily–Macaroni naming) → `27d5ae78` XV Triangle Genesis (#366–#387) → `e18ba565` XVI repair (#389) → `e8598cfa` XVII (#390–#424; 1315 files) → `4eb411e3` XVIII signed-lag (#436) → `eb4f69b6` XIX angular/Laurent (#456) → `81045770` count fix.

Discoveries and corrections:
- The signed-pushforward negative theorem (Mackey cartesian criterion, Main XII).
- Lonely Runner spine. The DeepSeek effective-density lemma was quarantined as REFUTED (XIV).
- **Operational triangle** (`f0d194c7`, PR #388, FOUNDATIONS §9).
- Golden-locus TG-11 supersedes "agree only at (2,1)" (`docs/OPERATIONAL_TRIANGLE.md:194`, XVI).
- Kempner corrective firewall. #334/#337 were first excluded as stale and later integrated in XV.
- The Main XIX integrated-PR count was corrected from ten to nineteen (`81045770`).

## Era VI — Selected-current, forges, Haar, and Principia Observatoris (11-03 → 11-16)

Spine: `a673ec95` Selected-Current (#490) → `d32342d3` XX proof forge (#491–#524) → `43a60781` XXI (#525–#543) → `43886e83` XXII parity/Haar (#575) → `c5f2fd6b` XXIII → `071ce1e0` XXIV categorical → `db9fb4b8` XXV rungs R0/R1 (#599–#603) → `81be6b89` XXVI (#656; 54 donors, 1347 files).

Discoveries:
- Learning-Yoneda, cursed categories, Dedekind–Yoneda, and the Scott-ω causal weld (`5c32bc9f`; its Lean files are **not CI-gated**).
- HT20 is superseded by MXXI-13: liminf log d_n/n ≥ 5 (`docs/CLAIM_SUPPLEMENT_MAIN_XXI.md:89`).
- **Principia Observatoris** (`f9efa624`, PR #619, 11-13) contains PO-Q1, the exact quotient criterion, correctly citing FutureSafeForgetting.lean. Its central statement is that a target is determined iff it is constant on the surviving source class. `ObservatorisQuantale.lean` (`55ccd00d`, PR #620) adds the weighted ancestral.
- The term "objective observer" first appears in `4c1e282d` (11-16).

**Gap, 11-16 → 12-08.** There were no merges to main, but research continued (`research/2026-11-17` … `2026-12-07`). This includes the **Axiom of Information Conservation** with the ordinal observer theorem (`34f172c6`, PR #724, 12-06), Talisman (`f2b3507a`, 12-07) and TARGET PS (`611b99f4`, 12-07).

## Era VII — Principia Magna (12-08 → 12-10)

Spine: `a050f794` XXVII (#750; 2075 files) → `40a20286` XXVIII (#855) → `129234ac` docs crosswalk (#856).

Discoveries:
- The selected-carry π proof spine: TARGET PS is equivalent to base-16 normality (`docs/principia/PROOF_SPINE.md`, conditional paper theorem).
- The first large Collatz wave (42 files).
- The `principia_*` packet naming: operatoris, virtualis, quanta, selector, sufficientia.

## Era VIII — CUCC (12-11 → 12-15)

Spine: `097d3e1f` XXIX CUCC (#906) → `c856e376` DIAGONALIS/DIODORUM (#908) → `4f36fefe` SEMICONDUCTORUM/DAEMONIS (#913) → `4830c1ee` XXX "returning carrier" (#927; donors #912, #914–#926) → `0a31450f` XXXI SYNTHESIS (#931; #928–#930) → `58fc90ef` wiki bookkeeping (#932).

Discoveries:
- **CUCC coined**: CNJ-01, SUCC×FUCC∼CUCC := im(s,f) (`80c48200`, PR #887, 12-11). The fellowship roles Frodo/Sam/Sméagol/Gollum/Ring come from SOCIETATIS (`a548169f`); "Gandalf" first appears in `213bdbe9`.
- COMPLETIONIS CP-01–05, where "objective observer = complete CUCC" is an author-directed designation (`2f1a68f3`, PR #905). DAEMONIS DM-01–07 covers safe forgetting (`1c5a89c2`, PR #911). The CUCC contract is `docs/CUCC.md` (`6f8f335b`).
- GANDALF (#921), `64ff5953`/`ea1661b8`/`d2200afc`: SUCC_w = E_A^*M_cE_B and FUCC_w = SUCC_w^*, the marked quarter-turn, and the objective algebra on the Collatz carrier as a criterion.
- UNITATIS (#926, `6cf431d4`): UC-01, the terminal quotient with arrow faithfulness; UC-02, the retrievable/lost information split and amplitude defect ledger; UA-01–06.
- Main XXX records an **external** Lean RH proof claim (Alpöge, 2026-11-20; not replayed). Older "RH remains open" lines are reinterpreted as historical SUCC-route statements.

## Superseded, refuted or withdrawn (with receipts)

| Item | Fate | Receipt |
|---|---|---|
| O08 "zero residual invalidates observation" | REFUTED | b(6)=0 with a(6)=1 (FOUNDATIONS §2) |
| O12 / O13 pointwise ⇔ global positivity | REFUTED | t⁴ Gram det −192; 1−cos t |
| O294 | REFUTED → UNVERIFIED (no receipt) | merge `2ffd90a5` message |
| O236 Gaussian moat bound | relabelled EXTERNAL CLAIM | merge `7c8b59cf` |
| O-ID collision O321+/O333+ | renumbered O333–O471 | merge `52d2c02b` |
| O581 uniform plateau horizon | REFUTED | n-state delayed ladder stabilizes at n−2 (`docs/CLAIM_LEDGER.md:1205`) |
| O583 | REFUTED (positive statement holds) | stable suffix closure gives descent (`docs/CLAIM_LEDGER.md:1207`) |
| DeepSeek effective-density lemma | quarantined REFUTED | merge `ec2fbe32` |
| "agree only at (2,1)" | superseded by golden locus TG-11 | `docs/OPERATIONAL_TRIANGLE.md:194` |
| PCR-09 | superseded by PCR-27 | `docs/CLAIM_SUPPLEMENT_POSITIVE_CARRIER.md:24` |
| HT20 (liminf ≥ 2) | superseded by MXXI-13 (≥ 5) | `docs/CLAIM_SUPPLEMENT_MAIN_XXI.md:89` |
| XC-12(B)–(D), XP round-1 claims | WITHDRAWN | `docs/CLAIM_LEDGER.md` Main XXX section (anchors 5/7, 11/7, 1/5; XP-13 countermodel) |
| Universal "every omission spoils future predictions" | REFUTED | persistent hidden register (`docs/AXIOM_OF_INFORMATION_CONSERVATION.md`) |
| Older "RH remains OPEN" lines | reinterpreted as historical | external claim, `docs/integration/main_xxx/CLAIM_AUDIT.md:117–130` (UNCHECKED here) |

## Buried results (proved early, later re-derived or treated as new without citation)

1. **Coarsest common refinement of two reports.** Kernel-checked on 2026-10-13 as `formal/EODCS_CausalDescent.lean:88` `observation_pair_universal` (PR #46). Its docstring carries the CNJ-01 caveat that a physical sensor for the pair is not asserted. It was re-proved on paper as CNJ-01 (Dec 11, PROVED LOCAL) and CP-03 (Dec 12, DISCLOSED) without citation.
2. **Dynamic descent through the kernel pair.** The criterion appears first in the Oct 10 traps note §4. It was kernel-checked in `EODCS_CausalDescent.lean:56` (Oct 13), `InstituteCausal.lean:36` (Oct 18, #178) and `FutureSafeForgetting.lean:46` (Oct 18, #179), and reused correctly in PO-Q1 (Nov 13). It was then re-derived as CNJ-01 dynamics, CP-03, DAEMONIS DM and UC-01 with paper labels. None of `docs/CUCC.md`, CONIUNCTIONIS, COMPLETIONIS, DAEMONIS or UNITATIS cites any of these Lean files or Principia Observatoris (grep count 0).
3. **Refinement bound.** O582 (Oct 13) proves n−b strict refinements, with sharpness. The Dec layer states only the weaker |R|−1 (CNJ-01, CP-03, fellowship rule). O52 (Oct 10) already had |X|−1.
4. **Nerode plateau.** `EODCS_NerodePlateau.lean:84` (Oct 13) is the stabilization step of the CNJ-01 refinement c_{n+1}=(c_n,c_n∘T).
5. **Holonomy descent.** `EODCS_CausalDescent.lean:153` `cover_descent_iff_holonomy_fixed` (Oct 13) is the formal ancestor of the DAEMONIS "spanning tree + fundamental loops" anchor control and the UA-02/03 edge-memory holonomy.
6. **Decoder ⇒ fiber constancy.** O50 (Oct 10) and `RealityPin.lean:128` (Oct 22) are the information-conservation "mathematical contract" (Dec 6). The AIC doc cites neither.
7. **Yoneda arrow faithfulness.** The Oct 10 note §4 names Yoneda faithfulness as the next obligation. It was discharged the next day: O210–O222 (PR #22, `docs/CLAIM_LEDGER.md:747–759`, `docs/ARCHITECTURE.md:426–444`) proves the restricted-Yoneda faithfulness criterion O212 (precomposition by lawful contexts), source-coalgebra morphisms and goal-labelled bisimulation with rank preservation, and the delayed-merger countermodel O220. UC-01 (Dec 14) gives the dual criterion (postcomposition by continuations plus tests) and the terminal descended-action quotient without citing O210–O222.
8. **CP-05 backward coverage lemma.** "Collatz for multiples of 3 ⇔ Collatz" is a complete, correct proof (rechecked to n ≤ 200000) but sits inside a row labelled OPEN.

## Renaming lineage of the central object (see dictionary.md)

The same object was named in turn:
1. observational kernel pair (Oct 10)
1a. restricted-Yoneda faithfulness / source-coalgebra bisimulation, O210–O222 (Oct 11)
2. carrier-indexed observation pair / causal descent (Oct 13)
3. institute quotient / future-safe forgetting (Oct 18)
4. Reality Pin observable equivalence (Oct 22)
5. Principia Observatoris exact quotient PO-Q1 (Nov 13)
6. SUCC × FUCC ∼ CUCC realized image (Dec 11)
7. objective observer = complete CUCC (Dec 12)
8. UNITATIS terminal joint object (Dec 14)

## Era IX — Principia Rigiditatis and the off-main stack (12-15 → 12-18, not on main)

Forty-one open PRs (#933–#973), 75 commits, 59 new packets, +94,309 lines. None is merged. Structure (B1): #933 Objectivitatis I–VII (7 commits) and #944 Grammatica (1 commit) fork from main independently; #934 Assimilatio Frobenii (21 commits) forks from main; #935–#973 form one linear chain that branches from #934 at 3e93efce, leaving #934's last 8 commits (320a0b24..40399ba0, eight packets: triadis_adjoint, periodi/numerorum/metricae/memoriae/filorum/automatorum causalium, campi_virtualis) outside the chain.

Arc, in four movements:
1. **Frobenius and multiclock (12-16, #934–#935).** Scaling-site prime clocks, completed characteristic-zero Hodge test, multiclock activation across log 3 and log 4, computer-assisted Weil positivity across the first prime contacts (CV-06, AM-05, RM-05), parity-gated affine Hodge theory, adelic Pisot anchors, authenticated P/Q routing compensation, three-frame adjoint closure. Strongest new results: RM-01 Schur-flow law, RR-04 measure-rigidity dichotomy, HP-04 Collatz word commutation.
2. **Holographic and causal series (12-17, #936–#958).** Worldsheet geometry, Gaussian carrier (GCF-03 positive mixture for the BBP tail), Weil–BBP transport, null conductors, transverse Green stress, action quantization, Pascal carry filtration and four binary cuts (mixed history action A_B = Σ(2B−max(n,m))⟨g_n|g_m⟩), adelic vacuum and rank, holographic interference, closure and recursion, Oily–Pascal duality, Einstein/dynamics/matter readings. Nine open targets here are each equivalent to π normality.
3. **Chemistry and reciprocity (12-17, #959–#963).** Theta ground state, BBP winding, common-N BBP–Collatz seam, quadratic adelic transport, marked feedback and Yoneda sewing, zero-seed Haar conjugacy (VC-01 re-proves main's BC-0).
4. **Rigiditatis (12-18, #964–#973).** Acquisition, relative work, Mangoldt damping, inclusion, anti-focusing, origin passport, signed two-rate coherence (#970), Riesz–Pascal bank (#971: RP-01 amplification, RP-05 open), Lorentz–Radialis (#972: LR-05 open), Mahler–Radialis (#973: MR-04 identity, open mixed-flux bound). The goal contracts to one inequality, stated three times (CURRENT_FRONTIER.md §1.3).

Lineage of the frontier object: main's one-rate LC-07 target F_B(u) ≤ B^{o(1)} (12-07) → two-rate joint transform C1/C2 (#970) → signed Riesz bank E_{B,L} (#971) → coherent radial deficit Δ^U (#972) → mixed radial–binary flux M(r,q) (#973). Each step is an exact rewriting.

## Era timeline at a glance

| Era | Dates | Main target | Key first-parent merges |
|---|---|---|---|
| 0 | before 10-10 | RH (imported) | FuckingRH ba075348 |
| I | 10-10 → 10-11 | foundations | 19656e98, 4de6d501, 68b33157 |
| II | 10-12 → 10-13 | descent, Lean | 7c8b59cf, 2ffd90a5, 52d2c02b, 6e0d88f1 |
| III | 10-14 → 10-21 | Weil/Hilbert/Schur | 03db4420 … b116841f |
| IV | 10-22 → 10-26 | π turn | e648df3e, 1e3a453e, 6dd80730 |
| V | 10-28 → 11-01 | memory, triangle | 8c42cc47 … 81045770 |
| VI | 11-03 → 11-16 | forges, Haar, Observatoris | a673ec95 … 81be6b89 |
| (gap) | 11-16 → 12-08 | research continues off main | — |
| VII | 12-08 → 12-10 | Principia Magna, TARGET PS | a050f794, 40a20286, 129234ac |
| VIII | 12-11 → 12-15 | CUCC, Collatz | 097d3e1f … 58fc90ef |
| IX | 12-15 → 12-18 | Rigiditatis (off main) | open PRs #933–#973 |
