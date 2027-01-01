# Ascensio V · Closeout and resume point

[Stage heads and archive assembly](PROGRESS.md) · [Live comparison receipt](LIVE_INTAKE.json) · [Verified donor archives](ARCHIVE.md) · [Live claims](CLAIM_ROUTE.md) · [Pinned Lean checks](LEAN_REPLAY.md)

## Verdicts

- The finite common-lift calculation retains an explicit source witness for realized joint tuples. The exact auxiliary alphabet applies to a helper who knows the realized history. Declared finite continuation availability and acquisition cost have separate witnesses. Physical availability remains to be established.
- A paid coarse circular descendant aperture preserves the selected BBP charge to sublogarithmic precision at the old normalization. The finite weighted comparisons retain both orientations. The authentic residual estimate remains open. [BBP review](../../ascensio/v/PI_REVIEW.md)
- Paid live Collatz returns obey a sharp affine contraction. The interval ledger keeps links that span both boundaries and preserves initial, terminal and event-free portions. A changing-origin family has unbounded gross refill at a fixed gap and first post-event primitive when the uncapped ternary depth varies. Fixed-origin cumulative refill, live-free tails and the global alternatives remain open. [Collatz review](../../ascensio/v/COLLATZ_PAID_REVIEW.md)
- The mixed-term range condition has an exact hostile control. The fixed-aperture Weil certificates reach full length 3/2 with a certified lower bound of 2.55×10⁻¹⁶ times the squared norm. The original-gap lower model has a rational negative witness at that length. The certificates retain the signed prime activations, half-density, both poles and parity sectors. Cofinal positivity remains open. [Analytic and arithmetic review](../../ascensio/v/WEIL_REVIEW.md) · [Support extensions](../../ascensio/v/WEIL_APERTURE.md)
- The phase-sensitive prepared-state comparison separates coherent and dephased preparations with the same marginal populations and detects the opposite phase. Its readout assumes the specified joint channel. Physical calibration and independent preparation remain due. [Geometry control](../../ascensio/v/OBSERVER_REVIEW.md#prepared-state-phase-control)

## Donor draft disposition

| Set at the live cut | Disposition |
|---|---|
| 115 open drafts from #1015–1133 and four closed PRs in that range | Pinned earlier heads remain reachable. Existing refs and statuses retain their own history. |
| 109 open drafts from #1138–1246 | Their exact SHA and comparison appear in the live intake. The archive assembly retains their git ancestry. An archive reachability verdict is distinct from an individual PR merge or a proof endorsement. |
| Five historical remote-only commits | Parked under the existing boundary. [Historical record](../../PARKED_WORK_NOTE_2026-12-18.md) |

The source registry and the [current route](CLAIM_ROUTE.md) retain the repeated labels and dated audit conditions. The 28 unresolved graph destinations, four unresolved historical registry records and 187 catalog warnings retain their reported scope in the historical generators. Two of those old graph indices now have directed live reviews. [Green aperture relation at 210](LOCATOR_210.md) · [Paid far-mask relation at 217](LOCATOR_217.md)

## Verify the settled tree

Run from an installed, clean repository root with full Git history. Set the archive input to the last join in the progress record.

~~~sh
python docs/integration/ascensio_v/verify_intake.py --git
python docs/integration/ascensio_v/reconcile.py --archive <last-donor-join> --live HEAD
python docs/integration/ascensio_v/verify_receipts.py
python docs/principia/registry.py --check
python scripts/build_math_memory.py --check
python scripts/source_status.py --check
python scripts/verify_provenance.py
python scripts/verify_math_memory_graph.py
python docs/integration/ascensio/verify.py
python docs/integration/ascensio_v/probes.py --native
python docs/integration/ascensio_v/observer_review.py
python docs/integration/ascensio_v/bbp_aperture.py
python docs/integration/ascensio_v/locator_210.py
python docs/integration/ascensio_v/locator_217.py
python docs/integration/ascensio_v/collatz_intervals.py
python docs/integration/ascensio_v/signed_weil.py
python docs/integration/ascensio_v/weil_tail.py
OPENBLAS_NUM_THREADS=1 python docs/integration/ascensio_v/weil_residual.py --full-length 3/2
python docs/integration/ascensio_v/weil_original_gap.py docs/integration/ascensio_v/weil_original_gap_witness.json
lean formal/Ascensio.lean
lean formal/AscensioAffine.lean
lean formal/AscensioDeck.lean
lean formal/AscensioSelected.lean
git diff --check
git status --short
~~~

Full discovery and the GitHub validation matrix apply to the current landing candidate. Record the actual default-branch merge and push-run links when GitHub reports their result. The exact check status on those objects governs landing.
