# Main XXXII audit packet — Operation Bibliotheca Alexandrina (2026-12-19)

Start with [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md). The executable plan is [INTEGRATION_PLAN.md](INTEGRATION_PLAN.md) with its machine form [INTEGRATION_BATCH_MANIFEST.json](INTEGRATION_BATCH_MANIFEST.json). The mathematics is in [CURRENT_FRONTIER.md](CURRENT_FRONTIER.md), [THEOREM_COMPOSITION_ATLAS.md](THEOREM_COMPOSITION_ATLAS.md) and [MASTER_THEOREM_REGISTRY.json](MASTER_THEOREM_REGISTRY.json).

Rebuild every generated file (deterministic):

```sh
python3 -I tools/build_registry.py <bibliotheca_dir> <main_worktree> .     # registry + graph
python3 -I tools/build_packet_docs.py <bibliotheca_dir> .                   # coverage manifest + CLAIM_AUDIT.md
```

where `<bibliotheca_dir>` contains `work/` (= `investigators/` here), `raw/` and `reconcile/`.

Layout: `investigators/<A1..A7,B1..B3>/` raw investigator outputs (unchanged) with their recheck scripts under `rechecks/`; `reconcile/` the reconciler's receipts, overrides and the rehearsal log; `validation/` baseline logs; `raw/` inventories; `tools/` scripts; `patches/` the B7–B9 patches.

Status discipline: this packet promotes no claim. Donor files are never edited; operative corrections live in [CLAIM_AUDIT.md](CLAIM_AUDIT.md). RH proved by SUCC: NO.
