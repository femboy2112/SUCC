# Validation

Parent #1027 at `205f6824dbe8d9287f5705c8befadcef65c467d3`;
base tree `5c30fdc3c3d95574935038b0072096a0ab7c03a5`.
Read-only sister #1028 at `8916c5144af764b545a80af71546ced086bc4a7d`.
No source archive edited, no production/Lean import or canonical
registry promotion. No merge or release.

| Command | Outcome |
|---|---|
| Parent targeted RDD, DDI | PASS (7 + 8 tests) |
| Parent full unittest discovery, 150s limit | TIMEOUT exit 124; no full-suite verdict |
| New targeted GI unittest discovery | PASS (7 tests; includes held-out N=27,k=4 and N=64 cut check) |
| verify_provenance.py | PASS parent and edited tree |
| observer_foundations_probe.py | PASS parent and edited tree |
| ordinal_succ_report_probe.py | PASS parent and edited tree |
| Formal Lean | Not run, executable unavailable; manuscript proof only |

Exact receipts (N,k)=(15,1),(20,2),(23,3) contain 548 selected
pairs, 401 retained deep cut-step pairs, 2,933 low-bit cardinality
checks and 373 adjacent mature vertical checks. Rank is 15 off
middle, 14 at middle, 15 for slope. Positive uniform null, nonuniform
degree-three null, locked phase, CRT mutation and deck-erasure controls
are finite exact tests. For k=3, 7 annihilates the mutation because
7 divides m, so use odd denominator 11 instead; the choice is
explicit in code, not a source change. Exact fine BBP source interval
and source-reference discrepancy checked; no empirical estimate
of an infinite limit.

Reproduce raw exact JSON, including every sampled source/row mark:

```sh
python research/2026-12-24/principia_geometriae_ignoti/probe.py > /tmp/gi.json
gzip -dc research/2026-12-24/principia_geometriae_ignoti/receipt.json.gz | cmp /tmp/gi.json -
python -m unittest discover -s tests -p 'test_principia_geometriae_ignoti.py' -v
```

The compact RESULTS.json index includes a raw SHA-256 and marks
rounded diagnostics explicitly; it is not the exact proof witness.
