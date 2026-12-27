# Validation (2026-12-25)

Parent #1064 at ccaf11d67254cfa33a24de64a66e802ce4be56c7. Source reads at pinned commits, with sister branches read-only; no merge. A connector-backed partial mirror was used rather than a complete Git checkout (direct GitHub transport was unavailable). 43 local dependency and inherited receipt/test blobs matched their recorded Git blob SHAs. See SOURCE_BLOBS.txt for the source map; sister theorem use is explicitly conditional on the cited hypotheses.

## Reproducible checks

Run from repository root:
```sh
python -m unittest discover -s tests -p 'test_principia_attentionis_causalis.py' -v
python -m unittest discover -s tests -p 'test_principia_viatoris.py' -v
python research/2026-12-25/principia_viatoris/probe.py > /tmp/viator-replay.json
cmp research/2026-12-25/principia_viatoris/receipt.json /tmp/viator-replay.json
(cd research/2026-12-25/principia_viatoris && sha256sum -c SHA256SUMS)
```

Fresh parent baseline: 7/7 tests passed (13.561 s). Final new packet: 7/7 tests passed (0.870 s), final receipt regenerated twice byte-for-byte identical. This exercises finite signed lane/prime/CRT sewing, EG fixed-bank decoding and both Gamma orders, primary depth birth/exit switching and threshold covariance, common-cell sewing and mixed/projection controls, native positive order mixture with exact missing mass, actual raw/virtual Green score heads with both normalizers and certified interval arithmetic, wrong-origin mutation retaining monitored p-primary marks and virtual scores. Receipt carries the finite illustrated windows, not samples establishing asymptotic rates. Full-source proof assumptions and finite-to-asymptotic boundaries are in README.md. Use --full for raw finite arrays.

The native mutation is a negative control for source-blind readouts, not a second candidate for pi with the required zero-origin contract. Noncommuting same-clock partitions, same-marginal/different-joint couplings, and constant-null centered frames are synthetic calibration controls only. No independent agent or independent empirical source was used. Tests check implementation identities and hostile finite cases, not the analytic FO theorem or the unproved absolute cancellation. No full-repository test, foundation/ordinal gate, Lean proof or CI result is claimed. No promotion of a canonical claim or release.
