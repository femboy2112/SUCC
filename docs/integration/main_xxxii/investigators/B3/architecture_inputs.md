# B3 · Architecture inputs: canonical structure, main → wiki sync, learning paths

Design inputs, not decisions. Each proposal cites the finding it answers (W = wiki_audit.md,
R = retrieval_audit.md). Constraints respected: AGENTS.md rule 2 (never rewrite preserved archival
originals / byte-frozen donor files), rule 10 (no licence), status discipline. Nothing here moves files;
it describes what a future integration PR could do on a non-main branch.

## 1. Principles

1. **One authoritative copy per fact type.** Status lives in exactly one machine-readable place;
   prose (README, frontiers, wiki) quotes it, never restates it independently. (W §1.4–1.5: the
   Main XXX/XXXI headline is hand-copied into ≥6 wiki pages; R §4: three non-overlapping registries.)
2. **Main is the source; the wiki is a build artefact.** Today the native wiki is authored and main
   receives a rendered copy (W §1.2). Invert it.
3. **Frozen donors + overlay corrections.** Keep donor packets byte-frozen; make every correction
   discoverable *from* the packet by a generated overlay, not by reading the ledger.
4. **Archive by move, not by deletion**, under a single `docs/archive/` (precedent exists) or a git ref,
   with a manifest mapping old path → new path, so pinned links and provenance keep resolving.
5. **Every checker that a manifest cites must exist in main** (W §1.3: `math_guard.py` is cited, absent).

## 2. Proposed canonical structure (target layout)

```
README.md                      landing + routing table (keep; add RH wording fix, link STATUS)
AGENTS.md                      rules (keep) + NEW "Where to look" = routing order below
CONTRIBUTING.md                + "how to record a claim" (packet CLAIMS.md schema; never edit donors)
docs/
  FOUNDATIONS.md METHOD.md CUCC.md          core theory (canonical)
  ARCHITECTURE.md                           code/implementation map only (move dated essays to archive/architecture_log.md)
  frontiers/                                one file per live problem, each with a generated status block
     COLLATZ.md PI_NORMALITY.md RH.md GEOMETRY_EHHS.md CUCC_OBJECTIVE.md
  status/
     CLAIM_LEDGER.md                        authoritative prose, current editions only; older sections → archive/ledger/<edition>.md
     STATUS.json  (generated)               one row per path-qualified claim ID: donor_status, operative_status,
                                            correction_ref, source path:line, sha256, frontier tags
     NAMESPACE_REGISTRY.json                extended to principia prefixes (path-qualified FQIDs)
     supplements/                           the 216 CLAIM_SUPPLEMENT_* (moved, unchanged; redirects in manifest)
  principia/                                library registry (keep as is; already good)
  retrieval/                                (renamed math_memory) generated catalog, topic map, relation graph, START_HERE
  wiki/                                     wiki SOURCE pages (authored here), _Sidebar, _Footer
  integration/<edition>/                    dossier, CLAIM_AUDIT, FRONTIER, VALIDATION, DONORS (keep)
  archive/                                  handoffs, dated frontiers, swarm audits, integration bookkeeping,
                                            README/PI snapshots (existing), historical/variants (moved out of integration/)
```

### Canonical vs archival classification of today's docs/ (327 top-level files; R §3)

| Keep canonical (≈20) | Generated (≈5) | Move to archive (≈85) | Move unchanged to status/supplements (216) |
|---|---|---|---|
| README, AGENTS, CONTRIBUTING, FOUNDATIONS, METHOD, CUCC, ARCHITECTURE (trimmed), CLAIM_LEDGER (current editions), CLAIM_NAMESPACE_REGISTRY, ROADMAP (current section), RH_HANDOFF, COLLATZ_FRONTIER, PI_NORMALITY_FRONTIER, PI_FRONTIER_CONTRACT, GEOMETRY_FRONTIER, EHHS_PONTIS_FRONTIER, PRINCIPIA_CUCC, AXIOM_OF_INFORMATION_CONSERVATION, LAW_OF_INFERENTIAL_DICHOTOMIES, CARRIER_ATLAS, CATEGORICAL_OBSERVER_ATLAS, WIKI_PUBLICATION_MANIFEST | CLAIM_CATALOG.json, STATUS.json, CLAIM_INDEX.md (generate from registry instead of hand-editing), topic map, relation graph | 43 integration-bookkeeping files (SUCC_*_INTEGRATION_*, *_MERGE_COVERAGE, *_DEPENDENCY_GRAPH, BRANCH_*, PHOENIX_II_*, LOCAL_GIT_PUSH_AUDIT…), 16 handoffs/next-step plans other than RH_HANDOFF/ROADMAP (MAIN_XXII/XXIV/XXV/XXVI_HANDOFF, CODEX_HANDOFF_MAIN_XXI, HILBERT_*_ROADMAP/PLAN, *_NEXT_*), 6 dated swarm/campaign audits, dated frontiers (RESEARCH_FRONTIER_2026-10-14/15, PI_BRANCH_CURRENT_FRONTIER_2026-11-03, SUCC_ACADEMIC_MAIN_*_RESEARCH_FRONTIER), MAIN_XXIII_TOOL_ATLAS, MAIN_XXII_GAMMA_OBSERVABLES, MAIN_XXVI_* atlases, 8 zero-inbound files | all CLAIM_SUPPLEMENT_* (authority unchanged; catalog already indexes them) |

