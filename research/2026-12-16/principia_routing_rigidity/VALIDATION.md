# Validation and reproducibility

Base local commit: 51709758e8057c09baada1896ef97720e492f1f1.
Base authenticated remote: ce6e8d6d1f7225826716be4e00c0bb7c739de35a
(draft PR #934, identical base tree). Only new research, tests and
append-only claim ledger are touched.

- `python -m unittest discover -s tests -p 'test_bbp_routing_rigidity.py' -v`:
  eight passing tests, including independent literal P/Q null
  checks, integer pair Hodge, tie/orientation flip, entropy
  controls, selected and wrong-origin lock, and reference covariance.
- `python scripts/verify_provenance.py`: SOURCE_PROVENANCE_VERIFIED,
  72 items (17 byte-identical, 55 namespace migrations).
- `python scripts/observer_foundations_probe.py`: completed,
  OBSERVATIONAL_SUCC_FORMAL_FOUNDATIONS.
- `python scripts/ordinal_succ_report_probe.py`: completed,
  FINITE_ORDINAL_SUCC_SECOND_ORDER_WEIL_PROBE.
- `OPENBLAS_NUM_THREADS=1 timeout 100s python -m unittest discover -s tests -p 'test_*.py'`:
  exit 124 (time limit) while printing passing-test dots, without
  an observed failure or error marker. Entire suite NOT certified.

Reproduction: run `python research/2026-12-16/principia_routing_rigidity/probe.py`
from the repository root. Its receipt records exact integer/rational
arithmetic and outward intervals of width 10^-12 (not point estimates).
Independent P/Q checks cover 127 clocks. Hodge checks use authentic
B=8,15,23 and four hostile clouds (ties, orientation changes and even
conductor collapse); selected windows B=16 through 2048; exact
stationary atomic/nonatomic and wrong-origin controls; six independent
piecewise quadratures for the reference covariance. Neither finite
checks nor full test-suite success prove infinite-limit claims.

Receipt replay after adding RR-08 reproduced every earlier JSON field
exactly and added the reference section. Final receipt SHA-256:
`3df0c2632bdca8f2c5d30235a1a1cf73132aae45bd79bd33479ed32b10cccd3e`.
Full-suite timeout occurred after 1737 passing-test progress dots.
