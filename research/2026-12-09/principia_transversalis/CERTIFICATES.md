# Finite authenticated spectral certificates

## C-1. Source and all-mode kernel certificate (PROVED LOCAL)

Use the literal positive-tail source of GLUING.md. For a shell of length B,
choose leader clock M=2B+16. Each completed phase `y_n`, B<n<=2B, is
approximated by the rational `R_M 16^(n-M)` modulo one, with circular error
at most `tau_M 16^(-16)`. Round this rational down to the grid
`G=2^48`. The resulting phase `p_n/G` has total circular error

\[
 \epsilon_B=G^{-1}+\tau_M16^{-16}.
\]

For `r=(p_(i+d)-p_i) mod G`,

\[
 B_2(r/G)=\frac{6r^2-6Gr+G^2}{6G^2}.
\]

Thus every all-harmonic spatial pair kernel is exact integer arithmetic.
There is no Fourier-harmonic truncation. Put

\[
 C_d=\sum_{i=0}^{B-d-1}B_2((p_{i+d}-p_i)/G).
\]

The grid Green energy and temporal spectral mass are exactly

\[
 J_B^{\rm grid}=\frac{B/6+2\sum_{d=1}^{B-1}C_d}{B^2},
\]

\[
 M_B^{\rm grid}(\delta)=\frac{\delta}{3}
  +\frac2B\sum_{d=1}^{B-1}
            C_d\frac{\sin(2\pi d\delta)}{\pi d}.
\tag{C-SPECTRAL}
\]

**Proof.** Expand the finite feature norm into its pair kernel. For the
second identity integrate the two conjugate temporal terms of each pair
over `[-delta,delta]`; the diagonal integrates to `2 delta/6`. This gives
the stated sign and factor. The periodic Bernoulli kernel is 1-Lipschitz,
so each off-diagonal kernel changes by at most `2 epsilon_B` on replacing
the grid phase pair by the completed pair. Consequently

\[
 |J_B-J_B^{\rm grid}|\le2\epsilon_B,
\qquad
 |\sigma_B(I_\delta)-M_B^{\rm grid}(\delta)|
 \le4\delta(B-1)\epsilon_B.
\tag{C-TRANSFER}
\]

The second bound uses the arc length `2 delta` on the integrated
exponential, counts the ordered off-diagonal pairs, and divides by B.
It is deliberately conservative. Positivity and total mass `1/6` may be
used to intersect the resulting interval with `[0,1/6]`.

## C-2. Rigorous transcendental evaluation

`dc_certificate.py` uses Python integer and Fraction arithmetic for all
certificate endpoints. Machin's identity

\[
 \pi=16\arctan(1/5)-4\arctan(1/239)
\]

and alternating series give a rational enclosure for pi, rounded outward
to a `2^160` denominator. The identity follows from the tangent addition
formula and the positive angle branch. For a rational angle fraction,
reduce to `r in [-1/2,1/2]` and evaluate sine at `r*(pi_low+pi_high)`.
The polynomial through degree 66 has its even coefficients zero; its
Lagrange remainder is bounded by `4^67/67!`. The uncertainty in its angle
adds at most `|r|*(pi_high-pi_low)`, because sine is 1-Lipschitz. Outward
rounding at `2^128` then produces a compact interval. All interval
products retain the four endpoint products, including negative kernels.

A **second** Machin implementation computes a much longer interval using
integer divisions with one-unit outward errors and the alternating tail.
At 8320 fractional bits it checks all 1984 completed phase enclosures
independently of the literal four-pole recurrence. This is an algorithmic
cross-check using a different representation of pi. It is not an external
referee and does not prove an asymptotic statistical assertion.

Calibration includes exact sine values, whole-circle Parseval mass `1/6`,
constant/alternating/spatial-grid tapes, and the short-period resonant
primary mutation from LOCALIZATION.md. Flipping the signed off-diagonal
contribution yields a negative purported mass in three constant-tape
fixtures and is rejected. The actual endpoints and every lag numerator
are preserved in [dc_receipt.json](dc_receipt.json).

## Executed finite results

The aperture schedule was fixed independently of the data:
`delta=1/q`, where q is the largest power of two not exceeding `sqrt(B)`.
For the completed authentic orbit the following decimal intervals are
rounded outward from the exact rational receipt.

| B | delta | Near-DC mass enclosure | Direct Green energy enclosure |
|---:|---:|---:|---:|
|64|1/8|[0.0451910997544, 0.0451910997547]|[0.00137231575678, 0.00137231575680]|
|128|1/8|[0.0371522418894, 0.0371522418899]|[0.00051620193161, 0.00051620193163]|
|256|1/16|[0.0174822923816, 0.0174822923821]|[0.00040613209748, 0.00040613209750]|
|512|1/16|[0.0204723797615, 0.0204723797625]|[0.00018566163593, 0.00018566163595]|
|1024|1/32|[0.0108143054707, 0.0108143054717]|[0.00006841259402, 0.00006841259404]|

The displayed near-DC values are not monotone: the increase from B=256 to
B=512 is preserved. No fitted decay exponent or uniform envelope is
claimed. Applying the simple rational AF-SHARP bound at B=1024 yields the
finite upper certificate `J_B<0.031647638805`; direct pair computation is
much sharper at that finite B. The purpose of the spectral bound is to
connect a future arithmetic *spectral* estimate to J, not to outperform
direct evaluation on an already computed short tape.

For the registration experiment, its grid error applies to the rational
CRT echo, not automatically to the completed phases. Each table entry in
REGISTRATION.md is correctly labeled a grouped one-echo statistic. At
selected registration zero its completed-source discrepancy is paid by
CM-05's joint endpoint transport. C-SPECTRAL instead uses a future leader
with a common rigorous error at every phase, so the table above encloses
the actual completed orbit itself.

## Scope

The script checks finite algebra, source transport and interval
arithmetic. The proof of the universal `1/(B delta)` bound is in
LOCALIZATION.md. No finite list of these certificates establishes that
the mass tends to zero. That requires a uniform source-specific estimate
with stated quantifiers, such as T-CURRENT in README.md or CM-06's signed
interaction bound.

Replay from repository root:

```sh
python research/2026-12-09/principia_transversalis/dc_certificate.py --out /tmp/succ-transversalis-dc
```

Compare the resulting `dc_receipt.json` to the archived receipt. Floating
decimal fields are displays of the exact endpoints, not decision inputs.
