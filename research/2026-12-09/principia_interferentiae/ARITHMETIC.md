# Actual late-clock cancellation on omitted primes

**Status.** A classical exponential sum input and local deductions, on the original time axis. The last coefficient remains open. No randomness of π is assumed.

[CM-05–07](../principia_communionis/ECHO.md) bound the two retained primes. Can an actual contribution from the complementary primes reassemble that field? Two tests below answer this for a family of empirical projections and for all proper coefficients of a separate origin-selection polynomial. These are different decompositions. The second estimate is uniform even against the whole selected carry tape. It improves the logarithmic proper-coefficient bound in [NO-08](../principia_noetheris/ORIGIN.md) to a power saving times that bound.

## Setting

Use the zero-root four-pole recurrence, $b=16$, $N=2B+1$, $R_N=A/q$, $t=N-n$, $n\in[B+1,2B]$, $e(x)=\exp(2\pi i x)$. Write $\mathbb E$ for the uniform mean over these clocks. Keep the exact CM pair

$$
A_0(n)=e(\ell P(t)),\qquad F_0(n)=e(\ell F(t)),\qquad
\ell=h(16^d-1),\quad h\ne0,\ d\ge1.
$$

The index $0$ distinguishes the tapes from the numerator. For $|h|d\le B^{1-\epsilon}$, $\epsilon>0$ fixed, CM-05 gives the primary estimate and transports $\mathbb E A_0 F_0$ to the completed echo with error $O((|h|+d)/B)$. None of the arguments applies an exponentially large $\ell$ directly to a raw tail estimate.

Use [OR-02/03](../principia_originis/ORIGIN_ACTION.md) with $Q=Q_3 Q_5$. The old primes $p>B$, $p>5$, $p^2>8N$, $p\mid q$, already activated by $B$, have $p\le8B$ and depth one. Write $\mathcal P$ for those with $r_p=\operatorname{ord}_p(16)\ge B^\gamma$ for fixed $0<\gamma<1/2$. OR-02 gives $|\mathcal P|=(5+o(1))B/\log B$. The terminal and forbidden charges are

$$
c_p=[A(q/p)^{-1}]_p,\quad f_p=[-b^{-N}c_p]_p,\qquad
[-f_p]_p=\left[\sum_{j=n_p}^N b^{-j}p\,g(j)\right]_p.
$$

The last equality is the exact recurrence divided by $b^N$ and reduced after multiplying by $p$. Both charges are nonzero. The local terminal echo factor is $e(\ell b^n(-f_p)/p)$, so cancellation of this particular prime uses the opposite sign

$$
v_p(n)=e(\ell b^n f_p/p).
$$

For $p\mid\ell$ it equals one. The number of such primes is at most $\log|\ell|/\log B=O((d+\log(2|h|))/\log B)$ by taking products. Denote the other, active primes by $\mathcal A$. At the CM aperture, the active bank still has $(5+o(1))B/\log B$ entries. Multiplication by $v_p$ removes a terminal phase from the completed or CM proxy tape. It does not assert that the resulting trajectory has the correct prebirth history. The canceled prime is absent from the modified terminal denominator.

## AR-1. Uniform small correlations for bounded numbers of prime characters

For a vector $u$ of residues on $\mathcal P$ with at most $k$ nonzero entries, set

$$
V_u(n)=e\left(b^n\sum_p u_p/p\right).
$$

Fix $k$ and $0<\lambda\le1$. On every interval of at least $B^\lambda$ consecutive positive clocks, for $u\ne0$,

$$
|\mathbb E_I V_u|\ll B^{-c},\qquad c=c(k,\gamma,\lambda)>0. \tag{1}
$$

