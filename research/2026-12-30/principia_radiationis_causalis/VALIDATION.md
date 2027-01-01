# Exact validation

Run from complete checkout of this branch, with independent checkout at pinned RZ head 582d76ded6d237a83932aa93ec66cc32767d8e7a:
```sh
p=research/2026-12-30/principia_radiationis_causalis
for t in test_arithmetic_evaporation.py test_bipolar_horizon_rigidity.py test_horizon_recycling.py test_principia_dissipationis_bipolaris.py test_principia_pingpong_arithmetici.py test_fibonacci_solenoid.py test_exterior_solenoid.py test_causal_radiation.py; do
  PYTHONPATH=. python -m unittest discover -s tests -p "$t" || exit 1
done
PYTHONPATH=. python "$p/probe.py" >/tmp/rad-main.json
cmp "$p/RECEIPT.json" /tmp/rad-main.json
PYTHONPATH=. python "$p/probe.py" --full >/tmp/rad-main-full.json
python "$p/probe_sister.py" /path/to/pinned-rz >/tmp/rad-sister.json
cmp "$p/SISTER_RECEIPT.json" /tmp/rad-sister.json
python "$p/probe_sister.py" /path/to/pinned-rz --full >/tmp/rad-sister-full.json
python "$p/verify_receipts.py" /tmp/rad-main-full.json /tmp/rad-sister-full.json
(cd /path/to/pinned-rz && PYTHONPATH=. python -m unittest discover -s tests -p test_talisman_existential.py)
(cd /path/to/pinned-rz && PYTHONPATH=. python -m unittest discover -s tests -p test_talisman_riemann_zappa.py)
sha256sum -c "$p/SHA256SUMS"
```

Executed isolated suites: 44 inherited (6 EA, 7 RHB, 7 RH, 13 dissipation, 10 PP, 1 SF), 8 exterior internal (fresh-process wrapper), 8 new internal (direct and wrapper), and 13 sister (6 PE, 7 RZ). 73 targeted mathematical cases, wrappers not double-counted. Every targeted case passed. Known inherited combined suite failure reproduced independently: `PYTHONPATH=.:tests python -m unittest test_fibonacci_solenoid test_principia_dissipationis_bipolaris` yielded 14 tests, 1 error ImportError of check from the wrong historical bipolar.py. Full discovery not claimed, full CI/Lean not run. Required observer_foundations_probe.py and ordinal_succ_report_probe.py passed; verify_provenance.py failed because partial mirror lacks provenance/IMPORT_MANIFEST.json, not a verdict on the complete repository; direct blob hashes compared separately.

Main receipt: exhaustive finite tower references 128 scalar q2, 81 full beta q3, 256 full inert q4 (465 total; coefficient reps/depth/norm compared); 14 native Fibonacci pair reversals; 4 actual hostile silent prefixes exact full real variation and full/censored inert heat; 2 actual full inverse bank witnesses; 102 deterministic fixed-source lag cases (including repeated cuts of 27), 2027 live/stop edges, 5 merger edges, 200 distinct nonroot rails. Both rate9 Gamma impulse lanes on the two realized histories inverted; parent preserves original C/B lanes. Conditional occupation block rational inequality separately checked r=2..1024, plus actual paths, wrong word and repeated root controls. None prove a global orbit theorem.

Sister: 3 actual fixed-origin atlas epochs m=6,8,9; 48+480+2912=3440 eligible raw exterior pairs verified against native determinant cuts, 3440 native completed pairs treated separately; lag-resolved heat matched inherited lag variation on both charts; constant/distinct/two-fibre controls; 3 actual PE arrows plus reversed lift and wrong-entry controls. Thermal N-rail probability is reconstructed from actual pair cut masses, including censor. No reference probabilities substituted.

Both compact files reproduced byte-for-byte. Full main and sister streams materialized and verified against compact values/digests, group counts main reference3/fib14/silent4/bank2/hold102 and sister native3/controls3/jstar3. Full streams are large (~40 MB and ~168 MB) and reproducible; not committed as huge redundant JSON. Reproducibility check script authenticates the digest of each complete group, not only the printed counts.
