# A forward-closed, summable square on the original Oily carrier

The tail $T_n=\int_0^1t^{8n}R(t)\,dt$ uses $R(t)=(4-2t^3-t^4-t^5)/(16-t^8)$. It has $R(0)=1/4$ and $R(t)\sim1-t$ as $t\uparrow1$. Write $u=t^8$. On the actual positive source $R(t)dt$, one unit of clock multiplies by $u$ and its complementary difference multiplies by $1-u$. Their products commute and sum at each fork to the original mass. This is the existing positive Pascal difference construction applied to the Green tail. [Original difference tape, ET-05](../../2026-12-07/interferentia_scalar_twin/DIFFERENTIAL_TAPE.md) · [Tail source, HG-05](../interferentia_harmonic_dual_seam/OILY_LAG.md)

## Which translate admits a finite sum?

For real $x,y$ let $Z_{x,y}=\int_0^1 u^x(1-u)^yR(t)dt$. A single cell is finite precisely for $x>-1/8$ and $y>-2$. The source density in the $u$ variable is $v(u)=R(u^{1/8})u^{-7/8}/8$. At zero it is asymptotic to $u^{-7/8}/32$. At one it is asymptotic to $(1-u)/64$. The two local integrability tests prove this boundary and apply to the absolute value for complex exponents with real parts $x,y$.

The *counting* measure on a future unit square has a stricter boundary. From any anchor $(a,b)$ its total mass is

$$
 \sum_{i,j\ge0} Z_{a+i,b+j}
 =\int_0^1 u^{a-1}(1-u)^{b-1}v(u)\,du
 <\infty\quad\Longleftrightarrow\quad a>7/8,\ b>-1 .
$$

Both geometric summations are justified by positivity. The earliest nonnegative integer anchor is consequently **$(1,0)$**. The ordinary sum on that forward quadrant equals $\int R(t)/(1-t^8)dt=\sum_{n\ge0}T_n$. A single time-successor shift removes the whole divergent edge while retaining the positive unit splitting $Z_{n,k}=Z_{n+1,k}+Z_{n,k+1}$ at every cell. It does not reset the BBP arithmetic recurrence.

Its total can also be evaluated. With $P(t)=4-2t^3-t^4-t^5$, partial fractions give $P/[(1-u)(16-u)]=(P/(1-u)-P/(16-u))/15$. The second integral is $T_0=\pi/16$. The first is the original unweighted forcing sum $C=\sum_{n\ge1}r(n)$ evaluated in HA-06. Thus

$$
 \sum_{n\ge1,k\ge0}Z_{n,k}
 =\frac{C-\pi/16}{15}
 =\frac{(3+5\sqrt2)\pi}{240}
   +\frac{\log 2+\sqrt2\log(1+\sqrt2)}{24}.
$$

The earlier Green balance $16T_n-T_{n+1}=r(n+1)$ independently gives the first equality by telescoping. [Four-lane constant, HA-06](../../2026-12-06/interferentia_harmonica/ARITHMETIC.md) · [Green balance, HG-01](../interferentia_harmonic_dual_seam/HARMONIC_GREEN.md)

At the origin the unweighted square through depth $N$ in both axes has mass asymptotic to $\Gamma(1/8)N^{7/8}/28$. Indeed $Z_{0,k}\sim\Gamma(1/8)k^{-1/8}/32$ by the beta integral against the endpoint density at zero. On any fixed complement of zero the factor $(1-u)^k$ decays geometrically. Comparison of the density with its leading equivalent near zero proves the asymptotic. Summing the row and adding the bounded translated quadrant gives the claim. This quantifies a divergence against the unit path with $N$ edges. Multiplicity in the branching history is a distinct count: at depth $N$, $\sum_{k=0}^N{N\choose k}Z_{a+k,N-k}=T_a$ exactly.

**A faster converging corner.** Let $M_{a,b}$ be the total at any summable anchor, and retain $0\le i,j\le N$ beyond that anchor. The omitted mass integrates the density $u^{a-1}(1-u)^{b-1}v(u)$ against
$$
 (1-u)^{N+1}+u^{N+1}-[u(1-u)]^{N+1}.
$$
The first integral is asymptotic to $\Gamma(a-7/8)N^{-(a-7/8)}/32$, from the endpoint zero. The second is asymptotic to $\Gamma(b+1)N^{-(b+1)}/64$, from the endpoint one. Each follows by comparison of the source density with its endpoint equivalent and the beta integral. The overlap is bounded by $4^{-(N+1)}M_{a,b}$. Hence the first corner $(1,0)$ converges slowly, with error asymptotic to $\Gamma(1/8)N^{-1/8}/32$. Moving one further unit tick to $(2,0)$ gives error asymptotic to $1/(64N)$. The rectangle counts here include $N+1$ sites on each axis; the [finite receipt](quadrant_receipt.json) uses the stated original row and column indices. Its independent rational integral bounds the entire $(1,0)$ mass between $0.21264653858318$ and $0.21264653858320$. [Exact polynomial replay](quadrant_probe.py)

