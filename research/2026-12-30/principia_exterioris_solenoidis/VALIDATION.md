# Validation

Python exact integers and fractions; no floating-point tolerance in proof-sensitive checks. From root of exterior branch, with the dependencies in the pinned ancestry:

```sh
p=research/2026-12-30/principia_exterioris_solenoidis
for t in test_arithmetic_evaporation.py test_bipolar_horizon_rigidity.py test_horizon_recycling.py test_principia_dissipationis_bipolaris.py test_principia_pingpong_arithmetici.py test_fibonacci_solenoid.py test_exterior_solenoid.py; do
  PYTHONPATH=. python -m unittest discover -s tests -p "$t" || exit 1
done
python "$p/probe.py" > /tmp/ex-compact.json
cmp "$p/RECEIPT.json" /tmp/ex-compact.json
python "$p/probe.py" --full > /tmp/ex-full.json
# Separate checkout at 582d76ded6d237a83932aa93ec66cc32767d8e7a
python "$p/probe_sister.py" /path/to/pinned-rz > /tmp/ex-sister-compact.json
cmp "$p/SISTER_RECEIPT.json" /tmp/ex-sister-compact.json
python "$p/probe_sister.py" /path/to/pinned-rz --full > /tmp/ex-sister-full.json
(cd /path/to/pinned-rz && PYTHONPATH=. python -m unittest discover -s tests -p test_talisman_existential.py)
(cd /path/to/pinned-rz && PYTHONPATH=. python -m unittest discover -s tests -p test_talisman_riemann_zappa.py)
sha256sum -c "$p/SHA256SUMS"
```

Executed isolated suites: 6 arithmetic evaporation, 7 bipolar horizon, 7 horizon recycling, 13 bipolar dissipation, 10 PP, 1 original SF; 44 inherited tests passed. New discovery wrapper passed, invoking 8 exact internal tests, also passed directly. Sister: 6 existential and 7 RZ tests passed separately. Total 65 targeted mathematical test cases (44 + 8 + 13; wrapper not double-counted).

Native main receipt: 128 deterministic held-out lag paths, 2786 edges, 1929 switches, 1 stop; 15 Fibonacci pair checks k=2..16; relay h=1,2,4; one paid actual origin birth and one unpaid cut37 source bank; hostile family R=1,3,5,8. Native sister: 48 + 480 eligible determinant cuts; 46 + 96 normalized steps; PE h=1,2,5 including reversed and wrong-entry controls. Both compact receipts reproduced, full main and sister streams reconstructed (approximately 27 MB and 22 MB respectively), full mark digests verified against compact receipts (main: 128 paths, 15 Fibonacci seams, 4 hostile cases; sister: 2 atlases and 3 PE journals). Fixed seeds, exact comparisons, and full mode retained. These are finite regression/hostile probes, not statistical or independent proof of global convergence.

Known inherited import collision: combined process discovery failed. In isolation `PYTHONPATH=.:tests python -m unittest test_fibonacci_solenoid test_principia_dissipationis_bipolaris` reproduces an inherited ImportError (cannot import check from the wrong bare bipolar.py); both individually pass. The new wrapper isolates its subprocess without altering prior suites. Full repository CI and Lean were not run. No claim of all-suite success.
