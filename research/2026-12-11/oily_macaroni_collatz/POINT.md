# A fixed-vertex spectral dichotomy at harmonic weight

**PT1–PT4 · DISCLOSED / local proof using [SH1–SH4](SHARP.md).** Take the shortened positive graph, $m(x)=1/x$, and $H$ with form
$$
 E(f)=\sum_{v\ge1}m(v)|f(v)-f(Tv)|^2
$$
in $\ell^2(m)$. Use either the full graph or the pins $1,2$ of [G1](GREEN.md). For a single unpinned coordinate put $e_x=1_{\{x\}}/\sqrt{m(x)}$, $\sigma_x(I)=\langle e_x,1_I(H)e_x\rangle$. Then
$$
 \boxed{\lim_{\lambda\downarrow0}
 \frac{\log \sigma_x([0,\lambda])}{\log\lambda}
 =
 \begin{cases}
  3/2 & \text{pins imposed and }x\text{ reaches them},\\
  1/2 & \text{otherwise}.
 \end{cases}} \tag{PT1}
$$
The same positive exponents occur with denominator $-\log t$ for $\log\langle e_x,\exp(-tH)e_x\rangle$ as $t\to\infty$. In particular the two pin conventions give different powers at **every terminating label**. At $b=1$ there is no zero eigenvector by [Z5](FLUX.md), even on a hypothetical exceptional component. The difference appears in continuous low-energy mass. No density for the spectral measure is asserted.

All limits fix $x$ first. The constants below may depend on $x$. The hypothesis that every vertex lies in the first pinned case would imply Collatz and remains unproved. Neither the empirical box law of Z4 nor the infinite coordinate averages of [E1–E5](EDGE.md) yield this result.

## PT1. A trace estimate on the ancestors of a nonperiodic odd unit

For an odd unit $y$ off all cycles let $D(y)$ be the labels reaching $y$, including $y$. Let $E_y$ use only edges with both ends in $D(y)$. At every sufficiently large $N$,
$$
 |f(y)|^2\ll_y N^{-1}\sum_{v\in D(y)}m(v)|f(v)|^2+
 N\log^3(2N) E_y(f). \tag{PT2}
$$
In fact the right side may be multiplied by an absolute constant times $y$ in place of the implicit $y$-dependent constant. We detail why only one factor $N$ accompanies the energy.

Use the inverse families of Z2 with the additional short interval tests of SH3. These are available for **each** length $n\in[N,2N]$. As in Z5, for $Q_j\le n<Q_{j+1}$ take a final block of length $t=n-d_j\in[j,2j]$ with the tests for $t$. Its rejection probability is $O(j^{-4})$, and the kernel comparison to the lifted $g_j$ costs $O(j^{-2})$. Thus (Z28) holds for all these lengths, after increasing the fixed base level once. All deterministic SH3 bounds hold as well. An incomplete last block contributes $O(j)$ clock and $O(\rho^{d_j}(2j)^6)$ offset to a prefix, its own interval tests use $\log(2t)=O(\log(2n))$, and the geometric bound for any early suffix stays valid with at most a factor $2^6$ on the last block. The proofs of (SH5)–(SH7) therefore apply. Here we need only exponent $b=1$, using (SH7) with $\omega_s$ itself. There is no use of the contraction in Z3 at this endpoint.

For each $n$ average over its paths $w$ with probabilities $\omega_w/\sum_w\omega_w$ and then average uniformly over $n$. Write $\mathbb E_y$ for this **finite path average**, with terminal labels $z$. Its first normalization costs at most $1/\eta$ by (Z28). All endpoints are distinct even across lengths, since repeated forward arrival at $y$ would make $y$ periodic. Thus
$$
 m(y)|\mathbb E_y f(z)|^2
 \ll N^{-1}\sum_{v\in D(y)}m(v)|f(v)|^2
$$
by $m(y)\omega_w\le m(z)$. Use the Cauchy–Schwarz inequality in SH4 for $f(y)-\mathbb E_y f(z)$, averaging over both paths and lengths before squaring. The weighted length factor costs $O(N\log(2N))$ by (SH6). At a fixed length $n$, **each edge source occurs in at most one possible command slot**. Indeed its forward distance to $y$ is unique, so the number of odd steps from the source to $y$ is fixed. This is the slot number at an odd source and one less at an even source. Hence the second factor, after multiplication by $m(y)$, costs $O(\log^2(2N)) E_y(f)$ by the single-slot calculation (SH7)–SH4. The average over $n$ preserves this estimate. Combining the two bounds gives (PT2).

## PT2. The free diagonal

Write $G_x(s)=\langle e_x,(H+s)^{-1}e_x\rangle$, $\mathcal L_s=1+\log(1/s)$ for small positive $s$. The variational formula from G1 is
$$
 G_x(s)=m(x)/C_x(s),\qquad
 C_x(s)=\inf_{f(x)=1}\{E(f)+s\|f\|_m^2\}.
$$
First consider the unpinned operator, or the pinned operator on a component that misses both pins. Then
$$
 s^{-1/2}\ll_x G_x(s)\ll_x s^{-1/2}\mathcal L_s^{3/2}. \tag{PT3}
$$

For the upper bound choose any fixed odd unit $y$ off all cycles in this component. Such a vertex exists because forward motion reaches an odd unit, and of two distinct odd unit children under acceleration at most one can lie on a cycle, as in Z5. A fixed finite path between $x$ and $y$ gives $|f(x)-f(y)|^2\ll_x E(f)$. Apply (PT2) with $N=\lceil s^{-1/2}\mathcal L_s^{-3/2}\rceil$. For the reverse bound test on this component with
$$
 f(v)=\max\{0,1-(\log v-\log x)_+/R\},\qquad R=s^{-1/2},
