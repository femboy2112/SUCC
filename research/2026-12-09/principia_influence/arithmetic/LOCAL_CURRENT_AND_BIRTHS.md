# Local current at its actual scale, and the first source carry after a prime birth

**Scope.** The selected signed current and base-16 normality of pi remain **OPEN**.
This note strengthens the quantitative *first-moment* part of the local current
reduction, and identifies an explicit source-selected birth-to-carry law. It
does not extend the second-moment/noise calibration to the stronger range.

**Pins.** Parent #780, `fdc7f652c4d60dbba12591d37e44595e3620fa6d`;
read-only #781, `d55ed578dfea5820499436348259ca5a3a7af750`,
`research/2026-12-09/principia_talismanis/TRANSDUCER.md`, TA-04--06.
The older carry bookkeeping is already present in
`research/2026-12-06/interferentia_mantissa_cocycle/KNOWLEDGE_VOLUME.md`;
it is not claimed as new. The new points here are the short-window estimate,
its optimized current error and stride range, and the explicit first-carry
times for the original four-pole source.

## IC-01. A finite short-window certificate

Write `e(x)=exp(2*pi*i*x)`, `b=16`, and

\[
 f(j)=e\!\left(\frac{c_3b^{-Jj}}{q_3}
                  +\frac{c_5b^{-Jj}}{q_5}\right),
 \qquad q_p=p^{a_p},\quad p\nmid c_p.
\]

Here `a_3,a_5>=1`, `J>=1` and the charges are integers; the charges are units
at their indicated primes. Inverses are modular. An arbitrary clock offset
is absorbed into the unit charges. Let `I` be an interval of `H>=1`
consecutive integer `j`, let `L=3^ell` for an integer `ell>=0`, and let
`K>=2` be an integer. A derivative conductor equal to one denotes a constant
port. Set `w_p=1+v_p(J)` and suppose

\[
                  q_5>5^{2w_5}(K-1).                 \tag{IC-survival}
\]

For every positive `r<K`, the `rL` derivative on the **j clock** has exact
reduced conductors

\[
 q'_{p,r}=p^{\max(0,a_p-w_p-v_p(rL))}.
\]

The 5-port still varies on the same stride `J`, since IC-survival implies
`a_5-w_5-v_5(r)>w_5`. The derivative's complete mean is therefore zero.
Define

\[
 Q_* = \max\!\left(1,\frac{q_3}{3^{w_3}L}\right)
                         \frac{q_5}{5^{w_5}}.
\]

Then, for an absolute constant `C`, independent of charges and offsets,

\[
 \left|\sum_{j\in I}f(j)\right|^2
 \le [H+(K-1)L]
       \left[\frac HK+C\sqrt{Q_*}\log(2q_3q_5)\right].       \tag{IC-finite}
\]

Take the minimum with `H^2`. An explicit conservative replacement
`C log(2q_3q_5) -> 4(2+log(q_3q_5))` is valid by the completion estimate
below. This is a finite certificate with a checkable survival condition, not
an assertion that its bound is numerically nontrivial on every small shell.

### Proof

For one port `q=p^a`, an orbit with stride `J` has period
`T=p^max(0,a-w)`. If `a>w`, the orbit is the full coset of
`1+p^w Z/p^a Z`, so its complete character sum is zero. Its normalized cyclic
autocorrelation is zero unless `p^max(0,a-2w)` divides the lag, and has modulus
one on that subgroup. Fourier transforming that autocorrelation gives

\[
 \max_k |\widehat f_{\rm unnormalized}(k)|
       \le T/p^{\max(0,a-2w)/2}\le\sqrt q.
\]

For a constant port, period one and transform modulus one are sufficient.
The 3- and 5-periods are coprime, so the complete product DFT factorizes.
If at least one port varies, its zero Fourier mode is zero. Remove complete
periods from any interval, apply Fourier inversion to the remainder, and
bound the nonzero geometric sums by the harmonic sum. This gives

