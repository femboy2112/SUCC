# Validation receipt
- Parent 44 targeted tests independently rerun PASS (27.982 s observed).
- Six additional methods PASS; final entire available targeted suite
  **50 PASS** (34.610 s observed). This is a partial repository mirror;
  not full-repo CI, Lean, verify_provenance or observer/ordinal probes.
- 894 signed cut edits and append refinements on complete finite layer
  domains through level 6; inverses, independent four-state gap
  propagation, all short split-gap tests. 7,290 exact support rows on
  Gamma-prepared levels 3/4, all earlier birth sections and prefix
  phases, integer conditional transition matrices. ESX phase negative.
- 256 binary marked before/after pairs, independent joint support rank
  and reversibility, excluded currents, nonclosure and malformed input
  controls. 64 independent direct amplitude-matrix geometry motions
  with exact spectra and brute weighted cut check, plus code birth
  dimension comparison.
- Native Gamma epochs 5,6,7 (holdout 7), both raw and completed
  charts, 80 cell time motions (8+16+16 per chart), 368 source step
  reports across the two charts, with independent complete/excluded
  RZ currents, exact source carry prediction and all aperture shells.
- 11 actual PP depth/source records (including holdout 6171/depth 4),
  468 paid comparison-edge reports including true merger edges.
  The seed 27/depth 3 rank 4->13->13->4, 318 mergers and splits,
  endpoint purity 645/1681, joint 327/1681, J(0)=0,
  J(1)=99373/18403588. Zero scalar entropy change is not no dynamics.
- Full finite valuation cylinder proof; independent exhaustive CRT
  period enumeration for 48 small (x,n,d) regimes. 8 explicit one-step
  projection counterexamples; 5 recorded shadow/endpoint aperture
  probes including 27, 30 turns, depth 32 with 2^31 endpoint labels
  **proved** by cardinality, not exhaustive enumeration. Large
  controls check four distinct representatives and exact inverse.
- Native silent recharge controls 4,5,8 retained; no physical fresh
  factor claim. Full compact deterministic replay byte-identical;
  full replay parsed (35,270,113 bytes), with every marked birth row,
  three Gamma epochs, 11 PP reports and 3 silent correction tapes.
  No large replay JSON committed; replay and exact compact digest
  preserve reproducibility. 72 parent/source Git blob pins freshly
  verified against exact parent commit. No main merge.

Reproduce from adequate checkout:
~~~sh
python -m unittest discover -s tests -p 'test_talisman_*.py' -q
P=research/2026-12-31/principia_dynamices_pontium
PYTHONPATH=. python "$P/probe.py" > /tmp/dp.json
cmp "$P/RECEIPT.json" /tmp/dp.json
PYTHONPATH=. python "$P/probe.py" --full > /tmp/dp-full.json
sha256sum -c "$P/SHA256SUMS"
~~~
