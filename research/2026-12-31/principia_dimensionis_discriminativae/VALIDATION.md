# Validation — scope and reproducibility

Pinned source: #1219 head 65c4f57268de24c6a67b4e493d39aa81ac2ee457.
Direct git transport failed TLS certificate verification; used
the authorized repository connector, without disabling TLS.
Retrieved 57 exact source/test/probe files and recursively followed
module imports. All 57 Git blob hashes matched independently.
Python 3.12 environment. Full repository checkout and archive
not available; full test discovery and imported-history provenance
are not claimed. The required provenance verifier was attempted
and stopped at missing provenance/IMPORT_MANIFEST.json in the
sparse mirror; no imported source was modified.

From repo root:

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_discriminative_dimension.py'
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_causal_machine.py'
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_primitive_compensation.py'
PYTHONPATH=. python scripts/observer_foundations_probe.py
PYTHONPATH=. python scripts/ordinal_succ_report_probe.py
PYTHONPATH=. python research/2026-12-31/principia_dimensionis_discriminativae/probe.py > /tmp/dd.json
cmp /tmp/dd.json research/2026-12-31/principia_dimensionis_discriminativae/RECEIPT.json
sha256sum -c research/2026-12-31/principia_dimensionis_discriminativae/SHA256SUMS
```

Results in sparse pinned mirror:
- 7 new tests pass; 4 parent causal-machine and 5 parent primitive
  compensation tests pass (16 test methods total).
- New tests include all 2,047 positive odd live seeds below 4096,
  64 exact delayed splits, all 10 transition witnesses, independent
  rational row reduction for ranks, 256 length-four words with
  5 cuts each, 70 sets of four ticks × four omissions, 84 sets of
  three fitting ticks with fresh holdouts 1–12 and 13.
  The three-tick residuals do not use output data to choose the
  test clocks. Complete four-lane comparisons, three-lane nulls,
  source coefficient mutations, boundary S, one-sign cohort,
  count/order and count/clock aliases, repeated-clock defects,
  and native section-composition seam plus alternate-section control.
- Both required inherited observer probes exited successfully.
- Deterministic receipt regenerated twice, byte-identical.
- No full discovery, remote CI, formal-kernel or selected-limit
  claim. No finite result is a proof of a universal open endpoint.
