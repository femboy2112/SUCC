# Validation and limitations

## Exact baselines

Parent is the remote #1121 head 5b57a7a86bb3c0b13624aa8d8516ddd5a7355159, stacked on #1118. Direct Git access through this environment failed SSL certificate validation (both GitHub and the available team Git host); no TLS bypass or login workaround. Used the authorized GitHub connector to fetch a partial mirror at that immutable commit, resolving the actual native import chain until it loaded. Each of the source entries in SOURCE_BLOBS.txt has a matching local git blob hash. Source files and archived manifests were not changed.

At the untouched parent:
- test_principia_renormalizationis_fibonaccianae.py: 7 unittest methods PASS.
- test_principia_gaussianae_transportationis.py: 7 unittest methods PASS.

New focused test_principia_cordarum_arithmeticarum.py: 8 unittest methods PASS. These include hundreds of exact subcases. Method count is not inflated to assertion count.

## Canonical probe (receipt.json)

Run on the same byte-verified mirror. Re-execution produced a byte-identical JSON receipt after final changes.
- 1,364 exhaustive positive valuation words, lengths 1..5, alphabet 1..4: full lift, rank chart, substitution mark, exact two-place decode and literal source verification. In this specific census 266 same-rank/full-lift classes, 169 collision classes. These are not general coverage claims.
- 256 fresh literal positive integer seed holdouts (60-bit sampling and 8..26 turns), independent actual-word replay and lifted substitution.
- All 576 rank pairs modulo 24, with inverse and orbit-rotation controls.
- 45 substituted prefix/address inclusion checks.
- 14 actual native Talisman carry reconstructions and separate signed root-defect reconstructions, using a genuine conductor row; 12 ordinary/covariant Gamma tape cases.
- 7 oscillator ranks, exact coefficients through level 48 by occupation DP and log-derivative recurrence. Auxiliary common-source vs same-level-only dimension count. Distinguish character neutrality from modular weight and full physical consistency.
- Negative controls retained: equal-rank full-lift aliases, opposite-sign neutral debts, a nonintegral affine trace-square, neutral hyperbolic commutator vs phase shift, and endpoint-cancelled spoof seam.

The compact receipt keeps explicit counterexamples, counts and deterministic digests of complete generated rows. To inspect any full row, run/modify the standalone probe. No floating approximations establish these claims. The analytic eta and modular group facts are standard imported classical facts (sources in README), not conclusions from finitely sampled numerical measurements.

## Reproduce from a complete original checkout

From repository root:
```sh
python -m unittest discover -s tests -p 'test_principia_gaussianae_transportationis.py'
python -m unittest discover -s tests -p 'test_principia_renormalizationis_fibonaccianae.py'
python -m unittest discover -s tests -p 'test_principia_cordarum_arithmeticarum.py'
python research/2026-12-26/principia_cordarum_arithmeticarum/probe.py > /tmp/cordarum-replay.json
cmp research/2026-12-26/principia_cordarum_arithmeticarum/receipt.json /tmp/cordarum-replay.json
sha256sum -c research/2026-12-26/principia_cordarum_arithmeticarum/SHA256SUMS
```

AGENTS.md root gates (verify_provenance, full unittest discovery, observer_foundations_probe, ordinal_succ_report_probe), generated catalog checks, registry and CI remain **UNVERIFIED**; cannot run them honestly in the partial source mirror. No CI claim. No modifications to core, donor sources, original manifest, canonical registry, or release state. This is a research-only stacked packet, not a landing-ready integration.
