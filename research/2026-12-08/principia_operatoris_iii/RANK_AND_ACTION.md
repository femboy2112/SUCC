# The reciprocal action scale is the critical spectral exponent

For **every fixed list** of $m\ge0$ positive lag labels $\mathbf a=(a_1,\ldots,a_m)$, define the native mass

$$
 Z_n=\int_0^1 t^{8n}R(t)\prod_i(1-t^{8a_i})\,dt,\qquad r=m+2,\qquad
 C_{\mathbf a}=(m+1)!\prod_i a_i/64 .
$$

The empty list gives the tail $T_n$. A single unit lag gives its difference $T_n-T_{n+1}$. Higher-order mixed lags act on the same authentic tail by commuting differences. Let $H(n,n+1)$ be the Hellinger affinity of adjacent normalized laws with this lag list, both in the same coordinate. The **same exponent** occurs in three separate measurements:

$$
 -\lim_{n\to\infty}\frac{\log Z_n}{\log n}
 =8\lim_{n\to\infty}n^2[1-H(n,n+1)]
 =F_Q(\log\lambda)=r=\hbar_{\rm OM}^{-1}.
$$

Here $F_Q$ is the one-copy quantum Fisher information for a dilation by $\lambda$ of the limiting positive Gamma amplitude. The first two expressions need only the source integral. For real exponent $N=8n$ the exact identity $-N\partial_N\log Z=E_N[-N\log t]$ connects source mass to the mean resolved endpoint. The further identity $N^2\partial_N^2\log Z=\operatorname{Var}_N(-N\log t)$ gives the log-clock information. Both moments approach $r$. [Affine derivation](AFFINE_SEAM.md) · [Quantum measurement](WEYL_METROLOGY.md)

**Proof of the critical frequency.** With $y=-8n\log t$ the native mass is $(\prod_i8a_i)(8n)^{-r}$ times the integral of $y^{r-1}e^{-y}A(y/(8n))$, where the positive factor $A$ has $A(0)=1$ and is smooth near the origin and bounded on the half-line. Splitting at a fixed positive multiple of $n$, using $|A(x)-1|\le Cx$ near zero and the exponentially small remaining tail, gives

$$
 Z_n=C_{\mathbf a} n^{-r}(1+O_{\mathbf a}(n^{-1})).
$$

The leading equivalent is inherited from HG-05. On $B\le n<2B$, choose the integer frequency $k_B$ nearest $B^r/C_{\mathbf a}$, with either tie convention. Then $k_B Z_n=(B/n)^r+O_{\mathbf a}(B^{-1})$ uniformly in turns. Every $k_B=o(B^r)$ makes the relative spectral phase $\exp(2\pi i k_B Z_n)$ tend uniformly to one. At the stated critical scale its limit profile is $\exp(2\pi i t^{-r})$ for $t=n/B$. This is a phase comparison between the unshifted and shifted observations on the common circle. The coefficient $1/C_{\mathbf a}$ calibrates one turn at the left edge. The exponent is determined already by the source. Fixed $m$ and fixed labels are essential. [HG-05](../interferentia_harmonic_dual_seam/OILY_LAG.md)

There is an all-clock bound with the sharp first-order coefficient. Let $D=r(7+8\sum_i a_i)/16$. Then $0\le1-n^r Z_n/C_{\mathbf a}\le D/n$, and $n(1-n^r Z_n/C_{\mathbf a})\to D$. For the inequality factor the integrand after $t^N$ as $(\prod k_i)(1-t)^{r-1}F(t)$ with $N=8n,\ k_i=8a_i$. Here $F=G\prod_i[(1+\cdots+t^{k_i-1})/k_i]$, $G=R/(1-t)$. All factors are increasing and at most one. Their derivative bounds give $0\le1-F(t)\le A_1(1-t)$, with $A_1=2+\sum_i(k_i-1)/2$. The exact beta integral for the leading term incurs a relative loss at most $r(r+1)/(2N)$, by comparing $N^r$ to $\prod_{j=1}^r(N+j)$. Integrating the additional factor $A_1(1-t)$ costs at most $A_1r/N$. Their sum is $D/n$. Sharpness follows by integrating the first-order Taylor term of $A(y/N)$ from the [affine expansion](AFFINE_SEAM.md), where the coefficient is $-(7+\sum k_i)/2$ and the Gamma mean is $r$.

