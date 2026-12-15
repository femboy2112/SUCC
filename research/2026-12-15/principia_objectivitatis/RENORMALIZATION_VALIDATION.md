# RAMIFICATIONIS — validation, mutations and receipts

Parent ccd40978663cb8ea488278969b380b672c6403ba, tree
911210dc528395e8a07df068225ec529ad0ac937 (verified against retained
local index). Run Python 3.9+ standard library:

    python renormalization_probe.py > /tmp/ramificationis.json
    cmp /tmp/ramificationis.json RENORMALIZATION_RECEIPT.json

Final receipt ran successfully and replayed byte-identically.
Probe blob efb9c25f3b411f29f4c10cae6b1267c6cb532b0a;
receipt blob e798441f6cbe904c785ee6d1abeb29ef6375d519.
All sign, variance, matrix, comparison and energy identities in the
probe are rational checks; decimals displayed are not certificates.
Same-session distinct formulations, not independent human review.
The infinity lifts in the manuscript are analytical proofs for the
defined models, not an inference from the finite probe.

## Executed controls

- Weighted Haar law on 1024 actual clock-pole distributions, two
  strain choices each, with exact three-node conditional binary
  imbalance bounds. Literal sign strain lives at the first split.
- Eight exact shell mark contrast products up to B=4096;
  exhaustive 16-path cross-check for B=2. Contrast decreases
  from 2.0130718954 at B=2 to 1.5423358689 at B=4096;
  analytical limit 2^(5/8). Wrong equal-four-mark reference
  has contrast ~6.77e9 on B=16, fails the 3-bound as intended.
- Nine rational network solves on 84-edge depth-three
  mass-weighted prefix trees, three choices of absolute cut
  conductance. Direct current and dissipation also checked.
  Symmetric depth-12 radial controls give exact compliance
  4095/4096, 12, 8190 with identical local branch ratios.
- Four exact actual odd-prime covers, 112, 392, 3024, 3824
  lifted edges respectively. Exact matrix conjugacy under the
  wrong-origin gauge, common-mode restriction and independent
  rational inverse-column/residual checking.
- Six finite Green innovation checks of exact orthogonality,
  q^-2 factor, positive innovation and TV bound. The literal pole
  first split used *as a test lift* at B=257 gives epsilon
  ~0.000914, innovation ~4.57e-8; using all four pole marks
  as if they were four equal-width radix sheets gives epsilon
  ~0.500914 and innovation ~0.0150. Deterministic sheet selection
  gives epsilon=1.5 and innovation ~0.1040. Thus the correct
  variable-depth dyadic prefix code is not optional; the
  pole-to-radix identification cannot be manufactured by
  calling four unequal pole marks four equal phase branches.
  None of these is an observed native radix conditional law.
- Five flux clouds (N=12,12,4,19,37) check complete unit-cell
  coverage and the rational mass floor 1/(2N) at flux
  endpoints, rank midpoints and range midpoint. OB-39's
  universal bound is proved in the manuscript; there is no
  numerical solution of the Gibbs circulation equation.

| B | N | q | cover diagonal ratio | genuine J | same-prime lock J |
|---:|---:|---:|---:|---:|---:|
| 8 | 5 | 2 | 1.482760 | 0.0443963 | 0.1665884 |
| 16 | 5 | 4 | 1.586524 | 0.0558999 | 0.1666491 |
| 64 | 6 | 8 | 1.682771 | 0.0365761 | 0.1666633 |
| 257 | 5 | 4 | 1.632255 | 0.0177489 | 0.1666664 |

Each actual/lock stiffness pair is exactly conjugate, not just
similar in the displayed diagonal contrast. The different Green
outcomes falsify the proposed inference from these material
bounds alone. They do not falsify a richer boundary-sensitive
geometry. The final window is a fresh regime relative to the
prior material probes, but not a blind validation experiment.

## Repository gates

The preceding full-checkout unittest session (material parent,
local shallow history) has now completed: 15,162 tests, 2 skipped,
2 errors. One was the meta-choice subprocess import; running
PYTHONPATH=. python scripts/meta_choice_descent_probe.py now
exits zero. The other was missing pinned Git source object
610efacf02556e1c5922bc5d4e87d0087f19b446 in the shallow clone.
Do not report the full suite green or assume the second error
is repaired. This continuation changes only research files and
does not modify the baseline tests/imports. Fresh focused
validation and provenance results below. No Lean formalization
or native physical constitutive derivation. Keep draft and
headlines OPEN.

Fresh runs: provenance verifier returned SOURCE_PROVENANCE_VERIFIED;
observer foundations and ordinal report probes exited zero.
With PYTHONPATH=. the six focused unittest patterns
(test_bbp_circle_pin_pair_energy, test_bbp_clock_transport,
test_bbp_green_coefficient_transport, test_bbp_spatial_haar_lift,
test_bbp_virtual_seed_prior, test_eodcs_meta_choice_descent)
passed 65 tests total (10+17+7+11+9+11).
Without PYTHONPATH the meta-choice script reproduces
ModuleNotFoundError; git cat-file -t on the pinned source still
fails in the shallow history. No full rerun or full green claim.
