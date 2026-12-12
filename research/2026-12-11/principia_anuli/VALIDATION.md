# Validation (2026-12-11; cloud container, Python 3.13, stdlib; numpy only for the two replays named below)

| gate | command | result |
|---|---|---|
| packet probe | `python research/2026-12-11/principia_anuli/probe.py` | 667 869 exact assertions (A 10 561, B 87, C 647 984, D 9 215, E 22), 4 s; `receipt.json` |
| packet tests | `python -W error -m unittest tests.test_principia_anuli` | 8 tests OK; stdlib only |
| provenance | `python scripts/verify_provenance.py` | `SOURCE_PROVENANCE_VERIFIED` |

- Exact: everything in the probe. π digits are produced by Machin's formula in integer arithmetic with 12 guard digits and checked against the known leading digits in bases 10 and 16.
- A_j for j ≤ 21 is recomputed by the committed stdlib code; A_22, A_23 come from a separate numpy implementation of the same level-by-level construction (scratch replay in this session, agreeing with the stdlib values for all j ≤ 21). The Walsh maxima quoted in COLLATZ.md AN-04 (j ≤ 20) are from the same scratch replay and are labelled OBSERVED.
- Not independent: probe and tests share `anuli_core.py`. Cross-checks that do not share code paths: the journal bijection against direct orbit iteration; the ternary recursion against brute-force class sums; the EPR overlap formula against completeness.
- Read-only inputs: CONIUNCTIONIS #887 @ 80c48200, SOCIETATIS #888 @ a548169f, DIFFUSIONIS #885 @ 7d4d9e41, CONNECTIVITATIS #886 @ e7ad3c34, OILY-MACARONI (selected) #883 @ 1f6c9f32, MOONSHOT #884 @ fb75242d. Of these only the CUCC definitions (CNJ-01–04), SO-01–09, DFU-02's use of the irrationality measure and #883's audit of #884 were read in full; #882 and #886 were skimmed at README level; the bulk of #883 (125 files) was **not** audited, including its claimed proof of the full Hardy interval.
- No hosted CI dispatched; no Lean check; full repository suite not rerun for this additive packet (it was run on #884: 15 108 tests, one environment error explained there).
