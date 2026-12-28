# Validation receipt

2026-12-28, pinned parent partial mirror (see PROVENANCE.md).

- Baseline: 48 inherited focused Talisman tests passed.
- Final: 57 focused tests passed, including 9 new tests (final run 5.993s).
- Fresh probe: exact finite monoid cuts 211, 257, 317; exact rational Green checks on 80 new signed vectors with a direct inverse solver; cutoff 4096 all-prime/radix compression; branch-winding mutation preserving scalar product; three native BBP overlap scales (X = 1568, 2336, 3136; N = 561, 826, 1082) and nine histories (literal, wrong-entry lock, full-grid seam). Origin impulse absent for literal histories, present in the two mutated cases at every scale. All exact checks completed.
- The final compact receipt was regenerated twice; byte-for-byte identical. Raw carry objects are reproducible with the full option; the compact receipt records their SHA-256 digests as well as exact aggregate and transport data. No claim that hashes alone recover raw carry.
- Conservative banks of sizes 11, 20, 22, depth 2 (off the prescribed depth 1 for these scales). Tests do not certify the asymptotic selected orbit or OT-08.
- Rational returning sector at q=1/16: c=16/225, kappa=257/225, H=8 tail epsilon=17/7549747200.

From repository root:
```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_logarithmi_existentialis/probe.py > /tmp/le_receipt.json
cmp /tmp/le_receipt.json research/2026-12-28/principia_logarithmi_existentialis/RECEIPT.json
PYTHONPATH=. python research/2026-12-28/principia_logarithmi_existentialis/probe.py --full > /tmp/le_full_carry.json
sha256sum -c research/2026-12-28/principia_logarithmi_existentialis/SHA256SUMS
```

Full repository tests, foundation/ordinal gate scripts, Lean and remote CI were not run in the partial mirror. No main merge or theorem-status promotion.
