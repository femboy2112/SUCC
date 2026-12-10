# A closed successor square for the amplified Oily phase

The chronological carrier here always advances by one genuine BBP clock. The large integer below multiplies a spectral phase. Subsampling the chronological carrier is a different operation. Put $e(x)=\exp(2\pi i x)$. Fix positive lag labels $a_1,\ldots,a_m$, allowing the empty list, and write $r=m+2$, $C=(r-1)!\prod_i a_i/64$. Use the native mass

$$
 Z_n=\int_0^1 t^{8n} R(t)\prod_i(1-t^{8a_i})\,dt.
$$

The authenticated raw phase is $p_n=\{U_n\}$, $U_0=0$. Its completion is $z_n=\{16^n\pi/16\}$, so $z_{n+1}=16z_n\pmod1$ and the raw/completed circular distance is $O(B^{-2})$ on $B\le n<2B$. Let $k_B$ be a positive integer. Form uniform empirical laws on that same shell for $p_n$ and $p_n+k_B Z_n\pmod1$. Their signed discrepancy $J_B$ is the squared Green norm with Fourier weights $1/(2\pi^2h^2)$ for $h\ne0$. On empirical differences of probabilities it is a continuous function of both weak limits, and it vanishes exactly when the two limiting laws agree. [Original signed clock](https://github.com/femboy2112/SUCC/blob/d32a9c22f8e81d7ada284b404fa03ee9060b0cf0/research/2026-12-08/principia_operatoris_iii/SELECTED_OILY_CLOCK.md) · [Rank, action and the previously proved one-difference case](https://github.com/femboy2112/SUCC/blob/d32a9c22f8e81d7ada284b404fa03ee9060b0cf0/research/2026-12-08/principia_operatoris_iii/RANK_AND_ACTION.md)

**Theorem.** Suppose $\liminf k_B/B^r>0$ and $k_B=O(B^D)$ for some fixed finite $D$, on dyadic shells $B=2^j$. Then $J_B\to0$ if and only if $\pi$ is base-16 normal. The multipliers can vary within this entire window from shell to shell. There are also multipliers $2^B\le k_B\le\exp(O_{\mathbf a}(B))$ for which $J_B\le 2/B$ for *every* seed sharing the forcing. Thus an arbitrarily large spectral step can alias the entire native observation.

## The unit-successor closure and its square

Use the unit forward difference $\Delta=E-I$, with $(Ef)_n=f_{n+1}$. Exactly $(-1)^j\Delta^j Z_n$ is the mass for the original lag list with $j$ appended unit lags, by multiplying the integrand by $(1-t^8)^j$. Its leading coefficient is $C(r)_j$, with rising factorial $(r)_j$ and $(r)_0=1$. Uniformly on a shell it equals $C(r)_j n^{-r-j}(1+O_{\mathbf a,j}(B^{-1}))$ by the fixed-lag mass theorem. The signed phase coordinates $s_j=k_B\Delta^j Z_n\bmod1$ obey the exact update $s_j(n+1)=s_j(n)+s_{j+1}(n)$.

For example, if $k_B\sim\lambda B^{r+2}/C$ with $\lambda>0$, the closed limiting state at the retained shell position $t=n/B$ is a **periodic square** $(s_0,s_1)\in(\mathbb R/\mathbb Z)^2$ with the update

$$
 (s_0,s_1)\longmapsto(s_0+s_1,\ s_1+\lambda r(r+1)t^{-r-2})\pmod1 .
$$

This square consists of phase and its unit increment. It has two phase coordinates in addition to the observed shell position and the separate BBP angle. The scalar $s_0$ alone cannot predict its own next value on this limiting carrier. At almost every $t$ the two-coordinate marginal is actually Haar, as proved below. Every fiber of the first-coordinate projection contains conflicting next phases. At higher integer exponents, keep the corresponding finite list of unit differences. From $d$ successive phase readings, the first $d$ differences through order $d-1$ are recovered by the Newton difference formula. This is an observability statement on the declared phase coordinates. An observer given the entire arithmetic clock and allowed to recompute the kernel has extra information.

## The finite-dimensional lemma

For $d\ge1$ let $A=I+N$ have ones on its diagonal and first superdiagonal. On the $d$-torus consider $S(s)=As+\alpha e_d$, with irrational $\alpha$ and $e_d$ the last unit vector.

1. Every invariant probability for $S$ is Haar. For a nonzero integer column $l$ fixed by $A^T$, only its last entry can be nonzero. Invariance then multiplies the mean of $e(l\cdot s)$ by $e(l_d\alpha)\ne1$, forcing zero. For the other columns induct on the smallest $j$ with $(N^T)^j l=0$. For each $v\ge1$, $((A^T)^v-I)l$ is nonzero and has strictly smaller such index, since its leading nilpotent term is $vN^Tl$. Thus every positive-lag self-correlation of $e(l\cdot s)$ vanishes by induction. Its $L$ translates are pairwise orthogonal, hence the modulus of its invariant mean is at most $L^{-1/2}$. This proves Fourier uniqueness of Haar.
2. Any joint invariant probability of $(z,s)\mapsto(16z,S(s))$ having Haar $z$ marginal obeys $E[e(hz+l\cdot s)]=0$ for each $h\ne0$ and all $l$. For $l=0$ this follows from Haar. Again take positive-lag correlations. The new angle frequency is $(16^v-1)h\ne0$ and the new torus column is $((A^T)^v-I)l$ of strictly lower index, including zero. The same orthogonal-average argument proves the assertion. This proof also works for rational $\alpha$ in this direction.
3. Without any hypothesis on the angle marginal, write $a_{h,l}=E[e(hz+l\cdot s)]$ in a joint invariant law. Invariance gives $|a_{h,l}|=|a_{16^v h,(A^T)^v l}|$. In particular for fixed $h\ne0$,
   $|a_{16^v h,16^v h e_1}|=|a_{h,l_v}|$ with $l_v=(A^T)^{-v}16^v h e_1$. These integer columns escape to infinity because their first entry is $16^v h$. By part 1 the $s$ marginal is Haar, so its weighting by $E[e(hz)\mid s]$ is an $L^1$ density. Riemann–Lebesgue gives $a_{h,l_v}\to0$. The result concerns specified marginals and phase transport. No probabilistic independence of the source clocks enters it.

## Integer and intermediate growth regimes

On an arbitrary subsequence, pass to a further subsequence on which the ratios $Ck_B/B^{r+j}$ have limits in $[0,\infty]$, for the finitely many $j$ needed to exceed $D-r$. This yields either $Ck_B/B^{r+d}\to\lambda\in(0,\infty)$ or $Ck_B/B^{r+d}\to\infty$ and $Ck_B/B^{r+d+1}\to0$, with integer $d\ge0$.

In the first case $s_d$ approaches the fixed function $\alpha(t)=(-1)^d\lambda(r)_d t^{-r-d}$ modulo one, uniformly. For $d\ge1$ the joint limits of $(z_n,s_0,\ldots,s_{d-1},t)$ are invariant under $(16z,As+\alpha(t)e_d,t)$. Indeed shifting the chronological record by one costs two shell endpoints, $t$ moves by $1/B$, and each retained phase moves by its exact unit difference. Disintegrate over shell time, whose marginal is uniform on $[1,2]$. The translation $\alpha(t)$ is irrational outside a countable set. The lemma applies to these conditional laws.

For intermediate growth put $\theta_B=C(r)_d k_B/B^{r+d}\to\infty$, $\theta_B/B\to0$. Here $s_d$ is uniformly within $O(\theta_B/B)$ in turns of $(-1)^d\theta_B t^{-r-d}$. The joint law of $(t,s_d)$ tends to $dt$ times Haar. To check this, restrict to any time interval and test any fixed nonzero Fourier character in the phase. The Riemann-sum error for its leading profile is $O(\theta_B/B)$, and the integral tends to zero after changing variables $t\mapsto t^{-r-d}$ and applying Riemann–Lebesgue. The top phase $s_d$ moves by $o(1)$ per unit tick. Conditional on $(t,s_d=u)$, the remaining $d$ coordinates therefore move by the same matrix with top translation $u$, irrational almost everywhere. Apply the lemma if $d\ge1$.

Under normality the global angular shell marginal is Haar by subtracting prefix sums. For the integer case its conditionals over $t$, and in the intermediate case those over $(t,u)$, are radix invariant, by testing the limiting transition against functions of the frozen coordinates. Haar for $z\mapsto16z$ is ergodic, so each such conditional angular law is Haar almost everywhere. For $d\ge1$, part 2 makes the shifted angle $z+s_0$ Haar as well. For $d=0$ the shift is already a function of the frozen coordinates. Compactness gives $J_B\to0$.

Conversely suppose $J_B\to0$. The limiting angular marginal $\mu$ is radix invariant. Equality with its shifted marginal gives, for $h\ne0$ and every $v\ge0$, $\widehat\mu(h)=\widehat\mu(16^v h)=\int a_{16^v h,16^v h e_1}$ in positive Fourier convention, integrating the conditional coefficients over the frozen base. For $d\ge1$ the right side tends to zero by part 3 and dominated convergence. For integer $d=0$, define $g_h(t)=E[e(hz)\mid t]$, invariant under $h\mapsto16h$. Equality instead gives $\widehat\mu(h)=\int g_h(t)e(16^v h\lambda t^{-r})dt$, tending to zero by the change of variables above. For intermediate $d=0$, the identity is $\int g_h(t,u)e(16^v h u)\,dt\,du$ and Riemann–Lebesgue applies to Haar $u$. The raw/completed errors vanish because the same native shift is applied to both observations. Thus every possible limiting angular shell marginal is Haar.

For completeness this suffices on dyadic shells: at every joint limit of $(z_n,t)$ the conditional angle laws are invariant and average to Haar, hence they equal Haar almost everywhere. For any varying partial endpoint $a_B\in[1,2]$, pass to a convergent subsequence; the time marginal has no atoms and the unnormalized Fourier sum up to $n<a_BB$ is $o(B)$. Summing full preceding dyadic shells and the last partial shell gives ordinary prefix uniform distribution. This establishes normality of the selected orbit.

## The failure for unrestricted multipliers

There is an explicit one-dimensional arithmetic reason a very large native measurement may alias. Put $x=\pi/16=T_0$ and $a_* = \sum a_i$. The tail relation $T_n=16^n x-U_n$ and the fixed mixed differences give $Z_n=16^n P x-Q_n$, where $P=\prod_i(1-16^{a_i})$ is a nonzero integer and $Q_n$ is a signed integer combination of $U_{n+j}$ with $j\le a_*$. The four-lane recurrence makes $L_B Q_n$ integral for every $B\le n<2B$ when $L_B=\operatorname{lcm}(1,\ldots,8(2B+a_*))$.

Put $M=2^B L_B$. By the one-dimensional pigeonhole principle there exists $1\le q\le B16^{2B}$ with $\|q M P x\|_{\mathbb T}\le1/(B16^{2B})$. For $k_B=qM$ every $\|k_B Z_n\|_{\mathbb T}\le1/B$ on the shell. The point-source Green displacement squared is $2d(1-d)\le2d$ at circular distance $d$, so Jensen gives $J_B\le2/B$ for every seed. Also $L_{2m}'\le {2m\choose m}L_m'$ for $L'_m=\operatorname{lcm}(1,\ldots,m)$, since each new prime power in $(m,2m]$ supplies its prime to the binomial coefficient. Dyadic iteration yields $\log L'_m=O(m)$, proving the exponential upper bound. The frequencies in this construction depend only on the native source and shell. The original unit-step chronology is preserved. Thus the failure comes from phase resolution.

**Status.** The closed square and its higher-dimensional extensions are paper deductions conditional on the authenticated fixed-rank estimates. The equivalence still requires decay of a selected signed discrepancy to yield a normality proof. [Exact finite checks](phase_jet_probe.py) · [Receipt](phase_jet_receipt.json)