$$
extending by zero off it. The squared norm is $O_x(R)$ by summing $1/v$. Each edge changes log height by at most $\log 2$, and only sources $v\le 2x e^R$ can contribute. The energy is $O_x(1/R)$. This proves (PT3).

## PT3. The pinned deficit

Suppose $x\ge3$ reaches the pins. Let $P$ be its finite path up to the first pin, necessarily $2$, and $A_x$ the sum of the source labels along $P$. Then
$$
 G_x(0+)=m(x)A_x,\qquad
 \frac{\sqrt s}{\mathcal L_s^{3/2}}
 \ll_x G_x(0+)-G_x(s)\ll_x\sqrt s. \tag{PT4}
$$

Indeed the minimum path energy at value 1 is $1/A_x$. Denote its profile by $g$, with drops equal to source label divided by $A_x$. Extend $g$ constantly on each branch at first join with the path, zero elsewhere. This bounded profile might have infinite norm. Multiply it by the compact log cutoff of PT2, replacing $x$ in that cutoff by the largest label of $P$. All path edges are unchanged, and the off-path energy is $O_x(1/R)$ since the profile is constant across every off-path edge. The squared norm is $O_x(R)$. Hence
$$
 1/A_x\le C_x(s)\le 1/A_x+O_x(\sqrt s).
$$

For the reverse deficit estimate choose a path vertex $a$ with $g(a)>0$ and a nonperiodic odd unit $y$ feeding $a$ on a side branch. One explicit choice suffices. Apart from $4$, every $x\ge3$ reaching the pins passes through $8$ then $4$ then $2$. At $a=8$ the two incoming branches begin with $5$ and $16$. Use $y=5$ if the path does not enter through 5. Otherwise use $y=85$, which goes through $128,64,32,16$ to 8. For $x=4$ take $a=4$, $y=5$ via 8. In each case $D(y)$ and the joining edges from $y$ to $a$ avoid all path edges. The chosen subtree contains no pin.

Let $E_{\mathrm{off}}$ be the energy away from the path edges. Apply (PT2) with the same $N$ as in PT2 and use the finite joining path. This gives
$$
 E_{\mathrm{off}}(f)+s\|f\|_m^2
 \gg_x \sqrt s\,\mathcal L_s^{-3/2}|f(a)|^2.
$$
On $P$, the energy equals $1/A_x$ plus the energy of the difference from $g$ because the cross term telescopes. The latter energy is at least $|f(a)-g(a)|^2/A_x$ by weighted Cauchy–Schwarz. Since $g(a)$ is fixed and positive, these estimates force $C_x(s)-1/A_x\gg_x\sqrt s\,\mathcal L_s^{-3/2}$. Inverting the capacity formula yields (PT4).

## PT4. Recovering the powers

For a positive finite measure $\mu$ supported in a bounded interval of $[0,\infty)$, suppose
$$
 c\,s^{-1/2}\mathcal L_s^{-3/2}
 \le J(s):=\int\frac{d\mu(u)}{u+s}
 \le C\,s^{-1/2}\mathcal L_s^{3/2}.
$$
Then $\mu([0,s])\le2sJ(s)\ll\sqrt s\,\mathcal L_s^{3/2}$. For fixed $0<\epsilon<1$ the contribution to $J(s)$ below $s^{1+\epsilon}$ is $O_\epsilon(s^{-1/2+\epsilon/2}\mathcal L_s^{3/2})$ by this upper bound. Above $s^{1-\epsilon}$ it is at most $2J(s^{1-\epsilon})$, of the same order. Thus the intermediate interval carries $\mu$-mass $\gg_\epsilon\sqrt s\,\mathcal L_s^{-3/2}$.

Apply this first to $\mu=\sigma_x$ in (PT3). Then apply it in (PT4) to $d\mu(u)=u^{-1}d\sigma_x(u)$, a finite measure by the finite limit, since $J(s)=(G_x(0+)-G_x(s))/s$. In the second case multiply the upper mass bound by $s$ and the intermediate lower mass bound by $s^{1+\epsilon}$ to obtain the corresponding bounds on $\sigma_x$. Taking $\lambda=s^{1-\epsilon}$ for the lower bounds and letting $\epsilon\downarrow0$ proves (PT1). For the heat diagonal use the lower bound $e^{-1}\sigma_x([0,1/t])$ and the upper bound $\sigma_x([0,t^{-1+\epsilon}])+e^{-t^\epsilon}$.

**Finite scale check.** For the exterior-charged pinned compression to $3,\ldots,R$ at harmonic weight the least eigenvalue satisfies
$$
 \frac{1}{(\log R)^2(1+\log\log R)^3}\ll
 \lambda_{\min}(H_R)\ll\frac{1}{(\log R)^2}
$$
as $R\to\infty$. The lower bound uses (SH1) with $b=1-1/\log R$ since all charged sources are $\le2R$ and their weights change by a bounded factor. For the upper bound take a continuous piecewise linear tent of height one on the log interval $[\log 3,\log R]$, zero outside that interval. Its squared norm is $\gg\log R$ and its energy is $O(1/\log R)$ by the same edge-length bound as in PT2. This box check shares (SH1)'s inputs and does not prove the fixed-vertex law.
