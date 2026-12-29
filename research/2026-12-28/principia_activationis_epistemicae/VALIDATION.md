# Validation

2026-12-28; 93 exact parent paths verified by Git blob hash before edits.
Partial mirror, full remote tree used for additive publication.

- Baseline: 102 focused parent Talisman tests PASS (11.700s).
- Final: 111 focused Talisman tests PASS (9 new, 12.813s).
  New tests check strict adjacent gap separation; exact safe radix age
  and slow age; finite near-lock and unsafe-alias controls; circular
  corridor and counts; rational phase calibration against uniform
  or coincident roots; exact birth energy bracket; paid Gamma splice,
  winding, complement and primary marks; mutation rejection; native
  origin controls, MT/RC word and completion carry; synthetic
  compensating origin strength. Initial test asserted a coarse
  analytic upper bound <1 on the four-mode B=257 finite example.
  The valid conservative bound is ~1.43, so the test now checks
  the mathematically justified nontrivial bound <4 and separately
  tests certified numerical energy overlap. Not an analytic failure.
- Three fresh pure birth-bank scales B=257,1027,4099, K=4,8,16.
  The middle aperture is prescribed; other finite apertures
  off schedule. Newborn, slow and exactly alias-safe ages per
  scale. Prefix lengths 1, floor(B/16), floor(B/4), B with
  exact pressure bounds; direct DFT off-corridor check on smaller
  sub-bank. Newborn and slow ages at these finite sizes can be
  near-lock; slower asymptotic bound is not a finite guarantee of
  tiny energy. Alias-safe ages 6,7,9 respectively.
- Certified newborn energy [3.984390,4], [7.968780,8],
  [15.937561,16]; certified alias-safe energy
  [0.024393,0.027038], [0.026083,0.029533],
  [0.000054,0.000413]. Outward-rounded summaries; exact
  rational bounds in receipt. Apertures and ages differ, no
  asymptotic inference from numerical trend.
- Three fresh Talisman windows X=1152,1536,2112, B=N=180,240,330;
  full common overlap lengths 397,537,727; finite conservative
  banks 11,12,18. Fixed local age 6 and K=4 off prescribed
  K=8 (M=16). Completion depth two off prescribed depth one.
  Twelve histories: literal, wrong-entry historical-conductor
  long lock, primary-seam, completion-seam. All birth and
  endpoint brackets sewn exactly, literal origin zero and
  other origin impulses nonzero with all interior errors zero;
  RC/MT endpoint and completed words/carry exact agreement.
  Each completion-seam control activates a completed word;
  at X=1152 primary-seam also has one completion change.
  All terminal bridges paid on same overlap.
- In each of these banks relative energy is IDENTICAL across
  four histories; the full dual band average is identical
  K/N=1/45,1/60,2/165. Actual literal completed four-mode energy
  is respectively [0.019654,0.025800], [0.017939,0.022930],
  [0.004206,0.006675]; historical-conductor lock energy is
  [3.968773,4] at each scale. This is a finite, same-forcing
  origin-sensitive discriminator; not persistent behavior of
  one wrong rational seed across all scales.
- Each of the 12 inherited wrong-entry mode corridor lower
  bounds is >0.92. The maximum certified literal upper across
  these 12 modes is <0.502. The corridor buffer is floor(sqrt(B));
  the analytical worst-case leakage bound can be coarse;
  measured finite energy does not prove uniform AE-R. Exact
  finite interval data, both signed spectra, primary phases,
  full origin, bridge, winding, raw and completed ladders, LE
  transport and MT seams retained in typed digests.
- Final compact receipt replay byte-for-byte identical.
  Binary-typed raw-mark digests avoid expensive decimal
  large-integer encoding; --full branch not separately
  executed. Full repository, provenance/foundation/ordinal
  gates, Lean and CI not run (partial mirror).

From repository root:
```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_activationis_epistemicae/probe.py > /tmp/ae_receipt.json
cmp /tmp/ae_receipt.json research/2026-12-28/principia_activationis_epistemicae/RECEIPT.json
PYTHONPATH=. python research/2026-12-28/principia_activationis_epistemicae/probe.py --full > /tmp/ae_marks.json
sha256sum -c research/2026-12-28/principia_activationis_epistemicae/SHA256SUMS
```