Remaining ≈20 topic dossiers (OPERATIONAL_TRIANGLE, PROOF_MECHANISMS, CONTEXTUAL_ZERO_BACKBONE, …) need
a per-file owner decision; default: keep, linked from the topic map.

`docs/integration/main_xxvii/historical/variants/` (419 files, ~18 MB) duplicates research paths; move to
`docs/archive/historical_variants/` or a dedicated git ref and exclude from indexes (R §3).

## 3. Status single-source design (answers R §4.1–4.4)

- **STATUS.json generator** (extend `scripts/build_math_memory.py`):
  inputs = supplement tables (existing parser) + packet ledgers (`research/**/CLAIMS.md`,
  `THEOREMS.md`, README ledger tables with an `| ID | statement | status | … |` shape) + integration
  claim audits + CLAIM_LEDGER rows of the form ``| `principia_x` ID | **STATUS** … |``.
  Output row: `{fqid: "principia_reditus:XC-03", donor_status, operative_status, operative_source,
  correction_ref, statement_excerpt, path, line, sha256, frontiers:[collatz], supersedes:[…]}`.
  `operative_status` may be filled **only** from the ledger/claim audits (authority rule); otherwise it is
  `donor_status` with `UNREVIEWED`.
- **Lint gate** (CI): fail if (a) a ledger row's status for an ID differs from another ledger row for the
  same ID without a `supersedes` (catches CLAIM_LEDGER.md:1380 vs :1405), (b) a frontier/wiki source page
  hard-codes a status token for an ID that disagrees with STATUS.json, (c) a bare prefix collides without
  path qualification, (d) a supplement/packet ID is cited that STATUS.json cannot resolve.
- **Correction overlay**: do not add files inside frozen donor dirs. Generate
  `docs/status/overlays/<packet>.md` (donor label → operative label → correction source) and have the
  packet registry (`docs/principia/REGISTRY.md`) link each packet to its overlay.
- **Disambiguate overloaded IDs** in the ledger, not in donors: e.g. CP-05 → "CP-05 (reduction,
  PROVED LOCAL via COLLATZ_FRONTIER)" vs "CP-05 (coverage, OPEN)"; log moat: decide PROVED-with-classical-
  import vs CONDITIONAL-on-unextracted-constant once, mark the other row superseded.
- **RH vocabulary**: replace bare "RH OPEN" in README/dossiers with two fields: `RH_PROVED_BY_SUCC: NO` and
  `RH_EXTERNAL: <as recorded in RH_HANDOFF, unreplayed>`; wiki status lines become generated from these.

## 4. main → wiki sync strategy (answers W §1.2–1.7)

**Authoritative-copy rules**
1. `docs/wiki/*.md` in main is the **source** (wiki-link syntax `[[…]]` kept as authored); the GitHub wiki
   repo is a **published build**, never edited by hand. Any hand edit on the wiki is overwritten and must
   be ported to main first.
2. Status facts on wiki pages are **include blocks** generated from STATUS.json and the frontier docs
   (e.g. `<!-- status:principia_reditus:XC-03 -->` → rendered "PROVED; BOUNDARY (criterion)"), so the 6+
   duplicated headline tables become one template.
3. On any disagreement the repo wins (existing rule) — and the page "(authoritative)" wording on
   Frontier-Ladder §8 is removed.
4. Pinned links (`/blob/<sha>/`) are allowed only to frozen donor heads and must be ancestors of main
   (already true: 302/302).

**Build (`scripts/wiki_build.py`, in main, replacing the three per-edition `wiki.py` copies)**
1. Read `docs/wiki/`, expand status include blocks from STATUS.json.
2. Validate: links (existing checks), pinned-object existence, crosswalk completeness vs PACKETS.md,
   reachability, **math portability** (vendor the `math_guard` logic into `scripts/` — must exist in main),
   **status lint** (no hard-coded status token disagreeing with STATUS.json), duplicate-page detector
   (flags pages sharing >50% long sentences, e.g. Glossary vs Glossary-and-Notation).
3. Emit two renders: `build/wiki-native/` (for the wiki repo) and `build/wiki-repo/` (repo-relative links,
   optional; or drop the repo-relative copy and let GitHub render `docs/wiki/` directly with a small link
   shim).