**Classical input and proof.** Use Bourgain and Chang, [*Exponential sum estimates over subgroups and almost subgroups of $\mathbb Z_q^*$, where $q$ is composite with few prime factors*](https://math.ucr.edu/~mcc/paper/122%20NewExp.pdf#page=38), equation (3.39) and Theorem 4.1. Their condition on the number of prime factors counts multiplicity. Here $m=\prod_{u_p\ne0}p$ is squarefree with at most $k$ factors and $B<m\le(8B)^k$. The numerator $\xi=\sum u_p(m/p)$ is a unit modulo $m$, by checking at each $p$. Put $\alpha=\min(\lambda,\gamma)/2$, $L=\lfloor B^\alpha\rfloor$ and $X=\{b^i\bmod m:1\le i\le L\}$. The projections of $X$ modulo each $p$ are injective since $r_p>L$. Thus $|X|=L=m^\delta$ with $\delta>\alpha/(2k)$ for large $B$. Every residue fiber has size at most $1<m^{-\rho}|X|$ with $\rho=\alpha/(100k)<\delta/25$.

The theorem gives a fixed integer $a$ and $\eta>0$ such that for each $n$,

$$
\left|\mathbb E_{1\le i_1,\ldots,i_a\le L} V_u(n+i_1+\cdots+i_a)\right|
=\left||X|^{-a}\sum_{x_1,\ldots,x_a\in X}
 e(\xi b^n x_1\cdots x_a/m)\right| \le m^{-\eta}.
$$

Here $\xi b^n$ is a unit. Average over $n$ in $I$. Each translated interval mean differs from the original by at most $2aL/|I|$. Thus the desired bound is $m^{-\eta}+2aL/B^\lambda$. This argument uses only short injective sets of powers even when $I$ covers several periods.

This also bounds $\mathbb E_I V_u\overline{V_{u'}}$ for distinct vectors of sparsity $\le k$ by applying (1) at $2k$. No hypothesis on the statistics of the coefficients $u_p$ is involved. Constants and exponents need not be effective for a proposed finite cutoff.

### Exceptional large correlations against the selected tape

Let $\mu_k$ bound these pairwise absolute inner products on the shell. For any tape $a$ of empirical norm at most one, any $J$ distinct such vectors satisfy

$$
\sum_{j=1}^J|\mathbb E a V_{u_j}|^2\le 1+(J-1)\mu_k. \tag{2}
$$

Indeed the Gram matrix of the conjugate vectors has diagonal one and off-diagonal entries bounded by $\mu_k$. Its largest eigenvalue is at most the maximum absolute row sum, and the analysis operator has squared norm equal to this eigenvalue. Hence for threshold $\tau>0$, if $\tau^2>\mu_k$, at most $(1-\mu_k)/(\tau^2-\mu_k)$ vectors have magnitude at least $\tau$. This includes the zero vector. Apply this directly to $a=F_0$ or $a=A_0F_0$, to the completed echo, or to an interval mean with the corresponding bound. Across **all** bounded-size prime cancellations on active primes, only boundedly many can give a correlation above any fixed threshold, even if chosen after inspecting the tape. The exceptional set can contain the unmodified source.

## AR-2. Signed cancellation of a sector of the actual complement in the original two-prime frame

For this section retain $\mathcal G\subseteq\mathcal P$ for which

$$
r_p^\circ=r_p/(3^{v_3(r_p)}5^{v_5(r_p)})\ge B^{\gamma/2}.
$$

The cost is $O(B^{1-\gamma/2}\log^2 B)$ primes. Indeed, for an excluded prime a number $3^i5^j>B^{\gamma/2}$ divides $p-1$, with $3^i5^j\le8B$. There are $O(\log^2 B)$ choices and at most $8B/(3^i5^j)$ multiples for each.

For all nonzero $u$ of sparsity at most $k$ supported there, every real polynomial $D$ of any fixed bounded degree $s$, and **any** two primary charges (including vanishing ones),

$$
\left|\mathbb E\, A_0(n)V_u(n)e(D(n))\right|\ll B^{-c_1}. \tag{3}
$$

Here $c_1>0$ depends on $k,\gamma,s$ and the fixed depth bounds. This bound holds uniformly in $\ell$ since its value has already been absorbed into the two primary charges.

**Proof.** Take $j=\max(3,s)$ differences with stride

$$
L=3^{\lceil v_3(Q_3)/j\rceil}5^{\lceil v_5(Q_5)/j\rceil}
\ll B^{2/j},
\qquad H=\lfloor B^{\gamma/4}\rfloor .
$$

CM-05 supplies $Q_3,Q_5=O(B)$. Each positive shift $iL$ with $1\le i<H$ multiplies a radix exponent's coefficient by $b^{iL}-1$ for the forward multiplicative difference. This follows also for $P(N-n)$ by writing its phase as a unit multiple of $b^n$ modulo the primary modulus. For $p=3,5$, $v_p(b^{iL}-1)=1+v_p(iL)$ by lifting the exponent. Thus $j$ differences erase both primary terms. For $p\in\mathcal G$ no shift can erase its term, since $r_p\mid iL$ would imply $r_p^\circ\mid i$, impossible. After $j$ differences the polynomial contributes a constant.

For clarity, if $f$ has modulus one on an interval of length $M\asymp B$, extend by zero. Averaging its $H$ translates and applying Cauchy–Schwarz on a containing interval of length at most $M+HL$ gives

$$
|\mathbb E_I f|^2
\le (1+HL/M)
\left(H^{-1}+\max_{1\le i<H}
|\mathbb E_{I\cap(I-iL)} f(n+iL)\overline{f(n)}|\right).
$$

In the expansion the two orientations have combined off-diagonal weight $(H-1)/H$, and discarding the overlap-length factor only enlarges the bound. At each of the fixed number of stages at least $B-jHL\ge B/2$ clocks remain for large $B$. At the last stage (1) applies with $\lambda=1/2$. Iterating proves (3). The same proof bounds any sum over a subinterval of the shell, **divided by $B$**, by a power saving. For lengths below $B^{9/10}$ use the trivial bound, and otherwise $jHL=o(B^{9/10})$ suffices.

A direct post-birth application uses $u_p(n)=[p b^{-n}R_n]_p$ on the shell in place of $-f_p$ (and arbitrary fixed residue multipliers). The residue can change only at a multiple of $p$ among addresses $8n-a$, $a=7,4,3,2$. Since $8N/p=O(1)$, a fixed set of $k$ such prime coordinates is piecewise constant on $O_k(1)$ intervals. Use (3) on each nonzero piece. On zero pieces with $D=0$, CM-TILT applies under the CM aperture. This handles true changing charges, including intervals when later injections cancel a prime.

**Empirical projection.** Let $U$ be the span of any $K$ different $V_u$ with $|\operatorname{supp}u|\le k$ supported on $\mathcal G$, possibly including the constant. Under the CM aperture there is $\delta_0>0$ such that for $K\le B^{\delta_0}$,

$$
\big|\mathbb E A_0\,\Pi_U F_0\big|
\le \|\Pi_U\overline{A_0}\|_2
\le \frac{\sqrt K\,\max_u|\mathbb E A_0 V_u|}
{\sqrt{1-(K-1)\mu_k}}=O(B^{-\delta_0/2}). \tag{4}
$$

Indeed the synthesis map has least singular value at least $\sqrt{1-(K-1)\mu_k}$ by the same Gram bound. Apply its adjoint to $\overline{A_0}$ and use (3) at $D=0$, or CM-TILT for $u=0$. Choose $\delta_0$ less than the Gram exponent, $c_1$, and $1/6$. The bound is uniform over adaptive sets of this size, with ordinary empirical orthogonal projection. It holds for $(I-\Pi_m)F_0$ as input as well, since the norm is still at most one. In CM-06, $\mathbb E((I-\Pi_m)A_0)((I-\Pi_m)F_0)=\mathbb E A_0((I-\Pi_m)F_0)$, so (4) can be used **after** the clock cut without assuming the two projections commute. Distinct moving post-birth tapes might coincide on large intervals. The Gram argument in (4) is only for the fixed vectors $u$.

**Hybrid temporal frequencies.** The same power-saving conclusion, after reducing $\delta_0$ if necessary, holds for a span of any $K$ distinct pairs $(u,m)$ using

$$
V_u(n)e(D_u(n)+mn/B),\qquad m\in\mathbb Z/B\mathbb Z.
$$

Pick one polynomial of degree at most $s$ per vector, with $D_0=0$. For identical $u$ and different $m$ the inner product vanishes by complete Fourier orthogonality. For unequal vectors, (3) with trivial primary charges, sparsity $2k$ and degree $\max(1,s)$ bounds every Gram entry. For the pairing with $A_0$, use (3) when $u\ne0$ and CM-TILT otherwise. Apply the same singular value argument. Thus a different frequency can accompany each omitted-prime pattern. The exponent here may be much smaller than CM-07's for the purely temporal dictionary.

## AR-3. Power saving for the total absolute proper-coefficient leakage at late clocks

Use the terminal-calibrated product law of NO-08, applied to the echo. For $p\mid\ell$ the local character is identically one, so the variable $z_p$ is absent. Use only the active bank $\mathcal A$ to define the order of a coefficient. With $w_p=1/(p-1)$, set

$$
M=\sum_{\mathcal A}w_p,\quad s_2=\sum_{\mathcal A}w_p^2,\quad
w_*=\max_{\mathcal A}w_p,\quad
\mu=\max_{p\ne r\in\mathcal A}|\mathbb E v_p\overline{v_r}|.
$$

Empty maxima are zero. For any $|a_n|\le1$, expand

$$
G(z)=\mathbb E\,a_n \prod_{p\in\mathcal A}
\{z_p(1+w_p v_p)-w_p v_p\}=\sum_{S\subseteq\mathcal A}C_S\prod_{p\in S}z_p .
$$

In particular $G(1)=\mathbb E a_n$. This is the exact single-site expectation since the uniform mean over residues excluding $f_p$ is $-w_p v_p$ for a nontrivial local character. The permissible choices of $a$ include the true completed echo and the CM proxy. The same argument treats the original unlagged NO-08 with $\ell=h$.

**Claim.**

$$
|C_{\mathcal A}-\mathbb E a_n|\le
\sum_{S\subsetneq\mathcal A}|C_S|
\le e^{2M}\left(\sqrt{s_2+\mu M^2}+
\frac{s_2}{1-w_*}\right)
\ll B^{-c_2}/\log B \tag{5}
$$

for some $c_2>0$ depending only on $\gamma$. No restriction to a bounded order of the coefficients is required.

**Proof.** For every common tape $T$ the phase-aligned weighted correlations satisfy

$$
\sum_p w_p|\mathbb E T v_p|\le
\|T\|_2\sqrt{s_2+\mu M^2}.
$$

Multiply each correlation by a constant unit scalar to make it nonnegative, apply Cauchy–Schwarz and expand the squared norm of the weighted sum. The diagonal costs $s_2$ and the off-diagonal absolute bound is $\mu M^2$. For a set $R$ of missing variables let $w_R=\prod_{r\in R}w_r$ and put

$$
T_R=a_n \prod_{r\in R}v_r\prod_{q'\in\mathcal A\setminus R}(1+w_{q'}v_{q'}).
$$

This common tape has norm at most $e^M$. For $p\notin R$ the absolute coefficient missing $R\cup\{p\}$ equals

$$
w_R w_p\left|\mathbb E\, T_R v_p/(1+w_p v_p)\right|.
$$

Replacing the inverse by one changes this by at most $w_R w_p^2 e^M/(1-w_*)$. Apply the common-tape inequality over $p\notin R$, then sum over $R$, using $\sum_R w_R\le e^M$. Every proper coefficient occurs at least once. This proves the finite inequality, including the first step by evaluation at $z=1$. Finally $M=O(1/\log B)$, $s_2=O(1/(B\log B))$, $w_*\le1/B$, and (1) at two distinct primes gives $\mu\ll B^{-c}$. Take $0<c_2<\min(1/2,c/2)$.

For the full coefficient alone a second finite bound is useful. Put $V=\prod_p(1+w_p v_p)$ and $Z=\sum_p\log(1+w_p v_p)$ using the local power series. Since $w_*\le1/2$, $|Z-\sum_p w_p v_p|\le s_2$ by the series tail. The Gram estimate gives $\|\sum_p w_p v_p\|_2\le\sqrt{s_2+\mu M^2}$. Since $\Re Z=\log|V|\le M$, integrating $Z\exp(tZ)$ over $0\le t\le1$ yields

$$
|C_{\mathcal A}-\mathbb E a_n|\le \|V-1\|_2
\le \exp(M)\left(\sqrt{s_2+\mu M^2}+s_2\right).
$$

The result survives including the old primes below the order cutoff. Their total weight is $O(B^{2\gamma-1}/\log B)$ by the OR-02 product bound. In the polynomial coefficient $\ell^1$ norm, replacing one active low-order factor by $z_p$ costs at most $2w_p$ before any averaging. Telescoping costs at most that total replacement cost times $\prod(1+2w_p)\le e^{2M_{\rm all}}$. Decrease $c_2$ if necessary. No survival approximation is made for the actual zero seed.

## Crucible and verdict

* (3)–(4) rule out a family of signed sparse contributions from the complementary primes, in the original two-prime chart. They neither bound the complementary prediction error nor control a span of arbitrary dimension. Even at fixed prime count the entire dictionary can be huge.
* (5) controls all proper interactions simultaneously at the true late times $n\asymp B$, where [PT-06](../principia_praeteriti/PRIMES.md) does not transfer its short-clock pairing. It uses pairwise separation rather than a common small rational chart. Its input is uniform over unit tapes, so it also forces the full coefficient to stay near **one** for $a_n=1$. The moving zero-winding CM lock has the same limit when $d=o(B)$ and $h$ is fixed. Neither argument can select the true value of the remaining coefficient.
* Forgetting the active-set restriction gives a false full-coefficient statement. Choose one bank prime $p$ and $d=r_p$. The corresponding $z_p$ is absent, making the nominal coefficient involving it zero even for the constant tape. This is a finite counterexample without a lag-size claim.
* The next test is to bound the signed overlap with the actual complement left after (4), exploiting the literal zero-seed winding. A high Gram rank or the small leakage (5) alone cannot supply it. No selected decay, normality, or physical interpretation is inferred.
