# Validation

Parent source mirror: 103 tests passed (5.841s); after additive implementation, 107 tests passed (6.994s) under `python -m unittest discover -s tests -p 'test_principia_*.py'`.

Executable receipt: 38,888 CAR checks (all cut sets A<=8, all mode pairs and signs), 769 carry edits, 1,020 signed lattice cases (including both signs and 40-bit payload), 225 chronological seam checks, 250,952 complete candidate words n<=10 and n<=A<=2n, exact signed periodic replay compared to direct repeats of witnessed primitive cycles. Six common-clock moving-frame Gamma cases and native MC Talisman tapes at row100, including signed payload and mutation controls. The tests regenerate the full receipt and compare exact JSON. Independent direct cycle replay is a different computational route within the same implementation environment, not a blind witness.

Reproduce from a complete checkout:

```sh
python research/2026-12-26/principia_gradationis_fermionicae/fermionica.py
python -m unittest discover -s tests -p 'test_principia_*.py'
```

Limitations: selected parent-source mirror, not a full Git worktree. The repository-wide provenance and observer/ordinal scripts and full test suite were not available in this mirror and have not been asserted to pass. No remote CI status asserted. Native sister source formulas read via pinned blobs; no sister code merge. Finite enumerations do not establish all-period cycle classification.
