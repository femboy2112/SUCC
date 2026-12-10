# A finite current channel for the observer fleet

This is an operational consequence of the authenticated local decoder,
not a source-mixing assumption. Logical source clocks and physical message
delivery times are different quantities; a real network must still meet
CM-01's coverage and error conditions.

## C-3. Logarithmic look-ahead gives a finite statistical screen

Let an observer report the completed phase at original source clock
`n=2k+1`. Its length-L approximation is

\[
 \widehat y_{k,L}=\left\{\sum_{r=0}^{L-1}
                                  D_{k+r}256^{-r-1}\right\}.
\]

GLUING G-4 gives circular error less than

\[
 \epsilon_L=(2+\tau_3)256^{-L}.
\]

The last required current is `D_(k+L-1)`. Its definition uses the
terminal state at clock `2(k+L-1)+3=2k+2L+1`. Therefore a leader
**2L original source steps ahead** can compute this report from already
realized source states. There is no future oracle and no backward physical
signal. The follower receives a delayed, certified record.

For K consecutive odd-clock reports `k=K,...,2K-1`, the union of required
current indices is `[K,2K+L-2]`, containing exactly `K+L-1` integers.
Since every D lies in `[-1,517]`, the fixed code `D+1` fits in ten bits.
Thus the shared arithmetic payload is at most

\[
 \boxed{10(K+L-1)\text{ bits},}
\]

excluding source identity, indices, framing, authentication protocol and
computation. This is an upper bound for one simple code, not a complexity
lower bound. It does not assert that computing D from the exact CRT source
is cheap. Overlapping observer reports reuse the same current records;
their overlap is not counted as independent evidence.

The full Green mean energy of these decoded phases differs from that of
the actual odd-clock orbit by at most `2 epsilon_L`, independent of K.
For individual hexadecimal digits, a cylinder seam must still be resolved
with an interval certificate; a nearby phase is not automatically an exact
digit. Continuous Green kernels avoid this false-certification problem.

## C-4. Certified temporal-band transport from those packets

Let `sigma_K^odd` be the actual Green temporal spectrum of the K odd-clock
records, and `sigma_(K,L)^dec` the one computed from their finite current
decodings. C-TRANSFER in CERTIFICATES.md gives

\[
 |\sigma_K^{\rm odd}(I_\delta)
      -\sigma_{K,L}^{\rm dec}(I_\delta)|
 \le4\delta(K-1)\epsilon_L.
\]

Applying the sharp localization theorem to the actual tape yields

\[
 \boxed{
 J_K^{\rm odd}
 \le \sigma_{K,L}^{\rm dec}(I_\delta)
       +4\delta(K-1)(2+\tau_3)256^{-L}
       +\frac{2}{3K\delta}.}
\tag{C-FLEET}
\]

Every decoded phase is rational, so the sine-interval method in
CERTIFICATES.md computes a finite rigorous enclosure of the decoded mass.
The right side retains the actual signed current blocks; no replacement
by independently sampled or randomly shifted blocks is permitted.

For any `0<a<1` and `eta>0`, and sufficiently large K so that the aperture
is at most 1/2 and the decoder length is at least one, choose

\[
 \delta_K=K^{-a},\qquad
 L_K=\left\lceil(1-a+\eta)\log_{256}K\right\rceil.
\]

Then the two displayed errors are respectively `O(K^(-eta))` and
`O(K^(-(1-a)))`. Rational apertures of comparable size may be used in an
exact implementation. The necessary logical leader gap is `O(log K)`
and the shared current payload is `O(K)` bits with a logarithmic endpoint
overhead. No actual infinite tape is required at a finite stage.

The remaining theorem would be a source-derived bound
`sigma_(K,L_K)^dec(I_delta_K)->0`. C-FLEET shows exactly what such a bound
would buy; it does not establish the bound. Normality of the odd-clock
base-256 orbit, normality in base 16, and the original pi target have the
same classical equivalence used in T-CURRENT.

## Why this helps without finishing the proof

The original observer intuition asked whether later observers can relay
complete enough information to earlier ones. At this finite accuracy the
answer has a concrete arithmetic realization: bounded signed currents, a specified causal lead, a shared payload, and a rigorous reconstruction
error. The unsupported step is now visibly statistical. Successful
reconstruction of every reported block does not establish the frequency
with which the actual current supplies those blocks.
