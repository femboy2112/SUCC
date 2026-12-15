# RN-68–74 exact execution receipt — 2026-12-14

Branch research/principia-renormalizationis-2026-12-14, previous
head 722c5f35c0af9d8247aaff0829c2890b14027303, draft PR #930.
Read AGENTS.md, Main XXX docs/ROADMAP.md, docs/COLLATZ_FRONTIER.md,
and previous RN/DG Chebyshev and shadow records. No local
full checkout; previous direct Git SSL certificate failure
not bypassed. No root-wide provenance/unittest/foundations/
ordinal/Lean/CI result is claimed. No archive/import/core/main edits.

Steelman: a near-miss to a marked Chebyshev terminal root may
still have load-bearing descent geometry. Crucible: exact
orientation-selected rational reference, valuation of common
prefix, rational phase bounds, literal forward prefix replay,
constant height-weighted lower gap, integer-only contraction
bound, r=6 counterexample, arbitrary false-shadow root family,
Mersenne prefixes, 27/31 local-vs-original-source controls.
Verdict: fixed-source/local criteria PROVED LOCAL, universal
capture/initial-source coverage OPEN. Unweighted small residual
does not certify equality. The analytic residual inequality is
proved, not floated; experiments test its underlying rational
phase bracket and arithmetic consequences. Same-model separate
methods, not independent human proof review.

Commands: python3 cheb_shadow_descent_probe.py and
python3 -m py_compile cheb_shadow_descent_probe.py; both exit 0.
The rational phase census uses a finite 20,000-tick cap;
the declared range had no censored case. These bounded data
are observations, not assumptions about all Collatz sources.
The 79 synthetic root shadows use only proven finite prefixes
and do not assume terminal outcome.

Exact stdout:

```text
height 30000: 29999 rational phase brackets and weighted gaps; 89989 literal prefix/mismatch checks
r>=7 strict local descents: 469; exact contraction square bound at r>=2
sharp suffix-depth cutoff mutation: 107 at r=6 goes to 137, not a descent
79 exact positive ternary-root dyadic shadows (r=2..80), no terminal-outcome hypothesis
Mersenne hostile prefixes: 4032 exact states, no r>=7 within specified prefixes
source-below integer-only contraction certificates (roots <=3000): 7285
reference congruence cells: 154
source 27: first 4 at t=68; local descent record (46, 2308, 8, 244), not source-below descent
source 31: first 4 at t=65; local descent record (43, 2308, 8, 244), not source-below descent
PASS: exact matched-depth, phase bracket, weighted gap and shadow descent checks

```

SHA-256 local inputs:

```text
70feefbcc342777047fa9e39b9bd0d1ca87fedef64206544da3b14d012ca58b2  CHEBYSHEV_SHADOW_DESCENT.md
56666a07aa6a0e1f40733b4bfd3ec0dbd006bb90499ab13e118305edca85b025  cheb_shadow_descent_probe.py
```
