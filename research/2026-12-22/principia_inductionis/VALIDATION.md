# Validation — PRINCIPIA INDUCTIONIS

Base: exact #989 head `3321865b8bd681ace4a159cb28e9d5fa99797360`,
tree `dcb0d000cd7cdcdeef3fad29e9a3e6f44976fa09`.
Separate additive research branch; user explicitly authorized publication
as draft PR, no merge/release. Main, previous donors and consolidation
are not modified.

## Runnable reconstruction and scope

Direct remote Git access failed with a certificate-chain error; did not
disable TLS verification. Used a copied prior runnable reconstruction
of #989, in a new scratch directory, and individually compared every
one of its 162 non-cache file Git blob hashes to the matching leaf
obtained by traversing the exact remote base tree through the GitHub
connector. 162/162 matched, 0 mismatches; all 162 remain byte-identical
after adding the packet. This is NOT a full checkout; it excludes
many root research files and tests. The remote commit is constructed
from the full pinned remote tree, adding only the packet files.

Local Python 3.12.16; C compiler Debian GCC 14.2.0.
No hosted CI, full exact-head root-suite or independent referee claim.

## Commands actually run

Baseline (before packet):
- `python scripts/verify_provenance.py`: exit 0, 72 verified imports
  (17 byte-identical archives, 55 mechanical namespace migrations).
- `python scripts/observer_foundations_probe.py` and
  `python scripts/ordinal_succ_report_probe.py`: both exit 0.
- `python -m unittest discover -s tests -p 'test_*.py'`:
  344 discovered tests, OK, 105.866s.

Final (after the 14 dedicated tests and the final probe implementation):
- Same three mandatory provenance/foundations/ordinal probes: exit 0,
  outputs byte-identical to base (provenance receipt unchanged).
- `python -m unittest discover -s tests -p 'test_principia_inductionis.py'`:
  14 tests, OK.
- `python -m unittest discover -s tests -p 'test_*.py'`:
  358 discovered tests, OK, 102.841s on the runnable reconstruction.
- `python research/2026-12-22/principia_inductionis/probe.py`:
  generated RESULTS.json and independently reran; byte-identical.
- Parent actual NaN probe:
  `cc -std=c11 -O0 -frounding-math -fno-fast-math -fno-builtin research/2026-12-22/principia_horizontis/native_nan.c -lm -o /tmp/induct-parent-nan`
  then execution and comparison with parent IEEE_RECEIPT.json:
  exit 0, byte-identical.
- All original 162 file bytes rechecked after final run.

## Probe audit

* Raw four-pole denominators and the reduced odd-lane grammar each
  reproduce the same entire 167042-clock period, half-return 68 and
  zero return, with all even/odd counts. These are two expressions
  of one recurrence, not independent physical sources.
* Coarse mod17 null versus mod289 exact 20 nonzero signed cells;
  total variation 170/83521, exact balanced-prior metric
  351531600638/6714929227110195; several unequal priors check the
  full score split rather than only the balanced special case.
* Direct conditional expectations on all 578 (X, parity) cells
  re-evaluate C(u), C(v), signed pair and Gram metric independently
  of the analytic 2x2 matrix formula.
* Exact rational Lorentz matrix conjugation on rational null
  eigenvalues, composition and reversal. Native squared
  electromagnetic-shaped components computed for all 289 reports
  (20 nonzero stored), signed moments and invariant checked.
* Exact Gram-self-adjoint spin congruences on the nonorthonormal
  native plane, three distinct strength pairs, determinant, order,
  infinitesimal rotation, isotropic null, identity-filter control.
* Coarse alias mutation, sign-discard mutation, zero and fully
  informative channels, invalid prior/population and boost domains,
  unequal-prior field guard, synthetic same-report phase extensions
  with pass and fail seam residuals.
* No float is used for the new finite arithmetic/statistical
  receipts. Displayed decimal summaries in the manuscript are
  approximations only. No assertion of physical quantities,
  external statistical independence, or asymptotic pi normality.

SHA256SUMS covers the packet's source, narrative, validation and
receipt plus its dedicated test; it is not a hash of the full
parent repository.
