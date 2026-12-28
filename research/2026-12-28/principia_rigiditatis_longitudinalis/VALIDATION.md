# Validation and claim boundary

Parent: `fbda07ca03e58a9967eef2e5f2a38ba52803e3d5` (TC, #1167).
Branch stacked on TC, no main merge. The local workspace is a
partial mirror of the relevant source/test/docs files, not a Git
checkout. Git transport was unavailable (TLS); official GitHub
connector used to fetch immutable parent objects and build the
additive commit. Local parent campaign, ledger, tensor and memory
module blob IDs match the fetched parent. The parent TC SHA256SUMS
passed, and no historical source or test was modified.

## Commands

From repo root (Python 3.12.16 here):

~~~sh
python -m unittest discover -s tests -q
PYTHONPATH=. python research/2026-12-28/principia_rigiditatis_longitudinalis/probe.py > /tmp/rl_replay.json
cmp /tmp/rl_replay.json research/2026-12-28/principia_rigiditatis_longitudinalis/RECEIPT.json
sha256sum -c research/2026-12-28/principia_rigiditatis_longitudinalis/SHA256SUMS
~~~

- Parent relevant suite: 50 tests passed, parent 6-artifact
  checksum set passed.
- Updated relevant suite: 54 tests passed. New exact tests
  cover kernel identity including seams, all 16 alias weights
  against direct rational tent evaluations, signed shifted
  affine subdivision, exact ladder telescope, raw TC pressure
  agreement, wrong-entry positive pressure, +Q force mutation,
  rank/time distinction and singleton/collapse controls,
  duplicate de Bruijn marginal/pressure separation.
- Byte-identical deterministic probe replay passed. The probe records three fresh scales X=1792,
  2304, 3328. Earlier attempted larger sweeps were interrupted
  deliberately for resource/time economy; no result or holdout
  claim from those unfinished runs. At all these X, actual
  prescribed M=16; fine M=256 is explicitly off-schedule,
  H=4 is a calibration horizon, not a tested asymptotic
  sequence. Bank selection is conservative and finite, and
  integer weights 1,...,#ports are exact calibration inputs,
  not the log-prime weights in the analytic asymptotics.
- Source and wrong-entry raw rational gaps, branch probabilities
  (unnormalized pressure), four signed Gamma lanes and true rank
  and chronological energies paid exactly. SHA256 receipts
  encode rational numbers with signed length-delimited integer
  fields. Displayed log/entropy/rounded summaries are descriptive.
- Separate duplicate-block controls at depth 1,2,3 are finite
  digit constructions, not BBP data or independent prime samples.
- Full-repo provenance verifier, observer-foundations probe,
  ordinal report probe, complete suite and CI are NOT certified:
  the relevant scripts and full checkout are absent in this
  execution mirror. No claim of a production release or main gate.

## Discrimination

RL-03 expects exact branch mass accounting and tiny *transport*
remainder on both real and same-force wrong-entry histories; a
bank-compatible force mutation must be detected. RL-04 would
need additionally the selected zero-alias excess to exhaust.
Finite data show the wrong-entry zero-alias excess is >1.32 at
each tested scale, while the authentic excess is negative at
these selected off-schedule fine apertures. This discriminates
local conservation from branch-selective exhaustion; it does
not certify selected decay or independent witness trials.
RL-05 compares rank with chronological time and the exact
harmonic census; the gap is not zero in the source examples.
The positive pressure lower bound on duplicated blocks
survives nearly balanced marginals.

Mathematical ledger: defined and proved finite identities and
their deterministic bounds are disclosed within scope. The
actual selected upper bound RL-04* is open and sufficient;
RL-05*/OT-08 is equivalent to the original target and open.
No inference of pi normality, physical GR quantization, or
Euler-constant irrationality from these observations.

TLICA: contact with original marked source and exact parent
is verified for this finite slice; finite identity discrimination
is available; asymptotic selected-source discriminator is missing.
Source-map scope is restricted to the partial mirror and specified
controls. Commitment to the chosen proof strategy is not evidence.
No independent reasoner or independent dataset is claimed.
