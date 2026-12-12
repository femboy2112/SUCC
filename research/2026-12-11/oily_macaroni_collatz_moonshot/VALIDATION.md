# Validation and authority (2026-12-11, cloud container; Python 3.13.18, numpy 2.x, 2 cores, 7 GB)

## Executed in this session

| gate | command | result |
|---|---|---|
| provenance | `python scripts/verify_provenance.py` | `SOURCE_PROVENANCE_VERIFIED`, rc 0 |
| required probe | `python scripts/observer_foundations_probe.py` | rc 0 |
| required probe | `python scripts/ordinal_succ_report_probe.py` | rc 0 |
| packet probe | `python probe.py` | **343 055 exact assertions passed** (A 13 578, B 186 625, C 12 027, D 2 224, E 128 127, F 437, G 37), 13 s; receipt `receipts/receipt.json` |
| packet tests | `python -W error -m unittest tests.test_oily_macaroni_collatz_moonshot` | 16 tests OK, 2.7 s (stdlib only) |
| level certificates | `python inverse_tree_bigk.py K P Q` for (11, 21/25), (13, 43/50), (14, 87/100), (15, 22/25), (16, 71/80) | each `verified_exact_int64: true`; receipts with SHA-256 of the certificate vector; level 16: 43 046 721 classes, 561 s |
| cross-check | numpy-proposed vectors at levels 11 and 13 re-verified by the stdlib routine `om_core.verify_tree_certificate` (separate index construction) | identical SHA-256 to the committed receipts, identical weights, minimum and slack |
| exponent chain | `python inverse_tree_chain.py` | 16 nodes, levels 4–11, union (0, 0.84], every node re-verified by the stdlib exact routine; 86 s |
| tightness probe | `python tightness_probe.py` | 229 survivors; OM-S3 holds on all (asserted) and is far from tight (OBSERVED verdict in SELECTED_ORBIT.md OM-S6) |
| float diagnostic | `python spectral_bottom_observed.py` | OBSERVED finite-aperture bottoms; consistent with OM-T4 (always above the certified λ, below the ray bound in the limit); not a certificate |
| full repository suite | `python -m unittest discover -s tests -p 'test_*.py'` | see "Full suite" below |

## What the receipts do and do not establish

- **Exact**: sections A–E, G and the certificate checks of F are integer/Fraction arithmetic. The level-k inequalities are checked in int64 with an asserted overflow bound (S + B + 1 ≤ 62) or in Python integers; the dyadic weight bounds are verified by big-integer powering.
- **Search heuristics only**: all floating-point power iterations, the reported Perron ratios and the "observed thresholds". A float never enters a proof; a candidate vector is accepted only after exact verification, and the test-suite includes a hostile mutated certificate that must be rejected.
- **Not certified**: infeasibility above the observed thresholds; any statement about the limit k → ∞; the finite-aperture spectral floats; the sampled isoperimetric ratios (FLOAT, labelled OBSERVED in the receipt).
- **Not independent**: probe and tests share `om_core.py`. The independent elements are (i) the brute-force ancestor counts replaying OM-T2 on actual integers, (ii) the stdlib re-verification of numpy-proposed chain nodes, (iii) exact linear algebra for OM-G1, (iv) the 5x+1 and negative-integer controls. No second implementation by another agent exists; none is claimed.
- The level ≥ 12 certificate vectors are not committed (size); the receipts pin them by SHA-256 and the runs are deterministic on this toolchain. A different BLAS/numpy could produce a different (equally valid) vector with a different hash; validity is established by the exact check, not by the hash.

## Corrections after external audit (2026-12-11, #883 round 2)

- **tightness_probe.py terminal phase (my error).** The path ends at 4 and continues 2, 1, 2, …, i.e. parities 0, 1; the probe padded with 1, 0. Fixed; the probe now also asserts that the padded journal equals an independent orbit replay. Corrected values: p/N minimum 183/70, median 176/35 (was 37/14, 176/35). No theorem depended on the probe; the retirement verdict is unchanged.
- **Rotation codings (my error).** "Coding of an irrational rotation by one interval has p(n) = n + 1" is true only in the Sturmian case; fixed in SELECTED_ORBIT.md.
- **Attribution.** Dubickas' precedent for linear complexity lower bounds added.
- #883's reproduction of this packet (16 tests, 343 055 assertions, matching JSON) is recorded there; the level-16 search was not rerun by them.

## Not done

- No Lean/formal check of any OM claim. No hosted CI run was dispatched or observed for this branch; no claim that CI passes.
- #868–#878 not re-read; sibling repositories `collatz`, `collatz-proof` and the ChatGPT-side history not accessible (FRONTIER.md).
- Literature search was targeted, not exhaustive (Krasikov–Lagarias, Applegate–Lagarias, a 2026 survey-type preprint citing an unverified x^0.90 claim). No priority audit.
- §V of the brief (quantum geometric tensor, Berry curvature, autonomous controller/action principle) was not advanced.

## Full suite

`python -m unittest discover -s tests -p 'test_*.py'` on this branch (15 092 inherited tests + the 16 packet tests): **Ran 15108 tests in 1298.8 s — 15105 passed, 2 skipped, 1 error.** This is not a clean green run and is not reported as one.

The single error is `test_eodcs_meta_choice_descent.TestMetaChoiceDescent.test_exact_probe_receipt_and_independent_count`: it launches `scripts/meta_choice_descent_probe.py` in a subprocess, which failed with `ModuleNotFoundError: No module named 'observational_succ'` because this container never ran the documented setup step `pip install -e ".[test]"` (the package was importable only through the test runner's working directory). Re-running that module with the repository root on `PYTHONPATH` gives 11/11 OK. The error is an environment artifact of this session, in a file this branch does not touch; it was reproduced and explained rather than dismissed. A clean single-pass run in a properly installed environment (or hosted CI) is still owed and is not claimed.

`| full repository suite |` row above refers to this section.
