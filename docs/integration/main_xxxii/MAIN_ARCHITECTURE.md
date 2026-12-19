# MAIN_ARCHITECTURE — proposed canonical organization of main

Inputs: B3 `architecture_inputs.md` and `retrieval_audit.md`, B1 provenance findings, the registry built in this audit. Two horizons:

- **Now (batches B1–B10, rehearsed):** bring main fully up to date without moving any existing file. Additive only: new packets arrive at their original paths, the audit packet lands in `docs/integration/main_xxxii/`, four lost blobs return under `historical/tree/`, small doc repairs, catalog coverage fix, CI checks.
- **Later (batch B14, separate authorization):** restructure for discoverability. Nothing below in §2 is executed by this plan.

## 1. Principles

1. **One authoritative copy per fact type.** Statements live in donor packets (frozen); operative status lives in one generated table; prose quotes it. Today the Main XXX/XXXI headline is restated on six or more wiki pages and three registries do not overlap (B3).
2. **Donors are frozen; corrections are overlays.** Never edit a packet, a supplement row's donor text, or any archive copy. Corrections go in `docs/integration/<edition>/CLAIM_AUDIT.md` and the ledger head (precedent: Main XXX/XXXI).
3. **Paths are provenance.** Research stays at `research/<date>/<packet>/`; identifiers stay as minted; collisions resolve by path (`<packet path> <ID>`), never by renumbering.
4. **Archive by move, with a manifest**, never by deletion; pinned links keep resolving (302/302 pinned wiki links already point at ancestors of main).
5. **Every checker a manifest cites must exist on main** (the wiki manifest cites `math_guard.py`, absent today).
6. **Use what works.** `docs/principia/registry.py` (byte-reproducible, 13,587 locators after B6), `scripts/build_math_memory.py` (byte-reproducible), `verify_provenance.py`, and the integration-edition folders are kept as they are.

## 2. Target layout (B14 proposal)

```
README.md                    landing page and routing table (exists; B7 fixes the RH row and adds the frontier row)
AGENTS.md                    rules + "Where to look" (B9.2 adds the pointer)
docs/
  FOUNDATIONS.md METHOD.md CUCC.md                 core theory (canonical; CUCC gains "Prior formal results" in B9.2)
  frontiers/   COLLATZ.md PI_NORMALITY.md RH.md GEOMETRY_EHHS.md CUCC_OBJECTIVE.md   one per live problem, each with a generated status block
  status/      CLAIM_LEDGER.md (current editions)  STATUS.json (generated)  NAMESPACE_REGISTRY.json  supplements/ (216 files, moved unchanged)
  principia/   registry (unchanged)
  retrieval/   generated catalog, topic map, relation graph, START_HERE (today's math_memory, regenerated)
  wiki/        wiki SOURCE pages (authored here; see WIKI_ARCHITECTURE.md)
  integration/<edition>/   dossiers, CLAIM_AUDIT, FRONTIER, VALIDATION (kept)
  archive/     handoffs, dated frontiers, swarm audits, integration bookkeeping, historical variants (moved with a path manifest)
research/<date>/<packet>/    frozen donors (unchanged)
formal/                      Lean (unchanged; one pin outlier noted)
```

Canonical vs archival classification of today's 327 top-level docs (B3): about 20 canonical, about 5 generated, about 85 to archive (43 integration-bookkeeping files, 16 handoff/next-step plans, 6 dated swarm audits, dated frontiers, 8 zero-inbound files), 216 supplements moved unchanged.

Why each change helps:
| Change | Gain |
|---|---|
| `docs/frontiers/` with generated status blocks | one place per problem; status cannot drift from STATUS.json |
| `docs/status/STATUS.json` | answers "what is the operative status of X" in one lookup; makes the lint gate possible |
| Supplements under `docs/status/supplements/` | removes 216 files from the docs root; the catalog already indexes them |
| Archive moves with manifest | 3.4 MB of bookkeeping leaves the reading path; links still resolve |
| `docs/integration/main_xxvii/historical/variants/` (419 files, ~18 MB) moved to archive and excluded from indexes | stops duplicates of research paths from polluting search |

## 3. STATUS.json (generated, B14)

Extend `scripts/build_math_memory.py`: inputs = supplement tables (existing parser, widened in B8) + packet ledgers (`research/**/CLAIMS.md`, `THEOREMS.md`, README ledger tables) + integration claim audits + ledger rows. One row per path-qualified ID: `{fqid, donor_status, operative_status, operative_source, correction_ref, statement_excerpt, path, line, sha256, frontiers, supersedes}`. `operative_status` may only come from ledger/claim audits; otherwise it is the donor status marked UNREVIEWED. The Bibliotheca registry (`MASTER_THEOREM_REGISTRY.json`) is the seed and test oracle for this generator: it already holds 2,881 rows with donor and audited status.

Lint gate (CI): fail if two ledger rows give one ID different statuses without `supersedes`; if a frontier or wiki source hard-codes a status token that disagrees with STATUS.json; if a bare prefix collides without path qualification; if a cited ID cannot be resolved.

## 4. RH vocabulary

Replace bare "RH OPEN" with two fields everywhere: `RH_PROVED_BY_SUCC: NO` and `RH_EXTERNAL: <as recorded in RH_HANDOFF, not replayed>`. B7 applies this wording to README now; the rest follows from STATUS.json in B14.

## 5. Sequence

B1–B10 now (additive, rehearsed). After the merge to main: B11 merge, B12 PR dispositions, B13 wiki edition. Then B14 in its own branch and PR, in the priority order of B3 §6: AGENTS/README pointers (done in B7/B9) → vendor the math checker → STATUS.json and lint → main as wiki source → archive moves → regenerate retrieval → backfill November Collatz packets into frontier docs.
