# Validation receipt
Commands run successfully: `python probe.py`, `python validate.py`; standard-library Python, exact integer/Fraction arithmetic. No repository-wide Lean/CI run.

## Full numerator recovery
| B | log 2 integral degree | tail terms | result |
|---:|---:|---:|---|
| 8 | 31 | 21 | both full numerators recovered |
| 31 | 109 | 67 | both full numerators recovered |
| 128 | 467 | 285 | both full numerators recovered |
| 257 | 920 | 554 | both full numerators recovered |

Both numerator intervals had width <1/2 on the common grid; all +/-1 integer mutations rejected. The non-dyadic last clock was selected as an out-of-atlas control. Exact scalar arctan term counts and integer endpoints are in receipt.json. Twenty polynomial/integral coefficient controls, plus distinct periodic short-spacing controls, passed.

## Raw counts and independent angular shadow
K=32 is a fixed diagnostic aperture outside the finite-scale asymptotic aperture prescription. No regression or extrapolation. Counts are unordered paid long-lag same-cell events. Shadow j=1 or 2 counts eligible angular candidates irrespective of scalar word; j counts the number of additional consecutive starts.

| B | L | M | Native scalar hits | Native joint hits | Lock joint hits | Shadow j=1 | Shadow j=2 | Lock thin starts excluded at j=1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|128|8|16|21|3|336|2|0|238|
|256|8|256|2|0|480|2|0|318|
|512|16|256|4|0|2912|4|0|2492|
|1024|16|256|20|0|5824|16|0|4976|
|2048|16|256|37|2|11648|44|4|9940|

All five native joint hits were isolated. No j=4 angular-shadow candidate survived in any epoch. This implies no run of five consecutive angular (and hence joint) hits within any tested lag line; NOT a uniform statement beyond these epochs. The j=2 shadow is not universally empty even within this finite atlas: four survived at B=2048. 17,964 counterfactual locked j=1 starts and 15,132 j=2 starts were excluded by the original-zero certificate. This is a comparison across separate source anchors, not evidence that the wrong history violates its own recurrence.

The independent directed atanh Taylor procedure checked every eligible angular candidate against a separate grid enclosure (no Padé recurrence) in validate.py; **zero ambiguous classifications** and exact count agreement in all tested (B,j) panels. It also recomputed C/D forcing using separately grouped fractions and matched both full anchor numerators, all stored checkpoints and all 3,963 epoch carry rows. The probe checked 603,136 bank primary residue positions (bank includes all suitable window p=1 mod 8 with the requisite 16^u identity, a superset of the order-filtered Talisman bank; no new order or projective multiplicity theorem is inferred). All negative controls retained the same literal force and bank carries. The previous packet's projective decoder provides the geometry; it is inherited, not re-run here.

The short-difference cap is deliberately audited even where far weaker than direct shadow counts; it is not represented as achieving AC-R at these diagnostic scales. For example at B=2048,j=1 it bounds the candidate count by 5,758 versus the direct 44. Both are valid but not interchangeable as evidence of asymptotic coercivity.

## Replay
`sha256sum -c SHA256SUMS` verifies the delivered packet; `python validate.py` validates existing receipts; `python probe.py && python validate.py` regenerates all binary and JSON witnesses (gzip mtime=0). The carry tape contains signed bank quotient jumps (including negative ones), scalar/C/D floor impulses, K-prefix impulses and seam bits for both histories. Full recurrences are encoded as exact force formulae and conductor data; the tape need not contain the entire unwrapped integer at every time. It is reproducible from the origin without dropping carry.
