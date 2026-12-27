# Validation — 2026-12-24 (America/New_York)

Parent d7baa592b6966e5e7798fcfb468d1681fd777482,
tree adecfdc862445a808ffd3c9e4ccc0c72c5313124.
Additive research branch, no archival source or CI modifications.

| Check | Parent | Child |
|---|---|---|
| verify_provenance.py | PASS | PASS (72 items, 17 byte-identical archives) |
| observer_foundations_probe.py | PASS | PASS |
| ordinal_succ_report_probe.py | PASS | PASS |
| Full unittest discovery, 150-second bound | TIMEOUT 124, no failure printed before limit | TIMEOUT 124, no failure printed before limit |
| HA focused tests (final) | N/A | PASS, 13 |
| RTP parent | inherited | PASS, 12 |
| DLG ancestor | inherited | PASS, 10 |
| CV ancestor | inherited | PASS, 9 |
| AP ancestor | inherited | PASS, 12 |
| CA ancestor | inherited | PASS, 10 |
| GI ancestor | inherited | PASS, 7 |
| Raw receipt regeneration | N/A | PASS, exact byte equality |
| Git whitespace | N/A | PASS |

Both full runs bounded by timeout; no complete-suite or CI pass
or Lean formalization claimed. Post suite began with the earlier
11 focused tests. The subsequent raw serialization attempt
caught a reused local variable in controls (non-diagonal deck
prefix was overwritten by wrong-seed rational rows); separated
the variables and added a serialization/type regression check.
Added conductor and sieve count controls, reran all 13 final
focused tests plus 60 ancestor tests and regenerated exact
receipt. No finite measure establishes the asymptotic bound.

From root:
```sh
python -m unittest discover -s tests -p 'test_principia_holonomiae_arithmeticae.py'
python research/2026-12-24/principia_holonomiae_arithmeticae/probe.py | cmp - <(gzip -dc research/2026-12-24/principia_holonomiae_arithmeticae/receipt.json.gz)
python scripts/verify_provenance.py
```

Raw SHA256 a140c47ae47aa11efa4535809898f94e3465c6ca6ad4a7af35680c818655e57c;
961071 bytes, 360331 bytes gzip. Four literal common frame banks:
(64,24,q=239,order=119); same window with genuinely coupled
q=277*353=97781 and orders 23,22, joint 506; (122,40,q=941,
order=235); (250,90,q=1949,order=487). All exact primary addresses
distinct and conditional fibre/primitive unit offdiagonal zeros
certified by geometric-sum/Ramanujan criteria. Each prime in
the forced coupled example aliases independently. Two native
cover windows, fresh p/p² lag order amplification, exact tagged
prime/force marks; signed angular sector intervals for q=3,8 at
rational radii, lcm split and double-modulus refinement. RTP's
outward rational Machin/Taylor Poisson enclosures are reused,
not a floating-point Fourier proof. Positive/negative controls:
uniform and locked root populations, non-diagonal compatible
deck, fixed odd periodic distribution and wrong rational seed
same exact force / same frame, plus late plateau holdout.
Actual selected primitive bound remains OPEN.