**Selected arithmetic consequence.** Pair each original zero-seed phase $p_n=\{U_n\}$ with $p_n+k_B Z_n$ modulo one, using the same $n$ for both. For each one of the fixed lag lists above, the squared Green norm of the difference of the two empirical laws tends to zero along $B=2^j\to\infty$ **if and only if $\pi$ is normal in base 16**. The rational shifts $(B/n)^r$ give the same equivalence. For the proof, in the [selected-clock argument](SELECTED_OILY_CLOCK.md) replace $t^{-3}$ by $t^{-r}$. The pushforward of uniform shell time has density $r^{-1}u^{-1-1/r}$ on $[2^{-r},1]$. In a joint shell limit, the conditional radix-invariant angular laws give a bounded function $g_h(t)$, identical for $h,16h,16^2 h,\ldots$. Equality of the raw and shifted marginals equates its mean with the Fourier coefficient at each $16^j h$ of the integrable pushed-forward density weighted by $g_h$. Those coefficients tend to zero. The limiting angular marginal is consequently Haar; its extremality gives product with shell time and controls every partial dyadic shell. Conversely normality gives the same product and both marginals are Haar. Raw/completed transport is $O(B^{-2})$ in angle. At subcritical frequency the two clouds coalesce for every seed. This proves a critical **exponent**, without claiming a universal sharp threshold constant.

The finite Bessel cost from the cubic proof has the general value $\int_1^2|d(t^{-r})/dt|^{-1}dt=(2^{r+2}-1)/(r(r+2))$, with the derivative bound $r$ for the cell-transport step. The source-only identification of $r$ fixes the power of the diagnostic, while its actual response still depends on the selected old phases. [Finite cubic bound](PASSBAND.md)

**An exact, rank-dependent wrong seed.** For the locked seed $-\pi/16$ the limiting signed law is $\delta_0-\operatorname{law}(V)$, $V=t^{-r}$ with $t$ uniform on $[1,2]$. Write $\mu_r=\int_1^2t^{-r}dt$ and $\eta_r=\int_1^2 t^{1-r}dt$. Ordering two independent times gives $E|V-V'|=6\mu_r-4\eta_r$. Expanding the Bernoulli kernel gives the exact control energy $4(\eta_r-\mu_r)-2\mu_r^2>0$. Positivity also follows since $V$ has a nondegenerate continuous law. Three examples show how the readout changes with causal rank:

| Lag labels | Action scale | Critical frequency before rounding | Locked limiting discrepancy |
|---|---:|---:|---:|
| Empty | $1/2$ | $64B^2$ | $4\log 2-5/2$ |
| $(1)$ | $1/3$ | $32B^3$ | $7/32$ |
| $(1,2)$ | $1/4$ | $(16/3)B^4$ | $47/288$ |

## When one tick sweeps a finite angle

There is a second, faster regime that the static profile argument does not cover. Suppose $k_B\sim\lambda B^{r+1}/C_{\mathbf a}$ with fixed $\lambda>0$ and use the **native** phase $s_n=k_B Z_n\bmod1$. The same dyadic signed-discrepancy criterion holds here. The proof uses a change in the clock dynamics. Exactly $Z_n-Z_{n+1}=Z_n^{\,\mathbf a\mathbin{\|}(1)}$, where the superscript appends one unit lag. Its leading mass coefficient is $r C_{\mathbf a}$. Thus $s_{n+1}-s_n$ modulo one approaches $\alpha(t)=-\lambda r t^{-r-1}$ uniformly for $t=n/B$ in the shell. The probe independently replays the difference identity in the finite rational four-lane expansion.

A subsequential joint shell limit of $(z_n,s_n,t)$, where $z_n$ is the completed angle, is invariant under $(z,s,t)\mapsto(16z,s+\alpha(t),t)$ by shifting the index one tick. Conditional on almost every $t$, the $s$ marginal is Haar since $\alpha(t)$ is irrational except on a countable set and irrational rotation is uniquely ergodic. This last fact also follows by testing each Fourier character. Write $A_{h,l}(t)=E[\exp(2\pi i(hz+ls))\mid t]$. Invariance gives $|A_{16^jh,l}|=|A_{h,l}|$ for all $j\ge0$, on a common full-measure set of $t$.

Under normality the conditional $z$ marginals are Haar by the joint prefix/shell argument. For fixed $l$ the weighted $z$ marginal has a bounded density relative to Haar. Riemann–Lebesgue therefore sends $A_{16^jh,l}$ to zero for $h\ne0$, so $A_{h,l}=0$ and the shifted angle is Haar too. Conversely, equality of angle and shifted-angle marginals implies $\widehat\mu(h)=\widehat\mu(16^jh)=\int A_{16^jh,16^jh}(t)\,dt$ in the positive Fourier convention. Its modulus is at most $\int|A_{h,16^jh}(t)|dt$. For each fixed $h$ the weighted $s$ marginal has a bounded density since this marginal is Haar. Riemann–Lebesgue and dominated convergence make the bound vanish. The resulting Haar angular marginal again recovers all partial dyadic shells by radix invariance conditional on $t$ and extremality. This proof concerns the native differences themselves. Replacing $s_n$ by the leading power-law approximation can leave an order-one phase error here.

**Status.** These are consequences of the fixed-rank Oily endpoint theorem, the specified dilation measurement and the signed selected-clock criterion. They explain how a source-defined inverse information determines the spectral power needed for a nontrivial normality diagnostic. The upper bound needed on the zero-seeded signed sum is open at every rank. [Exact finite-rank checks](grade_clock_probe.py) · [Receipt](grade_clock_receipt.json)