\[
 \left|\sum_{j\in I'} f(j)\right|
       \le 4\sqrt{q_3q_5}\,[2+\log(q_3q_5)] .
\]

The same estimate for a derivative uses `q'_{3,r}q'_{5,r}<=Q_*` and may
retain the larger logarithm in IC-finite. LTE gives the displayed exact
conductors and IC-survival excludes the constant-product exception.

Extend `f 1_I` by zero. Average its `K` translates by `0,L,...,(K-1)L`.
Their union has at most `M=H+(K-1)L` sites. Cauchy--Schwarz and expansion give

\[
 |S|^2\le\frac{M}{K^2}
 \left[K H+2\sum_{r=1}^{K-1}(K-r)
                  \left|\sum_j f(j+rL)\overline{f(j)}\right|\right].
\]

Each correlation has an interval of valid starts. Its coefficient mass is
`2 sum_{r=1}^{K-1}(K-r)/K^2<1`. Substitute the completion bound. This proof
does not wrap an incomplete interval around a modular period.

**Status:** PROVED PAPER, conditional only on the explicitly stated finite
input hypotheses. The supporting script checks the conductor and
autocorrelation identities exactly; it does not turn numerical sums into
universal proof certificates.

## IC-02. Improvement for the authentic two-port first moment

Fix nonzero harmonic `h`. In the authentic terminal chart `N=2B+1`, the
inherited source theorem gives the reduced 3- and 5-conductors
`c_h B <= q_p <= C_h B`. Fix `0<=delta<1/3` and `1<=J<=B^delta`.
Let `L` be the largest 3-power no greater than

\[
                         (B\log(2B))^{2/3}.
\]

For `H>=L`, choose `K=floor(H/L)+1`. If IC-survival holds, then `M<=2H`,
`H/K<=L`, and

\[
 \left|\frac1H\sum_{j=0}^{H-1}A_h(t+Jj)\right|
 \ll_h B^{1/3}H^{-1/2}[\log(2B)]^{1/3},                  \tag{IC-local}
\]

uniformly in the original offset `t` and in the authentic charges. For the
optimized `H` in IC-03, IC-survival holds for all sufficiently large `B`,
with the onset depending on `h,delta`. No explicit onset is claimed.

This is stronger than applying the global estimate
`B^(5/6) log B` to every shorter interval. At length `H=B` it recovers the
usual `B^(5/6)` scale, up to logarithms. For the first moment it becomes
nontrivial once `H` exceeds roughly `B^(2/3)`, rather than `B^(5/6)`.

For **any** fixed complementary weights `F(t)` with `|F(t)|<=1`, define

\[
 C(d)=\frac1B\sum_{t=1}^B A_h(t+d)F(t).
\]

Triangle inequality over `t` gives the same right side in IC-local as a
bound for `|H^-1 sum_{j<H} C(jJ)|`. Holding `F` fixed is essential; allowing
a new complement after each relative rotation invalidates this inference.

## IC-03. A better paid current reduction

For the **literal** complementary word
`F(t)=e(h w^({3,5})/16^t)`, retain the TA-06 current

\[
 I_h(d)=\frac1B\sum_{t=1}^{B-d}
                A_h(t+d)\,[F(t+d)-F(t)].
\]

Its exact boundary identity is

\[
\begin{split}
 C(0)-C(d)-I_h(d)
 ={}&\frac1B\sum_{t=1}^{d}A_h(t)F(t)\\
    &-\frac1B\sum_{t=B-d+1}^{B}A_h(t+d)F(t).
\end{split}                                                   \tag{IC-boundary}
\]

Thus, whenever `(H-1)J<B` and IC-survival holds,

\[
 W_B(h)=\frac1H\sum_{j=0}^{H-1}I_h(jJ)
 +O_h\!\left(
  B^{1/3}H^{-1/2}[\log(2B)]^{1/3}
  +\frac{JH}{B}+\frac{\log(2B)}B\right).                \tag{IC-current}
\]

The final term is the inherited authentic terminal-to-source transport;
the exact coefficient of the mean uniform boundary budget is at most
`J(H-1)/B`. No true source advance is identified with a rotation of just
the extracted ports.

Choose

\[
 H=\left\lfloor B^{8/9}J^{-2/3}[\log(2B)]^{2/9}\right\rfloor.
\]

For every fixed `delta<1/3`, uniformly `1<=J<=B^delta`, this eventually
satisfies `H/L -> infinity`, `(H-1)J=o(B)`, and IC-survival. Indeed

\[
 \frac{5^{2w_5}K}{q_5}
  \ll_h \frac{J^2H}{BL}
  \ll_h B^{-7/9}J^{4/3}[\log(2B)]^{-4/9}\longrightarrow0.
\]

Consequently

\[
 \boxed{\quad
 W_B(h)=\frac1H\sum_{j<H}I_h(jJ)
 +O_h\!\left(J^{1/3}B^{-1/9}[\log(2B)]^{2/9}
                    +\frac{\log(2B)}B\right).
 \quad}                                                    \tag{IC-optimized}
\]

This improves the **reference and chronology error** and extends the
admissible fixed-power stride range from `delta<1/6` to `delta<1/3`.
It does **not** bound the selected signed current on the right. It also
does **not** imply TA-LOCAL's second moment at these wider strides: that
calculation has reduced lag conductors which need not both be comparable
to `B`. A proof using IC-optimized must still exploit the authentic source
to cancel its current. `F=conj(A)` remains a decisive coherent-lock control:
the current then compensates for `C(0)=1`.

### IC-03b. Two cuts and an adaptive protected port extend the stride range

There is a second useful certificate. Keep the finite integer domains of
IC-01. Choose the protected prime `p_0` from `{3,5}` to minimize
`p^(w_p)`, with `w_p=1+v_p(J)`, and let `p_1` be the other prime. Since

\[
        3^{w_3}5^{w_5}=15\,3^{v_3(J)}5^{v_5(J)}\le15J,
        \qquad p_0^{w_0}\le\sqrt{15J},
\]

this chooses a port with a bounded loss from the compressed clock. Put

\[
 L=p_1^{\lceil a_1/2\rceil},\qquad K\ge2,\qquad
 M=H+2(K-1)L,
\]

and impose the finite condition

\[
                 q_0>p_0^{3w_0}(K-1)^2.                \tag{IC-two-survival}
\]

Two multiplicative differences with positive gaps `r_1 L,r_2 L`,
`1<=r_i<K`, kill the nuisance port exactly. The surviving driver conductor is

\[
 q'_0=p_0^{\max(0,a_0-2w_0-v_{p_0}(r_1)-v_{p_0}(r_2))}
       \ge\frac{q_0}{p_0^{2w_0}(K-1)^2}>p_0^{w_0}.
\]

It therefore varies on the **same compressed clock** and has zero complete
mean. The one-port DFT/completion argument from IC-01 bounds each surviving
incomplete square sum by `4 sqrt(q_0)[2+log(q_0)]`.

Apply the two-stage shift--Cauchy inequality to the zero-padded interval.
The probability that either chosen difference is zero is at most `2/K`,
and every such cube has at most `H` valid starts. Hence

\[
 \boxed{\quad
  \left|\sum_{j\in I}f(j)\right|^4
  \le M^3\left[\frac{2H}{K}
                       +4\sqrt{q_0}\,[2+\log(q_0)]\right].
 \quad}                                                    \tag{IC-two-finite}
\]

Here the inherited repeated shift--Cauchy lemma is used on the `j` clock.
Its padding gap `2(K-1)L` is at least each individual square edge. A square
with all four vertices in the supported interval cannot traverse that gap;
it lifts to an ordinary positive-gap square with an interval of valid
starts. No cyclic wrap or positivity of an individual off-diagonal square
is assumed.

For the authentic `q_p` comparable to `B`, `L` is comparable to `sqrt(B)`.
When `H>=2L`, choose `K=floor(H/(2L))+1`, giving `M<=2H`. Under
IC-two-survival,

\[
 \left|\frac1H\sum_{j<H}A_h(t+Jj)\right|
       \ll_h\left(\frac{\sqrt B\log(2B)}H\right)^{1/4}.
                                                               \tag{IC-two-local}
\]

As before, this is uniform in `t` and can be averaged against any fixed
complement of modulus at most one. For every fixed `0<=delta<1/2`, uniformly
`1<=J<=B^delta`, choose

\[
 H=\left\lfloor B^{9/10}J^{-4/5}[\log(2B)]^{1/5}\right\rfloor.
\]

Then `H/L -> infinity`, `JH=o(B)`, and IC-two-survival holds eventually,
because

\[
 \frac{p_0^{3w_0}(K-1)^2}{q_0}
   \ll_h\frac{J^{3/2}H^2}{B^2}
   \ll_h B^{-1/5}J^{-1/10}[\log(2B)]^{2/5}\longrightarrow0.
\]

The exact same boundary identity now gives the alternative reduction

\[
 \boxed{\quad
 W_B(h)=\frac1H\sum_{j<H}I_h(jJ)
  +O_h\!\left(B^{-1/10}J^{1/5}[\log(2B)]^{1/5}
                           +\frac{\log(2B)}B\right),
 \qquad J\le B^\delta,\ \delta<\tfrac12.
 \quad}                                                    \tag{IC-two-current}
\]

This extends the fixed-power stride range further, to `delta<1/2`. The
more general sufficient budget is `J log(2B)=o(sqrt(B))`, since the leading
error equals

\[
             \left(\frac{[J\log(2B)]^2}{B}\right)^{1/10}.
\]

Under that budget `H/L -> infinity` and the same survival ratio still
tends to zero; a fixed power separation from `B^(1/2)` is not required.
The
one-cut IC-optimized bound has a better power at `J=1`; their power-law
crossover is `J` of order `B^(1/12)` (with logarithmic and constant factors
retained in an actual choice). **They use different optimized values of
H and therefore different current windows.** Either valid finite
certificate can be chosen before the experiment; a minimum of their
optimized errors must not silently keep only one current window.

The third factor of `p_0^w_0` in IC-two-survival is essential. For example,
`q_0=3^5,J=1,K=4,r_1=r_2=3` satisfies the weaker
`q_0>3^(2w_0)(K-1)^2`, but the remaining conductor is `3`, which is constant
under multiplication by 16. Its complete mean has modulus one, not zero.
Adaptive driver selection is also substantive: large 3-valuation in `J`
can destroy a fixed ternary driver while leaving the 5-port usable.

This is still exclusively a **first-moment/reference** improvement. It
does not establish the selected current's cancellation or expand the
second-moment calibration to the new stride range.

## IC-04. The complement updates by the omitted ports' real carry

For a rational `x` with odd denominator, let `z_p(x)` be its canonical
p-primary representative in `[0,1)`. Thus if `x=a/q`, `q=p^e m`, `p` does
not divide `m`, then `z_p(x)=[a m^-1]_(p^e)/p^e`; it is zero for `e=0`.
For a fixed bank `P` define the rational lift

\[
 X_P(x)=x-\sum_{p\notin P}z_p(x).
\]

Its denominator is supported only on `P`. Its residue modulo `16^B` is
exactly the no-floor word `w^P` in CA-11. For the original recurrence
`R_n=16R_(n-1)+g(n)`, put

\[
 k_{p,n}=\left\lfloor16z_p(R_{n-1})+z_p(g(n))\right\rfloor.
\]

The pre-existing cross-primary carry identity specializes to

\[
 X_P(R_n)=16X_P(R_{n-1})+X_P(g(n))
                                  +\sum_{p\notin P}k_{p,n}.       \tag{IC-seam}
\]

This gives an exact cross-terminal compatibility condition for proposed
complement words, at any common binary precision. It must use the actual
omitted prime states. Merely declaring the source and bank does not predict
their carries. A source birth with zero incoming p-state has `k_{p,n}=0`
at that event; its phase can feed the integer carry in subsequent events.

### IC-04b. The literal last-t causal action inside the current

For an odd-denominator rational `x=a/q`, define the additive character

\[
 \chi_t(x)=e\!\left(\frac{[a q^{-1}]_{16^t}}{16^t}\right),\qquad t\ge1,
\]

where the inverse is modulo `16^t`. Put

\[
 u_j=X_P(g(j))+\sum_{p\notin P}k_{p,j}.
\]

The exact complement has the finite chronological factorization

\[
 \boxed{\quad F_{N,h}(t)=\chi_t(hX_P(R_N))
       =\prod_{s=0}^{t-1}\chi_{t-s}(h u_{N-s}),
       \qquad 1\le t\le N.\quad}                       \tag{IC-action}
\]

For the actual shell use `1<=t<=B` and `P={3,5}`. This is the same
`F(t)` occurring in IC-boundary and IC-current, with its original source
and its actual carries. It supplies a concrete chronological action for
that factor of the current, rather than an unspecified path weight.

**Proof.** Iterating IC-seam exactly `t` times gives

\[
 X_P(R_N)=16^tX_P(R_{N-t})+
                         \sum_{s=0}^{t-1}16^s u_{N-s}.
\]

The first term is zero modulo `16^t` in the ring of odd-denominator
rationals. The characters are additive and
`chi_t(16^s x)=chi_(t-s)(x)` for `s<t`. This proves IC-action without
a limit or approximation. It is an elementary corollary of the inherited
carry cocycle, now explicitly connected to the selected-current observable.

The formula also holds for any changed odd-denominator seed. The direct
old-state term vanishes at this binary precision, **but its information
remains in the subsequent actual carries**. Keeping those carries while
changing the seed is not a valid source replay. Thus IC-action is neither
a finite-memory closure nor a seed-independence theorem.

Nor is every source signal delayed until its first carry. For an omitted
prime `p>15`, the isolated negative birth term has
`X_P(-15/p)=-1`, although its incoming-state carry at that event is zero.
The direct source increment and the later carry increment are distinct
parts of the exact action. IC-05 below concerns the first canonical carry
only.

## IC-05. Explicit retarded carry emissions of the original source

Here retain **all** source details:

\[
 g(n)=15\left(\frac4{8n-7}-\frac2{8n-4}
                         -\frac1{8n-3}-\frac1{8n-2}\right),
 \qquad R_0=0.
\]

For a prime `p=1 mod 8`, `p>60`, let `n_0=(p+7)/8` and
`n_1=(p+1)/2`. Then:

1. The p-primary source state is exactly zero before `n_0`.
2. At `n_0`, the actual source injects `z_p(g(n_0))=60/p`.
3. There is no further p-primary source injection for `n_0<n<n_1`.
4. During that interval,

\[
 z_p(R_{n_0+s})=\frac{[60\,16^s]_p}{p},\qquad
 k_{p,n_0+s}=\left\lfloor\frac{16[60\,16^{s-1}]_p}{p}\right\rfloor
 \quad(s\ge1).
\]

The first nonzero real carry occurs at exactly

\[
 s_*(p)=\min\{s\ge1:60\,16^s\ge p\}.                    \tag{IC-delay}
\]

It occurs before `n_1`: `s_* <= (p-1)/8 < 3(p-1)/8=n_1-n_0`.
The elementary inequality `16^m>=1+15m` proves the first bound.

For a prime `p=5 mod 8`, `p>240`, the first event is instead
`n_0=(p+3)/8`, with charge `(p-15)/p`. There is again no additional
p-source before `n_1=(p+1)/2`, but already

\[
                       k_{p,n_0+1}=15.                    \tag{IC-fast}
\]

**Proof of source timing.** Combine the even lanes, whose only odd
denominator factors are `2n-1` and `4n-1`. Before `n_1`, the former is
less than `p`; the latter cannot equal `p` because `p=1 mod 4`. In the
odd lanes the only possible multiples below `4p` are `p` and `3p`;
`3p=3 or 7 mod 8` is in neither odd lane. Thus the stated first event is
the only p-injection before `n_1`. Its coefficient is respectively
`60/p` or `-15/p`. The zero seed and local recurrence give the formulas.
At `n_1` the combined even-lane p-charge is nonzero, so the asserted
source-free interval is maximal at this end. IC-fast is
`floor(16(p-15)/p)=15` for `p>240`.

Here "emission" means an integer carry in the explicitly fixed canonical
`[0,1)` p-primary phase chart. Its timing is chart dependent; it is not a
gauge-independent physical event or radiation. These are source-derived
causal carry times, with exact residues and signs. They are useful candidate
inputs for a current estimate. Their
existence alone gives no signed cancellation across distinct primes, and
no thermodynamic entropy, particle creation or physical energy is inferred.

## IC-06. An actual prebirth falsifier for shellwise locks

Let `s` be a rational changed seed with odd reduced denominator, and let
`p` divide that denominator. Before the authentic first p-forcing time,

\[
              z_p(R_n+16^n s)=z_p(16^n s)\ne0,
              \qquad z_p(R_n)=0.
\]

Multiplication by 16 is a unit on the nonzero p-primary group, so this is
exact. The same-envelope near-lock from CA-11 can retain terminal 3/5
charges and the terminal binary register while violating these prebirth
zero boundaries at omitted primes. This is an operational discriminator
along the source's causal path, beyond its terminal protected bank.

**Limit.** Every fixed rational seed has only finitely many denominator
primes. Its sufficiently large fresh-prime birth laws then agree with the
zero seed. Therefore an argument using only eventual fresh births would
still be seed-blind and cannot by itself establish normality. This note
does not claim to exclude every nonzero rational shift of pi. The exact
zero boundary and the cumulative carry alignment must both survive a
successful proof. Integer seed shifts give the identical real-circle
characters and are not hostile locks.

## Probe contract and next verdict-changing test

`probe.py` uses the standard library and exact fractions/integer arithmetic.
It checks one-port autocorrelation/zero-mean identities, short-window
derivative conductors and driver survival, actual source terminal transport,
IC-boundary as an identity of finite signed phase measures, IC-seam, the
source birth/delay laws and the prebirth failure of concrete same-envelope
aliases. Wrong LTE stride, wrong birth sign, erased source charge and dropped
boundary controls must fail. `receipt.json` records the executed finite scope.

The next arithmetic target is an upper bound for the **signed** average in
IC-optimized using the actual birth charges, the accumulated omitted-port
carries and the original zero boundary. A bound using only the count of
births, the timing laws, or absolute carry mass would still pass the wrong
kind of control. The first-moment improvement pays a smaller, explicit
reference error; it does not disguise the remaining selected arithmetic
estimate as solved.
