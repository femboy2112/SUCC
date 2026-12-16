# Validation — 2026-12-16

Baseline local 5e90beb5ad2549ccce59b971a0fef5cfd0b65571;
authenticated draft PR #934 head 9969708741c8dc1da95605161d5696464e7faa7e
with identical tree ad27a27d4d1de6442d59e202dd5e1a33946b154f.

Executed:

- `python research/2026-12-16/principia_hodge_paritatis/probe.py`:
  PASS, replay PASS. Exact Fraction arithmetic; 2,046 words through
  length 10 and 18,434 parity steps, 3,844 ordered pairs through
  length 5 (3,738 noncommuting valuation witnesses), 6,679 full
  twist checks, 512 Yang–Baxter triples. Independent direct
  least-squares comparison on 196 bouquets, 126 directed-cycle
  Smith forms, 10 typed graph controls, 216 strongly connected
  three-vertex graphs (22 compatible, 194 incompatible, 1,512
  finite closed-word witnesses). SymPy Smith normal form is
  independent of the tree and telescoping formulas, but not an
  independent author or proof of arbitrarily large graphs.
- `python -m unittest discover -s tests -p 'test_affine_parity_hodge.py' -v`:
  PASS, 5 regressions, including full exact replay against
  the saved receipt and independent Hodge/holonomy comparisons.
- `python scripts/verify_provenance.py`: PASS, SOURCE_PROVENANCE_VERIFIED
  (72 items, 17 byte-identical archives).
- `python scripts/observer_foundations_probe.py`: PASS (exit 0).
- `python scripts/ordinal_succ_report_probe.py`: PASS (exit 0).
- `OPENBLAS_NUM_THREADS=1 timeout 100s python -m unittest discover -s tests -p 'test_*.py'`:
  TIMEOUT (exit 124), 1,735 progress dots and no emitted failures/errors
  at that point. This run preceded the new focused regression
  file; the new tests were run separately. NOT a full-suite pass.

No hosted CI result observed at this point. Exact proofs are
scoped in MANUSCRIPT.md. All original parity gates, arithmetic
marks and donor archives are preserved. No proof of either
Collatz or RH. The positive-integer obstruction to full-twist
invariance is not a claim that such invariance is necessary
for ordinary Collatz cycles.
