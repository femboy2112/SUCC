# Validation

Parent: `08c107e1c8d963841d947a23213c4764640798c1`; isolated research
branch. All Python fixtures executed locally using the checkout on
2026-12-24. No unrelated source or archived theorem changed.

## Reproduction

From repository root:

```sh
export PYTHONPATH="$PWD"
python research/2026-12-24/principia_dualitatis_diagonalis/probe.py > /tmp/ddi.json
cmp /tmp/ddi.json research/2026-12-24/principia_dualitatis_diagonalis/RESULTS.json
python -m unittest discover -s tests -p 'test_principia_dualitatis_diagonalis.py' -v
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python -m unittest discover -s tests -p 'test_*.py'
```

Results of targeted replay: 8 tests passed. Receipt replay byte-identical,
SHA-256 `c3b4198cc0be1c6fe1f82c8ccb31b741ce6b83322090acd312edb349eba18ada`.
Exhaustive across width/alphabet pairs (1,2),(2,2),(3,2),(1,3),(2,3):
7,091 encoders, 614 decoders. Larger seeded holdouts: 400, across
(4,2),(5,2),(6,2),(3,3),(3,4). These are finite observations. The
verifier separately rescans incidence and profile values; the plus
orientation and incidence index are checked for every Boolean encoder.
Finite native clock widths 1–7, exact rational variance and literal
four-pole BBP replay. For width 4 the selected clock indices are 3 and
11, colliding at address 3 and distinguished by bit 3, with variance
1/4 and pair floor 1/64. The complete local fiber, signed seam and exact
source states are retained in RESULTS.

Negative controls: truncated word family fails realization; unmatched
decoder yields address drift; dropped fiber receipt rejected; singleton
alphabet refused; empty profile distinguished from mixed; sharp variance
and vanishing mass controls. The first deliberately broken selector
fixture used a mixed fiber whose mutant value happened to agree with
the healthy selector; it was not discriminating and was replaced by
a singleton-profile fixture. The corrected mutation is rejected.
Finite query mutation preserves the declared transcript but changes
vacancy at an unqueried address. The proof, not a sampled extrapolation,
certifies the infinite black-box boundary.

Baseline and post-edit required cheap probes:
- verify_provenance.py: exit 0, SOURCE_PROVENANCE_VERIFIED (72 items,
  17 byte-identical research archives, 55 mechanical namespace migrations).
- observer_foundations_probe.py: exit 0.
- ordinal_succ_report_probe.py: exit 0.

Full existing unittest discovery was started on the pinned baseline before
the research additions; completion had not been observed when this
receipt was assembled. New tests were separately completed on the final
tree. No full-suite or hosted-CI pass claimed without a final receipt.
Lean executable was not available; no new kernel-checked theorem or
independent human review is claimed. Mathematical statements have
explicit elementary proofs; finite tests do not establish them.
