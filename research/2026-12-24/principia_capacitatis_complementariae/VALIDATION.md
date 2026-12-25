# Validation and provenance

- Parent: PA #1036, commit f7d54549021b3679cba282d918b660984d24f155,
  tree b7638ef4cdee6eb5e6493c0d971ae426c6432281.
- Read-only sister ES commit 6146c3790057c0e271928cdc21a5c17a4511e48b
  (principia_embeddingis_selectivae/README.md and embedding.py).
  Full protected packet and envelope asymptotic credited to DG/ES.
  Existing CIRCLE_ZERO_FRAME_TRANSPORT, CIRCLE_CYCLOTOMIC_ORIGIN_GAUGE
  and pi_polygon_normality.py consulted. No imported or historical
  source modified. Classical Euclidean facts, BBP identity and
  fixed-modulus PNT-AP explicitly imported as in parent and ES.
- Baseline parent PA tests: 6/6 passed.
- New PC tests: 6/6 passed. Initial small-square lower-bound
  tolerance in the *test* was too tight for directed rounding;
  corrected from 10^-5 to 10^-4, then reran all six. The polygon
  construction and proved error bound did not change.
- Provenance verifier: exit 0, 72 items, 17 byte-identical archives.
- Observer foundations and ordinal SUCC report probes: both exit 0.
- Full unittest discovery: 120-second timeout (exit 124);
  not certified as a completed all-suite pass. Targeted tests run
  separately after final changes.

## Exact receipts

The geometry-only polygon circuit uses isqrt (no trigonometric or
π input) tested at n=0,8,32,128 plus intermediate/nesting controls.
The decoder determines the sole exact raw B_J for J=64,128,256
and held-out 73,193,511 from geometric and Γ bounds, protected odd
marks and modular dyadic recurrence; A_J/B_J audited afterwards.
The last holdout has 241 protected primes and a 1757-bit residual
odd denominator. Each one-index signed mutation is rejected.
Source lanes are separately verified and stored. Every other
primary coordinate is reconstructible from the decoded raw lift.

Hostile controls B=512,k=1 and B=768,k=2:
geometry-selected terminating prefix T=541 and 798, respectively;
same raw pre-window envelope with 423 and 600 primes, preserves
6 and 10 PA protected primary marks plus binary rail. Both pass
the actual signed entry screen and m b^B |s_B|<B^-2.
Uniform rigorous bound (NOT enumeration of individual contacts)
certifies 116403 and 271953 suffix pairs, respectively.
Five sampled exact raw CRT anchors per shell verify unchanged
binary aggregate, every protected primary mark, translated exact
signed interval and certain contact label; full original and mutant
CRT/deck retained. Exact prime envelope and rounding witness retained.
These are marked adversarial wrong seeds, not source observations.

Independent signed BBP audit of the geometry interval runs AFTER
the seed choice; source code shares the classical identity as a
mathematical dependency. Rank stability verified on dense, sparse,
clustered and seam-crossing rational clouds via exact rank products;
the asymptotic bound is a proof, not extrapolation.

Reproduce from repo root:

```sh
p=research/2026-12-24/principia_capacitatis_complementariae
python "$p/probe.py" >/tmp/pc.json
gzip -dc "$p/receipt.json.gz" | cmp /tmp/pc.json -
python -m unittest discover -s tests -p 'test_principia_capacitatis_complementariae.py' -v
python -m unittest discover -s tests -p 'test_principia_praevalentiae_arithmeticae.py' -v
```

See RESULTS.json for exact receipt hash and finite summary. All
receipt rational fields are strings in reduced fraction notation.
Proof requires no fitted constants or floating-point certificates.
No CI, Lean formalization, normality, or physical identifications claimed.
