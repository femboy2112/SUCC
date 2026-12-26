# Validation — CONNEXIONIS OBSERVATORUM

Parent SUPPORTUS #1083 a829c7757a4267693bea02e8234528a434756bc6. Partial connector-backed mirror rather than full root checkout. Verified 80 local Python/test/README Git blobs against exact parent; root governing files and current sister ABSOLUTAE #1061 pinned read-only. No inherited path changed.

- Inherited baseline available Principia suite: 111 tests passed (173.596 seconds).
- Final new focused suite: 11 tests passed (0.244 seconds). 122 successes across separate runs, not full root/CI/Lean verification.
- Probe recovered 320 literal clocks, 113 prime births. 32 exact bridge statistics across four shape parameters and lengths 1..8. 364 fully labelled ordinary/affine comparison paths with exact rational weights, all path inputs/outputs, edge forces, winding and chart-translation ledgers. All corrected routes end at actual P when compared in that frame; unit tests also check arbitrary offset transport.
- Independently computed the entire exact unwrapped phase distributions by triangular recursion on last edge plus jump count, matching the enumerated paths for ten banks. Explicitly separate path labels; aggregation is diagnostic only.
- All four matched affine bridges have certified squared-coherence upper bounds below 1. Certified phasor intervals use original outward rational instrument; e.g. n=64,h=1,d=2 ordinary retention squared ~0.999999992, affine ~0.51568211. Long holdout d=5, h=-2 on original rows 241..246, not optimized to a matched horizon. No finite-to-infinite extrapolation; asymptotic estimates proved in README.
- Mutations include uncompensated switch vs chart-corrected route, same-force rational common seed with P terminal zero, late shared prime edit with canonical gamma range violation, wrong chronology and unavailable horizon rejected.
- Full replay: 14 paired raw streams decoded and independently SHA256-recomputed; canonical compact result byte-identical to receipt.json. Entire original source/null/birth and path records accessible via --full.

Reproduce from full parent checkout plus this patch:
```sh
python -m unittest discover -s tests -p 'test_principia_connexionis_observatorum.py'
python research/2026-12-25/principia_connexionis_observatorum/probe.py > /tmp/conn-compact.json
cmp /tmp/conn-compact.json research/2026-12-25/principia_connexionis_observatorum/receipt.json
python research/2026-12-25/principia_connexionis_observatorum/probe.py --full > /tmp/conn-full.json
sha256sum -c research/2026-12-25/principia_connexionis_observatorum/SHA256SUMS
```

Original source, signed cofactor and birth ledgers are retained separately from declared mixed-path comparisons. Full-root provenance check, root suite, foundation scripts, formal proof assistant and CI not run in partial mirror. Actual selected identity concentration, pi normality, and physical claims not certified.
