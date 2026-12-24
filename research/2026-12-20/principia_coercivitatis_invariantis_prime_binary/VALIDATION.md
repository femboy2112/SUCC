# Local validation receipt
Parent 3a392a92a851f439593622b6a3cedf50b2d0dbe7;
branch research/principia-triternionis-2026-12-20; draft #977.
Validation tree is a reconstructed exact-blob subset of the repository,
not a full git checkout. Pinned source/probe and Round V proof/receipt/test
blob SHA comparisons all matched. No canonical or archive edit.

- python scripts/verify_provenance.py: SOURCE_PROVENANCE_VERIFIED
  (72 items, 17 exact archives, 55 mechanical migrations).
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- Parent Round V receipt regression: 1 test, exit 0.
- python -m unittest discover -s tests -p 'test_*.py': 244 tests,
  72.487 seconds, OK in the reconstructed validation tree.
- Final revised Round VI receipt targeted test: 1 test, OK.
  Independent exact source formulas checked on 640 time steps.
  9,491 binary congruence checks; 13,060 CRT component checks;
  360 signed filter terms; 72 fresh holdout checks; 20 rational
  origin discontinuity controls; 15 of 46 fixed native pairs
  have isolated-prime cancellation witnesses, 31 not certified.
- Controls include integer lock, nonprimitive conductor,
  mutated binary bit and positive rational-tail rival.
- Receipt generated locally with PYTHONPATH=. python probe.py
  and compared byte-for-byte by unit test. No CI/Lean or independent
  referee claim. The source-time asymptotic bound is open.
