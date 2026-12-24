# Validation and reproduction

Parent f063552e914908506385df0454098b67304d5547 (tree
dd10dea525bbf431d32dfc54bba668f2469b7b24), clean additive branch.
No source imported or changed; sister heads in TRANSVERSAE.md were fetched
and inspected read-only. All finite construction inputs are actual
Pascal/LCM marks, rational endpoints and certified log intervals from CO;
no nontrivial zero positions. Exact interval sweep independently checks
the four-product algebra. These are finite identity tests, not proof of
the cofinal upper bound. The proofs of TR-01--05 are in TRANSVERSAE.md.

From repository root with `export PYTHONPATH="$PWD"`:

- `python scripts/verify_provenance.py`: SOURCE_PROVENANCE_VERIFIED (72 items,
  55 mechanical namespace migrations).
- `python scripts/observer_foundations_probe.py`: exit 0.
- `python scripts/ordinal_succ_report_probe.py`: exit 0; no positivity
  proof promoted.
- `python -m unittest discover -s tests -p 'test_principia_cohaerentiae_transversae.py'`:
  9 passed, including fresh held-out rational square chronologies and
  actual centered-source block receipts. Initial test assertion was
  corrected from list to tuple; calculation unchanged.
- Separately replayed inherited suites, all passed: aperturae_criticae
  (9), trianguli_pascaliani (14), completionis_ordinalis (11),
  bernoulli_jet (12), formarum_mobilium (12), bernoulli_euler (16).
  Total targeted: 83 tests.
- `python research/2026-12-23/principia_cohaerentiae_transversae/probe.py`
  stdout exactly matched RESULTS.json via cmp. Receipt includes 2070
  rational pair/exponent tests, 506 critical distant zeros, six local
  blocks, 11 sister square-envelope ratios, the real centered source,
  matched fake-six mutation, and rank-one tail.
- Full `python -m unittest discover -s tests -p 'test_*.py'`:
  incomplete, interrupted after 4299 success markers (no F/E in that
  run's captured output), exit 130, no final suite verdict.
  A previous invocation without PYTHONPATH exposed an inherited
  subprocess import failure; configured rerun had no such error before
  interruption. Do NOT treat as full-suite pass or CI certification.
- `sha256sum -c SHA256SUMS` from this packet verifies durable receipts.

Unpaid truth debt: source-specific centered near-block energy (including
mass) at every critical-plus scale. No RH proof, no BBP phase proof, no
EHHS physical identification. Sister work not merged.
