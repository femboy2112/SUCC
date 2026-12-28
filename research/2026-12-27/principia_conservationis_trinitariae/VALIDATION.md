# Validation and reproducibility

Parent exact remote commit aca7719f02f743898dd315e803325955f0e061ad.
All changes additive. Source claims are pinned in SOURCE_BLOBS.txt. Native
Gamma/Talisman used directly; no alternate readout substituted.

From repo root:

    python -m unittest tests.test_principia_conservationis_trinitariae tests.test_principia_diagrammatum_virtualium tests.test_principia_coercivitatis_quarticae tests.test_principia_quarticae_causalis
    python research/2026-12-27/principia_conservationis_trinitariae/probe.py --write
    python research/2026-12-27/principia_conservationis_trinitariae/probe.py > /tmp/ct-receipt.json
    cmp /tmp/ct-receipt.json research/2026-12-27/principia_conservationis_trinitariae/receipt.json

Results:
- 31 focused tests passed (6 new, 25 three-parent tests).
- Receipt deterministic byte-for-byte on repeated execution.
- Independent literal division loop on 512 deterministic fresh holdout sources,
  26,047 odd edges; all 512 reached 1 within the declared cap of 512 odd steps.
  This is finite witness validation, not an estimate of universal recurrence.
- 1,536 literal rail edges and 3,072 modular rank decodes (rank sample
  below 10^30; normalized/raw seven readouts), including explicit pole cases.
- Eight order-three orbits exhaust 24 Klein cusps; all 84 edges and
  56 faces preserved by g. Distinguish primitive and projective cusp action.
- Exact carry-only paid source-7 decode (n,V,C)=(5,11,347), M=385.
- Same-rank true first-hit alias with V=65 and C residues 5 modulo385;
  the unpaid decoder refuses rather than selecting either source.
- Adversarial controls: wrong common trit, wrong raw pole depth, nonzero
  incomplete triple, root backtrack, bad carry, unpaid epoch and bank.
- Independent script and unit tests use distinct source samples and
  literal division vs mark binding; they share the same mathematical
  definitions, not independent universal proof witnesses.
- SVG rendered with Inkscape at 1000×680, visually inspected; projected
  correspondence drawing, not an isometric drawing of the genus-three surface.

Mandatory repository checks:
- scripts/verify_provenance.py exit 0 (72 archived items)
- scripts/observer_foundations_probe.py exit 0
- scripts/ordinal_succ_report_probe.py exit 0
- Full unittest discovery attempted with timeout 180; exit 124, 2,822
  progress dots and no F/E markers in captured output. INCOMPLETE, not
  a full-suite pass. It ran before the final additional local modular
  residual check and SVG wording refinement; focused suite rerun afterwards.

No CI result, no main merge, no global Collatz claim.
