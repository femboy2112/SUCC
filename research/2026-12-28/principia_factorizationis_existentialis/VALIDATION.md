# Validation

2026-12-28; 63 source files hash-verified at direct parent #1175 before
edits. Partial mirror only.

- Baseline: 74 focused Talisman tests PASS (7.620s).
- Final: 81 focused Talisman tests PASS (7 new, 10.530s). Includes
  central binomial coefficients, exact divisor partitions and unit
  endpoint, signed/general hyperbolic gauge, norm-leg difference,
  rational gauge debt, actual child phase and factor transport,
  composite/nonunit Fourier row identities, full and rank-one
  alignment controls, and native literal/wrong-entry/seam checks.
- Fresh holdouts: 3 factor cuts (149,227,311) with distinct shapes,
  3 independent signed norm tests, 3 signed hyperbolic shapes,
  5 rectangle controls (including nonunit frequency and k=0),
  3 rank-one nonreturn controls, 24 matrix holdouts. Exact arithmetic.
- Three fresh overlap scales X=1328,2064,2944 with N=473,725,1017,
  banks 9,16,22 and chosen native ports (p,order)=(1609,201),
  (2521,315),(3673,459). Nine literal/wrong-entry/activated seam
  histories. Depth 2 off prescribed depth 1; positive lag exception
  sizes 1,2,3. Literal origin impulse zero, controls nonzero and later
  error impulses zero. One raw seam in each activated case; no
  completed-word change at these scales (raw and completed scores
  checked for equality; matrix reused only for identical marks).
- Both shapes 1/2 and 1/3, forward/reverse and positive/negative legs:
  identical net carried scores; every exact rational squared
  rank/Frobenius bound holds. Full raw phase, lag, factor and gauge
  marks retained in the reproducible digest/--full output.
- Finite descriptive discriminator: remaining literal signed scores
  at levels 0,1 in these three windows respectively approximately
  (0.00640,0.03560),(-0.00144,0.00876),(0.00252,0.01025).
  Wrong entries approximately (1.925,4.791),(2.002,4.914),
  (2.095,4.895). Bounds are coarse: literal forward symmetric-shape
  squared bounds at level 1 approximately 4.87,3.64,2.93. These are
  descriptive rounded values of exact receipt entries, NOT
  asymptotic evidence or a proof of useful bound decay.

From repository root:
```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_factorizationis_existentialis/probe.py > /tmp/fe_receipt.json
cmp /tmp/fe_receipt.json research/2026-12-28/principia_factorizationis_existentialis/RECEIPT.json
PYTHONPATH=. python research/2026-12-28/principia_factorizationis_existentialis/probe.py --full > /tmp/fe_raw.json
sha256sum -c research/2026-12-28/principia_factorizationis_existentialis/SHA256SUMS
```

Full repository, provenance/foundation/ordinal gates, Lean and CI
not run (partial mirror). No selected-limit or main-merge claim.

Final compact receipt replay byte-for-byte identical. --full branches
not separately executed; compact probe constructed and hashed full marks.
