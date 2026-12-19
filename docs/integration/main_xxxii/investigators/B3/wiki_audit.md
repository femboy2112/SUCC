# B3 · Wiki audit (OPERATION BIBLIOTHECA ALEXANDRINA)

Snapshot: wiki clone `/home/claude/succ-wiki` @ `a88e32c` (57 files, 25 commits); main `58fc90ef` (PR #932).
Scratch evidence: `/home/claude/scratch/B3/{wiki_inv.py,wiki_inv.json,sample.py,sample_resolved.json,pinned.txt}`.
Machine-readable sample: `wiki_status_sample.jsonl` (this folder).

## 1. Headline findings

1. **The wiki is in good shape on links.** 0 genuinely broken links. 302 distinct commit-pinned links
   (`/blob/<sha>/…`, 407 occurrences) all resolve (`git cat-file -e sha:path`) and every pinned sha is an
   ancestor of main; every pinned path also still exists on main. The only parser hit (`](b)`) is LaTeX
   `\left[\left[D\right]\right](b)` in Diagrammatic-Mathematics-and-Gedanken.md:27, not a link.
   Every page is reachable from Home/_Sidebar/_Footer.
2. **The wiki is reproducible *from* main only in one direction.** main ships `docs/wiki/` (a rendered
   copy with wiki links rewritten to repo-relative links), the renderer `docs/integration/main_xxxi/wiki.py`
   (REV `a88e32c5`) and an incremental git bundle. I ran the renderer in a scratch worktree at 58fc90ef
   against the clone: it passes (`57 pages, 1033 navigation links, 407 historical references, 292
   registered entries`), i.e. **docs/wiki == render(wiki@a88e32c)** byte-for-byte, and the bundle verifies
   (`is okay`, tree `e5a83d20…`). But: the bundles are *incremental* (`main_xxxi/wiki.bundle` requires
   `57f3a9b`; `main_xxix/wiki.bundle` requires `72256e15`), so **the native wiki cannot be rebuilt from
   main alone** — the prerequisite commits (Oct-28 era and the Dec-10 rebuild `6a00251`/`72256e1`) live only
   in the wiki repo. The rendering transform (`[[Label|Page]]` → `[Label](Page.md)`) is lossy in reverse.
   The authoring direction is wiki → main, which inverts the repo's own "the repository wins" rule.
3. **The math check is not reproducible from main.** WIKI_PUBLICATION_MANIFEST.md:17 and :49 cite
   "SMPTeX `math_guard.py --strict-portable` reports 0 issues on every changed page", but no
   `math_guard.py` exists anywhere in main 58fc90ef. My own balance check (code fences stripped,
   `$\`…\`$` removed, `$$` pairs, `\(`/`\[` balance, per-line odd `$`) finds **0 unbalanced delimiters**.
   However 5 pages (Dec-10 rebuild) use bare `$…$` instead of the `$\`…\`$` convention adopted in Oct
   (commits `d9e7f1f`, `029f9b9` "backslash-escape mangling"): Authenticated-BBP (77 spans), SUCC-FUCC-Duality
   (82), Frontier-Ladder (72), Talisman (20), Brick-Graph (9). 19 of these spans contain `\{ \} \, \|`
   — precisely the escapes the Oct commits documented as mangled by GitHub's markdown pass (e.g.
   `x_n=\{U_n\}` in Authenticated-BBP-and-Selected-Winding.md:36). **Rendering not verified live** (I did
   not fetch github.com); treat as a latent rendering hazard, and these pages were not "changed pages" in
   XXX/XXXI, so the cited guard probably never ran on them.
