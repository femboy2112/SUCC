# Wave 2 full-suite acceptance (2026-12-24 01:28..01:46 EST)

Repository worktree: `/home/leah/succ-main-xxxii`
Branch: `integration/main-xxxii-bibliotheca`
Tested commit: `fd31e8d404da7d1b778492f9e34ef47c7d2d2964` (merge of PR #1013)
Suite runner: #!/bin/bash
Workers: 5 (one `python -m unittest discover -p test_X.py` per file)
Python: 3.12.3
Extras installed: mpmath, numpy, sympy, scipy (via `pip install -e .[test]`).

| Metric | Value |
|---|---|
| test_*.py files run | 1,159 |
| Tests reported by `Ran N tests` | 15,778 |
| FAIL files | 0 |
| ERROR files | 0 |
| Tree HEAD at start | `fd31e8d404da7d1b778492f9e34ef47c7d2d2964` |
| Tree HEAD at end | `fd31e8d404da7d1b778492f9e34ef47c7d2d2964` |
| Dirty-tree files at start | 0 |
| Dirty-tree files at end | 0 |
| Cumulative CPU seconds | 5625 |
| Wall time | ~18 min |

**Boundary.** This records that the merged tree runs the discoverable unittest suite to
completion without failure or error. It is not a mathematical audit of any claim; it is not
a proof of anything in the Principia stack. Required epistemic gates (`verify_provenance`,
`observer_foundations_probe`, `ordinal_succ_report_probe`, `verify_math_memory_graph`,
`docs/principia/registry.py --check`, `scripts/build_math_memory.py --check`) all exit 0
on this tree; all are recorded in the B10-equivalent gate run that preceded this suite.
