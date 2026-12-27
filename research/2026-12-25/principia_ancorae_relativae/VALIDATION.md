# Validation and exact provenance

## Source base

Stacked on remote GEOMETRIAE INVARIANTIS #1055, commit `56762d4481e0de4b5dc3d44e25c25c1274ab0d1d`, tree `8fce2600f46bebe10b06521a43f3dc2ca03dcf4f`. That parent imports exact NV -> AC -> HA -> AP/DLG/CV native source. No files imported from source are edited. Read-only sister inspection: RT `62d8d0bcb50444533a1154139d06daad229dd312`, CP `53fe8e54c5a49ec87fd8121f2f48e8ac4959bcf5`, GC `ef86a16cd33af2ef38854164ae42fe9308bcd4ed`. Their chart-specific results inform the interpretation; no merging or unverified theorem transplantation.

## Native exact receipts

| k | j | t | inferred J | candidate J count bound before sieve | fresh primes | nonzero lane decodes | sufficient late dyadic width (hex) | with extra live Q mark (hex) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 64 | 13 | 60 | 237 | 10 | 13 | 154 | 130 |
| 2 | 122 | 17 | 119 | 470 | 14 | 16 | 289 | 252 |
| 1 | 495 | 12 | 490 | 1967 | 7 | 11 | 1083 | 1060 |
| 3 | 171 | 23 | 168 | 659 | 17 | 23 | 404 | 359 |
| 3 | 200 | 16 | 197 | 794 | 14 | 16 | 454 | 415 |
| 4 | 70 | 20 | 69 | 262 | 18 | 20 | 188 | 145 |
| 2 | 800 | 15 | 795 | 3171 | 10 | 15 | 1738 | 1705 |
| total | | | | 7560 | 90 | 114 | | |

The first five windows inherit GI's cases; two additional windows probe new cutoff/level settings (not blind independent witnesses). All seven *rational* holonomy label decoders and all seven *finite reduced* label decoders returned the authentic label; each finite sieve had one cut candidate, one possible total exponent and order_P(b)>=j+k. 90 fresh packets reconstructed from finite GI observations, with 114 separate signed-lane cut decodes. 135 actual shared-cut triplets for k=1,2,3, compared in normalized AP coordinates. One floor and sufficient modular widths yield a unique *conditional D-grid* fibre in seven windows; same with additional Q mark. The tabulated widths are sufficient, not necessarily minimal. Odd Q mark costs are extra; these are synthetic readouts generated from exact raw states, not a physical readout or evidence of free access.

The clearing chart and certified single-pole prime domain are supplied to the finite decoder; no true cutoff, birth positions, lane labels, k/j, raw states or rational kicks supplied. The code replays source poles and independently checks results against AP. The rational decoder sees only ordered rational comparison translations by composition. Need native normalization for clock amplitude; no inference of general rational height lift from reduced data (Q <= twice actual height in every window). Four wrong-origin locks and 69 mismatching floors, all locks outside the grid; one additional near-clone preserves every tested floor and modular mark but leaves the grid. Negative tests cover corrupt orientation/advance, unavailable pulse run, invalid scale, lane mutation, incompatible congruences, graph cycle discrepancy and common-mode shifts.

Receipt regeneration was byte-identical:
- receipt.json.gz SHA-256 `7e2d1f552eda5158022dd0d5b657d2e495e02c8413a16a233699bec7aeb44ed7`
- RESULTS.json SHA-256 `411dc0b51947bcd0fa544ec056c1310f3d2ef065f5c3663765feaffb30b863cd`

## Validation commands

- `python scripts/verify_provenance.py` PASS baseline and final (72 items, 17 identical archives, 55 namespace migrations).
- `python scripts/observer_foundations_probe.py` PASS baseline and final.
- `python scripts/ordinal_succ_report_probe.py` PASS baseline and final.
- `python -m unittest discover -s tests -p 'test_principia_ancorae_relativae.py'` final 25/25 PASS (including modular label sieve).
- Unchanged ancestral focused suites: GI 20, NV 22, AC 20, HA 13, RP 12, DLG 10, AP 12, NEXUS GEOMETRICI 16, RECIPROCITATIS GEOMETRICAE 13; 138 total PASS. Along with final 25 new tests, 163 verified focused tests. Ancestor tests ran before final AR-03B addition (no ancestor changed); new suite rerun after it.
- Repository-wide `python -m unittest discover -s tests -p 'test_*.py'`: baseline bounded 80s exit 124; intermediate worktree bounded 75s exit 124; no failure output in those bounded runs, but full suite not certified. No CI pass asserted.
- Final worktree full suite bounded 40s exit 124, no reported failures before truncation; complete repository-wide suite status remains unknown.
- Every added file is confined to the new research packet and focused test file; ignored Python bytecode not included.
