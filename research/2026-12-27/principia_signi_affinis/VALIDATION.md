# Validation
Parent 33d6e92d2602227dc24f8488ade5451547027849 (draft #1138).
Additive new packet; no edits to imported proofs or production modules.

- Source mirror: 75 input blobs matched Git object hashes; previous
  eight CC files individually fetched and verified at the pinned parent.
- Direct packet `python research/2026-12-27/principia_signi_affinis/probe.py`:
  PASS. Exact Fraction arithmetic, literal numerator/division replay,
  781 words, 2343 legal lifts, 3711 composition cuts, 2520 fixed-seed
  prefixes, 210 native Gamma prefixes, 60 all-one growth controls.
  Talisman reconstruction at epoch 7 includes negative controls.
  See receipt.json for raw aggregate results.
- `python -m unittest discover -s tests -p 'test_*.py'`: 30 recovered/local
  tests PASS in 22.870s (prior to extending the native rational split
  edge mark checks from a representative cospan to every edge; direct
  packet rerun after that extension).
- `python scripts/observer_foundations_probe.py` and
  `python scripts/ordinal_succ_report_probe.py`: exit 0.
- `python scripts/verify_provenance.py`: blocked by missing
  provenance/IMPORT_MANIFEST.json in the source-verified partial mirror.
  Earlier complete checkout failed TLS certificate verification; no
  insecure bypass. Full repository validation and archival verification
  remain required before merge. No CI outcome is asserted.
- Scope and independence: native functions, exact derived formulas and
  the literal division loop are separate implementation paths for
  finite regression, not independent proof witnesses. All universal claims
  have algebraic proofs and explicit domains in README.md. No evidence
  for the open SA-07 is inferred from the finite tests.
