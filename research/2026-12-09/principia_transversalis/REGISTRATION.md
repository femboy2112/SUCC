# Complementary cross-spectrum: relative-registration census

## Scope and provenance

This packet extends the literal source definitions in SUCC #818,
`8ff7af641e65c45b4503fa99e7cefb8444503dc2`, specifically
`research/2026-12-09/principia_communionis/ECHO.md` (CM-05--07) and
`INFORMATION.md` (CM-10). It does not modify those archived claims.

The finite Fourier identities below are proved without an arithmetic
assumption. The polynomial arithmetic specialization depends on the stated
CM-TILT estimate, so it inherits any issue found in that estimate's audit.
The actual zero-seed exceptional-registration exclusion remains OPEN.

## RG-01. Exact relative-delay census (PROVED LOCAL)

Let A,F be complex tapes on the cyclic group Z/BZ, with
`B^-1 sum |F_t|^2 <= 1`. Use the normalized Fourier transform

\[
 \widehat A_k={1\over B}\sum_{t=0}^{B-1}A_t e(-kt/B),\qquad
 r_s={1\over B}\sum_t A_tF_{t+s},\qquad
 \Delta=\max_k|\widehat A_k|.
\]

Then

\[
 r_s=\sum_k\widehat A_{-k}\widehat F_k e(ks/B),
 \quad {1\over B}\sum_s|r_s|^2
 =\sum_k|\widehat A_{-k}|^2|\widehat F_k|^2\le\Delta^2.
\]

**Proof.** Substitute the two Fourier inversions into r, and average t.
Character orthogonality retains precisely the pairs of frequencies summing
to zero. Apply finite Parseval to the resulting s-series, then bound the
first factor by Delta squared and apply Parseval to F. The sign `-k` is
essential: this is the bilinear source interaction, not a silently changed
Hermitian pairing.

In particular, for any eta>0,

