# Validation and provenance

Parent `df540196a20860489e368a0da9bb27af3412f98d` (RL, draft #1168).
Non-main stacked research branch; no merge or release. Workspace is
a partial relevant-source mirror, not a full Git checkout. The
immutable parent docs, ledger, overlap, tensor, memory, extension
and longitudinal modules were fetched and the local Git blob IDs
checked against the connector. Parent RL six-artifact SHA256SUMS
and 54-test relevant baseline passed. Historical sources and
tests retained unchanged.

## Commands

From repo root (Python 3.12 environment):

~~~sh
python -m unittest discover -s tests -q
PYTHONPATH=. python research/2026-12-28/principia_conservationis_historiae/probe.py > /tmp/ch_replay.json
cmp /tmp/ch_replay.json research/2026-12-28/principia_conservationis_historiae/RECEIPT.json
sha256sum -c research/2026-12-28/principia_conservationis_historiae/SHA256SUMS
~~~

- Updated relevant suite: 59 tests passed (five added).
- Final receipt replay byte-identical. Exact small-grid exhaustive
  negative/positive winding, actual direct seam and delayed carry
  storage, marked original and historically legal wrong-entry
  refinement, positive contact and full-grid positive seam,
  bank-preserving force mutation, bank mutation, exact rank
  split with nonrefinement rejection.
- All prefix/readout/seam/actual primary/complement tables and
  fixed-start lower-projection thresholds computed using exact
  integers, with signed four-lane sampled interior Gamma packets
  and integer winding overflow retained. Every paid interior
  diagonal checked on same original starts. The full source
  and comparisons are reconstructed without changing forcing.
- Fresh X=1984,2688,3840; N=687,928,1341. Conservative finite
  bank (not the full asymptotic bank); prescribed aperture M=16.
  Probe depth 3 (M=4096) is off-schedule, larger than N here.
  All levels 0..3 are paid and recorded, but deep marginal
  entropy is not an OT-08 estimate. Rank probe weights 1..ports
  are exact integers, not log-prime approximations. Descriptive
  entropy values summarize counted fibers, not rigorous
  numerical asymptotic witnesses.
- Original and historical lock: zero direct seams and zero
  nonzero fixed-start projection thresholds at these tested
  depths. Lock largest word fiber 255,343,487 vs authentic
  3,3,3 at off-schedule depth 3. Positive control: exactly
  one seam at 310,417,600, respectively; the control uses
  a full D grid, NOT claimed admissible at historical D_a.
  All controls pay the same force and bank. Single-row +Q
  mutation gives two literal force mismatches; +1 rejects bank.
- Exact rank split calculated by actual pair classes and
  checked against independently recomputed RL rank energies.
  These share the same marked data, not independent evidence
  that the unproved selected gate holds.

## Scope and guard

CH-04/05/05b are genuine source-derived uniform bounds for
the particular oriented direct primary-overflow and fixed-start
projection correction channels at the prescribed ladder:
O(N/log X) contact starts, one-mark transcript, o(1) entropy.
This is not a bound on the accumulated complementary state.
A true overflow can be stored and affect a later digit while
direct seam correction remains zero; do not discard it.

The historical lock defeats the inference from local
history-preservation or direct seam exhaustion to selected
carry admission. It is not a fixed authentic BBP source.
CH-05** and RL-05* equivalent to OT-08, unresolved. No
pi normality, independent reasoner, physical quantization
or impossibility of all future proof routes is claimed.

Full repository provenance validation, observer-foundations and
ordinal-report probes, complete test suite and CI are NOT
certified: the full checkout and mandated scripts are absent
from the execution mirror. Parent and all new pushed blob IDs
are verified separately via the official GitHub connector.
No changes to main or historical defaults.

TLICA: contact and finite identity probes available for the
specified objects; source maps adequate to the marked finite
slice and analytical parent lemmas. The asymptotic selected
carry discriminator remains missing; finite observations
cannot pay its truth debt. Shared parent provenance and
common implementation are explicit, not independent witnesses.
