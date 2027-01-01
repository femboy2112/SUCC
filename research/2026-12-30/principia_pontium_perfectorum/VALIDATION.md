# Validation

The targeted suite was executed from the byte-verified partial source
mirror: **24 test methods passed** (7 inherited RZ, 8 inherited Pontium,
9 new Perfectorum; 10.215 s observed). No repository-wide gate,
hosted CI or Lean certified. New checks include:

- Every pair of ports across scalar decks of sizes 3,9 and ramified
  levels 1,2,3; every two-survivor decoder, full dual separation,
  exterior Weyl multiplication, logical shift/character checks.
- Even deck rank failure, invalid tree and pad inputs, biased population,
  rational-amplitude fidelity, recovered Bell overlap 1 vs 1/3 for a
  qutrit coherent/dephased control.
- Exhaustive labeled boundary bipartitions of five finite trees:
  single, two, three, four-node star and four-node path: **2,384**
  cuts. For every cut, exact tree DP agrees with brute vertex assignment,
  subgroup rank is d^k and Hall head-capacity matching succeeds.
  Independent exact cyclotomic purity for **460** phase-decorated cuts.
  Additional 20 three-vs-three cuts on a two-tensor nine-dimensional
  ramified deck; complete marked free inputs checked. Recovered
  entropy-one clades agree with independently removing actual edges.
- Native source windows m=6,7,9: raw signed marked exterior pairs,
  all four deck levels, separate dyadic full/debt/long charges.
  Five fixed-deck obstruction levels (ell=2,...,6), original raw
  odd_cofinal witness clocks and post-witness populations checked.
  The conductor theorem is not inferred from these finite tests.
- Separate sister probe: **3,456** RZ pair/deck comparisons on m=6,7,8;
  **2,058** complete PP prefix frames and **2,037** ordered seams from
  21 fixed sources with 96-turn cap. ESX standalone adapter agrees
  with our Smith/exterior calculation; native word carry agrees
  across all frames. Actual RHB paid 4-bit/4-trit read at epoch 61,
  R=2,3,4,5,8; the last three have identical aperture reports despite
  distinct recharge. All 69 sister blob hashes verified before paid
  execution. Shared source provenance; no quantum experiment.
- Compact receipt and sister receipt compared byte-for-byte to fresh
  deterministic replay. Full replay at m=5 parsed; exact raw source,
  complete marked rows and cut tapes, entire selected PP tapes retained
  in full output, not committed by default.

## Run from branch root

```sh
python -m unittest discover -s tests -p 'test_talisman_riemann_zappa.py' -q
python -m unittest discover -s tests -p 'test_talisman_entanglement.py' -q
python -m unittest discover -s tests -p 'test_talisman_perfect_bridge.py' -q
P=research/2026-12-30/principia_pontium_perfectorum
PYTHONPATH=. python "$P/probe.py" > /tmp/perfectorum.json
cmp "$P/RECEIPT.json" /tmp/perfectorum.json
PYTHONPATH=. python "$P/probe.py" --epochs 5 --full > /tmp/perfectorum-full.json
# A separate combined dependency mirror: pinned #1196 source files plus
# the single pinned #1198 exterior.py; do not silently merge.
PYTHONPATH=. python "$P/sister_probe.py" /path/to/sister-mirror > /tmp/perfectorum-sister.json
cmp "$P/SISTER_RECEIPT.json" /tmp/perfectorum-sister.json
sha256sum -c "$P/SHA256SUMS"
```