4. **Statuses on the wiki track main closely.** In a sample of **48 statements** (§4), 41 match their
   canonical source; 0 are status inflations of a headline problem. Discrepancies are minor:
   label compression (PA-04), two internally contradictory table cells on TARGET PS ⇔ normality
   ("equivalence PROVED" vs PROOF_SPINE.md:17 "Conditional paper theorem"), a missing "OBSERVED,
   range-bounded" qualifier on SX-02's 2.21%, a mis-cited claim ID + superseded rationale on the log
   moat (PSF-14 / exponent 15/2 vs ledger's exponent 8), and **RH framing drift**: ~20 pages built on
   Dec 10 say flatly "RH is OPEN" while Home/Riemann-Connection/What-SUCC-Has (and RH_HANDOFF.md:14) record an
   external machine-checked Lean proof (not replayed; `RH_PROVED`=NO means "not by SUCC"). Main itself
   still says "RH OPEN" in README.md's status table and `docs/integration/main_xxxi/README.md`, so this is a
   terminology inconsistency inherited from main, not a wiki-only error. (I did not and cannot verify the
   external claim; it post-dates my knowledge.)
5. **Duplicates.** `Glossary.md` is a legacy edition: 199 of its 206 long sentences are verbatim in
   `Glossary-and-Notation.md` (it says so at line 3). `What-We-Have-and-Have-Not-Proved.md` is a 69-word
   redirect stub. The Main XXX/XXXI headline tables are restated on ≥6 pages (Home, What-SUCC-Has,
   Theorem-Status, Current-Research-Frontiers, Vol IV–VII, Origin-Crosswalk), so every future edition must
   edit the same facts in 6+ places — the main source of drift risk. Overlapping Oct-28 legacy pages:
   What-Is-SUCC vs Start-Here; Navigating-the-Research vs Historical-and-Technical-References.
6. **Frontier can't reflect the open stack.** The 41 open PRs #933–#973 (tip `c5085e61`; 313 files, +73,433
   lines, ~49 new research dirs) are not in main; the stack touches no wiki/README/math_memory file
   (`git diff 58fc90ef c5085e61 -- docs/wiki README.md docs/math_memory` is empty; only `docs/CLAIM_LEDGER.md`
   and tests outside research/). The wiki's "current frontier" is therefore accurate only as of 2026-12-15.
7. **A wiki page claims authority.** The-Frontier-Ladder-R0-R1-and-TARGET-PS.md §8 is titled "The frontier
   status table (authoritative)" and was last edited Dec 12 (Main XXIX); this contradicts the wiki-wide
   rule that the repository ledger wins.

## 2. History of the wiki (git log, 25 commits)

