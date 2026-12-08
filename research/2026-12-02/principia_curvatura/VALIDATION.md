# Validation — exact scoped finite runs, 2026-12-02

Standalone JavaScript function executed directly in connector Code Mode; the generated probe.js contains the exact function body (serialized with toString) and a Node entry point. The Node CLI itself was not run. Python oracle separately run in the local container using explicit word enumeration, pair graph BFS, explicit GF(2) span sets and integer loops. These are method-separated implementations with shared authorship, not blind independent referees. The analytic proofs do not rely on these finite counts.

## Executed JS receipt

```json
{
  "finite_automata_models": 5832,
  "ordered_pair_checks": 52488,
  "F2_rank_models": 1024,
  "F2_order_closure_models": 1024,
  "F2_Hankel_models": 256,
  "square_Hodge_models": 625,
  "portfolio_models": 4096,
  "integer_square_loops": 1375,
  "status": "PASS"
}
```

Counts have different scopes and overlap (do not sum them as independent experiments). Automata: all pairs of 3-state maps and all binary report tables, including constant. Linear: all 2×2 matrices and scalar rows over F2; separate rank, permutation-word closure and fixed-point checks. Hankel: scalar input/output and all 2×2 hidden D over F2. Hodge: all signed integer square edge vectors in [-2,2]^4, exact scaled energies. Portfolio: all pairs of binary ports and binary targets over four source states. Loop: all k=-5..5 and integer initial triples in [-2,2]^3.

## Executed Python stdout

```
finite automata models=5832, ordered pair checks=52488
F2 linear models=1024
integer square loop checks=1375
```

The Python path was /mnt/data/curvatura/independent_oracle.py in the execution container. Source reproduced here in independent_oracle.py; GitHub read-back can be compared to its local hash. No prior chat's claimed execution counts were imported: those earlier counts had no accessible raw receipt in this turn. This round's new actual runs are the evidence.

## Environment / blockers

Live main 81be6b897ae980b801a3b9de9e22ef81e8360bfb; parent #695 dd1dd7478809d0991c72f98795c3072ba807d8a1. GitHub connector read access and branch creation verified. Container git ls-remote failed: Could not resolve host: github.com. No full checkout, no root provenance verifier, full unittest discovery, observer_foundations_probe, ordinal_succ_report_probe, hosted CI or Lean run asserted. No runtime/frozen imports changed. Web literature verified via article pages/abstracts (Mori–Zwanzig application and HodgeRank); exact proofs are written locally. Canonical E-Dyson-Sphere historical definition was not recovered; operational shell interpretation is explicitly proposed. No independently authenticated physical carriers, sensors or costs; no priority or universal arithmetic proof. Keep as research draft until source and root gate review.
