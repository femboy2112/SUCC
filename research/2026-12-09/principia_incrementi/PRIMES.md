# One new primary digit against a shifted complementary word

**PD-1 to PD-7. PROVED LOCAL.** A single primary digit tested against a half-cell shifted complementary reading controls the full Green energy of the selected shell. At $M=16^\ell$ inside the CH-1 aperture, [PD-6](#pd-6-linear-green-energy-bound-from-the-single-shifted-test) gives

$$
 J(\mu_B)\ll \widehat A_8(M)+B^{-\xi}\log(2B)+(\ell/B)^2+1/M.
$$

Here $\widehat A_8$ is a median conditional mutual information in nats across genuine old-prime charts. The shift is a deterministic change to the decoder. PD-6 suffices on its own for the energy implication in PD-4. PD-2 and PD-3 control the stronger moving **branch deficit**, using two offsets or sacrificing resolution. PD-5 identifies the exact stationary obstruction for the unshifted reading. PD-7 reduces the moving test further to **one new primary bit**. Decay of the selected observation is open.

We use the actual old-prime extension of [CH-1](../principia_interferentiae/CHARTS.md) and the rounded information law of [CH-5](../principia_interferentiae/INCREMENTS.md) from [#820](https://github.com/femboy2112/SUCC/commit/3e936ce6e62020e7f18807d886cbf4ac4a0def4a). All logs are natural. Throughout, CH-1 uses its bank of depth-one primes $p>B$ activated by $B$ with $\operatorname{ord}_p(16)\ge B^\gamma$, $0<\gamma<1/2$. Fix $0<\epsilon<1$ and take CH-1's corresponding $\delta,\xi>0$.

## PD-1. An oriented observable and its exact sliding sums

Use $b=16$. For a circle law $\mu$ let $s_m=s_m(\mu)$ be its stochastic rounding law on the $m$-grid. In particular, given $Y$ of law $\mu$, $\lfloor mY\rfloor$ is incremented with probability $\{mY\}$ and the answer reduced modulo $m$. Write $G_m=\log m-H(s_m)$ and $T(Y)=\{bY\}$. On $\mu_B$ the completed phases are $\{b^n(15\pi/16)\}$ for $B<n\le 2B$. The rounded branch deficit of CH-5 is

$$
 K_m(\mu)=G_{bm}(\mu)-G_m(T_*\mu).
$$

Set a coarse resolution $M\ge2$. In the CH-1 ideal law write $S\sim s_{bM}$, $U'$ independent uniform modulo $bM$, $V'=S-1-U'\bmod bM$. Read $U=\lfloor U'/b\rfloor$, $I=U'\bmod b$ and

$$
 V_u=\left\lfloor\frac{[V'+u]_{bM}}b\right\rfloor,\qquad
 A_u(M;\mu)=I_{\rm nat}(I;V_u\mid U).
$$

Here $[\ ]_d$ means least residue and $I_{\rm nat}$ denotes mutual information. In a genuine chart use the primary and complement $bM$-bin counts for $U',V'$ and call the result $A_{u,p}^{\rm obs}$. The complementary readout uses $M$ cells with boundaries shifted by $-u/(bM)$, hence $M$ possible messages. It requires local access to the shifted quantizer. No arithmetic state is translated.

Write $s=s_{bM}$ and define the cyclic histograms

$$
 q_i(k)=\sum_{j=1}^b s_{bk+i+j},\qquad k\bmod M,\quad i\in\mathbb Z.
$$

Under the ideal law $U+V_u\bmod M$ given $I=i,U$ has law $q_{i-u}$, independent of the value of $U$. Thus

$$
 A_u(M;\mu)=\frac1b\sum_{i=0}^{b-1}
 D_{\rm KL}(q_{i-u}\Vert\bar q_u),\quad
 \bar q_u=\frac1b\sum_{i=0}^{b-1}q_{i-u}.
 \tag{1}
$$

The lower summation endpoint 1 comes from the carry. Averaging the overlapping windows assigns the triangular interpolation weights to the central nodes, so $\bar q_0(k)=s_M(k+1)$ exactly. Equivalently, rounding at $bM$ and interpolating back to $M$ reproduces the coarse hats, which are already affine on each fine interval.

The fine joint approximation of CH-1 transfers (1) directly. If $bM\le B^\delta$ with CH-1's exponents, outside at most $\lceil B^\epsilon\rceil$ old primes, simultaneously for these $M$ and all $u$,

$$
 |A_{u,p}^{\rm obs}-A_u(M;\mu_B)|\ll B^{-\xi}\log(2B).
 \tag{2}
$$

Indeed all four entropy terms in the conditional mutual information are deterministic pushforwards of the same pair, with alphabets bounded by $(bM)^2$. TV contracts and the elementary maximal-coupling entropy bound applies. The same estimate holds for $\widehat A_u$, the median of the empirical information values. The exceptional prime assertion uses AR-1 via CH-1. No independence of the two actual words has been imposed.

## PD-2. Two neighboring quantizers give a linear upper bound

For $b\mid M$ and $\mu=\mu_B$,

$$
 K_{M/b}(\mu_B)
 \le C_b\big(A_0(M;\mu_B)+A_1(M;\mu_B)\big)
       + h_2(1/B)+\frac{\log M}{B},
 \tag{3}
$$

for example with $C_b=16b^3(b+1)^2$. For an invariant law the endpoint terms vanish. Thus, up to (2), this controls the branch deficit with one additional primary digit and **two separate coarse quantizers** of the complementary coordinate. No conditional dependence between the two new digits needs estimating.

**Proof.** Write $d(P,Q)=\|\sqrt P-\sqrt Q\|_2$ and $\sigma$ for unit cyclic translation. Jensen's inequality applied to $\sum\sqrt{P Q}$ gives $d^2\le D_{\rm KL}$. Compare $\bar q_0$ to its translate through $q_0$ and $q_{-1}$, using $q_{-1}(k)=q_{b-1}(k-1)$. The two external distances together cost at most $\sqrt{2b A_0}$ by (1). The middle distance costs at most $\sqrt{2b A_1}$ by comparison through $\bar q_1$. Consequently for $r=s_M$,

$$
 d^2(r,\sigma r)\le4b(A_0+A_1).
$$

To convert this to entropy, let $w_{kj}$ be the probability of rounding $j/M$ to $k/(M/b)$ at the coarser scale. Its column sums are 1, row sums $b$, and positive entries at least $1/b$. Put $p_k=\sum_j w_{kj}r_j=s_{M/b}(k)$. The chain rule for the joint laws $w_{kj}r_j$ and $w_{kj}/M$ gives

$$
 G_M-G_{M/b}=\sum_{k:p_k>0} p_k D_{\rm KL}
 \big((w_{kj}r_j/p_k)_j\ \Vert\ (w_{kj}/b)_j\big).
$$

The conditional likelihood ratio is at most $b^2$ on its support. Thus each KL is at most $(b+1)^2$ times the squared distance $d^2$, by $D_{\rm KL}\le\chi^2$ and factoring the difference of squares. The weighted sum of those distances is

$$
 \sum_{kj}w_{kj}(\sqrt{r_j}-\sqrt{p_k/b})^2
 \le 2\sum_{kj}w_{kj}(\sqrt{r_j}-\sqrt{r_{bk}})^2
 \le 4b^2 d^2(r,\sigma r).
$$

For the first inequality the distance from a nonnegative variable to its root mean square has second moment at most twice the variance. For the second, every positive edge has a path of length at most $b$ from $bk$ to $j$ on the grid. Apply Cauchy–Schwarz along it, use the row mass $b$, and note that each unit edge lies in at most two adjacent interpolation neighborhoods. For a single coarse cell, use paths forward from 0 of lengths $0,\ldots,b-1$. Finally $T_*\mu_B$ differs from $\mu_B$ by at most one sample in TV. Apply the finite entropy continuity bound to their coarse rounding laws for $B\ge2$. This proves (3).

## PD-3. One half-cell shift suffices with a scale loss

Take $M=b^\ell$, $m=b^l$, $1\le l\le\ell$. Then

$$
 \boxed{\displaystyle
 K_{m/b}(\mu_B)\ll_b
  \omega(\sqrt{A_8(M;\mu_B)}+\ell/B)+(m/M)^{1/4}
 +h_2(1/B)+(\log M)/B .} \tag{4}
$$

Here $\omega(t)=t\log(e/t)$ on $(0,1]$, extended by 0 at 0 and by 1 above 1. The same estimate holds for invariant $\mu$ after removing the shell endpoint errors. The exponents are sufficient here and no optimality is claimed.

**Proof.** For a scale $n$ let $v^{(n)}_i(j)=s_{bn}(bj+i)$, $0\le i<b$, $j\bmod n$. Use $\nabla_r x(j)=x(j+r)-x(j)$. Subtracting consecutive windows in (1) gives

$$
 q_{i+1-u}(k)-q_{i-u}(k)=s_{bk+i-u+1+b}-s_{bk+i-u+1}.
$$

For $i=0,\ldots,b-2$ this covers each row except index $-u\bmod b$. Pinsker and Cauchy–Schwarz therefore give

$$
 D_M^*:=\sum_{i\ne8}\|\nabla_1 v_i^{(M)}\|_1
 \le 2b\sqrt{2A_8(M;\mu_B)}.
$$

At any intermediate scale $n=M/b^j$ fold indices modulo $bn$ in the fine law. This gives exactly $s_{bn}(T^j_*\mu_B)$ by commutation of rounding with radix push. Each row variation contracts under folding. The shell shift differs by TV at most $j/B$, so

$$
 D_n^*\le 2b\sqrt{2 A_8}+4\ell/B=:\rho .
$$

For an invariant law take the second term zero. The missing row $a_n=v^{(n)}_8$ obeys the exact interpolation identity

$$
 a_n(j)=\sum_{i=0}^{15}\left[
 (1-i/16)v_i^{(16n)}(16j+8)
 +(i/16)v_i^{(16n)}(16j+7)
 \right]=g_n(j)+(L a_{16n})(j),
$$

where $g_n$ comprises all $i\ne8$ and $(Lx)(j)=(x(16j+8)+x(16j+7))/2$. Crucially $\|L\|_{\ell^1\to\ell^1}\le1/2$ since the sampled positions are distinct. Keep the exact sampling locations in the other terms. The iterate $L^r$ is an average of restrictions to progressions of step $b^r$ with fixed offsets. Thus in $L^r g_{b^r m}$ each known finer row $v_i^{(b^{r+1}m)}$ contributes through a convex combination of progressions of step $b^{r+1}$. For each such progression, the $\ell^1$ variation along it is at most the full row variation. Indeed the paths from one sampled index to the next partition the cyclic sequence of unit edges. Applying this estimate to each row and then summing gives $\|\nabla_1 L^r g_{b^r m}\|_1\le\rho$. Iterating through $k\le\ell-l$ levels yields

$$
 \|\nabla_1 a_m\|_1 \le
 k\rho+2\|L^k a_{b^k m}\|_1\le k\rho+2^{1-k}.
$$

For $0<\rho<1$ take $k=\min(\ell-l,\lceil\log_2(1/\rho)\rceil)$. If $\rho=0$ use every level, and for $\rho\ge1$ use the trivial bound. The resulting total row variation including $D_m^*$ is $O_b(\omega(\rho)+(m/M)^{1/4})$ since $\log_{16}2=1/4$. Coarsening by stochastic interpolation sends a shift by $b$ at resolution $bm$ to one unit at $m$. Hence

$$
 d^2(s_m,\sigma s_m)\le\|s_m-\sigma s_m\|_1
 \le\sum_i\|\nabla_1 v_i^{(m)}\|_1.
$$

The entropy conversion in PD-2 at scale $m$ proves (4). The contraction comes from the two weights at indices $16j+7$ and $16j+8$ in the missing row. No positive-entropy assumption is needed.

## PD-4. A narrower estimate that still has to be proved

Choose $M_B=b^{\ell_B}\to\infty$ with $bM_B\le B^\delta$ inside CH-1. If on all sufficiently large dyadic shells

$$
 \widehat A_8(M_B)\longrightarrow0,
$$

then $\pi$ is normal in base 16. Indeed take $m=b^{\lfloor\ell_B/2\rfloor}$, apply (2) and (4), then CH-5's primitive energy lower bound. Conversely normality implies convergence of this test for every fixed $M$ by continuity of the rounding hats and (2). A sufficiently slowly growing schedule therefore exists under normality. The existence version is an equivalence. The new independent estimates are (3) and (4), including the reason the half-cell shift can remove a blind spot in a directional test.

The target is now to control the ability to predict **one new primary subdigit from a shifted coarse complementary reading given the coarse primary**, using the literal seed. By (1) one may equivalently compare the $b$ shifted windows in TV. Indeed their joint law with the uniform subdigit is within their mean TV of its independent version, and conditional entropy continuity with the subdigit alphabet fixed costs $h_2(\tau)+\tau\log b$ at distance $\tau$ by coupling the two subdigit laws conditional on the window output. The tuples in (2) give the same limiting test. The proof so far pays the observation transfer and the one missing residue class. It does not prove cancellation between the $b$ windows of the actual source.

## PD-5. Why omitting the shift leaves exactly a stationary atom

For a $T$-invariant probability $\mu$ the following are equivalent.

1. $A_0(b^\ell;\mu)\to0$ along some unbounded sequence of depths.
2. $\mu=\alpha\,dx+(1-\alpha)\delta_0$ for some $0\le\alpha\le1$.

To prove necessity use the row variation argument of PD-3 with $u=0$, missing row 0. By folding and invariance, at every fixed $n=b^l$ all rows $i=1,\ldots,b-1$ are constant in $j$. Let $\psi(y)=\min(1,b\|y\|_{\mathbb T})$ and $q=\int\psi\,d\mu$. The sum of interior rounding hats in the $j$th coarse interval equals $\psi(T^l y)$ there and vanishes outside it, including boundaries. Invariance thus gives

$$
 \int_{[j/n,(j+1)/n)} \psi(T^l y)\,d\mu(y)=q/n .
$$

Every such interval has mass at least $q/n$, so $\mu\ge q\,dx$ by approximating nonnegative continuous functions uniformly by nonnegative grid step functions. Subtract the maximal Haar component $\alpha\,dx$ in the positive measure order. The residual retains invariance and the constant-row property by linearity. It must have zero integral against $\psi$, since otherwise it would dominate additional Haar mass by the same reasoning. This places the residual at 0. Conversely either component gives windows $q_i$ independent of $i=0,\ldots,b-1$, and the window equality is linear. In particular a point mass at 0 has $A_0=0$ but $A_8=\log2$ at every $M\ge2$ by (1), since exactly half the subdigits cross a cell edge. Its branch deficit is $\log16$.

For actual dyadic shells, vanishing of $\widehat A_0(b^{\ell_B})$ within (2) with $\ell_B\to\infty$ forces every weak sublimit to have the displayed mixture form. Fold first to a fixed $l$, paying $4\ell_B/B$ in variation before passing to the limit. The hats are continuous even at atoms, and invariance of a sublimit follows from the endpoint bound. No moving resolution is passed through weak convergence. This demonstrates exactly which spurious mode the half-cell test must exclude. No countermodel here is asserted to realize the literal zero-seeded orbit.
## PD-6. Linear Green energy bound from the single shifted test

There is a sharper way to recover the actual circle energy, with no intermediate resolution and no logarithmic loss. For $M=b^\ell$, $\ell\ge1$,

$$
 \boxed{\displaystyle J(\mu_B)\ll_b A_8(M;\mu_B)
       +(\ell/B)^2+1/M .} \tag{5}
$$

The same estimate holds for invariant $\mu$ without the endpoint term. The constant is independent of the shell, the resolution, and the remaining Fourier spectrum. More precisely, with $e(t)=\exp(2\pi i t)$ and $\widehat\mu(h)=\int e(hy)\,d\mu(y)$ we have for all nonzero integer $h$

$$
 |\widehat\mu_B(h)|\ll_b
 \sqrt{A_8(M;\mu_B)}+\ell/B+(|h|/M)^{3/4}. \tag{6}
$$

**Proof by two readings of the same Fourier coefficient.** Use PD-3's rows at $M$ and set
$\eta=\sqrt{A_8(M;\mu_B)}+\ell/B$. For $xM\in\mathbb Z$ put $V_i(x)=\sum_{j\bmod M}e(xj)v_i^{(M)}(j)$. By the row variation estimate,

$$
 \sum_{i\ne8}|V_i(x)|\ll_b\eta
 \quad\text{when}\quad \|x\|_{\mathbb T}\ge b^{-2}.
$$

Indeed multiplication by $1-e(-x)$ gives a transform of unit differences. The missing row obeys a different estimate. Coarsen $s_{bM}$ to $s_M$ in the first sum below and fold it to $s_M(T_*\mu_B)$ in the second. For $zM\in\mathbb Z$ their transforms at frequency $zM$ differ by at most $2/B$, so

$$
 \left|\sum_i(1-i/b+(i/b)e(z))V_i(z)
       -\sum_i e(iz)V_i(bz)\right|\le2/B .
$$

For $b^{-2}\le |x|\le1/2$ choose $z=(x-8\operatorname{sgn}(x))/16$. Then $bz=x\bmod1$ and $15/32\le |z|\le1/2$. If $zM$ is integral, both sets of known rows are controlled and the missing coefficient in the first sum has modulus $|\cos\pi z|\le\sin(\pi/32)<1/10$. Hence

$$
 |V_8(x)|\le \tfrac1{10}|V_8(z)|+O_b(\eta).
$$

For $1\le |h|\le M/b$ choose $j=1+\lceil\log_b|h|\rceil$ and start at $x=h/b^j$. This allows $\ell-j$ iterations since each step adds at most one radix place. Use $|V_8|\le1$ at the end. As $10^{-1}\le b^{-3/4}$ and $b^j\le b^2|h|$, the transform of the full **fine** law at $w=xM$ satisfies

$$
 \left|\sum_{a\bmod bM} e(wa/(bM))s_{bM}(a)\right|
 =\left|\sum_i e(ix/b)V_i(x)\right|
 \ll_b \eta+(|h|/M)^{3/4}=:d_h
$$

where $d_h$ denotes just the sum on the right.

**Removing the interpolation aliases.** Write $r=x/b=h/b^{j+1}$ and
$a_t=(\sin(\pi(r+t))/(\pi(r+t)))^2$. The fine transform just bounded equals

$$
 \sum_{t\in\mathbb Z} a_t\widehat\mu_B(w+t bM)
 =\sum_{t\in\mathbb Z}a_t\widehat\mu_B(h+t b^{j+1})+O(\ell/B).
$$

For the first identity interpolate the grid character linearly between successive nodes. Each normalized triangular hat is the convolution of two equal boxes up to scale, giving the squared sinc factor. Summing its translates against the grid character leaves only frequencies congruent to $w$ modulo $bM$. The Fourier series converges absolutely and evaluating at zero gives $\sum_t a_t=1$. The second identity uses $w+t bM=b^{\ell-j}(h+t b^{j+1})$ and the shell endpoint bound. For an invariant law this replacement is exact.

To absorb all other frequencies simultaneously, let $X=\sup_{h\ne0}|\widehat\mu_B(h)|/d_h$, finite for each $M$. For $|h|>M/b$ the ratio is at most $b^{3/4}$. In the remaining range $0<|r|\le b^{-2}$, so $a_0\ge1/2$. No alias index $h+t b^{j+1}$ is zero, and for $t\ne0$ we have

$$
 a_t\le4r^2/t^2,\qquad
 d_{h+t b^{j+1}}/d_h\le (2|t|/|r|)^{3/4}.
$$

The weighted sum of the nonzero alias coefficients is therefore at most $80|r|^{5/4}<1/8$, using $\sum_{t\ge1}t^{-5/4}\le5$. Isolate $t=0$ to obtain $|\widehat\mu_B(h)|/d_h\le C_b+X/4$. Taking the supremum proves (6). Finally sum squared moduli with weights $1/(2\pi^2 h^2)$ as in CH-3. The $|h|\le M$ part costs $O_b(\eta^2+M^{-3/2}\sum_{h\le M,\ h>0}h^{-1/2})$, and the tail is $O(1/M)$. This proves (5).

In particular (2) transfers (5) to the empirical median with additive error $O(B^{-\xi}\log(2B))$. Every fixed positive energy on the selected shell forces a comparably sized one-sided information cost at **every** sufficiently fine radix level within the aperture, with a constant depending only on $b$. The next target is to bound the signed differences in (1) at the literal seed. This requires an arithmetic estimate beyond these deterministic implications.

## PD-7. A single new primary bit suffices

The first binary digit of $I$ already suffices for the moving test. Keep $b=16$. Let $H=\mathbf1_{I\ge8}$, and put

$$
 P_u(M;\mu)=I_{\rm nat}(H;V_u\mid U).
$$

Use $\widehat P_u$ for the corresponding empirical median. The same transfer bound (2) holds since $H$ is a deterministic function of the fine primary reading. In fact the input pair at resolution $2M$ suffices for $u=0,8$. The two subbins determine $H$ and whether the shifted complementary cell advances by one. The proof below works within the original $bM\le B^\delta$ aperture.

**Exact cancellation.** Put $e_n(j)=s_{2n}(2j)$, $o_n(j)=s_{2n}(2j+1)$ for $j\bmod n$. The two conditional laws of $U+V_8\bmod M$ given $H$ have difference

$$
 \frac18\sum_{i=0}^7(q_{i-8}(k)-q_i(k))=e_M(k)-e_M(k+1). \tag{7}
$$

Indeed the net weights on fine offsets $-7,\ldots,7$ around $bk$ are $1-|i|/8$ at offset $i$, with their negatives around $b(k+1)$. These are exactly the even interpolation hats on the $2M$ grid. The identity also follows by reading the comparison law directly at $2M$. For $u=0$ the difference is instead $o_M(k)-o_M(k+1)$.

**Quantitative branch estimate.** Let $M=b^\ell$, $m=b^l$ with $1\le l\le\ell$. For $0\le k\le\ell-l$,

$$
 K_{m/b}(\mu_B)\ll_b
 8^k\big(\sqrt{P_8(M;\mu_B)}+\ell/B\big)
 +(15/16)^k+h_2(1/B)+(\log M)/B . \tag{8}
$$

To prove it, the conditional information is the mean of the two KL divergences to their midpoint. Pinsker and (7) give $\|\nabla_1 e_M\|_1\le\sqrt{8P_8}$. At each $n=M/b^r$ down to $m$, folding modulo $2n$ preserves parity, so as in PD-3

$$
 \|\nabla_1 e_n\|_1\le\sqrt{8P_8}+4\ell/B=:\lambda.
$$

For the odd row, interpolate $s_{32n}$ back to $s_{2n}$. The target center $2j+1$ has fine index $32j+16$. Therefore

$$
 o_n(j)=\sum_{a=-15}^{15}(1-|a|/16)\,
 s_{32n}(32j+16+a)=g_n(j)+(L o_{16n})(j).
$$

Here $g_n$ uses even $a$ and $L$ uses odd $a$. In particular
$(Lx)(j)=\sum_{a\ {\rm odd},\,|a|<16}(1-|a|/16)x(16j+(15+a)/2)$.
Each input index occurs exactly once, with weight at most $15/16$, giving $\|L\|_{1\to1}\le15/16$. Both the even and odd weight sums equal 8. Thus $L^r g_{b^r m}$ is a nonnegative combination, of total weight $8^{r+1}$, of restrictions of $e_{b^{r+1}m}$ to progressions of step $b^{r+1}$. The same partition of cyclic paths as in PD-3 bounds its variation by $8^{r+1}\lambda$. This gives

$$
 \|\nabla_1 o_m\|_1\le
 \lambda\sum_{r=0}^{k-1}8^{r+1}+2(15/16)^k .
$$

Adding the even variation bounds $\|\nabla_1 s_m\|_1$ by interpolation from $2m$ to $m$. The PD-2 entropy conversion proves (8). All shell endpoint terms may be dropped for invariant measures.

**Moving criterion.** If $\widehat P_8(b^{\ell_B})\to0$ on dyadic shells for some $\ell_B\to\infty$ inside the aperture, then $\lambda\to0$. Take $l=\lfloor\ell_B/2\rfloor$ and
$k=\min(\ell_B-l,\lfloor\tfrac12\log_8(1/\lambda)\rfloor)$ for large $B$, with the first entry chosen when $\lambda=0$. Then $k\to\infty$ and $8^k\lambda\to0$. Thus $K_{m/b}\to0$, proving normality by CH-5. Conversely, the existence of such a schedule follows under normality exactly as in PD-4, also by $P_8\le A_8$. The stronger single-digit information retains PD-6's linear energy bound. No such rate for the one-bit test is asserted.

**Stationary check.** The one-bit test with no shift admits exactly the same invariant false positives as PD-5. In fact vanishing along unbounded depths forces all odd rows constant at fixed scales by (7)'s unshifted version and folding. Summing the odd hats in a coarse cell gives PD-5's argument with $\psi(y)=2\|y\|_{\mathbb T}$. The residual is supported at 0. With the half shift, the corresponding even hats are centered at $j/n$ and supported within $1/(2n)$ of that point. Their sum is $1-2\|T^l y\|_{\mathbb T}$ for $n=b^l$. Constant even rows therefore imply domination of Haar by the same argument on centered cells, using uniform approximation on these partitions as $n\to\infty$. After maximal Haar subtraction, the residual would be supported at $1/2$. Invariance excludes this since $T(1/2)=0$. These fixed-scale checks agree with the moving bound without interchanging weak limits and growing resolutions.

## Finite controls. OBSERVED

Run `python primes_probe.py` here and compare its output to [the receipt](primes_receipt.json). The [probe](primes_probe.py) uses exact integer and rational arithmetic.

* At $M=16$, 576 conditional histograms agree with the window formula on an atom, a flat grid, and an asymmetric law. The asymmetric control detects both omitting the unit carry and reversing offset 1. The atom at 0 gives bin 15 on every unshifted subdigit, then splits evenly between bins 0 and 15 after the half-cell shift.
* A five-point invariant orbit at $M=4096$ checks the folding and interpolation identity coefficient by coefficient, including the sign of the Fourier phase. The bit controls verify both window identities on all three laws and the odd-row interpolation at 272 indices. The two inverse paths from frequencies $\pm256$ test both signs of the contraction.
* On the zero-seeded rational recurrence before the completion tail at $B=128$, $Q=30375$ and $p=131$, all 128 terminal carry checks pass. Reversing the complement sign breaks 127 of them. The half-cell readout changes 71 complementary bins. This does not certify the asymptotic good-chart estimate for this particular prime.

These controls check finite identities and conventions. None extrapolates a rate of decay from the sample.