4. Publish = commit `build/wiki-native/` onto the wiki repo's `master` (fast-forward), record
   `{edition, main_sha, wiki_sha, tree}` in WIKI_PUBLICATION_MANIFEST. Store a **full** (non-incremental)
   bundle or simply rely on reproducibility: the wiki becomes rebuildable from main alone.
5. Trigger: run in the integration PR for each Main edition; never on open research PRs (the 41-PR stack
   #933–#973 should reach the wiki only after integration, as now).

**One-time migration** (needs maintainer authorization; outward-facing): import native wiki @a88e32c into
`docs/wiki/` source form (the inverse of the current render is mechanical for this corpus because labels
are preserved in `[Label](Page.md)`), retire `Glossary.md` and `What-We-Have-and-Have-Not-Proved.md` as
redirects, convert the 5 bare-`$` pages to `$\`…\`$`, then republish and verify the rendered pages live.

## 5. Learning paths (built from existing pages; no new mathematics)

| Path | Audience | Sequence (existing wiki pages / main docs) | Exit check |
|---|---|---|---|
| A · Orientation (1 h) | lay | Home → Start-Here → The-Finite-Observer (first half) → What-SUCC-Has-and-Has-Not-Proved → Glossary-and-Notation (as needed) | Can state the four open problems and what "PROVED LOCAL" means |
| B · Author's intuition (1–2 h) | lay, collaborators | The-Genesis-Intuition → The-Blind-Men-and-the-Ladder → The-Strategy-Yoneda-Bricks → The-Oily-Macaroni-Principle → Why-Pi-The-Forge → RH Mountain I, II | Can separate intuition from theorem (each page's boundary paragraph) |
| C · Foundations (half day) | mathematicians | Mathematical-Foundations-and-Prerequisites → The-Observer-and-the-Act-of-Observation → Carriers-and-Lawful-Transport → Knowledge-Volume-and-Identification → docs/CUCC.md → Bookset Vol IV → docs/METHOD.md | Can define SUCC/FUCC/CUCC, objective observer, receipt |
| D · Collatz track | researchers/agents | Bookset Vol VI → docs/COLLATZ_FRONTIER.md (§"What a certificate must prove", Status ledger, Main XXXI) → main_xxxi/CLAIM_AUDIT RN/OR/SX → (to add) Nov-2026 Collatz packets map | Can list proved local certificates vs the open universal step |
| E · π normality track | researchers/agents | Authenticated-BBP-and-Selected-Winding → The-Pi-Normality-Program → The-Frontier-Ladder → docs/principia/PROOF_SPINE.md → SELECTED_PAIR_ESTIMATE.md → PI_NORMALITY_FRONTIER.md | Can state TARGET PS, R0, R1, (CH) and why SP3 is insufficient |
| F · RH track | researchers/agents | The-Riemann-Connection → docs/RH_HANDOFF.md (incl. external status) → main_xxxi CLAIM_AUDIT #928 (PV/PA) → AGENTS.md rule 7 | Can say what a source-derived completed Weil form must contain |
| G · Geometry / EHHS | physicists | Bookset Vol V → Observational-General-Relativity → Observer-Relative-Quantum-Mechanics → GEOMETRY_FRONTIER.md → EHHS_PONTIS_FRONTIER.md | Can state why W_E>0 makes PD/PV/RP conclusions vacuous under Collatz |
| H · Agent onboarding (15 min) | AI agents | AGENTS.md → README routing table → STATUS.json query by frontier tag → frontier doc → claim audit → packet | Answers "what is already proved about X" with ID, operative status and source line |

Each wiki page should carry a "Path: X, step n/N · prev · next" footer generated by the build.

## 6. Priority order (cheapest high-value first)

1. Fix AGENTS.md "where to look" + README RH wording (2 files; R Q4/Q5).
2. Vendor math checker into main; convert 5 bare-`$` pages (W §1.3).
3. Extend catalog → STATUS.json over packet ledgers + claim audits; add ID-collision and duplicate-status lint (R §4).
4. Make main the wiki source with generated status blocks; retire duplicate pages (W §1.5).
5. Archive moves per §2 with a path manifest; exclude historical variants from indexes.
6. Refresh/retire math_memory START_HERE/INDEX/TOPIC_ATLAS (or regenerate TOPIC_ATLAS from STATUS.json tags).
7. Backfill November Collatz and other unindexed packets into the frontier docs' "earlier work" sections.

## 7. Open questions for the maintainer

- Is the external RH record in RH_HANDOFF.md to be reflected in README's status table wording?
- Should packet IDs be renamed to collision-free FQIDs in the registry only (recommended) or also in prose?
- Is publishing the wiki from main by an automated job acceptable, given the Main XXIX episode where the
  agent lacked wiki write credentials (WIKI_PUBLICATION_MANIFEST.md Main XXIX section)?