**Stride and interpolation.** Replacing both unit edges by a same-axis step $s$ gives total local multiplier $u^s+(1-u)^s$. For $0<u<1$ this is exactly one at $s=1$, strictly less for $s>1$, and strictly greater for $0<s<1$. At $u=1/2$ the factor is $2^{1-s}$. At an integer stride $d$ the omitted terms are exactly the mixed routes in $(u+(1-u))^d$. A new unit fork may instead use $u^s$ and its actual complement $1-u^s$. The continuous exponents interpolate a specific positive source. Their negative powers have unbounded multiplication norm on the full source support. A continuous interpolation of arithmetic event histories would require separate dynamics.

## A positive square that measures the selected digit orbit

Fix a nonnegative integer $a$, and draw $u$ according to $w_a(u)du=u^av(u)du/T_a$. At depth $N$ draw two clocks $K,L$ conditionally independently with distribution $b_{N,k}(u)={N\choose k}u^k(1-u)^{N-k}$. Use the same $u$ in both paths. The relative origin $k=0$ marks the genuine physical clock $a$. In particular at $a=1$ the state $U_1$ comes from the original $U_0=0$.

Use the raw phases $p_n=\{U_n\}$ and completed phases $z_n=\{16^n\pi/16\}$ as in HG-02. Their distance is at most $T_n=O((n+1)^{-2})$. For either phase tape $c_n$, the conditional local observer is $\rho_{N,u}=\sum_k b_{N,k}(u)\delta_{c_{a+k}}$. With Haar $m$ and the periodic Bernoulli kernel $B_2(\{d\})=\{d\}^2-\{d\}+1/6$, define

$$
 V_{N,a}=\int J(\rho_{N,u}-m)w_a(u)du
 =\frac1{T_a}\sum_{k,l=0}^N {N\choose k}{N\choose l}
 Z_{a+k+l,2N-k-l}\,B_2(\{c_{a+k}-c_{a+l}\}).
$$

This quantity is nonnegative and at most $1/6$ by the inverse-rotor kernel. Both members of each pair retain their actual source indices. The weights sum to one. For every $A>0$ the terms at $|k-l|>A\sqrt N$ contribute in absolute value at most $1/(12A^2)$, since $E[(K-L)^2\mid u]=2Nu(1-u)\le N/2$ and $|B_2|\le1/6$. Thus one may restrict to separations $\sqrt N\,A_N$ with any $A_N\to\infty$. This reduction uses a changed, normalized positive observable. [Green identity, OP-05](../principia_operatoris/OBSERVER_ALGEBRA.md)

**Theorem.** For each fixed nonnegative integer $a$, base-16 normality of $\pi$ is equivalent to $V_{2^j,a}\to0$. The same equivalence holds for either of the two tapes.

**Proof.** First take the completed orbit. At each fixed $0<u<1$, the binomial weights are unimodal and their maximum goes to zero. Translating their index by one changes the law in total variation by at most that maximum, by telescoping the increasing and decreasing portions. Therefore the discrepancy between $\rho_{N,u}$ and its pushforward under multiplication by 16 goes to zero in total variation. Integration in $u$ is justified by bounded convergence. Any subsequential limit of the *law of* $\rho_{N,u}$, on the compact space of circle probabilities, is supported on invariant laws. For the maximum bound, Fourier inversion and $|1-u+ue^{it}|^N\le\exp[-2Nu(1-u)\sin^2(t/2)]$ give $C/\sqrt{Nu(1-u)}$.

The mean angular law has weights $p_{N,k}=\int b_{N,k}w_a$. These are within $o(1)$ in total variation of $q_{N,k}=\int_{k/(N+1)}^{(k+1)/(N+1)} w_a(v)dv$. To see this, both maps from a density to its output weights contract the $L^1$ norm. Approximate $w_a$ in $L^1$ by a continuous function $f$. For such $f$, $(N+1)\int b_{N,k}(v)f(v)dv$ is its expectation at a beta variable with parameters $(k+1,N-k+1)$, mean within $2/(N+1)$ of $k/(N+1)$ and variance at most $1/[4(N+3)]$. Uniform continuity proves the assertion simultaneously in $k$. This argument covers the genuine integrable singularity at $u=0$.

