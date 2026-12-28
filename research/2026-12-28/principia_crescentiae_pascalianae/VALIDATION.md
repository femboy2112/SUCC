# Validation

2026-12-28; verified partial mirror of #1173. 53 pinned files matched
before edits.

- Baseline: 66 focused Talisman tests PASS (7.241s).
- Final: 74 focused tests PASS (8 new, 7.579s). Tests include exact
  dyadic roots/weighted derivative, exact traces with signed inputs,
  independent exhaustive parity seed bijection through depth 8,
  incomplete-cohort remainder, distinct growth weights, pair lag
  identities, prefix/suffix exchange and native literal/wrong-entry/seam.
- Fresh deterministic probe: four additional root cuts (orders 8,16,32,64);
  80 signed exact character-trace holdouts; 55 signed pair-lag holdouts;
  four integer cohorts at depths 7,8,9,10 (complete and incomplete);
  rare-spike controls d=4,8,16,32. All arithmetic checks pass.
- Three new native overlap scales X=1808,2688,3456, N=666,928,1191;
  banks 12,23,26. Nine actual/mutated histories, depth 2
  (off prescribed depth 1). Literal origin impulse zero; both mutant
  entries nonzero, later force impulses zero. One raw seam at each
  activated control; no completed-word change on these scales.
  Return incidences 113,123,128. Heavy-return threshold 1/3 had
  zero qualifying lags; checked separately nonempty at-least-one-return
  calibration (111,120,128 lags). Short sets contain 2,3,4 lags.
  All raw/completed growth, signed lag scores, boundary exchange,
  and native pair carry checks passed.
- Final compact replay byte-for-byte identical. In-memory full mark
  mode independently replayed at X=1808, all three raw digests match.
  Full output for all scales is reproducible; all-scale full output
  mode not separately run. Digests do not replace the underlying marks.

From repository root:

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_crescentiae_pascalianae/probe.py > /tmp/cp_receipt.json
cmp /tmp/cp_receipt.json research/2026-12-28/principia_crescentiae_pascalianae/RECEIPT.json
PYTHONPATH=. python research/2026-12-28/principia_crescentiae_pascalianae/probe.py --full > /tmp/cp_raw.json
sha256sum -c research/2026-12-28/principia_crescentiae_pascalianae/SHA256SUMS
```

Full repository/provenance/foundation/ordinal scripts, Lean and CI
not run (partial verified mirror). No theorem-status promotion,
main merge or claim of selected source entropy exhaustion.
