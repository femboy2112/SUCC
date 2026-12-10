# A finite frequency bound for the cubic Oily clock

The critical one-step seam yields the all-rational shift $f(t)=t^{-3}$ in turns, with $t=n/B$. The raw shell $p_n$, its exact radix completion $z_n$, and the native shift are defined in [the selected-clock theorem](SELECTED_OILY_CLOCK.md). This estimate gives a finite version of the converse with explicit dependence on the observer's highest measured frequency. It applies to arbitrary shared-forcing seeds, using their own completed orbit.

Write $e(u)=e^{-2\pi iu}$. Let $J_X$ be the Bernoulli discrepancy of the raw and the $f(n/B)$-shifted raw clouds, both with the same clock labels. Write $\epsilon_B=1/[(8B+1)(8B+2)]$, $W_B(h)=B^{-1}\sum_{n=B}^{2B-1} e(h z_n)$. Choose any integer $h\ne0$ and $1\le M\le B$. Set $K=|h|16^{M-1}$. The following bound is deterministic:

$$
 |W_B(h)|\le \sqrt{\frac{31}{15M}}+
 \pi K\sqrt{J_X}
 +4\pi K\epsilon_B
 +\frac{4(M-1)+[6(M-1)+3]\pi K}{B}.
\qquad (1)
$$

With the native signed energy $J_{\rm OM}$ one may replace $\pi K\sqrt{J_X}$ by $\pi K\sqrt{J_{\rm OM}}+2\pi K\,45/(16B)$. This last error uses the coordinate difference directly. At fixed $h,M$ all costs except the measured discrepancy and the $M^{-1/2}$ term vanish as $B$ grows.

**Proof.** Extend $w(t)=e(h z_n)$ on the cell $[n/B,(n+1)/B)$ for $B\le n<2B$. For $k=h16^j,\ 0\le j<M$, put $c_k=\int_1^2 w(t)e(k f(t))dt$. After $u=t^{-3}$, these are integer Fourier coefficients of the zero extension to $[0,1]$ of $w(u^{-1/3})/(3u^{4/3})$ on $[1/8,1]$. Its squared norm is exactly

$$
 \int_1^2 t^4/3\,dt=31/15.
$$

Bessel therefore gives $\sum_{j<M}|c_{h16^j}|^2\le31/15$, for every $w$ produced by the clocks. The common time coordinate is essential to this estimate.

For each $k$, the Fourier coefficient of the real signed rational cloud has modulus at most $\pi |k|\sqrt{J_X}$ by retaining both $k$ and $-k$ in its energy. Replacing each raw occurrence by its completion costs at most $4\pi |k|\epsilon_B$ in the coefficient, one cost for each of the two clouds. The completed unshifted average at frequency $k$ differs from $W_B(h)$ by at most $2j/B$, because $e(kz_n)=e(hz_{n+j})$. In the shifted average, reindex the phase by the same $j$. The lost and gained terms cost $2j/B$, and replacing $f((n-j)/B)$ by $f(n/B)$ on the overlap costs $6\pi |k|j/B$ since $\sup|f'|=3$. Finally replacing the shifted weights at cell left endpoints by the cell integrals costs $3\pi |k|/B$, integrating the first-derivative bound over each cell. Thus each $|W_B(h)-c_k|$ is bounded by the last three terms of (1). At least one $|c_k|\le\sqrt{31/(15M)}$, proving (1). For the native variant the uniform one-turn normalization error is $|32B^3\Theta_n-f(n/B)|\le45/(16B)$, giving the stated change in the shifted character.

**Discriminator.** If $|W_B(h)|\ge d>0$, choose fixed $M$ with $\sqrt{31/(15M)}<d/2$. On all sufficiently large such shells the measured discrepancy has a positive lower bound, for example $J_X\ge(d/(4\pi K))^2$. Conversely an all-shell estimate $J_X=o(1)$ permits first $B\to\infty$ and then $M\to\infty$ at each fixed $h$. No rate for $J_X$ enters that inference. The exponential growth of $K$ prices the ability to resolve a small persistent mode. A fixed number of clock samples does not certify asymptotic decay.

**Status and controls.** Paper deduction from Fourier orthogonality, the explicit Oily phase and exact radix chronology. Using an arbitrary reordering of the raw phases destroys the equality $e(kz_n)=e(hz_{n+j})$. A fixed constant shift in place of $t^{-3}$ makes the clock measure atomic and voids the Bessel step. The locked-seed calculation in the companion note separates these failure modes from an estimate on the selected numerator. The open arithmetic question is a bound on that numerator or its weighted character sums. The finite tests check chronological reindexing, cell transport and the Bessel budget separately, since a loose upper bound on their sum could hide a sign error.

## A sharper bound when the orbit has a limiting digit law

Assume the completed orbit has a limiting prefix distribution $\eta$, which may be nonuniform and nonergodic. Then the joint distributions of $z_n,n/B$ on the shell converge to $\eta\otimes dt$ on $\mathbb T\times[1,2]$. To see this, restrict $n/B$ to any interval $[a,b)$ there. Subtraction of the two convergent prefix averages gives $(b-a)\eta$ against every continuous angle test. Step approximation gives the joint limit. Let $\lambda$ be the law of $t^{-3}$ for $t$ uniform on $[1,2]$. The limiting shear discrepancy is therefore

$$
 L(\eta)=\sum_{h\ne0}
 \frac{|\widehat\eta(h)|^2|1-\widehat\lambda(h)|^2}{2\pi^2h^2}.
$$

Its kernel separates all frequencies at a uniform relative cost. Indeed $\lambda$ has density at least $1/3$ on $[1/8,1]$. Integrating $1-\cos(2\pi h u)$ there gives, for every $h\ne0$,

$$
 |1-\widehat\lambda(h)|\ge
 c=\tfrac13(7/8-1/(2\pi))>0.
$$

Consequently $c^2J(\eta-m)\le L(\eta)\le 7/32$. The sharp upper bound follows termwise from $|\widehat\eta(h)|\le1$ and the exact energy of $\delta_0-\lambda$. Equality forces $|\widehat\eta(1)|=1$, so $\eta$ is a point mass. Every orbit law is radix invariant, so the possibilities for equality are precisely the fifteen fixed points $j/15$. Each is realizable by a corresponding altered seed. Haar gives zero, and any two-point orbit gives strict intermediate energy. The original zero seed's limiting distribution is unknown.

There is also an unconditional bound for an arbitrary orbit on the calibrated native clock. For each matched pair at shift $v$ the squared amplitude distance is $2\{v\}(1-\{v\})$. Convexity of squared norm bounds the energy of the mean difference by the mean of those squares. The native shifts converge uniformly to $f(n/B)$ in turns, so every seed satisfies

$$
 \limsup_B J_{\rm OM}\le2\int_1^2(t^{-3}-t^{-6})\,dt=29/80.
$$

This universal upper bound is compatible with the locked obstruction. The genuine arithmetic objective is still decay to zero. Formula (1) allows for the failure of the limiting-law hypothesis and quantifies a probe in that setting.
