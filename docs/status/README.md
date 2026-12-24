# docs/status/

Seed directory for Main XXXII's **B14 phase 1** (discoverability restructure,
additive seed, 2026-12-24). This directory will hold the generated, single-source-
of-truth status for every path-qualified claim identifier the repository mentions.

## Planned contents (phase 2)

| File | Generator | Role |
|---|---|---|
| `STATUS.json` | `scripts/build_math_memory.py --status` (planned extension) | One row per `path-qualified ID`: `{fqid, donor_status, operative_status, operative_source, correction_ref, statement_excerpt, path, line, sha256, frontiers, supersedes}`. **Only** ledger rows or integration claim audits may supply `operative_status`; otherwise the donor status is carried verbatim and marked `UNREVIEWED` |
| `CLAIM_LEDGER.md` *(moved)* | authored | the current editions' ledger file, moved from `docs/CLAIM_LEDGER.md` under phase 2 |
| `NAMESPACE_REGISTRY.json` *(moved)* | authored | the current `docs/CLAIM_NAMESPACE_REGISTRY.json`, moved and reindexed |
| `supplements/` *(moved)* | authored | the 216 supplement tables, moved from `docs/` without edits; the retrieval catalog already indexes them |

## Current contents (phase 1)

- `README.md` — this file.
- `STATUS.json` — a seed with the schema and a per-flagship entry stub. **Not generated yet.**

## Lint gate (phase 2)

Under phase 2, CI gains a lint gate on `STATUS.json`:

1. Two ledger rows naming the same ID with different `operative_status` and no `supersedes` chain: **FAIL**.
2. A frontier or wiki source hard-coding a status token that disagrees with `STATUS.json`: **FAIL**.
3. A cited claim ID that cannot be resolved against any donor manuscript: **FAIL**.
4. A bare prefix collision (same `<PREFIX>-N` across packets, no path qualification in context): **FAIL**.

Phase 1 does not install this gate; it only pins the location.

## RH vocabulary

Replace bare `RH OPEN` with two fields everywhere:

- `RH_PROVED_BY_SUCC: NO` (the SUCC program's own status, independently verified against the ledger).
- `RH_EXTERNAL: <as recorded in RH_HANDOFF.md, not replayed>` (today: Alpöge's Lean proof, 2026-11-20, certified by the Lean FRO and the Mathlib Initiative, not replayed by SUCC).

Phase 1 pins this convention in [`docs/integration/main_xxxii/MAIN_ARCHITECTURE.md`](../integration/main_xxxii/MAIN_ARCHITECTURE.md); phase 2 applies it via the generator.
