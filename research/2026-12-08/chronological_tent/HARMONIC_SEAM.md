# Harmonic cutoffs and the scale of a true BBP lag

Use Main XXVII's [selected-pair definitions](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md). Write $R_n=r(n+1)=4/(8n+1)-2/(8n+4)-1/(8n+5)-1/(8n+6)$, $T_n=\sum_{k\ge0}16^{-k-1}R_{n+k}$, and $g_{n,l-n}=(R_n-R_l)/15$. For $l>n$, the true moving center is $T_n-T_l>0$. The statements about the locked comparison use seed $-\pi/16$. All the forcing and tail identities hold at the selected zero seed too.

## Which cutoff has an Euler constant?

Put $c=(4,-2,-1,-1)$ on $j=(1,4,5,6)$. The ordinary sum and the clock-weighted sum are different channels of the same four lanes. [HA-06](../../2026-12-06/interferentia_harmonica/ARITHMETIC.md) gives the ordinary sum. [TS-10](../../2026-11-06/triangle_signed_return/FIRST_MOMENT_THEOREM.md) gives the one-ended first moment in the one-based clock as $(15/64)H_N+C-E_N$ with an explicit silver-ratio constant and $E_N=O(1/N)$. Thus a log-subtracted first moment retains $15\gamma/64$. Shifting to the zero-based moment $\sum_{n=0}^{N-1}nR_n$ subtracts the ordinary source mass. It leaves the coefficient of Euler's constant unchanged. These are source identities regardless of the digit law.

For the two-ended shell $B\le n<l<C$, put $m=C-B$, $w_n=B+C-1-2n$, and $G=512\sum_{n<l}g_{n,l-n}$. Grouping pairs, then using the digamma recurrence, gives a *finite rational* harmonic expression
$$
 G=\frac{512}{15}\sum_{n=B}^{C-1}w_n R_n
  =\frac{64}{15}\sum_j c_j(B+C-1+j/4)
          [\psi(C+j/8)-\psi(B+j/8)] .
