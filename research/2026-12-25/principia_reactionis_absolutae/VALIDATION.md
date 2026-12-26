# Validation — REACTIONIS ABSOLUTAE

Connector-backed partial copy at parent #1080, 16e6fc644f55ed767984aa99fcb1a4c873c1518a. All 47 listed parent artifacts / tests matched their pinned remote Git blob hashes before work. Read-only sister sources pinned in SOURCE_BLOBS. No modifications to any inherited source, test, or archival import. Root provenance/foundations/ordinal scripts and full root/Lean/CI discovery were unavailable in this partial copy; no certification inferred.

Reproduction from repository root:
```sh
python -m unittest discover -s tests -p 'test_principia_reactionis_absolutae.py' -v
python -m unittest discover -s tests -p 'test_principia_*.py'
python research/2026-12-25/principia_reactionis_absolutae/probe.py > /tmp/ra.json
cmp /tmp/ra.json research/2026-12-25/principia_reactionis_absolutae/receipt.json
python research/2026-12-25/principia_reactionis_absolutae/probe.py --full > /tmp/ra-full.json
sha256sum -c research/2026-12-25/principia_reactionis_absolutae/SHA256SUMS
```

- All 10 focused tests passed; final 94 available Principia regression tests passed. Initial lock test expected hits above cutoff 1/16, but actual lock branch probability was slightly below 1/16 due to the exact nonzero force. Corrected to a genuinely small 1/256 cutoff, retained the original numerical finding and added a deliberately tiny positive clipping control. First broad run contained that stale test assertion and failed; final rerun passed all 94.
- Final compact receipt reproduced byte-identically; all 29 stream digests recomputed from parsed full payload (about 12 MB). JSON normalized before hashing to preserve canonical ordering when integer keys become strings. 386 exact literal clocks, 134 genuine first-prime births, all source/null/lifted rails plus actual per-step windings, cofactor/CRT data and bin carries in the full stream.
- Three actual held-out shells of 64 observations each (X=64,192,320; h=1,-3,1; Q=256,256,4096 respectively). Exact branch partition vs independent interval intersection from first carry; every selected probability positive, endpoints' denominators divide the carried force LCM, full path products telescope. Exact native-vs-CRT repeat capital ratios, low-risk cuts, signed RC-05 force identity, original shot/near/relax terms untouched.
- Four same-force rational finite-lock histories (two authentic outer banks and two singleton controls); none is actual zero seed. Delayed learning as in IM. Under cutoff 1/256 all repeat hits of these controls are in the nonrare native sector. Tests include exact lower boundary, negative phase winding, wrap branch, zero-shift, incorrect forced recurrence and independent-coordinate mutation, predecessor cone against enumeration, near-singleton posterior and a tiny positive endpoint clip. The latter forces probability 1/65536, preserves its exact terminal carry measure, and pays its rare-hit information cost.
- Native log-capitals at these tiny horizons with RC's tuned reward are zero for literal cases, because the rigorous finite CRT capture bound gives R=1. Additional explicit R=16 trial avoids vacuity, same true records and causal masks. These are diagnostics, not asymptotic evidence.

Representative rounded descriptive values only (exact rational records/digests in receipt):
| source | X | Q | repeat hits /64 | hits with native risk <=1/256 | log inverse path probability | log K_abs | log K_CRT |
|---|---:|---:|---:|---:|---:|---:|---:|
| literal, h=1, fixed trial R=16 |64|256|1|0|180.218|-29.113|-34.692|
| literal, h=-3, fixed trial R=16 |192|256|2|0|180.218|-23.454|-27.658|
| literal, h=1, fixed trial R=16 |320|4096|0|0|182.991|-0.661|-1.635|
| same-force lock, singleton R=256 |64|256|62|0|180.218|168.370|273.315|
| same-force lock, singleton R=4096 |320|4096|61|0|182.991|168.905|379.610|

All the literal shell terminal intervals happened to have length 1; the positive tiny-clip control proves we are not always replacing the terminal measure with 1. The native signed score residual happened to be zero on each of these finite far-count cases; the nonzero CRT selected score then resides in the exact systematic reaction. This is not an asymptotic statement. Lock capitals illustrate native vs local comparison normalization; the singleton comparison uses a controlled reward, not the literal bank's RC schedule. All tests share authentic source data; independent algebraic constraints are not independent stochastic samples. The selected asymptotic nonrare exposure and systematic work estimates remain open.
