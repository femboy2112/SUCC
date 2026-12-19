# Validation — 2026-12-17

Additive research packet on HI #951 at
df3f388aa0110e1107ab2f4118dcf653cc45d595. No core,
archive or pre-existing test changes.

## Replay and validation scope

`python -m unittest -v test_rigoris_obscuri` passed
all 11 tests. The 10 HI, 10 AR, 10 VA, 7 PL and
9 PA tests passed again (57 focused tests total).
Provenance and both required foundation scripts
completed successfully. The six affected registry
tests passed after the pinned Git objects were fetched
during the preceding campaign. The preceding full
discovery ran 15,293 tests (two skips, one pinned-Git
object error subsequently addressed as documented in
HI validation). A fresh full discovery has not
completed for this packet; no claim of full CI pass.

`python probe.py > /tmp/do-receipt.json` followed
by `cmp receipt.json /tmp/do-receipt.json` reproduces
the deterministic receipt (byte-identical replay verified). Every receipt arithmetic
operation is exact integer/Fraction arithmetic with
outward rounding. No sampled thermodynamics or
computed floating-point Gamma values are used.

## Discriminating controls

* Original signed four-pole force versus the positive
  mixture for n=1..256, exact normalized mixture
  weights, and exact normalized Laplace transforms
  r(n+t)/r(n) at multiple nonnegative integer t.
* Exact first/second moments and L1 upper bound in
  the stated Gamma limit. The Mellin-phase factor is
  independently calibrated by complex endpoint powers
  versus midpoint quadrature of the convex factor.
  Those approximate comparisons are tests, not the
  proof of the analytic Mellin identity.
* Finite complex geometric sums verify radix
  factorization, the sign of every term of DO-WARD,
  and the first-dark-record norm budget. Source
  stitching is checked on exact rational phases of
  literal and exact-null shadow charts, including
  chronological winding modulo one and retained
  small drift lift.
* Independent complex evaluation of the two geometric
  packet factors checks the analytic envelope; explicit
  finite charge folding reproduces the unbounded
  generating function on rational phases. These are
  finite numerical calibrations of exact derivations.
* Stationary 1/3 phase is a hostile recurrence control:
  16 theta=theta mod1, q=3 resonates at all resolutions,
  and the dark weight remains positive. Removing the
  signed BBP drift invalidates our contact estimate.
* AR-06 force shadow retains exact null, seed and
  canonical anchor, but alters at least one common
  force. It witnesses the failure of a transfer from
  Gamma-resolved or late-channel decay to the original
  unfiltered dark-stress limit. The analytic asymptotic
  result, not monotonicity of finite shadow receipts,
  establishes the bright/late and resolved bounds.

## Receipt semantics

Horizons B=16,32,64,128,256, K next power of 16
>=B² bit_length(B)², Q=floor(B^(3/4)). All normalized
force and moment values are reported by conservative
decimal floors. Source density L1 bound uses the
explicit exponential density derivative estimate
2(1-lambda)/lambda for rates lambda<=1, the contractive
convolution estimate, and the positive exact mixture.
This is L1 distance, twice the usual total variation
distance. n=B for the moments. The Gamma(2,1) limit
has mean and variance 2, while kappa=15/64.

Every dark-field computation keeps exact corrected
z_n phases, all sixteen cuts, all time pairs with the
actual PA prefix exposures, and the common-null
hostile control of HI. Full action values are floors
of exact rational sums. Gamma amplitude envelope
uses min(1,1/(K² d²)) at distance d to the nearest
rational center with denominator <=Q, so it bounds
all admissible charge steps q<=Q simultaneously
without evaluating a chosen packet. Mean envelope
is over 16 B² pairs. Dark factor at J=K has upper
bound 1 minus HI's rigorous lower bound for Phi_J.
Multiply these two envelopes with |L| and exposure;
the result is a conservative absolute bound for
the specified Gamma-resolved dark action, not an
observed signed value or an estimate for the original
unfiltered dark action. The transport-defect envelope
uses the sum of two Fejer probability upper bounds
(clamped to 1), and |L|, excluding pairs whose two
clocks cannot advance inside the shell. Late record
envelope uses the fine bright bound times |L|; it
covers all subsequent radix release levels in the
compensated chronology. Upper envelopes are outward
rounded before summation and again at the final step.

At B=256 the scaled source mean and variance are
2.004929681 and 2.009873725 (floors); the L1 upper
bound from the exact mixture is 0.009859364. Literal
Gamma-resolved dark absolute stress <=0.000206892,
literal transport defect <=0.001960705, and late
record <=0.001960764. The full literal action is
approximately 0.001871477. The force shadow's
full action is approximately 0.382205366 while its
resolved upper bound is 0.270931564 at this finite
aperture. The finite bound is not required to be
monotonic; the proof gives decay of the resolved
current but not the unfiltered control.

## Limits

No fitted distribution, independently sampled digits,
unverified physical metric or Gamma spectrum was used
as evidence for a BBP digit limit. DO-MELLIN is an
exact source-derived Mellin factor; DO-PACKET is a
declared readout with scale K. Phase- and
Gamma-resolved estimates do not upper-bound the
unfiltered dark current. The full normality arrow
is explicitly OPEN. Hawking's Gamma-function
transform is a physical analogy, not a gravitational
consequence of the arithmetic results.
