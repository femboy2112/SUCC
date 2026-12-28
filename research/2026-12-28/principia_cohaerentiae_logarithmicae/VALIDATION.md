# Validation

2026-12-28; verified partial mirror of #1172, all 43 pinned source blobs
matched before edits. No whole-repository or CI claim.

- Baseline: 57 focused tests, PASS (6.327s).
- Final: 66 focused tests (9 new), PASS (7.656s). Includes exhaustive small signed floor-sum and threshold controls; independently enumerated 200 recognition families; 80 balance cases; nonempty restriction versus contradictory report; three endpoint Ward controls; partial structure; three de Bruijn checks; native literal and wrong-entry tests. Initial per-lane integrality regression corrected, preserving rational lane carries.
- Fresh probe: 300 independently enumerated signed-family holdouts, 100 lattice balance holdouts, one 10^100-candidate recognition via symbolic exact arithmetic, three periodic controls (radices 2,4,16), three new native X=1696,2496,3296 (N=584,874,1147; banks 13,21,22).
- At each native scale three histories: literal, historical wrong entry, activated full-grid seam; independently reconstructed literal anchor, exact four signed lane recurrence, raw recognition at all starts and levels, completed endpoint/locator inverse, Ward and transport. Literal origin impulse zero, both controls nonzero, later force impulses zero. Positive raw seam on every activated control. No positive completion change in these particular windows; inherited threshold mutations remain tested. Broad anchor families ambiguous in 18 selected queries, truthful singleton report certifies each; no outcome fitted to infer the anchor.
- Exact compact receipt includes raw and completed split, partial structure, full raw carry digests. Full raw journals can be reproduced with --full; hashes alone do not recover the carry. The holdouts are conservative-bank depth-2 probes (prescribed depth 1 here), not an asymptotic or selected-source certificate.

From the repository root:

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_cohaerentiae_logarithmicae/probe.py > /tmp/cl_receipt.json
cmp /tmp/cl_receipt.json research/2026-12-28/principia_cohaerentiae_logarithmicae/RECEIPT.json
PYTHONPATH=. python research/2026-12-28/principia_cohaerentiae_logarithmicae/probe.py --full > /tmp/cl_raw.json
sha256sum -c research/2026-12-28/principia_cohaerentiae_logarithmicae/SHA256SUMS
```

The compact run constructed and hashed the raw objects; the full-output
mode was not separately executed. Full repository, foundation/ordinal
scripts, Lean and CI were not run. OT-08 remains OPEN.

The compact receipt and its replay were byte-for-byte identical.
