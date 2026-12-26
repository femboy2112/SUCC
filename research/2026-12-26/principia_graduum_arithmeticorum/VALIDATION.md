# Validation and falsification protocol

Parent pinned to #1097 head fc6a013ed528de4181c65474773fa1f681a65386, source blobs in SOURCE_BLOBS.txt. Partial source mirror, not a full repo checkout. Baseline command on the six locally available parent research test modules passed 47 tests. After this additive round:

```sh
python research/2026-12-26/principia_graduum_arithmeticorum/rank_probe.py > /tmp/ga.json
cmp /tmp/ga.json research/2026-12-26/principia_graduum_arithmeticorum/receipt.json
python -m unittest discover -s tests -p 'test_principia*.py' -q
```

55 tests passed, including eight new unit tests. The receipt contains:
- 96 distinct odd seeds, 30 steps each (2,880 exact direct-division vs native Gamma selector checks, carry decodes and normalized recurrences). Actual geometric prefix weights, never reweighted; remaining mass 2^-96. Raw marks for 27 and 31 archived; all others deterministically reproducible. Exact per-time finite selected survival, normalized first moment and inverse-precision first moment, including tilt and signed release checks.
- 45 finite shell comparison cells, 128 increasing-runway controls, 24 full signed mixed cubes (every subset and moment through the cube's order).
- 3,239 signed native paired-report / dyadic CRT checks using cumulative source row 400; all odd components of moduli 2..80.
- 6,104 exact cyclic arc identities, 122,625 nested aperture comparisons, 108 distinct fixed-bank zero-to-positive controls (M=3..110).
- 255 exact square-root Jordan divisor identities in a sparse squarefree radical basis (no floating equality).
- 820 exact moving-aperture atom/time checks using literal source row 10 plus growing binary mark.

Positive controls: fixed vacuum, actual direct step, exact carried Gamma selector, CRT, rank decomposition and aperture recovery. Negative controls: fixed-bank aliases and growing runways. Prefix likelihood is evaluated from actual active atoms, not fitted reference probabilities. A failure of an equality or bound raises immediately; finite success cannot validate asymptotic survival. Analytic positive weights, infinite atomic limits, cofinality and RH-dependent bulk theorem are proved separately from numerical controls; no numerical use of zeta zeros or Lean verification. The full repo test suite and remote CI were not run locally.

Three independent read-only derivation/probe passes (atomic, rank, prime) challenged the interfaces. They use shared parent sources; exact independent arithmetic formulations corroborate identities but are not independent empirical witnesses to an infinite conjecture.
