# Baseline validation (this audit container, 2026-12-19)
Environment: Python 3.13.18, stdlib only. mpmath, numpy, sympy, scipy NOT installed (the repo's own [test] extra lists them; installing was not authorized in this phase). No Lean toolchain.

| Check | main 58fc90ef | stack tip c5085e61 (#973) |
|---|---|---|
| scripts/verify_provenance.py | PASS (exit 0) | PASS (exit 0) |
| scripts/observer_foundations_probe.py | PASS | PASS |
| scripts/ordinal_succ_report_probe.py | NOT RUN: needs mpmath | NOT RUN: needs mpmath |
| scripts/verify_math_memory_graph.py | PASS 57 nodes / 66 edges | PASS (graph unchanged) |
| unittest discover tests | 14,283 tests; 248 errors, 37 skipped | 14,414 tests; 249 errors, 37 skipped |

All errors are environment errors: 204 missing mpmath, 43-44 missing sympy, 10 mpmath-required guards, 1 subprocess probe that cannot import observational_succ when the package is not installed (meta_choice_descent_probe; passes in CI where the package is installed). Zero assertion failures (no FAIL lines) at either head.
The tip adds 131 tests and one extra sympy error. These are NOT passes: the dependency-gated tests must be rerun with `pip install -e '.[test]'` on the executing machine.
Raw logs: main_58fc90ef/unittest.log, tip_c5085e61/unittest.log.
