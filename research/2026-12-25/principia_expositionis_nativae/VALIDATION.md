# Validation — EXPOSITIONIS NATIVAE

Parent: REACTIONIS ABSOLUTAE #1081, 61c49e21b1ac9c2d128dbbde2c253c9f5bd520b4. Partial connector-backed mirror, not a full checkout. Verified all 60 downloaded parent source/test blobs by Git object hash. Root instructions and ledger, plus pinned SCALAE numerator/conic/FOLIORUM sources, recorded in SOURCE_BLOBS.txt. Sister work is read-only.

- Final focused suite: 8 tests passed.
- Final available inherited + focused Principia regression suite: 102 tests passed (141.962 seconds). No failures.
- Exact source replay: 386 clocks, 134 prime births; literal source, null, birth and rail ledgers retained, along with all selected lift, posterior and cone records.
- Three 64-clock actual shells: starts 64, 192, 320; harmonics 1, -3, 1. Two rational same-force lock controls; positive and negative forced seam mutation controls. Numerical conic-ridge diagnostic also includes completed-lock phasors.
- Full payload replay: 29 stream digest checks passed by recomputing canonical SHA256 from full payloads; compact replay byte-identical to receipt.json.
- Exact rational tests for endpoints, multiple turns, negative forces/harmonics, seam spacing, full posterior, cone stiffness, forcing mutation and wrong-lift controls. Numerical DFT checks calibrate projection/mass identities only, not uniform-in-X asymptotic estimates.

Reproduce from the full parent checkout plus this patch:
```sh
python -m unittest discover -s tests -p 'test_principia_expositionis_nativae.py'
python research/2026-12-25/principia_expositionis_nativae/probe.py > /tmp/en-compact.json
cmp /tmp/en-compact.json research/2026-12-25/principia_expositionis_nativae/receipt.json
python research/2026-12-25/principia_expositionis_nativae/probe.py --full > /tmp/en-full.json
sha256sum -c research/2026-12-25/principia_expositionis_nativae/SHA256SUMS
```

The 102-test total is the available local mirror's Principia suite; no claim of full-root test, Lean verification, or CI status. EN-05/06 estimates are mathematical arguments in README, not inferred from finite samples. Full selected exposure exhaustion, normality, and mixed-primary dictionary transfer remain open. No physical law claim.
