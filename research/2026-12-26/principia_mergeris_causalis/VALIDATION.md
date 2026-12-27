# Provenance and controls

The research base is #1110 at 17e3127b66417c38235a58d7a53795f82e195307.
[SOURCE_BLOBS.txt](SOURCE_BLOBS.txt) pins the sibling snapshots.
The direct mathematical dependencies are CR-02/04 (#1104 inverse
lattices and finite banks), DB-01/03 (#1106 raw product and occupation),
PP-02/04/05 (#1108 index rectangle, pairing and symbolic cover),
RC-01/03/07 (#1109 rewind, branch optimizer and first crossing), PCC-2
(#1110 run convention), VP-01 (#1111 forbidden outputs). No claims of
priority over general congruence methods. The signed negative orbit
here is an auxiliary arithmetic proof, separate from the canonical
positive 21 anchor. BBP receiver data are not required for this test.

Run from repository root with Python 3.12, assertions enabled.

```sh
d=research/2026-12-26/principia_mergeris_causalis
python -m unittest discover -s tests -p 'test_principia_mergeris_causalis.py' -v
python "$d/probe.py" | cmp - "$d/receipt.json"
# Optional, requires the #1108 and #1109 commit objects locally
python "$d/compare_pins.py" | cmp - "$d/comparison.json"
```

Observed on this packet: eight focused tests passed. The two fixed
seed forward banks compared 3,072 and 6,168 cut/lag cases, respectively,
including a disjoint holdout above 100,000. Evaluations overlap within
each seed. Full raw choice, mark and quotient data are retained for the
rank-279 lift and selected generic samples. The larger regenerated
samples are identified by deterministic seeds, parameters and hashes.
The search and its table optimizer agree on all 729 residues for
r=10,t=1 at four cuts. The tests mutate a quotient and a valuation.
The crossing controls check all 128 residue multiplicities, integer
powers and a threshold where the bound fails.

The optional pinned comparison passed 6,250 PP/RC rectangle comparisons
and independently replayed the rank-279 merger in both sister modules,
including RC's unchanged one-branch minimum. The modules share code
and provenance. For this reason direct integer recurrence and literal
forward replay are separate controls. A preliminary extraction containing
only research Python files lacked observational_succ/duck_bbp.py.
The comparator now loads the full Python dependency trees at the two
pinned commits in separate temporary directories.

No finite sweep or implementation establishes residual emptiness.
The asymptotic fixed-lag table is proved in README.md. Its L=6 count
uses exhaustive finite enumeration with an independent inverse check.
The universal crossing restrictions depend on the displayed elementary
integer comparisons in CROSSING.md. No floating point comparisons enter.
