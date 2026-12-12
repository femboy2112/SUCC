# ST5–ST9 · Is the noise joint, or does it just look joint?

**Local proofs.** [ST1–4](FOLD.md) give a source, a rank comparator and a finite rational address. Here a single extra coincidence measurement turns the pure three-way sector of [#888](https://github.com/femboy2112/SUCC/pull/888) into the primitive Green test of [#892 IN-08](https://github.com/femboy2112/SUCC/pull/892). We distinguish three experiments throughout. One records the two-way margins. One samples a random clock and discards the clock. One preserves chronology.

## ST5 · A query that survives carry

Set $b=16$, $\alpha=\pi/16$, $a_n=\lfloor U_n\rfloor$, $q_n=\{U_n\}$, $x_n=\{b^n\alpha\}$ for $n\ge1$. Use ST3 in reverse to answer two rank queries per argument $t\in[0,1)$,

$$
 D_n(t)=\sum_{j=0}^1 1_{(a_n+j+t)/b^n<\alpha}
       =\lfloor q_n+T_n\rfloor + H_{x_n}(t),\qquad H_x(t)=1_{t<x}.
$$

The bound $0<q_n+T_n<2$ gives the identity, including a carry through one. A rank beyond the unit interval returns zero. These are chosen inputs to the rank circuit. Passive averaging of disk clicks would not supply this access.

On each date draw fresh independent uniforms $t,r,u$ and independent fair sign $A$. Form

$$
 g=D_n(t)-D_n(r)-(r-t),\qquad O=2\,1_{u<(1+g)/2}-1,\qquad F=A O .
$$

Output $(t,F,A)$. The first two terms together are zero or have the sign of $r-t$ and magnitude one, so $|g|\le1$. The unknown integer part cancels. Conditional on $t$,

$$
 {\bf E}(O\mid t)=f_{x_n}(t)=H_{x_n}(t)-x_n+t-1/2=\{t-x_n\}-1/2 .
$$

The integral vanishes. These gates are rational comparisons and affine operations apart from the explicitly specified comparator. They also work with a generic phase $x$ and $H_x$ alone.

## ST6 · Identical pair laws, exact joint energy

The marginal of $O$ is fair. Relative to Lebesgue times two independent fair signs the joint density is

$$
                 1+FA f_x(t).
$$

Integrating away **any** one coordinate gives density one. Independent randomness across dates makes each pair of entire streams independent iid streams, even for the fixed phase sequence $x_n=0$ forever. The sign product recovers $O$ exactly. Multiplying the retained anchor by an independent fair sign erases the effect. This intervention distinguishes the wiring from genuine three-way independence.

Mix dates by any probability weights independent of their tapes, with phase law $\mu$. Put $\bar f=\int f_x\,d\mu(x)$, $e(t)=\exp(2\pi i t)$ and $\widehat\mu(h)=\int e(hx)d\mu(x)$. The mixed density has $FA\bar f$ in place of $FA f_x$. Integration by parts on the two intervals at $x$ gives $\int e(ht)f_x(t)dt=e(hx)/(2\pi i h)$ for $h\ne0$. Thus the Pearson divergence from the **product of the three margins** is exactly

$$
 \chi^2=\|\bar f\|_2^2
       =\sum_{h\ne0}\frac{|\widehat\mu(h)|^2}{4\pi^2h^2}
       =\tfrac12\langle\mu-dt,\widehat H^{-1}(\mu-dt)\rangle,
 \qquad \widehat H=-\tfrac12\partial_t^2
$$

on the circle with the zero mode removed, in quadratic-form sense. Equivalently the kernel is $B_2(\{x-y\})/2$, $B_2(t)=t^2-t+1/6$, by its Fourier series. For one clock the divergence is always $1/12$. The clock average must occur **inside** the squared norm.

With $Q_b f=f-b^{-1}\sum_{j=0}^{b-1}f(\cdot+j/b)$ one gets exactly

$$
 \|Q_b\bar f\|_2^2=\frac1{4\pi^2}\sum_{b\nmid h}\frac{|\widehat\mu(h)|^2}{h^2}.
$$

This is the primitive energy of IN-08 divided by $4\pi^2$ at its Abel clock. There is a physical readout in the stated model. Half the time run the original experiment. Otherwise replace $t$ in the query by a uniformly chosen translate $t+j/b$ modulo one, reverse $O$, and still report the original $t$. The resulting contrast is $Q_b\bar f/2$. This is a stochastic realization of a signed projection with the stated attenuation.

## ST7 · Which limit would prove normality?

Take $\mu_B$ uniform over the selected dates $B\le n<2B$ with multiplicity. The mixed three-report law tends to product in Pearson divergence iff $\pi$ is normal in base 16. The same equivalence holds using just the attenuated primitive report, or using total variation. Indeed, TV is half the $L^1$ norm of the contrast, uniformly bounded in magnitude by $1/2$. Vanishing of the primitive energies forces every fixed primitive Fourier mean to vanish. The identity $x_{n+1}=\{bx_n\}$ changes any mean on replacing $h$ by $bh$ by at most $2/B$, so all nonzero means vanish. The converse follows by summable domination. Shell and prefix vanishing are equivalent by differencing prefixes and by repeatedly halving a prefix with at most one endpoint error per halving, then discarding a small initial part. Weyl's criterion or approximation by trigonometric polynomials gives equidistribution, equivalent to the base-$b$ block frequencies by the radix cylinders. The shift by one hex place has no effect. No mixing assumption on a deterministic source was used.

## ST8 · The chronology distinguishes radix evolution from fresh Haar draws

At the same time, for **every** such radix orbit, set $Z_{n,h}=F_n A_n e(ht_n)$ for integer $h\ne0$. Then

$$
 {\bf E}Z_{n,h}=\frac{e(hx_n)}{2\pi i h},\qquad
 {\bf E}\big[Z_{n,bh}\overline{Z_{n+1,h}}\big]
 =\frac{1}{4\pi^2 b h^2}.
$$

Independence of the noise at distinct dates factors the expectation. The orientation of the frequencies cancels the actual radix phase. Both the prefix and shell averages of the latter product converge almost surely to the displayed constant. Split into even and odd starts and use the strong law for independent bounded centered variables on each subsequence. Equivalently, the fourth moment of each centered sum is $O(N^2)$ by expanding and removing singletons, which suffices by Markov and Borel–Cantelli. A fresh independent Haar phase on every date instead gives zero. The test works simultaneously for all fixed integer $h$ by countability. It distinguishes a normal deterministic source from independent phase refresh even if the one-clock product limit holds. It detects shift coherence. For constant phases the triples themselves can be iid across dates with dependent coordinates. For the irrational selected orbit the date-specific densities differ. A positive score does not identify $\pi$.

## ST9 · Compiling away the completed comparator

Drive the same gates with $H_{q_n}$ in place of $D_n$, on the **same** tape. This version uses only the finite BBP prefix. The difference $D_n(t)-H_{q_n}(t)$ is the indicator of the circular arc from $q_n$ of length $T_n$, including the portion after the wrap. Therefore the two thresholds for $u$ differ by $1/2$ precisely when exactly one of $t,r$ lands in this arc. The mismatch probability of the entire report is **exactly** $T_n(1-T_n)$. It is unchanged by the coupled shift and sign used for the primitive variant. For comparison the minimal mismatch after integrating out $r,u$ is also $T_n(1-T_n)$, since the total variation is $\tfrac12\int|1_{\rm arc}-T_n|$. Thus this simple causal coupling is optimal at each date for the original three reports. For the attenuated primitive output, hiding the random branch and translate makes the optimal mismatch smaller. It is $\frac14\|Q_b1_{\rm arc}\|_1=T_n(1-1/b)/2$, since $T_n<1/b$ makes the translated arcs disjoint. Our common-tape upper bound still applies.

From $R_j=6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)]$, $s=8j-7$, one has $T_n\le(8n+1)^{-2}$ by geometric summation. As in the [frontier contract](../../../docs/PI_FRONTIER_CONTRACT.md), summing by an integral gives

$$
 \Pr(\text{any mismatch over all }n\ge1)
 \le {\bf E}\#\{\text{mismatches}\}
 \le 1/81+1/72=17/648 .
$$

One trial per date suffices. With probability at least $631/648$ the two infinite report streams coincide everywhere. Almost surely they differ at only finitely many dates, even with $O(n^\delta)$ trials per date for any fixed $\delta<1$. This transports ST8 and [the shrinking-bin estimator](MICROSCOPE.md) to the raw rational program. The strong agreement concerns these randomized reports. Exact digits near a boundary can still differ.

**Failure modes and next test.** With a synthetic $q=15/16$ and $T=1/8$ a one-cell comparator saturates at one and misses the wrapped part. With a constant source all pairs pass and the mixed divergence stays $1/12$. With independent random phases the lag test fails. None bounds the mixed selected means. The next source-specific question is whether the conditional digit counts in [PIN](PIN.md) produce cancellation after the common phase is retained. [triad.py](triad.py) checks finite rational cells, including these mutations and a separate arctangent enclosure.
