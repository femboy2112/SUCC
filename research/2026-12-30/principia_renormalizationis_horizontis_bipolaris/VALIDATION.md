# Validation receipt and reproducibility

Validated 2026-12-30 against pinned parent #1163 and read-only sister #1192. Connector-backed partial source mirror; downloaded mirror source bytes checked against originating Git blob hashes. Missing dynamic dependencies during initial collection were recovered from the same pinned parent, not worked around or substituted. No claim of full repository CI.

- Inherited targeted baseline: 29 tests passed (EA, PP, bipolar dissipation).
- Final targeted suite: 36 tests passed, including seven new exact regression tests; runtime 11.590 s on the validation environment. Independent literal odd-step and C/B recurrences, character shell/control grid, 3192 ordered distinct actual odd pairs, actual fixed-source lagged comparisons, unbounded joint recharge family, genuine co-terminal merge, repeated blocks, Talisman paid-aperture censoring and mutation rejection, primary exhaustion controls.
- Compact deterministic probe replay: final two runs byte-identical. 192 predetermined seed/lag holdouts, 8025 compared edges, 5306 valuation switches, 47 genuine stops. Seven canonical sources at two lags, four arbitrarily deep constructed hostile pairs, and five repeated words. Seeded data are finite executable checks, not a random model of Collatz, not proof of universality.
- Cross-implementation check: independently executed the exact RZ sister binary shell implementation over all 65,536 ordered pairs mod 256. Its canonical JSON SHA-256 agreed with the new implementation: `87f628fca0d4d60b565e2daa7fa26c33d83b590f9925bd0309b8e418ca88309d`.
- The compact receipt archives exact counters, signed corrections, selected hostile marks, and SHA-256 digests of all actual histories, two Gamma lanes and pair steps. The --full mode produces all marked histories without loss. The proof is mathematical; finite checks try to break its derivation and preserve actual controls.

From repository root on the pinned child:

```sh
python -m unittest discover -s tests -p 'test_arithmetic_evaporation.py'
python -m unittest discover -s tests -p 'test_principia_pingpong_arithmetici.py'
python -m unittest discover -s tests -p 'test_principia_dissipationis_bipolaris.py'
python -m unittest discover -s tests -p 'test_bipolar_horizon_rigidity.py'
PYTHONPATH=. python research/2026-12-30/principia_renormalizationis_horizontis_bipolaris/probe.py > /tmp/rhbp-replay.json
cmp /tmp/rhbp-replay.json research/2026-12-30/principia_renormalizationis_horizontis_bipolaris/RECEIPT.json
PYTHONPATH=. python research/2026-12-30/principia_renormalizationis_horizontis_bipolaris/probe.py --full > /tmp/rhbp-full.json
sha256sum -c research/2026-12-30/principia_renormalizationis_horizontis_bipolaris/SHA256SUMS
```

Full repository required checks (provenance guard, all-suite tests, observer and ordinal probes), hosted CI and Lean were **not run/certified** in the partial mirror. See SOURCE_BLOBS.txt for pinned sources, the manuscript and CLAIMS.md for epistemic scope. The proof target RHB-R remains open, and no evidence here is a universal Collatz proof.