$$
Indeed $w_n/(8n+j)=(B+C-1+j/4)/(8n+j)-1/4$, and the constant terms sum to zero. Each digamma difference is exactly an interval harmonic sum. Each cancels its additive Euler constant already at finite endpoints. At any fixed lag, the sum of centers is $1/15$ times the first $h$ injections of the shell minus the last $h$, even when the two end blocks overlap. The fixed-width tent itself remains a signed occupation of the actual cofactor phases. [Digamma recurrence](https://dlmf.nist.gov/5.5.E2) · [Digamma asymptotic](https://dlmf.nist.gov/5.11.E2)

## The full-shell locked deficit through its first lattice correction

Define $D=512\sum_{B\le n<l<C}(T_n-T_l)=512\sum_{n=B}^{C-1}w_nT_n$. On the locked seed the raw phases are $-T_n\bmod1$. Thus $D$ is the full ordered, off-diagonal deficit from the maximum tent height once all separations are below $1/16$. The cofactor projection changes it by at most $256m(m-1)/H_B$, negligible at every algebraic order for fixed shell ratio. The finite exact correction to $G$ is nonnegative.
$$
 G-D=\frac{512}{15}\sum_{k=1}^{m-1} k(m-k)
       (T_{B+k-1}-2T_{B+k}+T_{B+k+1}).
$$
Indeed $15T_n=R_n+T_{n+1}-T_n$. Summation by parts gives $(15/512)(G-D)=(m-1)(T_B+T_C)-2\sum_{B<n<C}T_n$. A second difference of $k(m-k)$ gives the displayed curvature sum. The integral below proves strict convexity of $T_n$. The formula prices the residual from replacing the full future by the first fresh injection.

For $s=C/B$ in a fixed compact subinterval of $1<s<\infty$, write $F(s)=8(s-s^{-1}-2\log s)$, $J(s)=(s-1)^3/(2s^2)$. Then
$$
 D=F(s)+J(s)/B+O(B^{-2}),\qquad
 G=F(s)+(31/15)J(s)/B+O(B^{-2}).
$$
This gives $12-16\log 2+1/(8B)+O(B^{-2})$ for the true doubling-shell deficit. The rational center exceeds it by $2/(15B)+O(B^{-2})$. In log-scale $t=\log s$, the leading term is $16(\sinh t-t)$. The figure $12-16\log2$ is recovered at $s=2$. The coefficients at order $1/B$ concern the full shell. On the PS far mask the omitted near pairs must be subtracted first. Its inherited $o(1)$ error alone cannot preserve a $1/B$ coefficient.

Proof. Direct partial fractions at infinity give $R_n=15/(64n^2)-89/(512n^3)+O(n^{-4})$, and the Laplace representation below gives $T_n=1/(64n^2)-7/(512n^3)+O(n^{-4})$. For $A_n=a_2 n^{-2}+a_3 n^{-3}+O(n^{-4})$, the trapezoidal formula at the two endpoints yields
$$
 \sum_{n=B}^{C-1} w_n A_n
 =a_2(s-s^{-1}-2\log s)+(a_2+a_3)J(s)/B+O(B^{-2}).
$$
The leading lattice sum literally contains the ordinary harmonic numbers:
$$
 \sum_{n=B}^{C-1}\frac{w_n}{n^2}
 =(B+C-1)\big(H^{(2)}_{C-1}-H^{(2)}_{B-1}\big)
       -2\big(H_{C-1}-H_{B-1}\big).
$$
Here $H^{(2)}_k=\sum_{j=1}^k j^{-2}$. Taking both endpoints to infinity together produces $\log(C/B)$ from the final difference, with no Euler constant. In detail, integrate $f(u)=(1+s-2u)u^{-2}$ on $[1,s]$. The left-sum endpoint term $(f(1)-f(s))/2$ less $\int_1^s u^{-2}du$ is $J(s)$, and $\int_1^s(1+s-2u)u^{-3}du=J(s)$ as well. The smooth coefficients have bounded derivatives on the declared compact range. Substitute the coefficients of $T_n$ or $R_n/15$.

## Where the Oily–Macaroni readout actually lives

The positive source tail admits an exact probability experiment. Put
$$
 K(v)=\frac{\sum_j c_j e^{-jv}}{16-e^{-8v}},\qquad
 T_n=\int_0^\infty e^{-8nv}K(v)\,dv .
$$
For $v>0$, the numerator is $4e^{-v}-2e^{-4v}-e^{-5v}-e^{-6v}>0$. Integration termwise after expanding the geometric denominator proves the formula. At zero $K(v)=v-7v^2/2+O(v^3)$. At infinity it decays exponentially. This gives the coefficients of $T_n$ directly. Also, an integer shift multiplies the Laplace kernel by $e^{-8v}$, giving the convexity used above.

On the positive true lag $T_n-T_{n+h}$, normalize the same kernel after multiplication by $1-e^{-8hv}$ and observe $Y=8nv$. This operation is an explicitly declared auxiliary magnitude measurement on the analytic representation of the rational forcing. It applies at any seed. With $\alpha=h/n$ and $s=1+\alpha$, define the reference law
$$
 dP_\alpha(y)=\frac{y e^{-y}(1-e^{-\alpha y})}{1-s^{-2}}\,dy,\quad y>0.
$$
The limit at $\alpha=0$ is Gamma of shape three and rate one. The limit at $\alpha=\infty$ is Gamma of shape two and rate one. For every $0<\alpha<\infty$,
$$
 L_\alpha(t)=E_\alpha e^{-tY}
 =\frac{(1+t)^{-2}-(s+t)^{-2}}{1-s^{-2}},\qquad
 E_\alpha\log Y=1-\gamma+\frac{\log s}{s^2-1}.
$$
These follow from the elementary Gamma integrals and their derivative in the shape variable. In particular the one-ended log moment retains $-\gamma$. This expectation and the unweighted signed shell sum measure different observables.

Take $\lambda=\varphi^{-1}$ and the existing [Oily observer](../../../docs/OPERATIONAL_TRIANGLE.md), whose separate offspring iteration selects its golden Laplace rate. Its reading $F_\lambda(y)=\log y-e^{-\lambda y}$ on the true lag has the limiting curve
$$
 \Omega(\alpha)=1-\gamma+\frac{\log(1+\alpha)}{(1+\alpha)^2-1}-L_\alpha(\lambda).
$$
It decreases strictly from $3/2-\gamma-\lambda^3$ to $\lambda-\gamma$. For $0<a<b$, the ratio $(1-e^{-by})/(1-e^{-ay})$ is strictly decreasing in $y>0$, since $x/(e^x-1)$ decreases. Thus $P_b$ favors smaller readings of the increasing $F_\lambda$, proving strictness by the covariance inequality. A single tail, or the separated-clock limit $h/n\to\infty$, recovers the historical [Oily constant](../../2026-10-27-ravel-prime-ladder/CONSTANT_REGISTRY_OILY_MACARONI.md). Within a doubling shell $h/n<1$, hence $\Omega(1)<\Omega(\alpha)<\Omega(0)$. The fixed-lag end has one extra power of $y$, supplied by the signed difference of two neighboring clock tails.

The analytic readout is uniformly calibrated even at short lags. For $F=1,\log y,e^{-ty}$ at fixed $t\ge0$, or their linear combinations, its true expectation obeys
$$
 E_{n,h}F=E_\alpha F-\frac7{16n}\operatorname{Cov}_\alpha(F,Y)+O_F(n^{-2}),
 \qquad \alpha=h/n.
$$
Indeed replace $(8n)K(y/(8n))$ by $y-(7/(16n))y^2+O(y^3/n^2)$, with a global remainder since $K$ decays at infinity. For $0<\alpha\le1$, $1-e^{-\alpha y}\le\alpha y$, and $1-(1+\alpha)^{-2}\ge 3\alpha/4$; for $\alpha\ge1$ the denominator is at least $3/4$. Exponential moments of the error times $1+|\log y|$ are finite uniformly. Divide numerator by its normalizing expansion to obtain the covariance. This proof also applies with the lag multiplier replaced by one for the single tail. It makes no independence assumption about the selected chronological phase. A signed occupation estimate for that phase remains open.

## A finer rational center from the same two fresh injections

The kernel for the rational moving center $g=(R_n-R_{n+h})/15$ is precisely the kernel for $\theta=T_n-T_{n+h}$ multiplied by
$$
 \frac{16-e^{-8v}}{15}=1+\frac{1-e^{-Y/n}}{15}.
$$
This is an exact positive change of measure. In particular
$$
 \frac g\theta=1+\frac{E_{n,h}(1-e^{-Y/n})}{15}
 =1+\frac{\mu(\alpha)}{15n}+O(n^{-2}),\qquad
 \mu(\alpha)=\frac{2(1-s^{-3})}{1-s^{-2}}=
       \frac{2(s^2+s+1)}{s(s+1)},\quad s=1+h/n.
$$
The last identity uses the first moment of $P_\alpha$. The same uniform moment proof as above applies to $Y$ and $Y^2$; $|1-e^{-u}-u|\le u^2/2$ for $u\ge0$. Hence the clock-corrected center $g/(1+\mu(h/n)/(15n))$ is a rational number using the same two fresh injections and has error $O(\theta/n^2)$. For $1\le h\le n$ this is $O(h/n^5)$, since the integral for $\theta$ gives $\theta\ll h/n^3$. Even a short lag retains this accuracy. When used on the actual cofactor grid, its additional real-to-grid uncertainty remains at most $1/H_B$. On any increasing readout $F$ with finite expectations, passing from the true to the rational-center law changes its mean by exactly
$$
 \frac{\operatorname{Cov}_{n,h}(F(Y),\,1-e^{-Y/n})}
 {15+E_{n,h}(1-e^{-Y/n})}.
$$
For the Oily reading this is strictly positive at every finite $n,h$. Moreover the weight of the rational-center law relative to $P_\alpha$ is proportional to
$$
 \frac{1}{v}\sum_j c_j e^{-jv}
 =e^{-v}\left(2\int_0^3e^{-uv}\,du+\int_0^4e^{-uv}\,du+\int_0^5e^{-uv}\,du\right).
$$
It decreases strictly in $v$. Therefore for the increasing Oily reading the exact finite ordering is $E_\theta F_\lambda<E_g F_\lambda<E_\alpha F_\lambda$. For each decreasing Laplace test $e^{-tY}$ with $t>0$ both inequalities reverse. Rational $t$ with integer $n(1+t)$ permits a second arithmetic test. Its true expectation is $(T_{n(1+t)}-T_{n(1+t)+h})/(T_n-T_{n+h})$.

Fixed higher orders can also be obtained using rational arithmetic. If $K(v)=\sum_{j=1}^{p}k_jv^j+O_p(v^{p+1})$, each $k_j$ is rational by the exponential power series. The true center has expansion
$$
 \theta=\sum_{j=1}^p k_j j!(8n)^{-j-1}(1-s^{-j-1})
       +O_p\big(n^{-p-2}(1-s^{-2})\big).
$$
The polynomial error bound is global because $K$ is bounded beyond the Taylor neighborhood. To see the stated lag factor, integrate the remainder using $1-e^{-\alpha y}\le\min(1,\alpha y)$, as above. This gives a rational center of relative error $O_p(n^{-p})$ uniform in $h\ge1$. The constants depend on fixed $p$; no estimate for growing $p$ follows from this statement. Such numerical localization can narrow the arithmetic question. It does not select a residue or bound its recurrence.

The probe compares full pairs, harmonic endpoints, and discrete curvature over 16 shells. In nine other shells it computes rigorous finite intervals for the scaled first lattice coefficient. At $B=32$, $C/B=3/2$ the true scaled coefficient is only 0.172–0.173; an initial trial expecting it within 0.25 of its limit already at that shell failed. The asymptotic is proved above. The five smooth Oily integrals in the receipt are floating quadrature diagnostics; separate rational tail enclosures test the strict Laplace ordering.

[Arithmetic and analytic controls](harmonic_seam.py) · [Receipt](harmonic_seam_receipt.json)
