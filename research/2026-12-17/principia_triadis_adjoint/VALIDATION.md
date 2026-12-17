# Validation and reproducibility

Authenticated base 3e93efce9b06fd03ceb5d8179cef8b2bb653b6df,
tree a7238e517d6b89d809cfbfa5298953a0339293bb, open draft #934.
Read AGENTS.md, docs/METHOD.md, previous AR manuscript, and
the exact authenticated claim ledger. No imported files or
historical defaults changed. No zero positions used.

- `python -m unittest discover -s tests -p 'test_*adjoint_rigidity.py' -v`:
  all seven tests passed (three new plus four inherited AR).
- `python research/2026-12-17/principia_triadis_adjoint/probe.py`:
  twice run; byte-identical receipt. 25 exact normalized Gram
  cases (12 strict block cases), exact off-axis countermodel,
  eight moving-aperture tests with rational rotations, exact
  retained versus compressed return, 256 independently built
  integer Dirichlet coefficients, fake-six, deleted-five and
  matched non-Euler mixed-35 mutations, and nine even Hermite
  polynomial degrees checked. These are standard-library
  rational/integer tests, not universal numerical proofs.
- Optional mpmath direct Gamma/zeta calibration at four
  predetermined nonzero generic arguments, independent direct
  numerical integration of the three weighted theta channels,
  and displayed tail-bound values used 65-digit arithmetic.
  No interval certificate is claimed for those decimal values;
  the symbolic bounds are proved in the manuscript.

Workspace remains an isolated staging copy, not a full repository
checkout. Previous direct Git access failed TLS verification;
no bypass was attempted. The required full suite, provenance
script and two foundational scripts were not rerun. Hosted CI
not asserted. The authenticated base ledger is append-only,
and new research files are uploaded as verified Git blobs and
a leased non-force tree update to the same draft branch.

The source uniqueness theorem requires conductor one, an even
integer comb with polynomial growth, zero-mode normalization,
and exact theta reciprocity (or the explicit Mellin converse
hypotheses). The norm/positive generator-moment bounds are for the
Gaussian-labelled lift, not the signed Weil form. TF-05 motion/
activation is an abstract Hilbert norm balance, with a declared
positive generator-square when discussing an energy ledger.
No physical energy creation or native selection of K is asserted.
Cofinal Weil sign and self-adjoint determinant remain OPEN
for the SUCC route.

Receipt SHA-256: `e56d38e3f7eb673b11a526265099ef5c142eb847a6d0754ec37a4c15ab46ce91`.
