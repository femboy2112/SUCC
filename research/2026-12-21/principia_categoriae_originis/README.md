# PRINCIPIA CATEGORIAE ORIGINIS
### Origin-marked arithmetic, causal coequalizers, and dual observation

Research-only additive donor, 2026-12-21, based on #979 (ea72fd6ba23bbce7b9d6f8e04430f377230a0b5b).
Read [the manuscript](CATEGORIA.md), [the claim ledger](CLAIMS.md), [the validation](VALIDATION.md).

Dependency cut: replace height/termination bounds as the organizing object with
the exact augmentation diagram C1 -> C0 -> Z. Collatz closure is equivalent to
successor descending through native causal equivalence; a finite certificate
producer for the odd binary-parent relation would suffice by source-word induction.
For BBP, a normalized authentic observation descending through radix successor
differences is forced to be Haar. These are exact dual uses of augmentation,
not a claimed equivalence between Collatz and pi.

New structural guards:
- A zero seed alone does not authenticate a history: time-dependent translations
  can erase every force while preserving multipliers and initial zero.
- Full vertical elliptic jets faithfully observe fixed-source equality; transverse
  affine variation is separate. Symbolic whole-cylinder contact at m=3 mod 16
  and a singleton at m=2 demonstrate the difference.
- Even the union of all whole-cylinder odd-parent identities misses m=2. No finite
  fixed-word atlas with singleton exceptions can cover all positive sources.
- Arbitrary time-matching after observing digits is circular. Exact phase
  rotations are impossible on the pi orbit; compatible asymptotic cylinder
  transport from marked arithmetic remains a genuine open construction.

Run from root:
```sh
PYTHONPATH=. python research/2026-12-21/principia_categoriae_originis/probe.py
python -m unittest discover -s tests -p test_principia_categoriae_originis.py
```
No core or earlier donor modifications; no Collatz or pi normality proof claimed.
