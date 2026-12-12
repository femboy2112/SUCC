# Two CUCC experiments that give different answers

**CC1–CC4 · proof draft.** Use the marked joint report and cycle-space convention of [#887 CNJ-01–04](https://github.com/femboy2112/SUCC/blob/80c48200e527b3712a2237423114d060bee626a1/research/2026-12-11/principia_coniunctionis/CORE.md), its [CNJ-05–09 arithmetic realization](https://github.com/femboy2112/SUCC/blob/80c48200e527b3712a2237423114d060bee626a1/research/2026-12-11/principia_coniunctionis/COLLATZ.md) and [#886's transport question](https://github.com/femboy2112/SUCC/blob/e7ad3c343663f4cfc2f9a7dbd9bf0dfb698b430d/research/2026-12-11/principia_connectivitatis/TRANSPORT.md). The source in CC1–2 is an actual terminal integer with a possible record past. The source in CC3–4 is a date along **one** actual simple positive path. The two choices give different transport costs. No gravitational calibration is inferred.

## CC1. Many relational modes, vanishing observed coupling

Put $M=\lfloor .00006\log_2 X\rfloor$, and let $\mathcal A$ be any nonempty set of terminal residues modulo $3^M$. For example choose exactly the cylinders allowing an inverse strict first crossing of gain $G$ by that odd depth in [AG3](GAINS.md). Take $w$ uniform among integers in the AG1 interval in a fixed component $\mathcal C$, with ternary mark in $\mathcal A$. Report its next $r\le .00002\log_2 X$ parity bits $s$ and its ternary mark $f$. These are the two labels of the CUCC edge, retaining $w$ as the source. Parity words permute the binary residue classes, and V1 at each combined class gives

$$
 p(s,f)=\frac{1+O_{\mathcal C}(L^{-1/80})}{2^r|\mathcal A|},
 \qquad L=\log_2 X.
$$

The error is relative and uniform. Indeed $\lambda_{\mathcal C}>0$ by O1, the progression count has exponentially small relative rounding error, and division by the sum preserves this bound. For sufficiently large $X$ the graph is complete bipartite. Write $D=2^r|\mathcal A|$ and $\Pi$ for orthogonal projection off both marginal spaces in counting norm. Then

$$
 \dim\ker B=(2^r-1)(|\mathcal A|-1),\qquad
 D\|\Pi p\|_2^2\ll_{\mathcal C} L^{-1/40},\qquad
 I(s;f)\ll_{\mathcal C} L^{-1/40}.
$$

The rank follows by deleting one redundant incidence equation. For the norm subtract the uniform table killed by $\Pi$ and use contractivity. For information in nats use $I(s;f)\le\mathrm{KL}(p\Vert 1/D)\le D\sum(p-1/D)^2$, by expanding the marginals and using $\ln t\le t-1$. The dimension can grow exponentially in the aperture while the actual marginal-null signal decays. A unitary on the Hilbert space of edge amplitudes alone does not change the support count. This estimate is for the actual probability table.

There is a direct extension for **real** record eligibility in AG6, for $G\to\infty$. At depth $M$ the homogeneous crossing event and true eligibility differ by $o(G^{-2})$ in each binary class, by the threshold sandwich and HR3. The actual joint table conditioned on eligibility is thus $o(1)$ in TV from the product of uniform future bits and the uniform distribution on the homogeneous marked union (use the whole first-crossing event, without AG3's optional path pruning). This is a TV assertion. Without a rate we do not transfer the information bound to an arbitrarily large alphabet by continuity. At any fixed ternary depth the limiting law is AG7, of dimension strictly below that of its support as the depth increases.

## CC2. Price the edge rotation in actual labels

Drop component conditioning and use any union $\mathcal A$ as above. Change bit $r-1$ only, keeping all earlier future bits and the full ternary mark. This is a shift by $2^{r-1}\bmod2^r$ since a fixed earlier parity prefix gives an odd numerator multiplier. The minimum possible absolute label displacement is
$$
 H_*=2^{r-1}3^M\qquad(r\ge1).
$$
Indeed the difference must be a multiple of $3^M$ with exact binary valuation $r-1$. At this spacing each progression with the pinned earlier bits and ternary mark alternates between the two reports. Pair neighboring labels from the left, leaving at most one unmatched per progression. This is optimal by the smaller-side bound. The unmatched fraction is $O(2^r3^M/(\eta X))$. Below $H_*$ no positive mass can be assigned, even by a coherent matrix with that support restriction. On the paired labels the swap is a self-adjoint unitary $U$, extending as identity on unmatched labels. With $Z$ the sign of the last observed bit, $UZU^*=-Z$ on the paired space, hence the normalized trace of $UZU^*Z$ is $-1+2p_{\rm unmatched}$. This orientation is a declared binary character. Neither component preservation nor a matching along a single orbit was used. For true eligibility the same spacing lower bound holds, and deleting mismatched members of homogeneous pairs by CC1 still leaves $1-o(1)$ coverage without component conditioning.


## CC3. A summable phase perturbation on one path

For distinct consecutive odd states of an accelerated orbit, in either orientation $\varepsilon=\pm1$, set $u_j=\log_2 x_j$, $\theta=\log_2 3$, and $z_j=e^{2\pi i u_j}$. Then

$$
 u_{j+1}-u_j=\varepsilon\theta+\text{integer}+d_j,\quad
 d_j=\varepsilon\log_2(1+1/(3v_j)),\qquad
 \sum_j|d_j|\le C_*:=605/(3\ln 2).
$$

Here $v_j=x_j$ in the forward orientation and $x_{j+1}$ in reverse. This strengthens CNJ-09's harmonic estimate by D4 on the same path. Indeed the finite segment can be run forward. Its intermediate even labels in different accelerated steps cannot coincide since stripping their powers of two recovers distinct odd destinations. Thus every shortened input in the segment is distinct. It follows for all nonzero integer $h$ on all such windows that

$$
 \left|\sum_{j<N}z_j^h\right|
 \le \frac{2+2\pi |h| C_*}{|1-e^{2\pi i h\theta}|}.
$$

Multiply the sum by $1-e^{2\pi i h\varepsilon\theta}$ and telescope, bounding each step error by $2\pi|h|\,|d_j|$. On an infinite simple path the demodulated phase $e^{-2\pi i j\varepsilon\theta}z_j$ has finite total variation and converges to a point of modulus one. In the forward case that point is $e^{2\pi i\log_2(x_0 e^{J(x_0)})}$ with the correction $J$ of X3. Its positive real lift has reciprocal power $-a/2$ exactly equal to the escape amplitude in X3. Thus a perfectly coherent demodulated signal and equidistributed raw angles can occur on the same path. This implication gives no example of a positive escaping orbit.

## CC4. How local can a selected rational rotation be?

In a window of $N$ odd states use two copies of its date set. A supported pair $(i,j)$ satisfies $|i-j|\le H$ and
$\|u_j-u_i-1/b\|_{\mathbb R/\mathbb Z}\le\epsilon$ for integer $b\ge2$. This parameter is unrelated to the spectral weight. Put
$$
 \Delta_b(H)=\min_{|q|\le H}\|q\theta-1/b\|.
$$
If $\epsilon<\Delta_b(H)$, then the maximum matching size is at most
$$
 \frac{2H C_*}{\Delta_b(H)-\epsilon}.
$$
Indeed each assigned source date must have at least $\Delta_b(H)-\epsilon$ total absolute phase correction within its radius-$H$ neighborhood. Each step is in at most $2H$ such neighborhoods. The same proof bounds the squared Hilbert–Schmidt mass of a supported contraction since each source column has squared norm at most one. Conversely if $\epsilon>\Delta_b(H)$, a fixed lag realizing the minimum with the appropriate orientation covers all but at most
$$
 H+H C_*/(\epsilon-\Delta_b(H))
$$
dates. A boundary costs at most $H$, and a failed pair consumes the stated margin along its fixed-lag interval. This is an actual injective partial shift. In particular for fixed $H$ and noncritical tolerance, asymptotic coverage on long simple windows is either zero or one.

The Diophantine estimate in O1 gives $\Delta_b(H)\gg_b H^{-13.3}$ for $H\ge1$ by multiplying by $b$. The discrepancy argument there gives $\Delta_b(H)\ll H^{-1/15}$. These are sufficient, coarse rates. The phase-locked boundary $\epsilon=\Delta_b(H)$ needs the sign of the residual and cannot be obtained by dividing by zero. [The exact checks](coupling.json) test parity flips, greedy pairing, phase multiplication and the telescoping defect on rational data. They also include a short marked example where a stationary angular interpretation would wrongly predict exact rotation on every step.
