# Arithmetic validation receipt

Executed from the repository root on 2026-12-09:

```sh
python research/2026-12-09/triangle_action_current/arithmetic/probe.py > research/2026-12-09/triangle_action_current/arithmetic/receipt.json
```

The process exited successfully. The deterministic output reports **all
exact finite checks passed**. It uses only integers, standard-library
`Fraction`, and exact fourth-root real/imaginary coordinates; it does not
evaluate floating trigonometric sums or import pi digits.

## Scope actually executed

- Four actual zero-seeded source charts: `B=32,64,127,257`, with terminals
  `N=65,129,255,515`. Their unwrapped rational states are hashed in the
  receipt.
- 964 comparisons of the original four signed lanes with the independently
  combined rational forcing; the binary modular recurrence is replayed
  separately from the unwrapped rational recurrence.
- 3,856 local primary recurrence steps at primes `3,5,17,73`, checked
  against the terminal primary fractions.
- 480 exact terminal primary/complement transport identities.
- 21 actual-source signed-phase-measure identities for the new causal
  window current, at orders `1,2,3` and strides `1,3`, subject to the
  stated support condition.
- 14,985 pointwise finite-difference comparisons, including the rational
  derivative-bound certificate. The direct shifted-window combination and
  the binomial finite-difference expansion use separate loops.
- All polynomial moment identities through order six, and exact rational
  exponent balancing for the two distinct schedules through order eight.

The finite source rows use small legal averaging lengths to keep the
support condition explicit. They are not claims that the asymptotically
optimized schedules already give nontrivial bounds at these small clocks.

The held-out last clock size `B=257` was selected after the formula was
derived and before executing this probe; it is not claimed to be unseen
by all prior SUCC work. No parameters were fitted to these observations.

## Positive, negative, null and mutation controls

For `A_t=i^t`, `F_t=i^(-t)`, the genuine order-two current is exactly `5/8`,
the window mass. Deleting the doubled displacement changes it to `5/4`;
reversing that displacement's sign changes it to `15/8`. These are exact
nonzero evaluation discrepancies, stronger than a mere nonzero formal
polynomial. A constant complement gives exactly zero current. A linear
window detects a lost first moment, and a schedule violating the support
margin is rejected before reading an unavailable displaced clock.

Actual-source identities are verified as equal signed measures on rational
phase points. Such equality implies equality of their Fourier evaluation.
The proof does not rely on declaring an arbitrary nonzero group-ring
polynomial nonzero at a particular root of unity.

## Exact file hashes at execution

| File | SHA-256 |
| --- | --- |
| `probe.py` | `cd898b7a0172b6e8c9897438571eb51f0976d2c63359ad403288c16e7508a7cd` |
| `receipt.json` | `ead1ea972d33f999a1aaa955204ac657949ada5aee1b1368282d72054ddafaf7` |

The manuscript's all-scale identities and estimates rest on their displayed
proofs and the cited donor's primary cancellation theorem. Finite replay
does not prove a limiting current bound or base-16 normality. This local
receipt makes no claim about the repository-wide gates, CI, Lean, an
independent referee, or worldwide novelty; those require separate receipts.
