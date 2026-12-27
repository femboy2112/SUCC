# Validation and reproduction

Exact integer/Fraction arithmetic. Parent #1102, deb05e0bb4f7d15f7400dea3d4d085fe5500e174, source blob IDs in SOURCE_BLOBS.txt. Read-only retrieved source mirror, not a full clone; 62 available inherited tests passed before changes, 71 available tests passed after changes (including 9 added tests). Full repository suite, verify_provenance.py, observer_foundations_probe.py, ordinal_succ_report_probe.py and remote CI not run in this mirror. No change to imported historical sources; additive research and ledger only.

From repository root:

```sh
P=research/2026-12-26/principia_confluentiae_ramorum
python "$P/confluence.py" > "$P/receipt.json"
python "$P/sieve.py" > "$P/sieve_receipt.json"
python "$P/dynamic_sieve.py" > "$P/dynamic_receipt.json"
python -m unittest discover -s tests -p 'test_principia_confluentiae_ramorum.py'
```

* 12,600 exact pole tests; finite expanding prefixes through 64 repeats (positive controls); 1,201 compatible and 6,024 incompatible ordered word pairs; three exact terminal lifts checked per compatible pair. 8,551 two-rate branch rows, 8 full carry archives; 19 exact rewrites; 1,778 masked phase checks plus a nonzero cross-residual aliased mod5 and separated mod7 and bounded signed reconstruction.
* Exhaustive bank: 480,700 depth-7 words with cumulative depth at most25; residual bound 2891395/50331648 (~5.744%). High-depth tails retained. Exemplary source witnesses recorded.
* Independent recurrence implementation: exact DP vs exhaustive enumeration through depth5, total 243 states. One ternary digit, depth10, cap32: 118,098 final bank states, 15,430 disjoint excluded joint cylinders; upper bound 91685075/3221225472 (~2.8462793% of odd integers). Two ternary digits, depth8, cap32: 39,366 final bank states, 8,685 disjoint excluded cylinders; upper bound 146800685/4294967296 (~3.4179698%). Distinct finite budgets, not a comparison at matched depth. Every removed joint cylinder's canonical strict merger replayed; samples and exact weights archived. The bounds concern sets containing any least counterexample, not density of nonterminating trajectories.
* Negative controls: incompatible ternary terminal classes, finite aperture alias, arbitrary-long legal positive expanding prefixes, nonzero phase mutation; selected-vs-Haar distinction prevents extrapolation to full termination. The stronger no-spiral claim remains open; only the stated fixed/restricted aperiodic pole families excluded.

No assumption of RH or of selected digits following Haar; no claim of classical novelty. Read claims and the frontier contract before extrapolating.
