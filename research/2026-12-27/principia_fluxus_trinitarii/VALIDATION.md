# Reproduction and validation

Parent exact remote commit c445a2a014304dad90b77685015ee92fa87ae143.
Only additive files; read-only sister RN commit pinned. Retain prior
proof status and distinguish the hypothesis of an injective full orbit.

    python -m unittest tests.test_principia_fluxus_trinitarii tests.test_principia_conservationis_trinitariae tests.test_principia_diagrammatum_virtualium tests.test_principia_coercivitatis_quarticae tests.test_principia_quarticae_causalis
    python research/2026-12-27/principia_fluxus_trinitarii/probe.py --write
    python research/2026-12-27/principia_fluxus_trinitarii/probe.py >/tmp/flux-receipt.json
    cmp /tmp/flux-receipt.json research/2026-12-27/principia_fluxus_trinitarii/receipt.json

- 37 focused tests passed (6 new, 31 from four parent modules).
- Deterministic receipt byte-identical on repeat. Independent literal
  division loop sampled 256 fresh 40-bit-scale odd source holds, 32
  odd arrows each, 8,192 literal edges. Checked authentic carry prefix,
  signed reserve and native RC renewal values; checked 32 actual native
  paid histories at four Gamma orders. No inference of universal
  termination, shared mathematical provenance disclosed.
- Replayed RC-01 first passage with independent reserve implementation:
  source 10087, 57 arrows, total 88 ticks, reserve 26, endpoint 51191.
  Exact carry 5824414723518196472194900715. Full three-lane decoder verified
  at native M=5 epoch 4: generic quotient bound 5 refuses, public first
  passage bound 4 accepts and reconstructs the entire literal worldline.
- Exact controls: root laps; growing-source free all-one runs; RC zero-price
  recharge; arrival vs departure phase boundary for source 3; same-rank
  true root aliases at M=7; reversed slots, wrong phase, unpaid horizon/epoch
  and wrong first-passage mark rejected. Source 165 retained prior descent
  and cannot claim the no-descent ceiling.
- Rational RC occupancy constants independently rechecked via native
  uniform_carry_constants. Tail theorem is mathematical conditional result,
  not assumed satisfied by finite random histories.
- Generated chart derives from literal source-10087 chronology. Rendered
  in Inkscape 980×610 and visually inspected. Floating numbers used only for
  layout, never proof comparisons.
- Mandatory provenance, observer foundations, ordinal observer probes exit 0.
- Full unittest discovery attempted with 180s timeout: exit 124, 2,815
  progress dots, no F/E markers in captured log. INCOMPLETE, not pass.
  Full discovery preceded the final extra local variation residual check;
  focused suite and exact receipt rerun after that check.

No CI verdict, no main merge, no universal Collatz or physical QFT claim.
