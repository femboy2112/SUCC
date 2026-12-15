# RESIDUI CUCC — exact proof probes and countermodels

Parent 60ac29a29290c68153a832fe141e72a296a8093c, tree
18ddab5895bf49ba7c0e2ce5dc924fb7da661689, verified from the
retained index and remote PR head. No core/import/default/Lean edits.

Reproduce from this directory using Python 3.9+ standard library:

    python renormalization_probe.py > /tmp/ramificationis_baseline.json
    cmp RENORMALIZATION_RECEIPT.json /tmp/ramificationis_baseline.json
    python attractor_probe.py > /tmp/residui.json
    cmp ATTRACTOR_RECEIPT.json /tmp/residui.json

Both baseline and final new receipt were executed and replayed
byte-identically. Probe blob 4ea8005432b38f22eae227eee8ef9cb54b5ee289;
receipt blob 596ec3346e161a77ca70297a05b7a7d2407ed2a1.
All mathematical assertions inside the probe use exact rational
arithmetic. Decimal display of exact rationals/interval midpoints
is not a floating-point proof certificate. Same-session orthogonal
formulations, not independent human or Lean verification.

## Executed instruments

- Seven tail intervals, depth 18, exact remainder from the positive
  literal source with clocks through 16402. Check recurrence and
  first-order bound for the normalized tail, and exact stage
  relation after four halvings. At n=16,384 the enclosed midpoint of
  n² T_n is 0.015624165584991224 vs analytic limit 0.015625.
  The five scaled stage midpoint readings are
  0.24998664936, 0.12499332468, 0.06249666234,
  0.03124833117, 0.01562416558.
- Six finite exact Hessians, weighted/unweighted, sizes 3,9,13.
  Direct inverse matrix products and independent elimination of
  each inverse column (50 solves overall); boundary minimizer
  verified by residual work. Finite unweighted ordering defect
  checked including both boundary ends.
- Rational orbit fixtures with constant and periodic behavior,
  exact shifted-window equality, band telescope and finite-aperture
  stress floor. An equal 16-point grid has zero primitive
  stress at depth zero, then 85/512 in every deeper band;
  this is the expected finite-observer aliasing failure.
- Ten real-source and rooted-dyadic-injection towers, B=8,16,32,64,97,
  depth equal to B. Raw primitive energies and shift bounds are
  calculated exactly, with certified raw/completed per-band error.
  Single dyadic injection affects clock floor(B/2), preserves origin
  and prefix and all odd prime components; explicit prime-primary
  extraction through B=16 in addition to checking dyadic denominator
  of every difference in all windows. Every locked primitive band
  exceeds 1/8. The nonzero edit incurs the proved exponential
  denominator threshold at all five sizes.
- Rooted rational-tail fixture with positive decreasing-order forcing
  and same leading tail/cycle, but eventually coincident completed
  phase; exact primitive stress above 1/8 in late raw windows.
- Finite reference: 4096 origins, two windows of length B=2, d=2,
  arbitrary rational offsets. Exhaustive primitive energy mean
  equals 85/1024 in both windows, matching exact (1-b^-2)/(6B).
  Infinite and larger finite reference statements are the analytic
  Fourier/alias proof, not inferred from enumeration.
- 3833 nearest-rational nonzero comparisons on height fixtures
  (M,D)=(4,16),(12,32),(23,64), all above the proven discrete
  residual-work floor. More distant candidates are covered by
  the mathematical rational-spacing bound, not exhaustive search.

## Selected and hostile stress, same normalization

Depth d=B; values below are exact rational receipts rounded for
display. The reference E S=(1-16^-2)/6=85/512 (~0.166016)
is not a deterministic selected-source upper bound.

| B | literal raw S | rooted lock S | injected nominal work |
|---:|---:|---:|---:|
| 8 | 0.150764 | 1.327908 | 3.02922e-11 |
| 16 | 0.282172 | 2.656149 | 1.92304e-20 |
| 32 | 0.099681 | 5.312451 | 7.71516e-40 |
| 64 | 0.176165 | 10.624976 | 7.79557e-79 |
| 97 | 0.210723 | 16.103500 | 3.07435e-120 |

At B=97 the root remains zero, the first 47 taps are literal,
the tap at 48 is changed, and all later taps are literal.
The correction's reduced dyadic denominator has bit length 979;
the actual modified tap denominator has bit length 1010. The
lock is shell-adaptive, not a single infinitely biased literal
BBP source. It violates the exact pole source law and is not
a refutation of normality. Rather it is a calibrated falsifier
of a source-independent soft-energy-to-phase-stress bound even
with the root, early prefix, shared odd-primary network and
eventually identical complementary tail. No inference of an
infinite true-source bound from the modest observed literal S.

## Repository gates

Fresh provenance verifier SOURCE_PROVENANCE_VERIFIED;
observer foundations and ordinal report probes exit zero;
65 targeted existing tests pass with PYTHONPATH=. (10+17+7+11+9+11
in the same six focused patterns as RAMIFICATIONIS).
Python compile check and staged whitespace check pass.
The prior full checkout suite had 15,162 tests, 2 skipped and
2 errors (meta-choice subprocess import without PYTHONPATH,
missing pinned Git object in the shallow local history);
see RENORMALIZATION_VALIDATION.md. The import is resolved for
the focused run, but the full suite has not been rerun and
the missing history has not been repaired. No full-suite/CI
green claim. Keep draft and all headline statuses OPEN.
