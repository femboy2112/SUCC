# Main XXVIII validation

Focused validation per the integration mandate: the mandatory repository gates
and key foundational probes, run in the integration worktree at the frozen
integration head. This is not the full hosted CI matrix; the integration PR
records the frozen head and the actual CI results when run.

Commands (from the repository root, `PYTHONPATH` set to the repo, never `python -I`):

```sh
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python -m unittest discover -s tests -p 'test_*.py'
```

## Results

| Gate | Result |
|---|---|
| `verify_provenance.py` | **PASS** (rc=0) — `SOURCE_PROVENANCE_VERIFIED`; 72 items, 17 byte-identical research archives, 55 mechanical namespace migrations; `establishes_mathematical_truth: false` (provenance is not a proof of mathematical truth, by design). |
| `observer_foundations_probe.py` | **PASS** (rc=0) — finite-survival claims are not universal proofs (`false`), first observed counterexample at prefix 19; honest open/refuted labels preserved. |
| `ordinal_succ_report_probe.py` | **PASS** (rc=0) — exact-rational covariance report; `positive_definiteness_proved: false` (not asserted from finite evaluation). |
| `unittest discover` (full suite) | Running `nice`'d in the integration worktree; result to be recorded here and on the integration PR on completion. Not merged to main until this gate passes. |

## Scope and boundary

- Protected baselines (`provenance/`, `formal/`, `observational_succ/`, `scripts/`,
  `tests/`, `.github/`, `pyproject.toml`) are byte-untouched versus `origin/main`;
  the integration is additive under `research/` plus the claim ledger, frontier
  note, selected-pair estimate, and regenerated catalog.
- Validation exercises the integrated tree's gates; it does not re-run every
  packet's own probe, and it does not establish any open mathematical claim.
  Base-16 normality of π, RH, general ER=EPR and quantum gravity remain open.
- Per the mandate, an unvalidated candidate is not merged merely to finish: the
  merge to main is gated on the full suite passing at the frozen head.