| Era | Commits | What happened | Author field |
|---|---|---|---|
| Seed | `ec8dce3` 10-28 | Initial Home page | Leah |
| I · Oct-28 explanatory guide | `531e4a2` (+2542 lines, 12 files), `00b9581` (Journey guide, author provenance ledger; Blind Men, RH Mountain I/II, Strategy, Brick Graph, Why-Pi) | Human-readable explainer + intuition narratives | femboy2112 |
| I · Oct-28 math portability | `84e1ab5`, `029f9b9`, `d9a009f`, `d9e7f1f` (517 lines), `376e709`, `90e7f4e`, `ae31f66` | Convert all math to `$\`…\`$` / ```` ```math ```` / `\lt \gt`; correct Collatz signal f | femboy2112 |
| II · Main XXVIII rebuild | `ed0b171` 12-10 (honest scoreboard), `6a00251` (52 files, +5111/−787: encyclopedia + bookset Vol 0–III), `72256e1` (one linear reading path) | Public baseline `72256e15` | femboy2112 |
| III · Main XXIX staged | `509acf9` 12-12 (30 files: Vol IV–VII, origin crosswalk) + 9 small Codex commits to `57f3a9b` | Staged, not published (no wiki write credentials; WIKI_PUBLICATION_MANIFEST.md Main XXIX section) | Codex |
| IV · Main XXX | `f68d4d2` 12-14 (13 files) | Fast-forward published | femboy2112 |
| V · Main XXXI | `a88e32c` 12-15 (8 files) | Published; recorded by PR #932 (`06a95ba3`, "docs: record the published Main XXXI wiki edition") | femboy2112 |

Page birth: 9 pages survive from era I (`531e4a2`/`00b9581`), 1 from `ed0b171`, 4 Bookset IV–VII from `509acf9`,
the rest from `6a00251`. 27 pages were last touched on 12-10 (era II) and have not been revised for Main
XXIX–XXXI; 18 were touched in 12-12/14/15 editions.

## 3. Sync mechanism (main ↔ wiki) as found

- `docs/WIKI_PUBLICATION_MANIFEST.md` (per edition: native revision, tree, bundle range, link counts,
  provenance counts, checks, publish recipe).
- `docs/integration/main_xxix|main_xxx|main_xxxi/{wiki.py,wiki.bundle}`: three copies of the same renderer
  differing only in `REV` (manifest says "the Main XXX renderer with the revision updated"); each bundle is
  incremental.
- The renderer validates: every `[[link]]` target exists; every `/blob/main/` path exists in the checkout;
  every pinned `sha:path` exists (`git cat-file --batch-check`); reachability from Home/_Sidebar/_Footer;
  crosswalk completeness vs `docs/principia/PACKETS.md`; and that `docs/wiki/*.md` equals the render.
- Not validated: math rendering (external `math_guard.py`), status agreement with the ledger,
  duplicated-fact consistency across pages, links to sections (`#anchors`) inside main documents.
- `docs/wiki/` was changed in 10 main commits (6f8f335b 12-12 … 06a95ba3 12-15).

## 4. Status comparison sample (48 statements)

Verdict key: MATCH; MINOR (wording/qualifier/label compression, no change of truth value);
MISMATCH (label differs in a way a reader could act on); FRAMING (terminology drift shared with main).

| # | Statement | Wiki (page:line) | Canonical (path:line) | Verdict |
|---|---|---|---|---|
| 1 | SX-01 exact-transport gate, PROVED LOCAL | What-SUCC-Has:23 | integration/main_xxxi/CLAIM_AUDIT.md:191 | MATCH |
| 2 | SX-02 "2.21% of deep near-misses are local-only" | What-SUCC-Has:32 | CLAIM_AUDIT.md:198 "OBSERVED, range-bounded" (odd seeds 3..500000) | MINOR: qualifier dropped on this page (kept in Vol VI:219) |
| 3 | SX-04 refutes first-deep-near-miss firing | What-SUCC-Has:23 | CLAIM_AUDIT.md:202 | MATCH |
| 4 | RN-01–74 PROVED LOCAL; RN-06 refutes one-block descent | What-SUCC-Has:24 | CLAIM_AUDIT.md:31–33 | MATCH |
| 5 | RN-06 Mersenne refutation | Theorem-Status:17 | CLAIM_AUDIT.md:33 | MATCH |
| 6 | OR-01 universal central-node exact-two descent, 5/6 | What-SUCC-Has:25 | CLAIM_AUDIT.md:70 | MATCH |
| 7 | OR-04/05 integer-cycle count via Π₀; Knight exclusion | What-SUCC-Has:26 | CLAIM_LEDGER.md:13 | MATCH |
| 8 | OR-07 uniform projector-vanishing OPEN | What-SUCC-Has:26 | CLAIM_AUDIT.md:81 | MATCH |
| 9 | DI-05 BBP orbit ≡ π digit orbit; decay OPEN | What-SUCC-Has:27 | CLAIM_LEDGER.md:14 | MATCH |
| 10 | PA-04 completed-Weil/Yoneda pinbed | What-SUCC-Has:28 "CONDITIONAL" | CLAIM_AUDIT.md:120 "PROVED LOCAL / CONDITIONAL" | MINOR (downward compression; equivalence via Bombieri Thm 2 is proved) |
| 11 | PX-01/09/10 hard negatives; no physical ER=EPR | What-SUCC-Has:35 | CLAIM_AUDIT.md:57–66 | MATCH |
| 12 | XC-01/02 minimal source; split exact M∈{3,5,7}, fails M=9 | What-SUCC-Has:49 | CLAIM_LEDGER.md:30 | MATCH |
| 13 | XC-03 V_j(3)→0 ⇔ Collatz; criterion | What-SUCC-Has:50 | CLAIM_LEDGER.md:31 | MATCH |
| 14 | XC-04 pressure ⇔ eventual periodicity | What-SUCC-Has:51 | CLAIM_LEDGER.md:32 | MATCH |
| 15 | XC-14 radix-four Tao analogue false | What-SUCC-Has:52 | CLAIM_LEDGER.md:38 | MATCH |
| 16 | XC-C1 CONJECTURE; XC-08 CONDITIONAL on FSM_4 | What-SUCC-Has:66 | CLAIM_LEDGER.md:34, 39 | MATCH |
| 17 | RO-24 cert / UC-J4 PROVED-FINITE calibrations | What-SUCC-Has:53 | CLAIM_LEDGER.md:84, 96 | MATCH |
| 18 | XP flywheel verdict | What-SUCC-Has:54 | CLAIM_LEDGER.md:54 | MATCH |
| 19 | NS-03 / XP-C1 dual labelling | What-SUCC-Has:55 | CLAIM_LEDGER.md:50 | MATCH |
| 20 | XB-01 seed-blindness BOUNDARY | What-SUCC-Has:56 | CLAIM_LEDGER.md:62 | MATCH |
| 21 | XB-02 fixed rational mutations | What-SUCC-Has:57 | CLAIM_LEDGER.md:63 | MATCH |
| 22 | XB-03 lock depth, CONDITIONAL on Mahler/ZZ | What-SUCC-Has:58 | CLAIM_LEDGER.md:64 | MATCH |
| 23 | XB-05 density wall | What-SUCC-Has:59 | CLAIM_LEDGER.md:66; PI_NORMALITY_FRONTIER.md:39 | MATCH |
| 24 | UNITATIS UC/UA DISCLOSED | What-SUCC-Has:60 | CLAIM_LEDGER.md:74 | MATCH |
| 25 | GA-19–22 conditional on Bourgain–Chang | What-SUCC-Has:75 | CLAIM_LEDGER.md:103 | MATCH |
| 26 | Hurwitz detector = relabeling | What-SUCC-Has:74 | CLAIM_LEDGER.md:102 | MATCH |
| 27 | ND-04 RH-equivalent reformulation | What-SUCC-Has:76 | CLAIM_LEDGER.md:100 | MATCH |
| 28 | NEGATIVORUM strong verdict NOT SUPPORTED | What-SUCC-Has:73 | CLAIM_LEDGER.md:101 | MATCH |
| 29 | TRANSDUCTIONIS E16 receipt wrong ×100 | What-SUCC-Has:43 | CLAIM_LEDGER.md:107 | MATCH |
| 30 | PD/PV/RP physics vacuous under Collatz | Theorem-Status:45 | CLAIM_LEDGER.md:98 | MATCH |
| 31 | Multiples of three suffice (PROVED-LOCAL reduction) | Theorem-Status:65 | COLLATZ_FRONTIER.md:19 | MATCH (independently rechecked: 2 generates (Z/9)^×; exact check n≤2·10⁵, 0 failures). Elementary/likely CLASSICAL — flag for originality audit |
| 32 | same, cited to CP-05 | Theorem-Status:65 | principia_completionis/README.md:58 lists "CP-05 … Collatz coverage — OPEN" | MINOR: canonical-internal ambiguity (CP-05 row = coverage OPEN; frontier cites CP-05 for the proved reduction) |
| 33 | TARGET PS definition | Glossary-and-Notation:413 | principia/PROOF_SPINE.md:94–96 | MATCH (b=16) |
| 34 | TARGET PS ⇔ normality | Frontier-Ladder:88 "equivalence proved, inequality open" | PROOF_SPINE.md:17 "Conditional paper theorem" | MISMATCH (table cell inflates; same page §6:62 says CONDITIONAL) |
| 35 | same | Theorem-Status:118 "CONDITIONAL theorem (equivalence PROVED, inequality OPEN)" | PROOF_SPINE.md:17 | MINOR (self-contradictory label) |
| 36 | SP3 deficit ≥ 12−16 log 2, insufficient | Frontier-Ladder:89 | principia/SELECTED_PAIR_ESTIMATE.md:76 | MATCH |
| 37 | R1 from positive lower density of middle-half returns | Frontier-Ladder:90 | PROOF_SPINE.md:116 | MATCH |
| 38 | normality ⇒ CH_k ⇒ CH ⇒ R1 ⇒ R0, "every implication strict" | Theorem-Status:187 | PI_NORMALITY_FRONTIER.md:659, 714 (controls per rung) | MATCH (read_statement; strictness witnesses not rechecked) |
| 39 | Four-pole zero-seeded source contract | Theorem-Status:129 | README.md:47 | MATCH |
| 40 | U_n+T_n=16ⁿπ/16, 0<T_n<r(n+1)/15 | Theorem-Status:96 | README.md:53 | MATCH (rechecked r(n)>0 and decreasing for n<3000 exactly; tail bound follows) |
| 41 | DM-08 Demonis focusing CONDITIONAL | Frontier-Ladder:98 | CLAIM_LEDGER.md:164–165 | MATCH |
| 42 | IC-07 raw gravitational contrast UNRESOLVED | Frontier-Ladder:96 | CLAIM_LEDGER.md:165 | MATCH |
| 43 | "RH is OPEN (RH PROVED: NO)" on Dec-10 pages | Glossary-and-Notation:3 (+~20 pages) | RH_HANDOFF.md:14 (external machine-checked proof recorded, not replayed) | FRAMING (stale relative to Main XXX record; main's README also says OPEN) |
| 44 | External Lean RH proof, not replayed | Home:40 | RH_HANDOFF.md:7–18 | MATCH |
| 45 | μ(π) ≤ 7.103205334137 | Pi-Normality:192 | CLAIM_LEDGER.md:64 | MATCH |
| 46 | Log moat N−(log₈N)/14 "PROVED (LOCAL) given μ<15/2 … PSF-14" | Pi-Normality:178, 186–194 | CLAIM_LEDGER.md:1379–1380 "PROVED but logarithmic"; :1400–1405 strengthening round: barrier is exponent 8 not 15/2, "CONDITIONAL, not open"; CLAIM_SUPPLEMENT_PI_SELECTED_PHASE.md:23 PSF-14 = normality OPEN | MISMATCH (wrong claim ID cited; superseded rationale; main itself labels the moat both PROVED and CONDITIONAL) |
| 47 | Objective observer = completion, not omniscience | Home:5 | CUCC.md:76 | MATCH |
| 48 | OR-01 supersedes finite "exact-two through height 80" | Vol VI:225 | CLAIM_AUDIT.md:72 | MATCH |

Totals: MATCH 41 (of which 31, 38, 40 carry recheck notes) · MINOR 4 (2, 10, 32, 35) · MISMATCH 2
(34, 46) · FRAMING 1 (43, a family of ~20 pages). No sampled wiki statement promotes
universal Collatz, π normality, TARGET PS, R0/R1, physical ER=EPR or an SUCC proof of RH.

Sampling bias (honest): 28/48 statements come from the Main XXX/XXXI scoreboard, which was written
directly from the claim audits and is the best-maintained page; older concept pages (Dec 10) were
sampled less (items 33–46) and produced all the substantive discrepancies. A full audit should weight
the 27 pages untouched since 12-10.

## 5. Stale frontier statements (pages not updated after Main XXVIII/XXIX)

- Frontier-Ladder §8 "authoritative" table (last edit 509acf9, Main XXIX era) — no Main XXX XB-01..05 rows
  (seed-blindness, density wall), which bear directly on R0/R1/TARGET PS.
- 27 pages last edited 2026-12-10, including Carriers-and-Lawful-Transport, Proof-Access-and-Method,
  The-Finite-Observer, The-Genesis-Intuition, Information-* and Causality pages — none mention CUCC,
  which main made "the foundational contract" on 12-12 (`6f8f335b`).
- `Historical-and-Technical-References.md` and `Navigating-the-Research.md` describe the math_memory
  catalog / MM-graph as the retrieval layer; those artifacts are themselves stale (see retrieval_audit.md).

## 6. Page inventory (57 files)

"In" counts distinct pages linking in (including _Sidebar/_Footer); "Repo links" splits `/blob/main/…`
from commit-pinned links; "Broken" excludes pinned links (all verified) and the LaTeX false positive.
Math columns: `$\`…\`$` inline spans / ```` ```math ```` fences / bare `$…$` spans.
| Page | Title | Purpose | Audience | Words | In | Out (wiki) | Repo links (main / pinned) | Broken | Math: $`..`$ / ```math / bare $..$ | Last edit | Created |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Authenticated-BBP-and-Selected-Winding | Authenticated BBP and Selected Winding | concept article | expert | 1745 | 17 | 10 | 0 / 0 | 0 | 0 / 5 / 77 (10 escape-sensitive) | 6a00251:2026-12-10 | 6a00251 |
| Bookset-Origin-Crosswalk | PRINCIPIA · Origin crosswalk | provenance index: origin PR -> pinned manuscript (300 pinned links) | reference | 14460 | 7 | 14 | 8 / 292 | 0 | 18 / 0 / 0 | a88e32c:2026-12-15 | 6a00251 |
| Bookset-Supplement-Physics-Metaphor-Bodies | Bookset Supplement — The Physics-Metaphor Bodies | bookset supplement (physics metaphors) | intermediate | 2163 | 7 | 13 | 0 / 0 | 0 | 5 / 0 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Bookset-Vol-0-The-Ancestral-Root | Bookset Vol. 0 — The Ancestral Root | bookset volume | intermediate | 2904 | 4 | 13 | 11 / 0 | 0 | 81 / 8 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Bookset-Vol-I-Principia-Observatoris | Bookset Volume I — Principia Observatoris | bookset volume | intermediate | 3998 | 11 | 15 | 21 / 0 | 0 | 123 / 5 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Bookset-Vol-II-Genesis-to-Proof-Spine | Bookset Volume II — From Genesis to the Proof Spine | bookset volume | intermediate-expert | 3431 | 18 | 15 | 0 / 0 | 0 | 94 / 12 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Bookset-Vol-III-The-Gamma-Coupled-Program | Bookset Volume III — The Gamma-Coupled Program | bookset volume | expert | 5213 | 17 | 24 | 0 / 0 | 0 | 91 / 7 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Bookset-Vol-IV-CUCC-and-the-Fellowship | IV · Three views of one arithmetic event | bookset volume (current research) | intermediate-expert | 2987 | 13 | 6 | 13 / 16 | 0 | 76 / 4 / 0 | f68d4d2:2026-12-14 | 509acf9 |
| Bookset-Vol-V-Geometry-and-Observers | V · What moves when the arithmetic stays fixed? | bookset volume (current research) | intermediate-expert | 3564 | 10 | 5 | 17 / 34 | 0 | 67 / 5 / 0 | f68d4d2:2026-12-14 | 509acf9 |
| Bookset-Vol-VI-Collatz-and-Coverage | VI · Collatz and the missing integer | bookset volume (current research) | intermediate-expert | 4569 | 12 | 4 | 23 / 27 | 0 | 190 / 6 / 0 | a88e32c:2026-12-15 | 509acf9 |
| Bookset-Vol-VII-Whiting-Out-and-Pi | VII · Generating π and testing its digits | bookset volume (current research) | intermediate-expert | 2224 | 11 | 6 | 10 / 18 | 0 | 76 / 3 / 0 | a88e32c:2026-12-15 | 509acf9 |
| Carriers-and-Lawful-Transport | Carriers and Lawful Transport | foundations article | intermediate-expert | 3304 | 18 | 7 | 15 / 0 | 0 | 102 / 12 / 0 | 6a00251:2026-12-10 | 531e4a2 |
| Causality-Horizons-and-Causal-Proximity | Causality, Horizons, and Causal Proximity | concept article | intermediate | 1658 | 9 | 13 | 0 / 0 | 0 | 96 / 6 / 0 | 6a00251:2026-12-10 | 6a00251 |
| Current-Research-Frontiers | Current Research Frontiers | frontier / next tests | expert | 2907 | 7 | 16 | 22 / 0 | 0 | 42 / 1 / 0 | a88e32c:2026-12-15 | 6a00251 |
| Diagrammatic-Mathematics-and-Gedanken | Diagrammatic Mathematics and Gedanken | concept article (TLICA-style diagrams) | intermediate | 1587 | 4 | 11 | 0 / 0 | 0 | 24 / 4 / 0 | 509acf9:2026-12-12 | ed0b171 |
| Encyclopedia-of-Observational-SUCC | Encyclopedia of Observational SUCC | index of concept articles | all | 937 | 6 | 34 | 0 / 0 | 0 | 1 / 0 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Glossary-and-Notation | Glossary and Notation | reference: glossary (current) | reference | 5429 | 19 | 14 | 37 / 0 | 0 | 215 / 17 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Glossary | Glossary | legacy glossary (97% duplicate of Glossary-and-Notation) | reference | 4634 | 5 | 9 | 34 / 0 | 0 | 164 / 17 / 0 | 509acf9:2026-12-12 | 531e4a2 |
| Historical-and-Technical-References | Historical and Technical References | reference: how to trace results | reference | 1397 | 4 | 9 | 17 / 0 | 0 | 4 / 2 / 0 | 509acf9:2026-12-12 | 6a00251 |
| Home | Observational SUCC | entry/landing | lay | 953 | 11 | 12 | 11 / 0 | 0 | 0 / 0 / 0 | a88e32c:2026-12-15 | ec8dce3 |
| Information-Conservation | Information Conservation | concept article | intermediate | 1389 | 5 | 9 | 0 / 0 | 0 | 21 / 2 / 0 | 6a00251:2026-12-10 | 6a00251 |
| Information-Parallax-and-Hidden-Causal-Rails | Information-Parallax and Hidden Causal Rails | concept article | intermediate | 1891 | 6 | 13 | 0 / 0 | 0 | 98 / 7 / 0 | 6a00251:2026-12-10 | 6a00251 |
| Knowledge-Volume-and-Identification | Knowledge Volume and Identification | concept article | intermediate | 1305 | 8 | 10 | 0 / 0 | 0 | 69 / 4 / 0 | 6a00251:2026-12-10 | 6a00251 |
| Mathematical-Foundations-and-Prerequisites | Mathematical Foundations and Prerequisites | reading guide to foundations | intermediate | 1266 | 6 | 15 | 0 / 0 | 0 | 6 / 2 / 0 | 72256e1:2026-12-10 | 6a00251 |
| Navigating-the-Research | Navigating the Research | legacy Oct-28 navigation guide (overlaps References) | intermediate | 3952 | 8 | 4 | 37 / 0 | 0 | 41 / 12 / 0 | 6a00251:2026-12-10 | 531e4a2 |
| Observational-General-Relativity | Observational General Relativity | concept article (physics) | intermediate-expert | 3127 | 11 | 14 | 9 / 0 | 0 | 70 / 7 / 0 | f68d4d2:2026-12-14 | ed0b171 |
| Observer-Relative-Quantum-Mechanics | Observer-Relative Quantum Mechanics | concept article (physics) | intermediate-expert | 1356 | 8 | 11 | 0 / 0 | 0 | 76 / 7 / 0 | 6a00251:2026-12-10 | 6a00251 |
| Proof-Access-and-Method | Proof Access and the Method | method article | intermediate | 4682 | 17 | 4 | 32 / 0 | 0 | 96 / 13 / 0 | 6a00251:2026-12-10 | 531e4a2 |
| Reality-Carriers-and-the-Vacuum-Hierarchy | Reality, Carriers, and the Vacuum Hierarchy | concept article | intermediate | 1651 | 6 | 10 | 0 / 0 | 0 | 8 / 2 / 0 | 6a00251:2026-12-10 | 6a00251 |
| SUCC-FUCC-Duality-and-the-Gamma-Seed | SUCC–FUCC Duality and the Gamma Seed | concept article | expert | 1810 | 12 | 11 | 0 / 0 | 0 | 0 / 6 / 82 (6 escape-sensitive) | 509acf9:2026-12-12 | 6a00251 |
| Source-Authentication-and-Adversarial-Controls | Source Authentication and Adversarial Controls | method/concept article | intermediate | 1637 | 13 | 12 | 0 / 0 | 0 | 17 / 1 / 0 | 6a00251:2026-12-10 | 6a00251 |
| Start-Here-What-Is-Observational-SUCC | Start Here — What Is Observational SUCC | entry/on-ramp | lay | 1012 | 4 | 16 | 0 / 0 | 0 | 0 / 0 / 0 | 509acf9:2026-12-12 | 6a00251 |
| The-Blind-Men-and-the-Ladder | The Blind Men and the Ladder | author-intuition narrative (Journey) | lay | 2394 | 1 | 3 | 3 / 0 | 0 | 77 / 7 / 0 | 6a00251:2026-12-10 | 00b9581 |
| The-Brick-Graph | The Brick-Graph | technical appendix to Strategy | expert | 1722 | 3 | 9 | 0 / 0 | 0 | 57 / 2 / 9 | 6a00251:2026-12-10 | 00b9581 |
| The-Complete-PRINCIPIA-Bookset | The Complete PRINCIPIA Bookset | bookset table of contents | all | 2501 | 16 | 20 | 8 / 0 | 0 | 9 / 1 / 0 | a88e32c:2026-12-15 | 6a00251 |
| The-Extruded-Triangle-and-Information-Geometry | The Extruded Triangle and Information Geometry | concept article | intermediate-expert | 1362 | 6 | 11 | 0 / 0 | 0 | 53 / 6 / 0 | 6a00251:2026-12-10 | 6a00251 |
| The-Finite-Observer | The Finite Observer | foundations article | intermediate | 3708 | 17 | 4 | 24 / 0 | 0 | 94 / 15 / 0 | 6a00251:2026-12-10 | 531e4a2 |
| The-Frontier-Ladder-R0-R1-and-TARGET-PS | The Frontier Ladder: R0, R1 and TARGET PS | concept article: pi frontier ladder | expert | 1904 | 22 | 10 | 0 / 0 | 0 | 10 / 3 / 72 (3 escape-sensitive) | 509acf9:2026-12-12 | 6a00251 |
| The-Gamma-Operator-and-ER-EPR | The Gamma Operator and ER=EPR | concept article | intermediate-expert | 1552 | 13 | 13 | 0 / 0 | 0 | 38 / 4 / 0 | 6a00251:2026-12-10 | ed0b171 |
| The-Genesis-Intuition | The Genesis Intuition | author-intuition narrative | lay | 3823 | 6 | 5 | 14 / 0 | 0 | 152 / 21 / 0 | 6a00251:2026-12-10 | 531e4a2 |
| The-Law-of-Inferential-Dichotomies | The Law of Inferential Dichotomies | concept article | intermediate | 1391 | 10 | 10 | 0 / 0 | 0 | 57 / 4 / 0 | 6a00251:2026-12-10 | 6a00251 |
| The-Observer-and-the-Act-of-Observation | The Observer and the Act of Observation | concept article | intermediate | 1468 | 9 | 11 | 0 / 0 | 0 | 29 / 3 / 0 | 6a00251:2026-12-10 | 6a00251 |
| The-Oily-Macaroni-Principle | The Oily-Macaroni Principle | author-intuition article | lay-intermediate | 1271 | 5 | 13 | 0 / 0 | 0 | 104 / 6 / 0 | 509acf9:2026-12-12 | 6a00251 |
| The-Pi-Normality-Program | The Pi-Normality Program | concept article: pi program | intermediate-expert | 5548 | 25 | 7 | 31 / 0 | 0 | 211 / 18 / 0 | f68d4d2:2026-12-14 | 531e4a2 |
| The-RH-Mountain-I-The-Path-and-the-Places | The RH Mountain I — The Path and the Places | author-intuition narrative (Journey) | lay | 2083 | 3 | 2 | 0 / 0 | 0 | 106 / 8 / 0 | 6a00251:2026-12-10 | 00b9581 |
| The-RH-Mountain-II-The-Top-Hat-and-the-Rabbit | The RH Mountain II — The Top Hat and the Rabbit | author-intuition narrative (Journey) | lay | 2303 | 3 | 3 | 5 / 0 | 0 | 48 / 9 / 0 | 6a00251:2026-12-10 | 00b9581 |
| The-Riemann-Connection | The Riemann Connection | concept article: RH program and status | intermediate-expert | 4464 | 24 | 5 | 22 / 0 | 0 | 128 / 14 / 0 | f68d4d2:2026-12-14 | 531e4a2 |
| The-Strategy-Yoneda-Bricks | The Strategy — Yoneda Bricks | author-intuition narrative (Journey) | lay-intermediate | 2022 | 6 | 2 | 17 / 0 | 0 | 25 / 4 / 0 | 6a00251:2026-12-10 | 00b9581 |
| The-Talisman-and-the-Epistemic-Loop | The Talisman and the Epistemic Loop | concept article | intermediate-expert | 1944 | 5 | 10 | 0 / 0 | 0 | 12 / 7 / 20 | 509acf9:2026-12-12 | ed0b171 |
| Theorem-Status-and-Open-Problems | Theorem Status and Open Problems | status register (per-item) | expert | 3966 | 27 | 5 | 29 / 20 | 0 | 101 / 0 / 0 | a88e32c:2026-12-15 | 6a00251 |
| What-Is-SUCC | What Is SUCC? | legacy Oct-28 explainer (overlaps Start-Here) | lay-intermediate | 3266 | 9 | 8 | 30 / 0 | 0 | 59 / 17 / 0 | 509acf9:2026-12-12 | 531e4a2 |
| What-SUCC-Has-and-Has-Not-Proved | What SUCC Has — and Has Not — Proved | status scoreboard (primary) | all | 2967 | 34 | 9 | 8 / 0 | 0 | 45 / 0 / 0 | a88e32c:2026-12-15 | 6a00251 |
| What-We-Have-and-Have-Not-Proved | What We Have — and Have Not — Proved | redirect stub (moved) | - | 69 | 1 | 1 | 1 / 0 | 0 | 1 / 0 / 0 | 6a00251:2026-12-10 | ed0b171 |
| Why-Pi-The-Forge | Why π — The Forge | author-intuition narrative (Journey) | lay | 2747 | 4 | 3 | 4 / 0 | 0 | 46 / 5 / 0 | 6a00251:2026-12-10 | 00b9581 |
| Zero-Is-Not-One-Thing | Zero Is Not One Thing | concept article | intermediate | 1328 | 8 | 9 | 0 / 0 | 0 | 51 / 3 / 0 | 6a00251:2026-12-10 | 6a00251 |
| _Footer | _Footer | navigation chrome | - | 31 | 0 | 3 | 2 / 0 | 0 | 0 / 0 / 0 | 509acf9:2026-12-12 | 531e4a2 |
| _Sidebar | _Sidebar | navigation chrome | - | 56 | 0 | 16 | 0 / 0 | 0 | 0 / 0 / 0 | 509acf9:2026-12-12 | 531e4a2 |