\[
 {\#\{s:|r_s|\ge\eta\}\over B}\le{\Delta^2\over\eta^2}.
\]

For the actual primary echo `A=A_(d,h)` in CM-TILT's declared aperture,
`Delta <= C B^(-1/6) log(2B)`. Therefore at most
`C eta^-2 B^(2/3) log^2(2B)` cyclic registrations can carry an amplitude of
at least eta, uniformly for every complementary tape of unit modulus.
This suppresses almost every relative registration; it does not control
the distinguished one `s=0`.

## RG-02. One census for the entire observer bank (PROVED LOCAL)

Let alpha index any finite or countable bank of pairs `(A_alpha,F_alpha)`.
Let nonnegative q_alpha have sum at most one and put

\[
 Q(s)=\sum_\alpha q_\alpha r_{\alpha,s}.
\]

If every primary satisfies `max |Ahat_alpha| <= Delta`, then

\[
 {1\over B}\sum_s|Q(s)|^2\le\Delta^2.
\]

Indeed Cauchy--Schwarz in the weights gives
`|Q(s)|^2 <= (sum q)(sum q |r_alpha,s|^2)`; average s and apply RG-01.
More generally the right side can be replaced by
`(sum q)(sum q Delta_alpha^2)`. No independence of observer lags, harmonics,
messages, or the common shift is assumed. There is no union-bound factor
equal to the number of channels.

For the signed Bernoulli Green bank, use the nonnegative weights
`omega_(rho,d) w_h`, where `sum_h w_h=1/6`. For a retained bank
`d<=D`, `0<|h|<=K`, define

\[
 G_s=\sum_{d\le D}\omega_{\rho,d}
       \sum_{0<|h|\le K}w_h\operatorname{Re}r_{s,d,h}.
\]

Then `||G||_(L2(s)) <= Delta/6`. If the omitted absolute weight is tau,
the full bank obeys

\[
 \|G^{\rm full}\|_{L^2(s)}\le\Delta/6+\tau.
\]

In CM-06's geometric schedule,
`tau=O(K^-1+exp(-D/H))`; retain `KD<=B^(1-epsilon)` to invoke the
primary aperture. The shrinking exceptional-registration density remains
valid after paying these tails. A common cyclic shift is used for every
retained channel, so this statement addresses collective coherence.

**Boundary.** The averaged object is a deliberately re-registered bank.
Only `s=0` is the original selected arithmetic vertex. For shifted tapes,
the zero-seed source transport and communication-band normality criterion
cannot be silently reused as if the source had stayed fixed.

## RG-03. What a registration law would have to provide (PROVED LOCAL)

For any probability p on Z/BZ, possibly chosen after inspecting the tapes,

\[
 \sum_s p_s |Q(s)|^2\le B\|p\|_\infty\Delta^2.
\]

This follows simply by replacing p_s by its maximum in RG-02. It needs no
independence assumption. Under CM-TILT, a sufficient min-entropy condition
for a truncated bank is

\[
 -\log\|p\|_\infty-\tfrac23\log B-2\log\log(2B)\longrightarrow+\infty.
\]

For a full bank, the stronger pointwise bound on the omitted component
gives
`||G_full||_(L2(p)) <= sqrt(B ||p||_infinity) Delta/6 + tau`.
Thus only the census-controlled component receives the pmax amplification;
the absolute tail weight is uniformly bounded at every registration.

There is also a Shannon-entropy version. Suppose `|Q|<=1` and let u be
uniform on Z/BZ. For `E_eta={s:|Q(s)|>=eta}` and `f=u(E_eta)>0`, binary
coarse-graining of relative entropy gives

\[
 p(E_\eta)\le{D(p\Vert u)+\log2\over\log(1/f)}.
\]

To see this directly, write v=p(E_eta); the binary relative entropy is
`v log(v/f)+(1-v)log((1-v)/(1-f))`, at least
`v log(1/f)-h2(v)`, and `h2(v)<=log2`. The case f=0 is immediate.
If `D(p||u)=log B-H(p)=o(log B)` and the census has
`f=O_eta(B^-1/3 log^2 B)`, every fixed threshold is crossed with probability
tending to zero. Since Q is bounded, `sum p|Q|^2 -> 0`.

These are conditional channel criteria, not a distributional statement
about pi. The authentic source selects `p=delta_0`, for which min-entropy
is zero and `D(p||u)=log B`; neither hypothesis has been supplied.

## RG-04. Perfectly diffuse marginals can retain one perfect trap (PROVED LOCAL)

For every even B, take the periodic chirp

\[
 A_t=e(t^2/(2B)),\qquad F_t=\overline{A_t}.
\]

It is B-periodic because replacing t by t+B changes the exponent by the
integer `t+B/2`. For every s modulo B,

\[
 r_s=e(-s^2/(2B)){1\over B}\sum_t e(-st/B)
     =\begin{cases}1&s=0,\\0&s\ne0.\end{cases}
\]

The autocorrelation identity and Fourier inversion give
`|Ahat_k|^2=|Fhat_k|^2=1/B` for every k. Hence RG-01 is sharp:
its mean square is `1/B`, yet the selected amplitude is one. Rotating F
by a nonzero shift changes the selected amplitude to zero while preserving
every Fourier magnitude and every marginal cyclic autocorrelation exactly.

This refutes a source-blind inference from diffuse marginal temporal
spectra to selected cross-spectrum decay. It is not a counterexample to
pi normality or to a theorem imposing additional authenticated-source
conditions. The literal matched-primary lock below is a second, arithmetic
control for the same missing distinction.

## RG-05. Delays must be transported, not treated as randomization (PROVED LOCAL)

A common cyclic clock shift sends `(A_t,F_t)` to `(A_(t+a),F_(t+a))`
and preserves `r_0` exactly by changing the summation variable. An
independent shift of F generally changes it. In a timestamped observer
relay, aligning the two reports back to the same source vertex implements
the first operation. Intentionally pairing distinct source indices
implements the second. The latter can be a useful probe, but it changes
the mathematical observable.

Consequently a large observer fleet does not obtain RG-01's averaging
for free. The next arithmetic lemma must constrain the authentic selected
registration, or establish a correctly transported identity that expresses
its value in terms of a controlled registration average with an error
tending to zero.

## RG-06. Exact literal carry recurrence (PROVED LOCAL)

Write the fixed terminal complement as `w=sum d_t 16^(t-1)` and
`F_t=[w]_(16^t)/16^t`. With `P_0=c/Q`, `F_0=0`, choose the primary
inverse-branch digit `a_t` by

\[
 P_t=(P_{t-1}+a_t)/16,\qquad
 F_t=(F_{t-1}+d_t)/16,\qquad a_t,d_t\in\{0,\ldots,15\}.
\]

Let `C_t=floor(P_t+F_t)` and `Z_t={P_t+F_t}`. Then

\[
 Z_t={Z_{t-1}+a_t+d_t+C_{t-1}-16C_t\over16},
 \quad a_t+d_t+C_{t-1}-16C_t\in\{0,\ldots,15\}.
\]

This follows by adding the first two identities and using
`P_(t-1)+F_(t-1)=Z_(t-1)+C_(t-1)`. It preserves the binary carry and
the literal digit input. The recurrence has only one carry bit but receives
an arbitrary-length digit word; small carry state alone is not a bound on
the information or spectrum of the selected complementary input.

## Executed finite probe and verdict

`PROBE_PLAN.md` froze B=128,256 as training shells and B=512,1024,2048 as
untouched evaluation shells before execution. Controls were the authentic
zero-seed source, the matched-primary moving dyadic-seed lock, and a
declared SHA-256 synthetic digit word. No model or threshold was selected
after looking at the evaluation values.

The script checks 4097 literal source steps, 65 direct Fraction source
comparisons, 11904 each primary/complement/carry recurrence identities,
3968 each authentic/lock CRT identities, 22350464 exact integer B2 grid
pair evaluations, 15984 independent sorted-pair queries (26 census mean
identities), 112 exact constant/uniform-grid registrations, ten exact
closed-form lock enclosures, and 23778 exact digit prediction counts.
It also records 210 explicitly floating FFT/direct/Parseval/rotation
checks. No full repository test suite or remote CI was run by this probe.

For the census, P and F are separately rounded down to the `2^48` grid.
Every signed Bernoulli mean is enclosed by the displayed exact rational
grid value plus/minus `2/2^48 < 7.11e-15`: B2 is 1-Lipschitz on the
circle, and the two rounded phases contribute at most `2/2^48`. The
threshold `1/48` is tested by exact integer interval comparisons, retaining
an ambiguity count. The raw numerator vectors are preserved in
`registration_raw.json.gz`.

For the locked tape, `Z_t=c/(Q16^t)`. For ell=1 or 15 every phase stays
below one, so the selected exact value independently equals

\[
 {1\over6}-{a(1-16^{-B})\over15B}
       +{a^2(1-256^{-B})\over255B},\qquad a=\ell c/Q.
\]

The run checks each grid enclosure against this formula.

| Holdout B | Actual d=1 echo signed B2 | Matched lock | Lock re-registered by floor(B/3) | Actual registrations >=1/48 in absolute value | Lock registrations >=1/48 |
|---:|---:|---:|---:|---:|---:|
|512|0.002499204908|0.166149495078|0.000451366956|0/512|3/512|
|1024|0.003119866323|0.166399815936|-0.002355517473|0/1024|1/1024|
|2048|0.000461296929|0.166528332725|0.002185718612|0/2048|1/2048|

Here `ell=15=16^1-1`; the entries are signed one-echo Green interactions,
not nonnegative full communication-band energies. Every table interval
had zero threshold ambiguity. The rotated tape is an intervention control,
not the authenticated trajectory.

At B=2048, the ell=1 complementary phasor's best 16 temporal Fourier
modes contain about .0483 of its squared norm for the actual tape, .0447
for the lock, and .0457 for the synthetic tape. These are floating
diagnostics; they do not establish an asymptotic bandwidth law. They show
that the proposed fixed small Fourier dictionary did not approximate the
actual complement in these holdouts, and broad spectra did not distinguish
the locked interaction.

The frozen previous-digit and `(previous digit,t mod4,birth flag)` majority
predictors had approximately 93--95 percent holdout digit error. The richer
actual-tape model had 78/127 and 158/255 errors on its training shells,
but 477/511, 967/1023, and 1912/2047 errors on the holdouts. The lock and
synthetic control showed the same collapse. These exact counts refute
neither every finite-state predictor nor the conditional CM-10 theorem;
they reject these two concrete candidate decoders as an observed route to
vanishing error.

**Verdict.** The probes support the distinction between marginal complexity
and selected alignment. RG-01--05 rigorously sharpen it: a strong trapped
mode occupies a sparse set of relative registrations, yet its distinguished
registration can remain maximal even when every marginal spectrum is
perfectly flat. The arithmetic selector, not generic communication delay,
is the surviving obligation.

## Reproducibility

Run `python registration_probe.py --out /tmp/succ-transversalis-registration` from this directory with NumPy installed. The replay writes `receipt.json` and `census_raw.json.gz`; these are archived here as `registration_receipt.json` and `registration_raw.json.gz`. The raw archive's
SHA-256 is `cfe90e047513b60603a27ec3257bf0aab698b9359c60695831f8a9c0aebf4ed5`.
`registration_receipt.json` records Python/NumPy versions, exact counts, all diagnostic
rows, exact rational numerators/denominators for summaries, and both raw
and compressed checksums. An additional validation pass added independent
sorted-pair sums, constant/uniform-grid fixtures, and closed-form lock
checks without changing the predeclared hypotheses or raw census data.