Under normality the orbit is uniformly distributed. Differences of two prefix sums give uniformity on every fixed proportional interior interval. Approximating the density in $L^1$ by step functions yields a Haar mean angular limit. Haar is extreme among radix-invariant probabilities, since it is ergodic (equivalently use Fourier coefficients of invariant functions). Hence any limit law of the conditional rows is concentrated on Haar. The functional $\rho\mapsto J(\rho-m)$ is bounded and continuous by its continuous kernel, so $V_{N,a}\to0$.

Conversely, if $V_{N,a}\to0$ on dyadic $N$, convexity gives Haar for each limiting mean angular law, since $J=0$ determines Haar by Fourier uniqueness. On every compact interior parameter interval $[d,e]\subset(0,1)$ the density $w_a$ is bounded below by a positive constant. Thus any limit of the ordinary empirical probability over $dN\le k\le eN$ is absolutely continuous with respect to Haar, by domination using $q_{N,k}$ and the total-variation comparison. Telescoping the two endpoints of that ordinary interval gives radix invariance. Its density therefore has coefficients $\widehat f(h)=\widehat f(16^jh)$ and is constant by Riemann–Lebesgue. To recover any prefix of length $M$, choose dyadic $2M\le N<4M$, extract a limit of $M/N$, and discard a prefix of relative length $O(d)$ before applying the interval result. Moving an endpoint by $o(N)$ changes bounded sums by $o(N)$. Send $d$ to zero. A fixed shift by $a$ is immaterial to prefix limits.

Finally, for each $u>0$ the binomial clock $a+K$ tends to infinity in probability. The circular raw/completed displacement there tends to zero in mean. The 1-Lipschitz periodic kernel bounds the difference of the two pair energies by twice the mean displacement, and dominated convergence in $u$ completes the proof. The same argument applies to every altered seed with the shared forcing and its own completed orbit.

## What removing the first edge actually saves

Let $H_{N,a}=P(K=L)$. At the origin $H_{N,0}=\Theta(N^{-1/8})$. At the first summable translate $H_{N,1}=\Theta(N^{-1/2})$. For the upper bounds use $\sum_k b_{N,k}^2\le\max_k b_{N,k}\le\min(1,C/\sqrt{Nu(1-u)})$. The origin bound follows by splitting at $u=1/N$ and using $w_0(u)\asymp u^{-7/8}$ near zero. With the anchored density $w_1$, $w_1(u)/\sqrt{u(1-u)}$ is integrable on the whole interval. For the lower bounds, on $u\le1/(4N)$, $P(K=0)\ge3/4$, giving the first order. For any $u$, at least $3/4$ of the binomial mass lies within $\sqrt N$ of its mean by Chebyshev. Cauchy–Schwarz on those $O(\sqrt N)$ integers gives the second lower bound. These are exact orders of the *equal-clock weight*. Off-diagonal signs determine the full energy.

There is even a seed-independent startup cost on the unshifted square. The unit point amplitudes have norm $1/\sqrt6$. If $P(K=0)\ge3/4$, their weighted vector mean has norm at least $1/(2\sqrt6)$ by the reverse triangle inequality. Since $w_0(u)\sim u^{-7/8}/(32T_0)$,
$$
 \liminf N^{1/8}V_{N,0}\ge4^{-1/8}/(96T_0).
$$
At the altered seed $-\pi/16$ the completed orbit is identically zero, so $V_{N,a}=1/6$ for every depth and either anchor. The raw locked energies tend to the same value. The positive source, the unit counting normalization, and the Pascal diagrams all agree for the genuine and locked seeds.

**Arithmetic obligation.** The first summable square removes the slow diagonal cost while preserving equivalence to the selected normality question. Its equal-clock term is $D_{N,1}/6\to0$. The remaining theorem is an $o(1)$ upper bound on its actual weighted, signed off-diagonal Bernoulli sum at dyadic depths. Distances beyond $\sqrt N A_N$ can already be charged as above. Nothing about finiteness of the unmarked square pays the signed sum. The dyadic Riemann/Bernoulli experiment in Operatoris III is a separate normality equivalent.

**Finite calibration.** The [probe](pascal_square.py) evaluates the original four-lane recurrence from zero, computes the two-conditionally-independent-clock weights using exact beta integrals, checks every marginal and second lag moment, and compares the locked tape. Truncating $1/(16-t^8)$ after $L$ terms deletes between zero and a fraction $16^{-L}$ of any integral with nonnegative remaining integrand, including the conditional squared norm, before expansion into signed pairs. The normalized energy is consequently bracketed by $(1-16^{-L})S$ and $S/(1-16^{-L})$ around the truncated readout $S$. Raw locked endpoints receive an additional Lipschitz transport budget. At depth 32 the selected anchored readout is between 0.033144367819 and 0.033144367820; the raw altered-seed value is between 0.166095175201 and 0.166095175203. These certify finite readouts only. [Exact intervals](pascal_square_receipt.json)
