# Validation receipt — 2026-12-16

Baseline checked: local clean branch at e477ddbe27945dcc1a5679c77f6862436ec798dd,
same Git tree 59383f5b1f40cb64130fad67b8c500e81edfee40 as authenticated
remote draft PR #934 head 68224100db04d76d1e0beeebf670c3829b620cec.
No main changes, no frozen archive updates. Existing FS interval primitives
used read-only; the centered polynomial and tail enclosure here are new.
The full prior baseline suite had two errors (missing shallow pinned Git
objects and one isolated subprocess error); targeted retests previously
passed. See FS-10 VALIDATION for details. No global pass inherited.

Executed in this turn:
- python scripts/verify_provenance.py — exit 0 (72 items, 17 byte-identical
  archives; no truth claim).
- python scripts/observer_foundations_probe.py — exit 0.
- python scripts/ordinal_succ_report_probe.py — exit 0.
- python certificate.py > certificate.json — exit 0; four rational main
  points plus exact equal-L²-variance transported rival; certified E,
  aperture derivative, genuine/mutated contacts and matched source.
- python sweep.py > sweep.json — exit 0; 182 cells, 13 fixed-variance
  shapes, 5 direct/Fourier Gamma checks, SciPy 1.17.0, NumPy 2.3.5.
  Floating outputs are exploratory, not interval certificates.
- python -m unittest discover -s tests -p test_volumetric_observer.py -v —
  7 passed, final replay 4.632 s; independent rational autocorrelation,
  boundary jets, Chebyshev, simplex covariance, Pisot recursion,
  null enclosure and full certificate receipt. Initial test incorrectly
  demanded a zero-width dyadic enclosure at an exact rational polynomial
  null; corrected to containment and tiny absolute width, exact
  polynomial null checked separately. Initial m=6 interval too wide
  due to premature rounding of large antiderivative coefficients;
  grouped rational coefficients before rounding and tightened constants
  and tail (at wider precision sign was not known).
- python -m unittest discover -s tests -p test_frobenii_scaling_site.py -v —
  6 passed, 4.718 s.
- python -m unittest discover -s tests -p test_assimilatio_frobenii.py -v —
  4 passed, 0.131 s.
- timeout 75s python -m unittest discover -s tests -p 'test_*.py' —
  exit 124, incomplete (progress dots only, no final result printed).
  The full suite cannot be called passed; hosted CI must finish.
  Bounded attempt started before last matched-variance certificate
  addition; final targeted receipt replay succeeded after that addition.

No nontrivial Riemann zero coordinates used; no RH, π-normality or
Collatz theorem promoted. Finite computations do not imply universal proofs.
