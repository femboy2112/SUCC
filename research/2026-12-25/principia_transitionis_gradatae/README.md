# PRINCIPIA TRANSITIONIS GRADATAE
A research-only extension to GRADATIONIS ARITHMETICAE (#1066): finite recursive totient addresses, their exact Euler defect, native centered Collatz carries, reversible run-length certificates, nonuniform switching obstruction. Read MANUSCRIPT.md for proofs and CLAIMS.md for scope. The classical address and height construction is not claimed as new; the coupling to the existing rails and full prime ledger is the research contribution.

Run from repository root:
```sh
python research/2026-12-25/principia_transitionis_gradatae/probe.py
python -m unittest discover -s tests -p test_principia_transitionis_gradatae.py
```
RESULTS.json is the exact finite summary. Concatenate receipt.json.gz.part* in manifest order and decompress to recover original addresses, direct occupations, rational Euler bounds, actual marked macro steps and carries, exact reciprocity and native BBP denominator cuts. Do not interpret a capture core as a visited state. A giant compiled block may be evaluated without factoring its intermediates; no worst-case speedup or global halting theorem.

Publication scope: research branch and draft PR, no merge, no release.
