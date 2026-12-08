# What the BBP talisman tells an embedded observer

At a known starting clock, the observer takes a bearing and tries to identify which local offset produced it. This experiment gives the proposed dual knowledge volume a specific unit and a fixed budget. Some of that budget resolves the offset. The rest appears as a measurable departure of the bearing distribution from uniformity. The genuine arithmetic determines the split.

## A local experiment with a known search rule

Fix positive integers $B,L$, radix $b=16$, and the unwrapped rational source

$$
U_0=0,\qquad U_n=bU_{n-1}+r(n),\qquad
r(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2}.
$$

Write $Y_n=(U_{n+2}-U_n)/b$, with phases evaluated modulo one. Draw a shell clock $N$ uniformly from the integers in $[B,2B)$, an offset $J$ uniformly from $0,\ldots,L-1$, and a dither $V$ uniformly from $[0,1/b)$, independently. Return the bearing $Z=\{Y_{N+2J}-V\}$. At a fixed starting clock the offset reaches at most $2(L-1)$ ticks forward, plus the two ticks needed to read the return. A walk can collect those registers in chronological order and score its starting clock after the last reading. This experiment specifies who randomizes what. All the $U_n$ remain deterministic rational numbers.

Let $P$ be the induced law. The reference $Q=P_N\otimes\lambda$ samples a clock and a circle origin independently, where $\lambda$ is normalized Lebesgue measure. For each $n,z$, let $M_n(z)$ count the offsets whose phase belongs to the circle arc $[z,z+1/b)$. Endpoints have zero $\lambda$-measure. Conditional on $N=n,J=j$, the output density is $b$ on the arc of origins covering that phase and zero elsewhere. Thus

$$
g_n(z)=\frac{dP_{NZ}}{dQ}(n,z)=\frac{bM_n(z)}{L},\qquad
0\le g_n\le b,\qquad \int g_n\,d\lambda=1.
$$

The query is fixed before any responses arrive. A feasible finite computation only needs the rational zero-seeded recurrence and interval comparisons. The auxiliary randomness describes an experiment that can also be integrated exactly over every offset and origin.

## Four bits at every clock and scale

**Finite identity (Disclosed).** Use natural logarithms, so the digit budget is $\log16$ nats, or four bits. Define the output-law deficit

$$
D_{B,L}=D_{\rm KL}(P_{NZ}\Vert Q)
       =\mathbb E_N\int g_N\log g_N\,d\lambda,
$$

with $0\log0=0$. Each single-offset output has KL divergence $\log b$ from $\lambda$. Decompose the likelihood first at $(N,J)$, then at $N$ alone. The chain rule gives

$$
\boxed{\ I_P(J;Z\mid N)+D_{B,L}=\log b.\ }
$$

Equivalently, for a received bearing the posterior is uniform over the $M_n(z)$ compatible offsets, counting coincident phases with their full multiplicity. Hence $H_P(J\mid N,Z)=\mathbb E_P\log M_N(Z)$ and $D_{B,L}=\log b-\log L+\mathbb E_P\log M_N(Z)$. These finite formulas distinguish the output-law deficit $D_{B,L}$ from the observer's residual uncertainty $H_P(J\mid N,Z)$. Even at exact four-bit saturation the latter is $\log L-\log16$ when $L\ge16$. At $L<16$ the experiment has only $\log L$ nats' worth of offsets to distinguish. The budget applies separately to each experiment. Adding the budgets over overlapping clocks would count shared source information repeatedly.

**Relation to the existing gate (Disclosed).** Put $\Lambda(t)=b(1-b\lVert t\rVert_{\mathbb T})_+$. Integrating the overlap of two width $1/b$ arcs gives

$$
\mathscr C_{B,L}
=\mathbb E_N L^{-2}\!\sum_{i,j<L}\Lambda(Y_{N+2i}-Y_{N+2j})
=\mathbb E_Q[g_N^2],\qquad
\chi^2(P_{NZ}\Vert Q)=\mathscr C_{B,L}-1.
$$

Because $u\log u-u+1$ has second derivative $1/u\ge1/b$ on $(0,b]$, its tangent bound at one, extended to zero, gives the lower estimate below. Jensen's inequality applied to $\mathbb E_P\log g_N$ gives the upper estimate.

$$
\frac{\mathscr C_{B,L}-1}{2b}\ \le\ D_{B,L}\ \le\ \log\mathscr C_{B,L}.
$$

For a finite numerical bound, the lower constant can be sharpened to $c_b=(b\log b-b+1)/(b-1)^2$. Taylor's integral remainder gives $(u\log u-u+1)/(u-1)^2=\int_0^1(1-t)/(1+t(u-1))\,dt$. Its minimum on $[0,b]$ occurs at $b$, with endpoints interpreted by limits. Hence $D_{B,L}\ge c_b(\mathscr C_{B,L}-1)$.

At $B=32768,L=256$ the inherited source receipt encloses $\mathscr C$ between $1.058285168$ and $1.058285171$. The inequalities give **between 3.918 and 3.990 bits** of information about the local offset from the bearing and starting clock, averaged across this shell. For the lower bound, $(16/1.058285171)^{500}>2^{1959}$ by integer comparison. For the upper bound, $\log 2>2/3$ by strict Jensen applied to $1/x$ on $[1,2]$, so $c_{16}/\log2=(64-15/\log2)/225>83/450$, and $0.058285168\cdot83/450>0.010$. This is a consequence of one existing certified energy interval and the new channel inequality. [Exact source receipt](../interferentia_mixed_history/compact_receipt.json)

