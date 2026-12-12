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

## Not done

- No Lean/formal check of any OM claim. No hosted CI run was dispatched or observed for this branch; no claim that CI passes.
- #868–#878 not re-read; sibling repositories `collatz`, `collatz-proof` and the ChatGPT-side history not accessible (FRONTIER.md).
- Literature search was targeted, not exhaustive (Krasikov–Lagarias, Applegate–Lagarias, a 2026 survey-type preprint citing an unverified x^0.90 claim). No priority audit.
- §V of the brief (quantum geometric tensor, Berry curvature, autonomous controller/action principle) was not advanced.

## Full suite

Started in this session (background) with the packet test file present; not finished at the time of this commit. No pass is claimed until the result is recorded here.
