# Validation receipt, 2026-12-31

Local workspace is a sparse exact Git-blob mirror of the parent, not a full clone. 68 unique verified inherited files (see SOURCE_BLOBS). The connector was used for Git writes. All added files are additive, no imported or archival edits.

Executed:
- `python -m unittest discover -s tests -p 'test_causal_bayes.py' -v`: 10 passed, including 100 fixed-seed positive rational matrix holdouts, two independent score variance expressions, zero rows, support guards, cost lookahead, duplicated observations, destructive actions, actual Collatz and native digit census.
- `python -m unittest discover -s tests -p 'test_*.py'`: 99 passed **in sparse mirror**, including 89 inherited targeted tests; not the entire remote repository suite.
- `python scripts/observer_foundations_probe.py`: exit 0.
- `python scripts/ordinal_succ_report_probe.py`: exit 0.
- `python scripts/verify_provenance.py`: blocked by unmirrored provenance/IMPORT_MANIFEST.json. This is a local access/coverage failure, not a pass or evidence parent provenance is defective. Full repository checkout and full suite/provenance are required before merge. No CI result claimed.
- `python research/2026-12-31/principia_inferentiae_causalis/probe.py` reproduces RECEIPT.json; re-run under PYTHONHASHSEED=123 byte-identical.
- `python .../probe.py --full` generated complete lossless full-carry JSON, stored with gzip -n; SHA256SUMS checks file bytes; compact full_sha256 checks canonical sorted compact JSON rather than pretty-printed bytes. Replay on parent plus additions.
- Every nonzero-observation posterior integrates to its prior exactly; conditional innovation budget equals terminal difference; terminal collision independently counted from raw partition; original Collatz affine word reconstructs endpoint. Null and mutation constraints exercised in unit tests.

Validation limits: no stochastic adaptive operational simulator beyond the mathematical finite-kernel theorem and deterministic native field with hidden-state uncertainty; arbitrary stochastic kernels tested in the static dagger/Fisher implementation. Kernel estimates and out-of-model effects not calibrated. Exact rational planner exponential in horizon; finite reference, not a production learner. Raw source authentication and identity rely on declared marks/context plus pinned code. No selected-source asymptotic estimate, physical observation, or Nous runtime tested. See claim ledger and NOUS plan.
