# Validation and provenance — PI

Pinned PA #1159 head `a342333c5482f41d7ecd2e5d874eb810292619b1`.
Non-main additive research. Reused the earlier source-pinned partial
mirror in this workspace, verified all nine PA parent files against
the pinned remote, and recovered FR's original debt source/README,
SF's README and live Ascensio ledger directly at the parent. All
102 listed source Git blob hashes were recomputed locally.
The original PA archive acquisition had a direct git TLS failure;
this turn used the authorized GitHub connector and the verified
mirror instead of disabling certificate checks or pretending
there was a complete checkout. No donor source rewritten.
Sibling #1160/1161 titles/PR descriptions read only, no merge.

## Executed validation

- `python scripts/verify_provenance.py`: exit 0,
  SOURCE_PROVENANCE_VERIFIED, 72 historical items, 17 verbatim
  research archives and 55 mechanical namespace migrations.
- `python scripts/observer_foundations_probe.py` and
  `python scripts/ordinal_succ_report_probe.py` completed (exit 0).
- `python -m unittest discover -s tests -p 'test_*.py'`:
  **280 tests, OK**, 35.599 seconds on the recovered archive/PA/native
  suite, including seven new PI methods. This is a partial mirror,
  not the full repository-wide suite; hosted CI UNVERIFIED.
- Focused PI methods rerun after the final independent binary-depth
  addition: all seven passed.
- Deterministic probe generated twice after selecting a fresh literal
  holdout range 1025..1791 (odd); byte-identical receipt. An initial
  calibration run reused PA's literal seed range 257..1023; replaced
  it so final holdouts are disjoint from the prior PA range and our
  focused tests. All conclusions either have exact derivations or
  retain the TESTED MODEL label.

## Calibrated controls

- 1296 joint and 81 ternary edges, all slacks nonnegative; lifted by
  modulus to all positive valuations, independently reconstructed
  Bellman-Ford potentials. Target+1 mutations rejected. The zero
  reduced-edge cycles prove sharpness at the declared weights.
- 340 ordered words length 1..4 over valuations 1..4 checked for full
  signed replay, direct OM carry and independent finite residue
  calculation. Forged cleared carry metadata rejected.
- 128 heldout valuation words over labels 5..20, disjoint from the
  focused alphabet; 358 paid masked rank/carry turns, exact signed
  tape inverse, actual moving-source replay and independent OM check.
- 384 literal heldout odd sources 1025..1791, 12 turns each = 4,608
  actual turns. First no-descent portions: 192 sources, 787 turns
  with floor debt, distinct occupation and pointwise norm checks.
  All literal runs retain root repetitions; root explicitly rejected
  from the distinct-departure and floor-13 branches.
- Actual moving source sharp rail families h=4 and h=13 at v=8,16,32;
  largest joint length 659, total V=1043, source bit length 1043;
  exact first minimal crossing and no-descent, distinct departures,
  zero-slack counts.
- True shallow same-rank alias: (1,38), (37,2), C=5 and
  137438953475; complete depth-two rank tape and final ranks, even
  mod9 cleared-numerator masks coincide. Full signed tapes separate.
- Exact Talisman epoch 7 for depth two and, on a first actual
  innovation from source 15, a sufficient depth-six request at
  epoch 547. One-tick-early request explicitly rejected; other
  cofinal depths calculated not asserted paid. Integer coefficient
  and cleared-carry masked ordinates kept separately.

## Reproduction

In a full checkout of the draft branch:

```sh
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python -m unittest discover -s tests -p 'test_pisot_innovation.py' -v
python -m unittest discover -s tests -p 'test_*.py'
python research/2026-12-27/principia_innovationis_pisotianae/probe.py > /tmp/PI.json
cmp /tmp/PI.json research/2026-12-27/principia_innovationis_pisotianae/receipt.json
(cd research/2026-12-27/principia_innovationis_pisotianae && sha256sum -c SHA256SUMS)
```

No global source-selected upper innovation budget, Collatz proof,
publication priority, external referee, or physics claim. The proofs
are exact within their stated domains; the numerical receipts are
not an infinite verification.
