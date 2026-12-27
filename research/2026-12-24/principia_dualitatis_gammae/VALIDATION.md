# Validation — 2026-12-24 (America/New_York)

Parent bf3b8e36754484c59d109e19c1c6606f184899fb, tree
1b5a8d7ee31dfa6add724621e1639a10b6f09e00.
Non-main additive branch, no archival source changes.

| Check | Parent | Child |
|---|---|---|
| verify_provenance.py | PASS | PASS (72 items, 17 byte-identical archives) |
| observer_foundations_probe.py | PASS | PASS |
| ordinal_succ_report_probe.py | PASS | PASS |
| Full unittest discovery, 150-second bound | TIMEOUT 124; no failure printed before limit | TIMEOUT 124; no failure printed before limit |
| Focused DLG tests (final probe) | N/A | PASS, 10 |
| CV parent | inherited | PASS, 9 |
| AP ancestor | inherited | PASS, 12 |
| CA ancestor | inherited | PASS, 10 |
| GI ancestor | inherited | PASS, 7 |
| Final receipt regeneration | N/A | exact byte equality |
| Diff whitespace check | N/A | PASS |

The bounded post suite started with the core new probe/tests; subsequent
additional prime denominator/CRT assertions were independently rerun
in the final targeted checks and raw regeneration. No complete-suite
or remote CI pass is claimed, and no Lean formalization was performed.
No finite experiment validates an asymptotic selected normality claim.

Reproduction from root:

```sh
python -m unittest discover -s tests -p 'test_principia_dualitatis_gammae.py'
python research/2026-12-24/principia_dualitatis_gammae/probe.py | cmp - <(gzip -dc research/2026-12-24/principia_dualitatis_gammae/receipt.json.gz)
python scripts/verify_provenance.py
```

Raw SHA256 6bb00e9b31d0c7d25dfe9c3568659c380f441f1a34a74d4fb9fcedb7615f45b5;
714354 bytes, gzip 251765 bytes. Exact finite receipts:
three source windows (64,13), (100,19), (122,17) with respectively
10,13,16 genuine fresh-prime jet permutations and 34,49,60 old protected
prime records. Whole CRT slope certified coprime to the fresh-prime
product; actual selected lag denominator divisible by the combined
surviving product. No rounded Fourier sums. Two wrong-seed exact-force
comparison windows and two deformed aperture windows; these finite
apertures need not be asymptotic-scale, and exact variation is paid.
The independent holdouts include a late plateau near tick 501,
rational orders, signed mutation/aliases, early-residual rejection,
factorial denominator guard and 137-bit wrong-seed lock. All comparisons
explicitly noncanonical. Selected chronological inequality CV-9 OPEN.
