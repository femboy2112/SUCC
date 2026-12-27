# Validation receipt

Research branch only; preserve upstream source. Remote #1099 head was checked identical to 7e0ac23c9031e6e6121948472fbda07707bc45b2, source tree 0434c6eb0aca67aa82f96da810b74716088818f2, local parent f0d468544da448c68013d5318e16e60433b567e2.

## Executed checks

- PASS: `python scripts/verify_provenance.py` (72 items; 17 byte-identical archives, 55 mechanical migrations; SOURCE_PROVENANCE_VERIFIED, not mathematical truth).
- PASS: `python -m unittest discover -s tests -p 'test_principia_connectivitatis_ternariae.py'` — 11 tests, including full Q affine winding mutation, growth-episode hostile CRT controls, root/branch phases, exact Gamma inverses and source history, finite matrix lift and independent ordinary LCA tests.
- PASS: `test_principia_sceleti_arithmetici.py` (12), `test_principia_convolutionis_ternariae.py` (12), `test_principia_convolutionis_causalis.py` (8), `test_principia_gammae_computationalis.py` (11): 54 focused tests total across new and parent suites. Initial parent skeleton and spline baseline also passed before edits.
- PASS: `python scripts/observer_foundations_probe.py` and `python scripts/ordinal_succ_report_probe.py`.
- INCOMPLETE: required repo-wide `python -m unittest discover -s tests -p 'test_*.py'` stopped at 150-second cap, exit 124; progress dots, no reported failure before interruption. Do not report full suite PASS. The cap was applied while deriving this additive packet; focused tests rerun after final code change.
- PASS: `python research/2026-12-26/principia_connectivitatis_ternariae/probe.py`. Deterministic exact probe replayed after last core matrix change; see receipt.json. Optional `--export /some/path` emits canonical rank and literal ordinary rank CSVs; use `--receipt /some/path/receipt.json` to avoid changing committed receipt for other seed limits.
- PASS: separately read the preceding direct session raytrace's ranked CSV at /mnt/data/succ_raytrace/ranked_integers.csv; canonical JSONL triples (integer,parent or null,ordinary_distance), ordered by depth then integer, SHA256 exactly agrees with the new quotient-lift reconstruction: 816250a5842a8152e6727b6c408a7bcdf0fdabeb41045fc7630dc101d48cd2ee. Source CSV is a separate session artifact, not copied into repository. Both methods are reproducible; the new code independently builds the sparse quotient and expands ordinary edges.

## Finite verdict

Full seed scope 1..250000: 157024 canonical vertices, 157023 canonical edges, 542755 original ordinary ancestor vertices, 542754 ordinary edges, 947995 vertices in the augmented lift including artificial anchors, 442 maximum ordinary steps at 230631. Exact local parent/degree/rank recurrence checked for every lifted edge; no unresolved seeds. 4096 literal direct trajectory replays, 4096 LCA vs path-set comparisons, 1024 outside-window random anchor holdouts (seeds 6*m+3, m from 10^6..10^10-1, exact arithmetic), 256 hostile CRT constructions with both increasing and contracting controls in the same finite aperture plus the all-canonical net-growth episode, 2904 formal cylinder checks, 64 actual-source Talisman address/phase checks, 12 fractional/integer Gamma order checks. Random seeds fixed, row digests with canonical JSONL. No inference of infinite termination or actual BBP trajectory synchronization. Test failures if any future rerun differ should be investigated, not hidden.

## Claim boundaries

TC-04H is an actual arithmetic counterfamily to bounded-horizon descent and one-episode net descent on every finite address aperture, including canonical fold. It is not a counterexample to Collatz. TC-08 specifies the missing multi-episode selected inequality. The full Gamma suite and Talisman diagnostic use source code pinned in SOURCE_BLOBS; masked output is not source-independent authentication.
