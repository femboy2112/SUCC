# Validation and provenance

## Exact source base

Research branch based on remote NEXUS VACUI #1054:
- parent commit `cebf32f69ac753f79f44bbad164e481f3a621eb9`
- parent tree `97bec65b9b4ed5d9755a95aad480b46a14fe3c98`
- previous AC source #1052: `44106b34a526a6c0e4792221e7c3d0a76af1e9a4`

No imported file altered. Source path is same-date NV probe importing AC -> HA -> AP/DLG/CV and the raw BBP rational recurrence. Source integrity checker reports 72 items, 17 byte-identical research archives and 55 mechanical namespace migrations, not mathematical truth.

## Native exact probe

| K | j | t | protected old q | fresh p packets | summed obstructed prime cycles |
|---:|---:|---:|---:|---:|---:|
| 1 | 64 | 13 | 239 | 10 | 64 |
| 2 | 122 | 17 | 941 | 14 | 130 |
| 1 | 495 | 12 | 3917 | 7 | 52 |
| 3 | 171 | 23 | 659 | 17 | 210 |
| 3 | 200 | 16 | 787 | 14 | 268 |
| total | | | | 62 | 724 |

First four windows inherited from AC/NV; fifth used here as additional window (NV already has a history test at that location; not a previously unseen blind holdout). The decoder receives only the marked CRT domain and oriented differences, never the true birth indices/amplitudes. All 62 force packets reconstructed, verified against raw rational kicks; 62 anchored residue histories verified; 62 exact kernel-quotient intertwining certificates. All 62 prime-lift a=1 obstructions nonzero. The aggregate is descriptive across these windows, not a sampling statistic or statement about all primes.

`receipt.json.gz` contains raw states, Gamma, edge lanes, windings, exact forcing, oriented comparisons and derived certificates. SHA-256:
`c53da6e2d3760e8629d177e8e7132fb7281273f579f7093e0f1f547014b9a3a4`.

Character-order histograms encoded by prime orders, exact dimension, size and SHA-256 of canonical sorted integer pairs; run charge_orbit_count to regenerate. This avoids persisting a large redundant derived table without deleting source information. Exact rational resistance bounds use outward rounding. No floats. The full P-dimensional state space is not enumerated.

## Validation commands

- `python scripts/verify_provenance.py`: PASS (baseline and final worktree).
- `python scripts/observer_foundations_probe.py`: PASS (baseline and final worktree).
- `python scripts/ordinal_succ_report_probe.py`: PASS (baseline and final worktree).
- Focused `unittest discover -s tests -p 'test_principia_NAME.py'`: 126 tests passed across eight suites:
  - GEOMETRIAE INVARIANTIS: 20
  - NEXUS VACUI: 22
  - CURVATURAE ARITHMETICAE: 20
  - HOLONOMIAE ARITHMETICAE: 13
  - RADICUM PERTURBATARUM: 12
  - DUALITATIS GAMMAE: 10
  - NEXUS GEOMETRICI: 16
  - RECIPROCITATIS GEOMETRICAE: 13
- Full suite: baseline bounded 150s timed out (exit 124), no reported failure before truncation.
- Full suite after change: bounded 75s timed out (exit 124), no reported failure before truncation. Full suite not certified; no CI result claimed.
- Regeneration: RESULTS.json and compressed receipt both byte-identical on second run (SHA-256 checks passed).
- All additions confined to the new research directory and focused test file.
