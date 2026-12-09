# Review of the finite near-DC certificate

Target: `principia_transversalis/dc_certificate.py`; exact target SHA-256 is
recorded in `dc_audit_receipt.json`. Read alongside `LOCALIZATION.md`.
This is a same-model delegated audit with an independent derivation and
small numerical quadratures, not an external referee or formal proof.
No root test suite or remote CI was rerun by this audit.

## Verdict

No mathematical or interval-arithmetic defect found in the inspected
certificate. The claimed output is a finite enclosure of the actual
completed source's near-zero temporal Green spectral mass. It does not
prove an asymptotic estimate or pi normality.

### Sine and pi intervals

The 80-term arctangent bounds use adjacent alternating partial sums. Machin's
identity combines the intervals with the correct signs, then rounds the
lower endpoint down and upper endpoint up to a dyadic grid.

For `sin_turn_interval`, the reduced r lies in `[-1/2,1/2)`, and
`x=r*(pi_lo+pi_hi)` differs from `2*pi*r` by at most
`|r|*(pi_hi-pi_lo)`. The loop sums all odd terms through degree 65, which
is also the degree-66 Taylor polynomial because the even coefficient is
zero. Since `|x|<4`, the real Taylor remainder is at most `4^67/67!`.
Sine is 1-Lipschitz on the real line, so the two declared error terms add
correctly. Final dyadic endpoint rounding remains outward. Multiplication
uses all four endpoint products, so signed lag coefficients are handled.

### Independent fixed-point Machin phases

For each alternating arctangent term, integer division encloses the scaled
term in `[t,t+1]`, with the bounds reversed correctly for a negative term.
When the next quotient is zero, the whole alternating remainder has the
next term's sign and magnitude below one scaled unit. The Machin linear
combination again uses correct endpoint signs.

The resulting pi interval is transported to `15*pi*16^n/16`. Reducing only
its lower endpoint modulo one and retaining the full interval width gives
a continuous lift even when the true phase interval crosses a circle seam.
The integer lift chosen around the grid point is then checked by two exact
inequalities. These are checks against an algorithm separate from the BBP
recurrence; both Machin routines share the same classical identity and are
not independent source families.

### Authentic phase transfer

For the relay clock `M=2B+GUARD`, the generated grid contains the rounded
phases `{16^(n-M)R_M}`, for `B+1<=n<=2B`. The tail contributes at most
`tau_M*16^-GUARD`, and grid rounding contributes less than `1/GRID` in
circle distance.

The stated tau bound can also be checked directly. With `a=8n-7`,

\[
g(n)=\frac{15}{a}\left(\frac6{a+3}+\frac4{a+4}+\frac5{a+5}\right)
\le\frac{225}{a(a+1)}.
\]

Summing the positive discounted tail after M and using
`sum_(j>=1)16^-j=1/15` gives
`T_M<=15/[(8M+1)(8M+2)]`. Identification of the infinite discounted source
with `15*pi/16` remains the inherited BBP identity, not a new consequence
of finite computation.

### Full Green kernel integration and constants

Let `c_d` be the sum of the integer Bernoulli numerators at time lag d,
with denominator `6*GRID^2`. The full all-spatial-mode temporal spectrum is

\[
\frac16+\frac{2}{B}\sum_{d=1}^{B-1}
  \frac{c_d}{6\,GRID^2}\cos(2\pi d\theta).
\]

Integrating over `[-delta,delta]` gives exactly

\[
\frac\delta3+\sum_{d=1}^{B-1}
  \frac{c_d\sin(2\pi d\delta)}{3B\,GRID^2\pi d}.
\]

Thus the code's factor of three, both lag orientations, diagonal term,
and reciprocal-pi interval are correct. There is no truncation of the
spatial Green Fourier series; its already summed kernel is B2.

If every phase has circle error at most epsilon, each off-diagonal kernel
changes by at most `2 epsilon`, while each diagonal stays exactly 1/6.
The spectral density changes pointwise by at most `2 epsilon (B-1)`.
Integrating over length `2 delta` gives the code's bound
`4 delta epsilon (B-1)`. Its separate Green-mean error `2 epsilon` is also
valid, with a harmless factor `(B-1)/B` omitted. Positivity and total mass
1/6 justify clamping completed intervals to `[0,1/6]`.

### Localization allowance

The proof in `LOCALIZATION.md` is valid: the convolution of two periodic
triangles has a nonnegative impulse sequence proportional to `sinc^4`,
mass one, frequency support inside the target arc, and first absolute
moment at most `2/delta`. The bounded-tape mean loss and Jensen/Parseval
lemma then give `J <= sigma(arc)+4*C^2/(B delta)`.
For `C^2=1/6`, this is the code's allowance `2/(3B delta)`.
The analysis kernel is noncausal; no physical causal implementation is
inferred from this finite certificate.

## Independent numerical bearing

`dc_audit.py` checks 41 additional rational sine arguments against
100-decimal mpmath values, and checks the 256-bit fixed-point Machin
interval against mpmath pi. It independently constructs each full B by B
Bernoulli Gram matrix, retaining both ordered entries, and numerically
integrates the resulting cosine density for four small controls:
constant, alternating, spatial grid, and quadratic grid. It also integrates
over the whole circle to recover 1/6. The numerical results and exact
certificate intervals are preserved in `dc_audit_receipt.json`.

These quadratures are explicitly floating diagnostics with no certified
quadrature remainder. They provide a distinct implementation check on the
normalization and integration factor; the exact proof above, not their
agreement, supports the rigorous enclosure claim.
