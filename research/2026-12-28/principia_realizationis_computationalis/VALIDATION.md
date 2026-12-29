# Validation

2026-12-28; 73 direct-parent files checked by Git blob hash, partial mirror.

- Baseline: 81 parent focused Talisman tests PASS (10.445s).
- Final: 91 focused tests PASS (11.015s), 10 new. Exact rational
  functional, four lanes, nested Newton/geometric envelopes,
  Gamma cut sewing, mixed-tail signs, positive Hankel minors,
  lane amplitude mutation, rational countercontrol, actual native
  endpoint completion, rejection of altered interior force.
- Positive controls: artificial full-window-grid completion seam
  forces raw 255 -> complete 0 at depth 2 and two subsequent
  zero digits. Separate endpoint control deliberately crosses
  an integer within the order-zero enclosure; cap zero reports
  ambiguity, refinement certifies the same integer as MT.
- Holdouts: 30 Newton tail orders across five new clocks, 20 signed
  mixed-lag cubes, 10 Gamma sew cuts, five order-eight positive
  forcing/control Gram checks, four distinct new lane clocks,
  20 steps of the rational functional. All exact rational.
- Twelve native tapes at X=1456,2176,3072, N=515,797,1065,
  conservative banks 11,16,22; selected port (p,order)
  (1721,215),(2713,339),(3833,479). Depth two is OFF prescribed
  depth one in these windows. Literal, wrong entry, primary seam,
  and deliberately forced completion seam per scale.
- Exact Newton and MT completed endpoint, raw/complete words and
  unwrapped carry agree on every tape. Literal origin zero; all
  other origins nonzero; interior origin errors zero. Genuine
  literal/no-completion-change cases do not exercise the completion
  seam; positive artificial cases all have one completed change
  and certified two-digit zero continuation. Holdout endpoint
  Newton and MT depth zero suffice; forced endpoint-refinement
  unit test exercises the nonzero-order branch.
- Both raw and completed growth ladders recorded, child signed
  lag and FE gauge 1/3 at final child depth checked against exact
  mass excess; reuse an identical trace only for identical labels.
  Native pair marks, Talisman phases, signed Gamma tapes and
  LE transport retained. No asymptotic claim from finite results.
- Initial diagnostic without a positive completion-seam example
  passed but did not test a changed complete digit. Added a
  separate artificial full-window-grid control; rerun shortened
  duplicated FE calculations (final child only, reuse identical
  marks). Baseline and unit checks unaffected.
- Full repository, foundation/provenance/ordinal gates, Lean and
  CI not run; local mirror is intentionally partial. --full
  serialization branch not separately run. Compact probe constructs
  and hashes the full marks.

From repository root:

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_realizationis_computationalis/probe.py > /tmp/rc_receipt.json
cmp /tmp/rc_receipt.json research/2026-12-28/principia_realizationis_computationalis/RECEIPT.json
PYTHONPATH=. python research/2026-12-28/principia_realizationis_computationalis/probe.py --full > /tmp/rc_marks.json
sha256sum -c research/2026-12-28/principia_realizationis_computationalis/SHA256SUMS
```


Final compact receipt replay byte-for-byte identical.
