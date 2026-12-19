# B3 · Entrypoints and AI retrieval on main (58fc90ef)

Question under test: *can a new agent answer "what have we already proved that is relevant to problem X?"
quickly and correctly?* Short answer: **for the five flagship frontiers (Collatz, π/TARGET PS, RH, CUCC,
geometry) yes, in 2–4 file reads via README's routing table; for anything older than ~2026-12-09 or
off the flagship paths, no — the only working tool is `grep` over 13,204 research files.** The layer that
was built for AI retrieval (`docs/math_memory/`) is frozen at Main XII (2026-10-27) and does not know
CUCC, the PRINCIPIA packets or any Main XXIX–XXXI claim ID.

## 1. Entrypoint inventory

| File | Last change (main) | Role it claims | Finding |
|---|---|---|---|
| README.md (12.5 KB, 181 commits) | fd3a9e64 12-15 | Main XXXI landing + routing table "Start with a question" | **Best entrypoint.** Routes to CUCC.md, GEOMETRY_FRONTIER.md, COLLATZ_FRONTIER.md, principia/*, CLAIM_LEDGER, main_xxxi dossier, ROADMAP, RH_HANDOFF. Status table says "Completed Weil positivity / Riemann hypothesis — OPEN" without the external-proof caveat recorded in RH_HANDOFF.md:14. |
| AGENTS.md (28 lines) | 4a8e5817 **10-10** | Agent instructions | Points to FOUNDATIONS, METHOD, CLAIM_LEDGER, ARCHITECTURE, ROADMAP, RH_HANDOFF only. **Does not mention** README's routing table, CUCC.md, docs/principia/, docs/math_memory/, the wiki, the claim audits or the `principia_*` path-qualified ID convention. Its "Required validation" list is still the Oct-10 list. |
| CONTRIBUTING.md | 4a8e5817 10-10 | Contributor rules | Says "a claim ledger update" per PR; no mention of claim supplements vs packet ledgers vs integration claim audits, which is how claims are actually recorded now. |
| docs/ARCHITECTURE.md (118 KB, 82 commits) | fd3a9e64 12-15 | "Implementation map for Main XXIX" + Main XXX layer + ~60 dated append-only sections back to 10-12 | Accretion log, not an architecture. Heading at line 3 is still "Main XXIX". |
| docs/CLAIM_LEDGER.md (332 KB, 1,545 lines, 170 commits) | fd3a9e64 12-15 | Authoritative status | Newest-first editions at top (Main XXXI → XXIX), then ~1,400 lines of dated sections back to October. Authoritative but not queryable: no per-ID anchors; IDs are path-qualified only since Main XXX. Contains internal status disagreements (e.g. the log moat is "PROVED but logarithmic" at :1379–1380 and "CONDITIONAL, not open" at :1400–1405). |
| docs/CLAIM_INDEX.md (47 KB) | 6f8f335b 12-12 | Index of supplements | Lists supplements; not updated for Main XXX/XXXI. |
| docs/CLAIM_NAMESPACE_REGISTRY.json | fd3a9e64 12-15 | FQID namespaces (180) | Covers supplements; principia prefixes (RN, SX, OR, XC, …) are handled by path-qualification in prose, not by registry entries. |
| docs/math_memory/START_HERE.md | c99a8ff3 **10-27** | "AI/human research map" | Stale: says "This branch includes 23 typed concept nodes"; "The full consolidation is Claude's next task, not already finished here". |
| docs/math_memory/INDEX.md | 3d7837bc **11-11** | Front page, "Main XXIV" | Stale counts: claims 2,055 rows/179 namespaces (actual catalog 2,063/180); graph "51 referents, 60 relations" (actual 57 nodes/66 edges). |
| docs/math_memory/TOPIC_ATLAS.md | 6f8f335b 12-12 (4-line edit) | Natural-language → concept routing | Content is Oct-27/28 (genesis, Farey/Gauss, Oily, CPS). **0 mentions of CUCC / objective observer**, no PRINCIPIA, no Collatz frontier. |
| docs/math_memory/RELATION_GRAPH.json | 6f8f335b 12-12 (4-line edit) | Typed concept graph | 57 nodes, 66 edges, `coverage: MAIN_XII_EXPANDED_CROSS_BRANCH_2026-10-27`, baseline sha 6dd80730. Validator exists (`scripts/verify_math_memory_graph.py`). |
| docs/math_memory/CLAIM_CATALOG.json (2.7 MB) | fd3a9e64 12-15 | Generated claim-row catalog | **Reproducible**: `python3 scripts/build_math_memory.py --check` exits 0 in my scratch worktree (2,063 rows, 216 supplements, 5,233 source documents, 178 namespace warnings). But its scanner reads **only `docs/CLAIM_SUPPLEMENT_*.md` tables**; research packets are listed only as file hashes. None of SX-01, OR-01/04/07, XC-03, PA-04, XB-03, RO-24, UC-J4, NS-03, XP-C1, XC-14, GA-58, RN-71, DG-143 is in `claims[]` (tested). 134 rows have namespace `null`. Every row's authority is `UNCLASSIFIED_RAW`. |
| docs/principia/{README,REGISTRY,PACKETS,SOURCES.tsv,SOURCE_INDEX.jsonl,INGREDIENTS,PROOF_SPINE,SOURCE_PASSPORT} | 12-14/12-15 | PRINCIPIA library: origin/packet/file registry | Good **file-level provenance** (280+ origins, blob shas) and a curated proof spine for π. Not claim-level: no table of claim IDs → status. |
| docs/integration/main_xxviii/CONCEPT_CROSSWALK.md, main_xxix/CONCEPT_CROSSWALK.md | 12-10, 12-12 | Concept crosswalks (PR #856) | Useful, but nested inside dated integration dossiers; not linked from README or AGENTS.md; not refreshed for XXX/XXXI. |
| docs/integration/main_xxxi/{README,CLAIM_AUDIT,FRONTIER}.md | 12-15 | Current-edition authority | Clear and well-scoped. The "operative status" of donor claims lives here and in the ledger, not in packet files (donor files are byte-frozen) — so a reader who opens a packet directly sees **pre-correction** statuses. |
| docs/wiki/* (57) | 12-15 | Rendered reader's guide | Best human on-ramp; see wiki_audit.md. |

## 2. Five retrieval trials (simulated new agent, starting from AGENTS.md)

Cost counted as (file reads + searches). "Dead end" = a file read that did not advance the answer.

### Q1. "What is known about mixed second differences of carry functionals?"
- AGENTS.md → README (no route) → math_memory/INDEX + TOPIC_ATLAS (no entry for "mixed difference",
  "carry interaction") → CLAIM_INDEX (one unrelated hit: "mixed-lag tuples") → `grep -ril 'mixed
  (second )?difference'` → **35 markdown files**, 20 in research/. Relevant packets found only by grep:
  `research/2026-10-27/MIXED_LAG_PERIODIC_COERCIVITY.md` ("arbitrary mixed-difference order", uniform signed
  loss), `research/2026-12-07/interferentia_mixed_history/` (cited by chronological_tent/README.md:37),
  `research/2026-12-08/successor_carrier_square/POLYNOMIAL_PHASE.md:50` (fixed mixed differences give
  `Z_n=16^nPx−Q_n`, aliasing), `research/2026-11-05/critical_carry_jets/CRITICAL_CARRY.md:131` (mixed signs
  refute universal third-order positivity), plus the ledger's "Principia Noetheriana — selected carry
  interactions" (CLAIM_LEDGER.md:174).
- Cost ≈ 5 reads + 4 greps before any status is known; then one read per packet to get statuses.
  Dead ends: 4 (README, INDEX, TOPIC_ATLAS, CLAIM_INDEX). **No synthesis exists**; statuses are scattered
  over ≥5 packets with different vocabularies ("mixed lag", "mixed history", "carry interaction",
  "carry jets").

### Q2. "What is proved toward Collatz?"
- README routing row "Can every positive multiple of three be certified?" → docs/COLLATZ_FRONTIER.md
  (700 lines). Its "Status ledger (Main XXX)" (:651) and "Main XXXI" section (:692–700) answer the Dec-11…15
  work well. Cost: 2 reads (+1 for the claim audit to see operative corrections). Good.
- Gap: COLLATZ_FRONTIER links research only from 2026-10-29 (2), 11-20 (1), 12-09 (1), 12-11..14 (91).
  348 research markdown files mention Collatz (15 Oct, 75 Nov, 258 Dec). November Collatz packets —
  `collatz_parity_dual_category`, `source_first_bbp_collatz_parity`, `two_three_causal_transport`,
  `analytic_symbolic_gate` (all 11-18..11-22) — appear in **none** of CLAIM_LEDGER, CLAIM_INDEX,
  ARCHITECTURE, ROADMAP, COLLATZ_FRONTIER; only as file hashes in the catalog and as rows in the wiki
  origin crosswalk. A new agent would conclude Collatz work began in December.
- Contradiction met: the reduction "multiples of three suffice" is PROVED LOCAL at COLLATZ_FRONTIER.md:19
  citing CP-05, but the CP-05 donor ledger row says "OPEN" (principia_completionis/README.md:58) — the row
  covers coverage, not the reduction; the ID is overloaded.

### Q3. "Where is TARGET PS defined?"
- `grep -l 'TARGET PS'` → 146 markdown files. README mentions it in the status table without a link to the
  definition. Definition: docs/principia/PROOF_SPINE.md:94–96 (G_B, then the boxed statement).
  The wiki's Glossary-and-Notation.md:413 and its "Canonical name box" (:431) give the same statement
  and warn about two differently defined neighbouring estimates. Not in SOURCE_PASSPORT, math_memory or
  CLAIM_INDEX.
- Cost: 1 grep + 2 reads if you guess PROOF_SPINE; 3–4 otherwise. Consistent across sources (b=16). The
  equivalence status differs by source: PROOF_SPINE.md:17 "Conditional paper theorem" vs wiki tables
  "equivalence PROVED" (wiki_audit.md §4 #34–35).

### Q4. "Is RH proved, within SUCC or outside?"
- README status table: "OPEN". RH_HANDOFF.md:3–18: external Lean proof released 2026-11-20, certified by
  the Lean FRO/Mathlib Initiative (per the repo), not refereed, **not replayed**; SUCC `RH_PROVED`=NO.
  CLAIM_LEDGER Main XXX "External RH status" row and main_xxxi/CLAIM_AUDIT agree with RH_HANDOFF.
  `docs/integration/main_xxxi/README.md` donor table: "RH OPEN; RH_PROVED = NO".
- Cost: 3 reads. **Contradiction in terminology**: "RH OPEN" is used for "no SUCC proof" in README and the
  XXXI dossier, while RH_HANDOFF says RH has a publicly checkable machine-verified proof. The ledger
  explains ("Older 'RH OPEN' lines describe the SUCC route at their time") but README does not.
  (B3 did not verify the external claim.)

### Q5. "Where is the objective observer defined and what is proved about it?"
- README → docs/CUCC.md:21 (table row) and :74–84 ("a completion, not an oracle"; refines CP-03 by UC-01).
  Statuses: CP-03 DISCLOSED, universal native completeness OPEN (principia_completionis/README.md);
  UC-01–05 DISCLOSED, audit sound (CLAIM_LEDGER.md:74). Cost: 2–3 reads. Good.
- math_memory has **zero** coverage of CUCC (TOPIC_ATLAS 0 hits, RELATION_GRAPH 0 hits), although main
  made CUCC "the foundational contract" in 6f8f335b (12-12).

### Summary of trials

| Q | Reads+searches to first correct answer | Dead ends | Contradictions | Verdict |
|---|---|---|---|---|
| Q1 mixed second differences | ≥9 (no synthesis) | 4 | — | FAIL (grep-only) |
| Q2 Collatz | 2–3 for Dec work; Nov work unreachable except by grep/crosswalk | 0–1 | CP-05 overloaded | PARTIAL |
| Q3 TARGET PS | 1–4 | 0–2 | equivalence label | PASS |
| Q4 RH | 3 | 0 | "OPEN" vs external proof | PASS with confusion |
| Q5 objective observer | 2–3 | 0 | — | PASS (math_memory useless) |

## 3. docs/ sprawl measurement

- docs/: 1,189 files, 44 MB; top level 327 files (+12 dirs) = 6.1 MB.
- Top-level classification (`/home/claude/scratch/B3/docs_classes.json`):

| Class | Files | Bytes | Reached in 1 hop from an entrypoint* |
|---|---|---|---|
| CLAIM_SUPPLEMENT_* | 216 | 1.06 MB | 26 |
| integration bookkeeping (audits, manifests, merge coverage, dependency graphs, branch inventories, PR dispositions) | 43 | 3.35 MB | 12 |
| topic dossiers / atlases | 23 | 0.28 MB | 9 |
| handoffs / next-steps / roadmaps (incl. MAIN_XXII/XXIV/XXV/XXVI handoffs, CODEX_HANDOFF_MAIN_XXI) | 17 | 0.28 MB | 6 |
| frontiers (incl. dated RESEARCH_FRONTIER_2026-10-14/15, PI_BRANCH_CURRENT_FRONTIER_2026-11-03) | 11 | 0.33 MB | 5 |
| core docs (ARCHITECTURE, CUCC, FOUNDATIONS, METHOD, RESEARCH_HISTORY, PRINCIPIA_*, WIKI manifest) | 8 | 0.27 MB | 7 |
| dated swarm/campaign audits | 6 | 0.07 MB | 1 |
| canonical registry (LEDGER, INDEX, NAMESPACE_REGISTRY) | 3 | 0.50 MB | 3 |

  *Entrypoints = README, AGENTS, CONTRIBUTING, ARCHITECTURE, ROADMAP, math_memory INDEX/START_HERE,
  principia/README, wiki/Home. 69 of 327 are named in one hop; 269 in two (mostly via CLAIM_INDEX).
- 8 top-level docs have **no inbound reference anywhere** in main: APOLLO_NEXT_CROSS_SCHUR.md,
  CARRY_SAFE_OBSERVER_DOSSIER.md, HILBERT_SUCC_NEXT_STEPS.md, HILBERT_SUZUKI_CONNES_EXECUTION_PLAN.md,
  LOCAL_GIT_PUSH_AUDIT.md, OBSERVATION_PINNED_FIELD_PROTOCOL.md, ONE_OBJECT_RESIDUAL_MOONSHOT_ROADMAP.md,
  TATE_SUZUKI_NEXT_ROUNDS.md. 75 of 216 supplements have ≤2 inbound references.
- docs/integration/: main_xxvii 496 files / 18 MB (419 under `historical/variants/` — archived file variants
  of other branches, e.g. `historical/variants/<hash>/research/2026-10-13/SWARM_ATLAS/X10/DOSSIER.md`,
  which **duplicate research paths** and will pollute any grep-based retrieval), main_xxix 37 / 5.6 MB,
  main_xxx 33, main_xxxi 23, main_xxviii 5.
- docs/archive/ already exists (old README and PI frontier snapshots) — a precedent for archival moves.
- research/: 64 dated dirs, 634 packet dirs, 13,204 files. Packet-name collisions across dates:
  `principia_vacui` ×3, `principia_coniunctionis` ×3, `principia_quadraturae`, `_parallaxeos`, `_luminis`,
  `_curvaturae`, `_circuitus` ×2 each. Claim-ID prefix collisions: 16 bare prefixes in Main XXXI alone
  (CLAIM_LEDGER.md Main XXXI preamble), 7 in Main XXX.
- handoffs/: 94 files (agent handoffs, e.g. `ASTRA_*`, `CLAUDE_SUCC_MAIN_XII_MATH_MEMORY_CONSOLIDATION_…`).

## 4. Why retrieval fails where it fails (diagnosis)

1. **Three claim registries that do not overlap:** (a) supplement tables (catalogued, FQIDs; no new
   supplement file added after 2026-11-12), (b) packet-local ledgers `research/**/CLAIMS.md|THEOREMS.md|README.md` (PRINCIPIA era,
   not catalogued), (c) operative corrections in `docs/integration/main_xxx*/CLAIM_AUDIT.md` + the ledger
   (authoritative, prose). No single machine-readable table maps claim → operative status → source line.
2. **Donor files are byte-frozen, corrections live elsewhere.** Opening a packet gives the pre-audit label
   (e.g. RO-24 "next lamp", NEGATIVORUM "SURVIVES"). Nothing in the packet points to its correction.
3. **The discovery layer stopped at Main XII.** START_HERE/INDEX/TOPIC_ATLAS/RELATION_GRAPH were never
   extended to CUCC, PRINCIPIA, Collatz or geometry frontiers.
4. **Append-only canonical docs.** CLAIM_LEDGER (1,545 lines), ARCHITECTURE (118 KB), ROADMAP (131
   commits) prepend each edition; old sections are not superseded in place, so contradictory labels persist.
5. **AGENTS.md is from 10-10**, so an agent following instructions never learns the current routing.

## 5. Recommendations for retrieval (feed into architecture_inputs.md)

- Extend `scripts/build_math_memory.py` to scan packet ledgers (`research/**/CLAIMS.md`, `THEOREMS.md`,
  README ledger tables) and the integration claim audits, emitting one row per path-qualified ID with
  `donor_status`, `operative_status`, `correction_ref`, `source_path:line`, `sha256`. Keep
  `UNCLASSIFIED_RAW` for parsed-but-unreviewed rows.
- Add a generated `docs/STATUS.json` (or extend CLAIM_CATALOG) with an `operative_status` field sourced only
  from the ledger/claim audits, plus a `supersedes` link for corrected rows.
- Rewrite AGENTS.md's "where to look" section to README's routing table + the status JSON + the frontier
  docs + "search order: ledger → claim audit → frontier → packet".
- Add a topic→packet map for non-flagship topics (Q1 class), generated from packet READMEs' titles and
  keyword lists, and add synonyms (mixed lag / mixed history / carry interaction / carry jets).
- Exclude `docs/integration/*/historical/variants/` from retrieval indexes (or move to an archive ref).
