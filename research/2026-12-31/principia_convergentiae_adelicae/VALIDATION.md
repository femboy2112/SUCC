# Validation
Parent #1223 source-matched dependency mirror: all 162 parent
Git blob hashes matched authenticated inherited pins. Parent
SHA256 manifest passed before edit and branch/ledger verified.
Baseline 92 Talisman tests PASS (21.021 s).
Four new test methods PASS (1.196 s).
Final 96 targeted tests PASS (21.668 s).

Reproduce from checkout containing pinned ancestry:

~~~sh
python -m unittest discover -s tests -p 'test_talisman*.py'
PYTHONPATH=. python research/2026-12-31/principia_convergentiae_adelicae/probe.py > /tmp/ca-replay.json
cmp research/2026-12-31/principia_convergentiae_adelicae/RECEIPT.json /tmp/ca-replay.json
PYTHONPATH=. python research/2026-12-31/principia_convergentiae_adelicae/probe.py --full > /tmp/ca-full.json
sha256sum -c research/2026-12-31/principia_convergentiae_adelicae/SHA256SUMS
~~~

Compact receipt 556,334 bytes repeated byte-for-byte.
Full carry-preserving replay 375,026,281 bytes produced;
all exact compact summaries/digests match corresponding full
records. Full replay reconstructible from checked-in code
and seeds rather than committing redundant inherited records.

Coverage:
- 1,364 arbitrary valuation words lengths 1–5 over {1,2,3,4};
  independent positive/negative direct path replay at five fiber
  ranks, source and endpoint residues. Empty word in tests.
- 4,096 positive odd origins through 8,191, independent 16-step
  trajectories, exact simultaneous dyadic/ternary rank checks.
- Four static positive rational target limits and exact signed
  Gamma recurrence violations at exhausted ranks.
- Five sparse complete-prefix word families lengths 8–256;
  marker growth, exact continued word, finite native realizability
  and exact rational real tail envelope tested against twice-length
  holdout. At n=256 upper tail ~2.2181e-40. Infinite limit/source
  statements follow separate analytic proofs, not extrapolation.
- 16 native histories including four longer holdouts, explicit raw
  steady and zero rails, full local products and signed mode
  identities, homogeneous polynomial diagonal-compatible controls
  and non-compatible product control.
- Five actual finite-report aliases at varying moduli; common
  Gamma word and signed marked spectra, exact absolute shift and
  different primitive admittance.
- Independent pair sums at s=0 per sign and report lane; exact
  signed outer product including diagonal debt, preserved original
  lag exclusions and within/cross/coarse roof correction at s=0,1,2.

Finite probes check derivations/controls; no claim that finite
samples prove an untested universal Collatz statement. Full
repository test suite, provenance script, observer/ordinal probes,
Lean and GitHub CI not run/certified. No independent physical test.
