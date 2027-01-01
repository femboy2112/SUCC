# Validation

Parent baseline **24 test methods PASS**, final targeted suite
**32 PASS** (24 inherited + 8 new; 10.476s observed). Partial
authenticated source mirror only: no full required repository tests,
Lean, provenance script or hosted CI certified.

- Raw first births 0–6 from full recurrence; every adjacent 3-primary
  affine transition to raw level 6; altered numerator rejected.
- Exact direct cyclotomic polynomial Fourier sum vs derived geometric
  coefficient at seven interval choices, including same-clock, single
  and multi-birth intervals; forward injections, dual fiber inversion,
  full phase composition checked. Every complete character pad to
  ell=5 (363 nontrivial labels across ell=1–5); C=1 exactly.
  Cyclic/product transported addition hostile mismatch; underpaid
  tower rejected. Pair-projection bijections and coherent decoder
  checks on levels 1,2,3.
- Old/new layer spectra: independently enumerate complete fine
  support on refinements ell=0,1,2,3 then direct partial-trace
  squared-overlap purity; compare closed sector census and rank.
  Phase-free two-tensor cut purity on levels 1,2 checks exact
  area increment. No physical state prepared.
- Five fixed odd sources, 182 live PP comparison edges in compact
  replay, 720 legal branch masks; exact correction valuations,
  kernel/image split, inert and ramified RAD contrasts, true merge
  rejection. Hostile R=2,3,4,5,8 controls (last three alias paid read).
- Exhaustive 64 length-three binary report-pair populations, forward
  update and exact current identities. Native m=6,7,9: 64 cells
  and 640 successor marks per chart (raw and completed), 64 retained
  boundary marks per chart, all raw signed quotient/secondary seam
  carries and full ordered comparison currents. No asymptotic claim.
- Separate 69-blob #1196/#1198 sister check: 120 complete label reads
  at four scaled native Talisman birth epochs, all immediately
  preceding epochs rejected; actual RAD/ESX/RHB silent pulses
  and correction aperture checked. RAD manuscript pinned/read,
  its full suite not rerun.
- Compact and sister receipts repeated byte-for-byte. Full replay
  levels 1–3, epoch 5 parsed (4,145,459 bytes), exact source,
  character rails, carries and full selected PP and silent tapes.
  No fitted or rounded quantum calculation.

Reproduce from a proper checkout of this branch:

~~~sh
python -m unittest discover -s tests -p 'test_talisman_horizon_reconstruction.py' -v
P=research/2026-12-30/principia_horizontum_reconstructionis
PYTHONPATH=. python "$P/probe.py" > /tmp/horizon.json
cmp "$P/RECEIPT.json" /tmp/horizon.json
PYTHONPATH=. python "$P/probe.py" --levels 1 2 3 --epochs 5 --full > /tmp/horizon-full.json
# separate #1196 dependency mirror plus pinned #1198 exterior.py
PYTHONPATH=. python "$P/sister_probe.py" /path/to/sister-mirror > /tmp/horizon-sister.json
cmp "$P/SISTER_RECEIPT.json" /tmp/horizon-sister.json
sha256sum -c "$P/SHA256SUMS"
~~~
