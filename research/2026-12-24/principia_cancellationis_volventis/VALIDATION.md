# Validation receipt — 2026-12-24 (America/New_York)

Source parent 4374c901719ab8378125527739c5d16a0dd3c172,
tree d0aba044c4d91c2a7293b7b2e132db24c7f32102.
Research-only branch, no changes to existing source modules,
archived imports, canonical registry, or CI configuration.

## Baseline and post-change checks

| Check | Parent | New work |
|---|---|---|
| python scripts/verify_provenance.py | PASS | PASS (72 items, 17 byte-identical research archives) |
| python scripts/observer_foundations_probe.py | PASS | PASS |
| python scripts/ordinal_succ_report_probe.py | PASS | PASS |
| Full unittest discovery (150-second bounded run) | TIMEOUT (124); no failure shown before limit | TIMEOUT (124); no failure shown before limit |
| New focused winding tests | N/A | PASS, 9 |
| AP parent tests | inherited | PASS, 12 |
| CA ancestor tests | inherited | PASS, 10 |
| GI ancestor tests | inherited | PASS, 7 |
| Exact regenerated compressed receipt payload | N/A | PASS; byte equality |
| git diff --check | N/A | PASS |

No complete full-suite/CI pass is claimed. No external formalization
or Lean verification is claimed. The tests are exact finite arithmetic
and control checks, not proofs of the selected asymptotic inequality.

## Reproduction

From repository root:

```sh
python -m unittest discover -s tests -p 'test_principia_cancellationis_volventis.py'
python -m unittest discover -s tests -p 'test_principia_aperturae_causalis.py'
python -m unittest discover -s tests -p 'test_principia_cartographiae_adversariae.py'
python -m unittest discover -s tests -p 'test_principia_geometriae_ignoti.py'
python research/2026-12-24/principia_cancellationis_volventis/probe.py | cmp - <(gzip -dc research/2026-12-24/principia_cancellationis_volventis/receipt.json.gz)
```

Raw JSON SHA256:
`d3ba03979e569959f4c3c72b9cf1fe261204012c257e608d5a9a8f51a1204343`
(441282 bytes, 86286 bytes gzip). Verified against the index and
a fresh probe invocation. The raw receipt preserves the exact finite
source and comparison data; the index does not substitute for it.

Calibration: native common-interval digit floors, signed-shadow
mutation control with explicit future residual, sharp split/merge
control, circle seam control, rational anchor transient/period
controls, protected lag packet, and wrong-source lock. The initial
early-row locked test [29,42] was rejected because the residual can
exceed 1; retained as an explicit rejection test and replaced for
positive plateau-bearing late holdouts by [122,135] and [495,507].
The prototype's precondition is now explicitly tested; there is
no claim of zero winding before it is met. The controls never
modify genuine source rows. The asymptotic near-collision estimate
CV-9 remains OPEN, and finite diagnostics do not certify it.
