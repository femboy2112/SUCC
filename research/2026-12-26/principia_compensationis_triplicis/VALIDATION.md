# Validation — 2026-12-26

Connector-backed partial mirror at exact parent #1087;
not a full checkout. Verified dependency blob hashes (SOURCE_BLOBS.txt).
No full-repository suite, global provenance scripts or CI result claimed.

- Initial partial dependency suite hit missing observational_succ/duck_bbp.py.
  Fetched exact pinned blob, then ran 163 inherited tests: 160 successes
  and 3 errors due solely to missing archived receipt files. Fetched both
  exact missing pinned receipts, reran the exact 3 failing test methods:
  all passed (62.850 s). Thus 163 inherited pass outcomes across
  the repaired runs; not a single green full-suite run.
- New focused suite: 9/9 passed (0.441 s). Covers fixed-bank orbits,
  CRT cosets, valuation differences in a four-prime large-product
  branch (integer scale 2^200), odd and dyadic shallow periodic clocks,
  exact literal carry against parent, pair-only and triple positive
  controls, imbalanced cells, actual source/Gamma and hostile restarts.
- Probe receipt: three exact literal deep bank samples at B=16,32,64
  with auxiliary banks empty, {7}, {7,17} and K=2. Exact source across
  the parent streams, shallow 2/3 and signed complement, analytic
  completion enclosed via source tail cap and inherited outward
  circle tool. Native crew weights used without normalization, missing
  weight retained. For finite calibration only, use zero-extended
  convolution on this shell (not EN's cyclic convention) and coarse
  n mod 2, not the asymptotic birth/report partition. Gaussian-rational
  midpoint arithmetic; uniform receiver approximation error at most
  4.000000001e-10. Bin imbalance L1 = 0.5, 0.6875, 0.71875;
  no inference of conditional convergence or actual triple exhaustion
  from such sparse grids, no fitting or interpretation as π evidence.
- At B=96, each hostile primitive clock j=12,24 has exact Q of
  772 bits, uniform turn error below 1.8e-32 and positive primitive
  coefficient lower bounds >0.0184 and >0.0092 respectively before
  error. Exact odd-numerator predecessor rejection, same-force
  invariance and preservation of selected fixed prime phases.
  This is a foreign origin, not actual BBP.

Reproduce from the repo root:
```sh
python -m unittest discover -s tests -p test_principia_compensationis_triplicis.py -v
python research/2026-12-26/principia_compensationis_triplicis/probe.py > /tmp/ct-receipt.json
cmp /tmp/ct-receipt.json research/2026-12-26/principia_compensationis_triplicis/receipt.json
(cd research/2026-12-26/principia_compensationis_triplicis && sha256sum -c SHA256SUMS)
```
