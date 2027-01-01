# Validation

Dependency mirror (244 authenticated source paths), not complete
repository checkout. Parent manifest: 11/11 verified before edits.
Baseline: 125 inherited Talisman tests passed. Final suite target:
132 inherited/new Talisman tests (7 new). No full repository CI or
formal Lean certification asserted. Required repository-wide scripts
were not present in this dependency mirror.

Reproduce from repository root:

    python -m unittest discover -s tests -p 'test_talisman*.py'
    PYTHONPATH=. python research/2026-12-31/principia_curvaturae_primitivae/probe.py > /tmp/cp.json
    cmp /tmp/cp.json research/2026-12-31/principia_curvaturae_primitivae/RECEIPT.json
    sha256sum -c research/2026-12-31/principia_curvaturae_primitivae/SHA256SUMS

Probe: 91 receipts (88 raw traces, 3 RZ histories), 5847 raw arrows,
14 live links including four positive recharge instances (one actual
discovery and its three moving-origin aliases), one frontier retreat,
86 valid distinct high windows, 316 zero frames retained, 360 marked
RZ pairs. Fresh 48 160-bit origins, seeded 202612312211, length 96;
32 small controls. Independent raw recurrence (low bit, integer
ternary division) recovers letters, integer ranks, selected live
clocks, both local valuations, primitive ratio and normalized gain.
The fresh holdout is not an independent theorem proof or an estimate
of event frequency. Moving aliases share provenance and do not count
as independent origin dynamics. Receipt hashes cover each complete
projected raw/step/link/window record and each full native pair lift.
Second run reproduced receipt byte-for-byte.

Tests: exact two-word exchange, homogeneous actual growth, steady
mask, 837799 raw peak, reserve release mutation, origin alias, dual
chart covariance and wrong-covector control, certified rational logs,
retreat and weighted moment caps, crossing links and independent
marked RZ pair recomputation. The RZ test's signed pole channel has
nonzero pair motion. The positive-recharge discovery is authenticated
in the raw trace; no native pair of two nonzero recharge charges
was found in the small RZ histories. No claim of measured nonzero
positive-recharge pair spectrum in those histories. Nontrivial
recharge-spectrum holdout remains outstanding.

Conclusions: exact finite arithmetic/analytic bounds under stated
hypotheses; the unweighted fixed-origin replenishment question and
physical ER=EPR remain open.
