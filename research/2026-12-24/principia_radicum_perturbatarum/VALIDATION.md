# Validation — 2026-12-24 (America/New_York)

Parent e530ad5e7198a63b5e6f97c46e296636cfc68b4c,
tree 76c661ee9f80c1317621ad03ae5b9c4052ed3640.
Additive research branch, no historical source/CI changes.

| Check | Parent | Child |
|---|---|---|
| verify_provenance.py | PASS | PASS (72 items, 17 byte-identical archival items) |
| observer_foundations_probe.py | PASS | PASS |
| ordinal_succ_report_probe.py | PASS | PASS |
| Full unittest discovery, 150-second bound | TIMEOUT 124, no failure printed before limit | TIMEOUT 124, no failure printed before limit |
| RTP focused tests (final probe) | N/A | PASS, 12 |
| DLG parent | inherited | PASS, 10 |
| CV ancestor | inherited | PASS, 9 |
| AP ancestor | inherited | PASS, 12 |
| CA ancestor | inherited | PASS, 10 |
| GI ancestor | inherited | PASS, 7 |
| Final regenerated raw payload | N/A | PASS, byte equality |
| Git whitespace | N/A | PASS |

The full post run started with 11 core RTP tests; the additional
restricted-digit counterexample and final receipt were independently
rerun in the final 12 focused tests. Full-suite/remote CI pass is
not claimed; no Lean formalization performed. Finite receipts do not
establish asymptotic selected π normality.

Reproduce from root:
```sh
python -m unittest discover -s tests -p 'test_principia_radicum_perturbatarum.py'
python research/2026-12-24/principia_radicum_perturbatarum/probe.py | cmp - <(gzip -dc research/2026-12-24/principia_radicum_perturbatarum/receipt.json.gz)
python scripts/verify_provenance.py
```

Raw SHA256 16f59649b07cf994918f335a42e4b0e5fe0584878a6000289e4a92ff33a0b46c;
275149 bytes, 85217 bytes gzip. Two literal windows (64,12) and
(122,16), respectively 9 and 14 authentic fresh-prime lag marks,
complete row/force CRT primary addresses, signed edge marks, exact
Mellin coefficients and dyadic lifts. Two Poisson radii 31/32,
127/128, each with four independently calculated signed odd-energy
channels; endpoint/fold bound at r=15/16. These finite rational radii
are diagnostic, not an asymptotic-scale claim. Poisson intervals use
Machin's rational alternating arctan bounds, cosine Taylor through
degree 40 with remainder <=4^42/42!, exact angle quantization and
a Lipschitz error, outward 44-bit rational rounding and positive
denominator interval inversion. No supplied numerical π digits or
floating-point Fourier cancellation used. Uniform root populations,
locked populations, exact group-ring factor alias, held-out native
plateau at 501, opposite sheets, {0,8} digit mutation, small-force
endpoint, signed orientation and rational oscillator coefficients
calibrate distinct claims. The hostile exact-force wrong rational
seed retains full source forces but differs at origin/support.
Raw source data retained; selected primitive inequality RTP-19 OPEN.
