# Validation and reproducibility

Source comparison at authenticated remote head
3e93efce9b06fd03ceb5d8179cef8b2bb653b6df; tree
a7238e517d6b89d809cfbfa5298953a0339293bb. Read AGENTS.md, METHOD.md,
RH_HANDOFF.md, current claim ledger, Main XXXI FRONTIER/VALIDATION,
and the actual AR, FS, AF, RR and relevant sibling packet manuscripts.

## Replayed baseline

Fetched AR-01–08's exact standalone probe and committed receipt from
the pinned donor. Executed the probe locally with Python 3.12 and
mpmath 1.3.0. All top-level fields of the donor JSON were identical to
the pinned receipt, including loop, sources, aperture, small_aperture,
theta, nontrivial_zero_inputs and RH_PROVED. Theta is a numerical
calibration, not a rigorous interval. This is a replay of one
implementation, not an independent mathematical proof.

## New probes

From a staging root with the same relative paths:

    python research/2026-12-17/principia_triadis_adjunctae/probe.py
    python -m unittest discover -s tests -p test_triadis_adjunctae.py -v

All four packet tests passed. A second probe execution was
byte-identical to probe.json. Exact scoped counts:
28 parameter-frame cells; 123 Gaussian-rational character cases
(including explicit phase-only controls); 1,440 Chebyshev paired
recurrences; 294 actual prime-power real-axis winding cases;
203 rational marked vertices and inversions, 1,421 positive
metric shift-conjugations, 2,400 integer compression cells;
2,800 independently factorized stationary Gram entries;
257 signed-winding traces and 1,028 hostile positive-metric cells;
1,680 pairs of distinct integer powers of 2 and 3.
Numeric-only: 5,397 actual-clock phase-separation comparisons
over seven finite windows, plus a single exact-in-principle
one-clock alias checked numerically on the other clock. Not
interval-certified; numerical samples do not prove the bound.

The proofs, not these finite banks, establish the universal local
statements. Character controls are exact algebra and not asserted
to be one common physical or arithmetic real tilt; the genuine
real-winding and two-clock tests are labeled separately. No zeros
of zeta, observed or generated, are construction inputs. False
identifications are controlled by exact sign and Jordan witnesses,
and prior AR-04 source mutations were replayed rather than invented.

## Integration boundary

Direct clone failed TLS certificate verification; no bypass attempted.
Authenticated GitHub connector supplied exact base files. No full
checkout, hence AGENTS.md's root provenance check, full unittest
suite and two required foundational probes were NOT run in this
round. No new hosted CI result is claimed. The add-only research
packet plus test and append-only ledger are proposed on a stacked
draft PR against the donor branch, not merged to main. No changes
to imported code/formal proofs/historical archives.

SHA-256:
- probe.py: df1a455b9bf2c37d61f7a200128912b774ea8bdf6f31d8e0f93e5e583d490082
- probe.json: cab425defa7e99cf9ff832df1b0c77262b12b872cd325e6e482c0b0ab934d817
