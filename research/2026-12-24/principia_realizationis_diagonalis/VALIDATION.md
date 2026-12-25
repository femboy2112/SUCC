# Validation receipt

Parent: DDI #1025 at `4d4262f971350270dbf4c96209b65dfa3eae1d29`.
Work performed on isolated non-main branch; no production changes.

From repository root:

```sh
export PYTHONPATH="$PWD"
python research/2026-12-24/principia_realizationis_diagonalis/probe.py > /tmp/rdd.json
cmp /tmp/rdd.json research/2026-12-24/principia_realizationis_diagonalis/RESULTS.json
python -m unittest discover -s tests -p 'test_principia_realizationis_diagonalis.py' -v
python -m unittest discover -s tests -p 'test_principia_dualitatis_diagonalis.py' -v
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python -m unittest discover -s tests -p 'test_*.py'
```

Final targeted run: **7/7 new tests**, and **8/8 parent tests**.
Byte-identical exact receipt replay; SHA-256
`1d3fa9b92b0b7f0ebed77bb9ef053da874759a1db5d96e67a454f90f582ded9a`.
- 99 full local profile cases (raw fibers retained), including no-halt controls.
- Mutual diagonal collision tested at first-halt parameters 0–8 and 12.
  This treats the no-halt case as a mathematical control, not a decision
  about a general program. Exact formulas establish the infinite claims.
- 3,476 finite marked bonding/commutation checks.
- 49,152 exact Boolean algebra combinations, independent coordinate check.
- 510 exact native arithmetic residues in complete original-source
  blocks through modulus 256, including independent literal/polynomial
  backward and forward computations; 60 held-out inverse-lift targets
  through 64 bits.
- Four native complete-block support ledgers, coordinate-swap controls,
  17 exact rational source marks with full signed pole values, winding,
  denominator/remainder, and retained rigorous future-tail intervals.
  No claim to evaluate an infinite source history in finite time.
- Explicit controls for missing identity fiber, long plateau, omitted
  finite marks, all-ones continuation, exact rational nonmember and
  ordinal-versus-arithmetic −1 alias. Each is tied to an explicit proof
  domain. Finite test counts are not universal proof.

Baseline and post-edit provenance, observer foundations and ordinal
SUCC report probes each returned exit 0. Full existing unittest
discovery was started on the pinned baseline under an explicit
180-second budget; it timed out with exit 124. No full-suite success
claimed. The only new executable files are the scoped probe and tests;
the final targeted runs passed. No Lean executable was available and
no new theorem is represented as kernel-checked or externally refereed.
The inherited BC source proof remains cited as parent authority with
its scope, not replaced by finite testing.