Using the inherited every-tick gate on this exact source, the following three statements are equivalent.

1. π is normal in base 16.
2. $\displaystyle \limsup_{L\to\infty}\limsup_{B\to\infty} D_{B,L}=0$.
3. $\displaystyle \liminf_{L\to\infty}\liminf_{B\to\infty} I_P(J;Z\mid N)=\log16$.

First let shells grow at each fixed local scale, then increase the scale. The equivalence uses the arithmetic-to-orbit argument and the vanishing raw/completed seam proved in [MH-06](../interferentia_mixed_history/COMPACT_LAG.md). Statement 3 makes a proof target operational. It asks for asymptotically four bits of offset discrimination under a specific channel on the literal source. An observer can implement the channel even if it has no evidence for that limit.

## What disappears when the clock is hidden

Let $R=f(N)$ be the clock label actually retained. The same chain rule and the fact that $R$ depends only on $N$ yield

$$
D_{B,L}
=D_{\rm KL}(P_{RZ}\Vert P_R\otimes\lambda)+I_P(N;Z\mid R),\qquad
I_P(J;Z\mid N)-I_P(J;Z\mid R)=I_P(J;N\mid Z,R).
$$

The first identity prices a deficit concealed by mixing clocks. The second prices the missing clock information in an attempt to decode the offset. For a constant $R$ even a perfectly uniform marginal bearing can conceal an average clock-conditioned deficit of four bits. To see this, take $L=1$, a shell evenly divided over the $b$ phases $a/b$, and one assigned phase per clock. Each clock covers one width $1/b$ arc and their mixture is uniform. A statistic that only inspects the marginal bearing returns zero deficit on this finite control.

For a subjective plane storing a statistic $S=S(N,Z)$, disintegrating the same likelihood gives a more general identity,

$$
D_{B,L}=D_{\rm KL}(P_S\Vert Q_S)
       +\mathbb E_{P_S}D_{\rm KL}(P_{NZ\mid S}\Vert Q_{NZ\mid S}).
$$

Successive refinements of a finite record move nonnegative increments from the residual to the visible term. This defines a dual filtration for a fixed experiment. Changing $B,L$, forgetting the previous record, or using a policy that changes the sampling law changes the experiment and calls for a fresh likelihood. A fully informed model could reproduce a positive source deficit exactly.

## Local reach, controls and the arithmetic obligation

The likelihood yields a lower bound on how often a defect is *within observational reach*. For an independent reference query $(n,z)\sim Q$, write $\delta=\mathscr C_{B,L}-1$. Since $g_n-1\in[-1,b-1]$ and $\mathbb E_Q(g_N-1)=0$, the squared positive part is bounded by $(b-1)(g_N-1)_+$, while the squared negative part is bounded by $(1-g_N)_+$. Their first moments agree. Consequently $\delta\le b\mathbb E_Q(1-g_N)_+$. For $\delta>0$, bounding $(1-g_N)_+\le1$ now gives

$$
Q\!\left(g_N(Z)<1-\frac{\delta}{2b}\right)\ge\frac{\delta}{2b}.
$$

Here $Z$ in the displayed probability is a uniform query coordinate under $Q$. An empty arc can be found by asking about that coordinate and replaying all local offsets. Under $P$ that same empty arc cannot emit a bearing. The bound concerns a fraction of clock-origin pairs. A guarantee conditional on *every* realized history would require a lower bound after conditioning on each admissible history of the walk.

Two endpoint controls are exact for the finite instrument. If all offsets give the same phase, then $D=\log16$, $I=0$, and $\mathscr C=16$. Sixteen offsets giving the sixteen points $a/16$ cover every queried origin once, so $D=0$, $I=\log16$, and $\mathscr C=1$. To check an arbitrary finite window, sort the rational endpoints of its covering arcs, count compatible offsets on each intervening interval, and integrate by interval length. Comparing the resulting second moment with the independent pairwise tent sum detects sign, width, normalization and wraparound errors. [MH-06](../interferentia_mixed_history/COMPACT_LAG.md) supplies a nonmonotone set of finite checks on the original source.

**Open arithmetic target.** For each fixed $\epsilon>0$, bound the fraction under $Q$ of genuine shell-clock/origin pairs with $g_N(z)>1+\epsilon$ so that its iterated upper limit is zero. This one-sided target is equivalent to the KL target. On the complement $(g_N-1)_+\le\epsilon$, and globally $(g_N-1)_+\le b-1$, with both signed parts of equal first moment. Conversely $\mathscr C-1\to0$ in the stated order controls these fractions by the second moment. One route would bound multiplicities in these translated arcs directly from the signed BBP registers. In the difference between the $i$th and $j$th local phases the underlying filter, before division by 16, is $A(X)=X^{2i}(X^2-1)(X^{2(j-i)}-1)$ for $i<j$. Its old-state coefficient $A(16)$ survives, coupled to the signed fresh forces. Eliminating this coefficient loses the completed return being tested. The exact decomposition and a pair of modified-force rivals with opposite normality verdicts show where any proposed bound must use the literal source. [Short-filter decomposition](../interferentia_mixed_history/FILTER_CONDUCTOR.md) · [Matched valuations and denominator control](../interferentia_mixed_history/RIVALS.md)

The finite likelihood, the knowledge ledger and the opportunity bound follow from the channel. The uniform-in-shell arithmetic estimate remains open.
