# Analytica — selected Abel loss and arithmetic of the anti-diagonals

## Source and conclusions

All selected quantities use the literal $U_0=0$ and four signed BBP lanes pinned in PR #772. Write $b=16$, $R_n=15U_n$, $x_n=\{R_n\}$, and $y_n=\{b^n\beta\}$ with $\beta=15\pi/16$. The authenticated Oily tail gives $R_n=b^n\beta-15T_n$ and $\sum_{n\ge0}T_n<\infty$. Use $K(x)=B_2(\{x\})$, $K_*(x)=K(x)-b^{-2}K(bx)$, and $C=K_*(0)=85/512$. On $|z|<1$ put
$$
G(z)=\sum_{i,j\ge0}z^{i+j}K(x_i-x_j),\qquad
A(z)=\sum_{i,j\ge0}z^{i+j}K_*(x_i-x_j).
$$
Their rational Taylor coefficients are $G_n$ and $a_n$. The selected problem is $(1-q)^2 A(q)\to0$ as $q\uparrow1$, equivalent to base-16 normality. [PR #772, commit 49ab826](https://github.com/femboy2112/SUCC/tree/49ab8267f9dc0dc9c7e32306d4194f743c80f5a4) · [#770 SS-02–04](https://github.com/femboy2112/SUCC/blob/c45d32871662c1d386dfb193889c2d55b0e140aa/research/2026-12-08/principia_sufficientia/PROOFS.md).

| Claim | Status | New obligation paid |
|---|---|---|
| AN-01 | Proved from the inherited selected logarithmic Fourier loss | The actual Abel capacity loses at least order $B\log B$ at $q=1-1/B$, excluding a Laurent coefficient exactly $C$ if a meromorphic germ exists. |
| AN-02 | Proved by literal lane residues and the spline | Exact prime-power saturation of the coefficient denominator lcm, a signed anti-diagonal residue formula, and transcendence of $A$ and $G$ over $\mathbb C(z)$. |
| AN-03 | Proved by a positive local Laplace argument | An integrable distributional boundary near $s=2$ suffices. The local pseudofunction test needs a single positive smoothing kernel. |
| AN-04 | Proved counterexamples | Pointwise $a_n=o(n)$ can fail under normality. Even real $(s-2)Z(s)\to0$ permits a nonnormal same-forcing source. |

## AN-01. A selected $B\log B$ saving from maximum capacity

With $\tau=1-q$, as $q\uparrow1$ the literal zero-seeded series satisfies
$$
0\le A(q)\le \frac{C}{\tau^2}-
      \frac{C}{7\log 8}\frac{\log(1/\tau)}{\tau}
      +O(\tau^{-1}).
\tag{1}
$$
The proof inherits the all-$N$, all-integer-frequency theorem in the [frontier contract](../../../docs/PI_FRONTIER_CONTRACT.md) and its [whole-block coercivity proof](../../2026-10-27/GLOBAL_BRANCH_COERCIVITY.md#3-authentic-source-exclusion-and-all-n-assembly). That theorem uses the literal seed, exact BBP completion, and the published irrationality-measure bound for $\pi$. Its universal onset $J_2$ is unspecified. The imported number-theoretic input is in the [corrected primary paper by Zeilberger and Zudilin](https://arxiv.org/abs/1912.06345v2).

For $h\ge1$ let $H_h=\max\{J_2,1+\lceil\log_{64}(15h)\rceil\}$. The inherited estimate at frequency $15h$ is
$$
\left|\sum_{n=1}^N e^{2\pi i h R_n}\right|
\le N-\frac1{14}\bigl(\lfloor\log_8 N\rfloor-H_h\bigr)_+ .
$$
Abel summation, including the clock-zero term, gives
$$
F_h(q)=\tau+\tau^2\sum_{N\ge1}q^N\sum_{n=1}^N e^{2\pi i hR_n},
\quad
|F_h(q)|\le1-d_h(q),
\quad
d_h(q)=\frac{\tau^2}{14}\sum_{N\ge1}q^N
                     \bigl(\lfloor\log_8N\rfloor-H_h\bigr)_+.
$$
Define $D(q)=\tfrac{\tau}{14}\sum_{j\ge1}q^{8^j}$, which equals the same sum with $H_h=0$. Then
$$
0\le d_h\le D,\qquad d_h\ge D-\frac{\tau q}{14}H_h .
$$
If $J=\lfloor\log_8(1/\tau)\rfloor$, the first $J$ terms of $\sum q^{8^j}$ differ from $J$ by at most $\tau\sum_{j\le J}8^j\le 8/7$. The remaining terms are at most $\sum_{k\ge0}e^{-8^k}$. Hence
$$
D(q)=\frac{\tau}{14\log 8}\log(1/\tau)+O(\tau).
$$
For the primitive frequencies $h\ge1$ with $16\nmid h$, the weights $w_h=1/(\pi^2 h^2)$ sum to $C$ and $\sum w_h H_h<\infty$. The periodic Bernoulli Fourier expansion now gives
$$
\begin{aligned}
C-\tau^2 A(q)
 &=\sum_{16\nmid h}w_h(1-|F_h(q)|^2)\\
 &\ge 2CD(q)-\frac{\tau q}{7}\sum_{16\nmid h}w_hH_h-CD(q)^2.
\end{aligned}
$$
All the summations are absolutely convergent. Since $D(q)^2=O(\tau^2\log^2(1/\tau))=o(\tau)$, this proves (1).

If a meromorphic germ at $1$ exists, the radial $O(\tau^{-2})$ bound allows at most a double pole. A double pole with coefficient $C$ in powers of $1-z$ would imply $C/\tau^2-A(q)=O(\tau^{-1})$, contradicting (1). Its possible double-pole coefficient therefore lies in $[0,C)$. The literal source estimate removes a Laurent coefficient at maximum capacity and leaves every strictly intermediate coefficient unexcluded.

For the exact same-forcing seed $R_0=-\beta$, the completed orbit is constantly zero and the raw orbit is $\{-15T_n\}$. The periodic Lipschitz bound for $K_*$ and coupling with the fixed point give $\tau^2 A_{\rm lock}(q)=C+O(\tau)$. This contradicts (1) with any uniform remainder across the two seeds. The irrationality-measure contradiction in whole-block coercivity uses the seed in the rational approximation center. Rational changed seeds at distance at most $B^{-2}b^{-N}$ from $-\beta$, with $N=\lceil B\log B\rceil$, give the same $C+O(B^{-1})$ estimate at $q=1-1/B$, by controlling the first $N$ orbit errors and the remaining Abel mass $q^N\le B^{-1}$. Seeds on a sufficiently fine $3$-power grid preserve all frozen-packet coordinates from #772. The finite-type sparse example $x=\sum_{j\ge1}16^{-2^j}$ in [PSG-09](../../../docs/CLAIM_SUPPLEMENT_PI_SOURCE_GENESIS.md) has a completed empirical limit $\delta_0$ despite its finite irrationality measure. Its Abel energy approaches $C$. A logarithmic absolute loss leaves a vanishing normalized capacity gap.

## AN-02. Exact denominator saturation and transcendence

Write $D_N=\operatorname{lcm}_{1\le k\le N}\operatorname{den}(g(k))$, where $g=15r$ is the frozen forcing. All denominators are odd because the two even-address terms combine to
$$
-\frac{2}{8k-4}-\frac1{8k-2}
=-\frac{3k-1}{(2k-1)(4k-1)} .
$$
For every prime $p>15$ and integer $N\ge1$,
$$
\begin{aligned}
v_p\operatorname{lcm}_{0\le n\le N}\operatorname{den}(a_n)&=v_p(D_N),\\
v_p\operatorname{lcm}_{0\le n\le N}\operatorname{den}(G_n)&=2v_p(D_N).
\end{aligned}
\tag{2}
$$
The upper bounds follow from the exact spline and the degree-two Bernoulli polynomial. On a spline branch $j=\lfloor b\{x\}\rfloor$ with $\kappa=2j+1-b$,
$$
K_*(x)=C+\frac{\kappa}{b}\{x\}-\frac{j(j+1)}{b^2},
\qquad \kappa\in\{-15,-13,\ldots,15\}.
\tag{3}
$$
The addresses $8k-7,8k-4,8k-3,8k-2$ are strictly ordered in chronological order. For every $e\ge1$, the first active address divisible by $p^e$ is $p^e$ if $p^e\equiv1\bmod4$, and $2p^e$ if $p^e\equiv3\bmod4$. The former lies in residue $1$ or $5\bmod8$. In the latter case $p^e$ itself is inactive, and $2p^e\equiv6\bmod8$. Write $k$ for the clock of that address. It has exact $p$-valuation $e$, and at most one address at clock $k$ is divisible by $p$, since all addresses at that clock differ by at most five. The lane numerator is a $p$-unit. Earlier $g$ and $R$ have valuation $\ge1-e$, while $R_k=bR_{k-1}+g(k)$ has valuation $-e$. Taking a real fractional part subtracts an integer and preserves this negative valuation.

The only terms using clock $k$ in the $k$-th anti-diagonal are $(0,k)$ and $(k,0)$. Both kernels are even, so the endpoint pair contributes twice one value. By (3), the pair has valuation $-e$ for $K_*$, since $\kappa/b$ is a $p$-unit and $p>15$. The squared term in $B_2$ makes the pair have valuation $-2e$ for $K$. All interior terms have higher valuation in their respective series. Thus $v_p(a_k)=-e$ and $v_p(G_k)=-2e$. Every attained maximal $e$ in $D_N$ occurs at one such first clock $\le N$, proving (2).

The fixed-modulus prime number theorem for the two odd classes modulo 4 gives $\log\operatorname{rad}D_N=(6+o(1))N$. The first active addresses give cutoffs $8N+O(1)$ for $p\equiv1\bmod4$ and $4N+O(1)$ for $p\equiv3\bmod4$. Prime powers above the first contribute at most $O(\sqrt{N}\log N)$ because $D_N$ divides the least common multiple of the integers through $8N$. The finitely many primes $p\le15$ contribute $O(\log N)$ in each coefficient lcm, using (3) and the quadratic formula. In particular
$$
\log\operatorname{lcm}_{n\le N}\operatorname{den}(a_n)=(6+o(1))N,
\qquad
\log\operatorname{lcm}_{n\le N}\operatorname{den}(G_n)=(12+o(1))N.
\tag{4}
$$
The only distributional prime input is the fixed-modulus PNT in progressions [used in #772 SE-01](https://github.com/femboy2112/SUCC/blob/49ab8267f9dc0dc9c7e32306d4194f743c80f5a4/research/2026-12-08/principia_selector/PROOFS.md#se-01-a-larger-authenticated-frozen-packet-and-a-one-dimensional-crt-aperture). The exact identity (2) needs no PNT.

### Further frozen residues

Fix $p>15$, $p\equiv1\bmod4$, let $k$ be its first clock and $s_p=60$ or $-15$ according as $p\equiv1$ or $5\bmod8$. For $k\le n<2k$, all pairs with a $p$-denominator have one endpoint $j\in[k,n]$, and the other endpoint $n-j<k$. The multiples $2p,3p$ are inactive, $4p>8(2k-1)$, and $p^2>8(2k-1)$. Consequently $pR_j\equiv s_p b^{j-k}\bmod p$ across the high endpoints. Write $\kappa_j=2\lfloor b\{R_j-R_{n-j}\}\rfloor+1-b$ and $W_{n,k}(X)=\sum_{j=k}^n\kappa_jX^{j-k}$. Reducing the spline and Bernoulli polynomial in the $p$-local rationals gives
$$
p a_n\equiv 2s_p b^{-1}W_{n,k}(b),\qquad
p^2G_n\equiv 2s_p^2\sum_{j=0}^{n-k}b^{2j}\pmod p.
\tag{5}
$$
The polynomial value $W_{n,k}(b)$ is odd and bounded by $b^{n-k+1}-1$ in modulus. Thus $v_p(a_n)=-1$ whenever $n-k+1\le\lfloor\log_b p\rfloor$. For $p>17$, the second geometric sum vanishes precisely when $\operatorname{ord}_p(b^2)$ divides $n-k+1$. The exponent in $G_n$ is exactly $-2$ off those indices. In a window with $n-k+1$ spanning $M$ consecutive positive integers, at most $1+M/\operatorname{ord}_p(b^2)$ exceptions occur, and $\operatorname{ord}_p(b^2)\ge\log_{b^2}(p+1)$.

### Algebraic boundary

Both $A$ and $G$ are transcendental over $\mathbb C(z)$. A finite-degree algebraic relation over $\mathbb C(z)$ would supply one over $\mathbb Q(z)$. Indeed, after clearing denominators fix the finitely many monomials $z^iY^j$ appearing in such a relation. Their substituted series impose rational homogeneous row equations on the finite unknown coefficient vector. A finite set of rows spans the rational row space. A nontrivial complex solution forces a nontrivial rational solution.

For completeness, let $f\in\mathbb Q[[z]]$ be algebraic and take a polynomial relation $P(z,f)=0$ with $P_Y(z,f)\ne0$, possible in characteristic zero by minimality. Put $m=v_z(P_Y(z,f))$ and choose an integer $M>m$. With $P_M$ the truncation of $f$ through order $M-1$, write $f=P_M+z^M u$. Taylor expansion gives
$$
Q(z,U)=z^{-M-m}P(z,P_M+z^M U)\in\mathbb Q[z,U],
\qquad Q(0,U)=aU+c,\quad a\ne0 .
$$
Indeed the linear term has valuation $M+m$ and the higher terms have valuation at least $2M>M+m$, so the relation forces that divisibility for the constant term. Invert finitely many primes to contain the coefficients of $Q,P_M$ and $a^{-1}$. The constant term of $u$ is $-c/a$. Recursively, the coefficient of order $j\ge1$ in $Q(z,u)=0$ is $a[u]_j$ plus a polynomial in previous coefficients. All coefficients of $f$ therefore lie in one localization of $\mathbb Z$. Equation (2) contradicts this finite-prime form of Eisenstein's algebraic-series theorem.

The same implicit recursion works over a number field, and the finite row descent works over $\overline{\mathbb Q}$. For each fixed nonzero integer $h$, the raw Fourier series $\sum_{n\ge0}e^{2\pi ih R_n}z^n$ is also transcendental over $\mathbb C(z)$. Algebraicity would put all coefficients in one number field. At the first clock of each prime $p>15$ with $p\nmid h$, the phase $hR_n$ has reduced denominator divisible by $p$. Its exponential generates a field containing a primitive $p$-th root of unity, contradicting the root's degree $p-1$ for large $p$.

Every fixed rational changed seed with the same forcing has the first-clock valuations in (2) for primes outside its denominator. Arithmetic saturation therefore has no power to select zero initialization among rational seeds. A transcendental series can be meromorphic near $z=1$. For instance $e^z/(1-z)^2$ has rational Taylor coefficients, a double pole at $1$, and an essential singularity at infinity, which precludes algebraicity. Equations (2)–(5) constrain the global algebraic route and the $p$-adic arithmetic. The real signed numerator upper bound at the required scale remains open.

### A necessary condition on polynomial time recurrences

Suppose $c_n=a_n$ or $c_n=G_n$ satisfies an eventual recurrence $\sum_{j=0}^r P_j(N)c_{N+j}=0$ with $P_j\in\mathbb Q[N]$ and $P_r\ne0$. Put $m=1$ for $a_n$ and $m=2$ for $G_n$. Then the leading polynomial must satisfy
$$
\prod_{\rho\in\{7/8,\,3/8,\,1/4\}}(N+r-\rho)^m\ \mid\ P_r(N)
\qquad\text{in }\mathbb Q[N].
$$
Indeed, clear the coefficients' denominators and use $N=k-r$ at the first active clock of a large prime $p$. Every earlier $c_j$ is $p$-integral, and (2)'s first-clock proof gives $v_p(c_k)=-m$. Cancellation forces $v_p(P_r(k-r))\ge m$. In each of the three first-lane classes there are arbitrarily large primes with $k=\rho+\lambda p$, where $\lambda=1/8$ for $\rho=7/8,3/8$ and $\lambda=1/4$ for $\rho=1/4$. If $P_r$ had multiplicity $d<m$ at $\rho-r$, evaluating its factored form at $k-r$ would give valuation exactly $d$ for all large primes in that class. This gives an exact modular rejection test for candidate holonomic descriptions. Recurrences with the required factors remain possible under this necessary condition.

## AN-03. A local Dirichlet boundary test

For $\operatorname{Re}s>2$ use the actual signed coefficients to form
$$
Z(s)=\sum_{n\ge0}\frac{a_n}{(n+1)^s},\qquad H(s)=\Gamma(s)Z(s).
$$
Set $t=-\log(1-q)$, $p(t)=e^{-2t}A(1-e^{-t})$ for $t\ge0$, and extend $p$ by zero for $t<0$ to obtain $p_+$. The Abel probability weights and the positive Fourier series give $0\le p(t)\le C$. The sum of the absolute derivatives of the Abel weights is at most $2$, which gives a Lipschitz constant $4C$ for $p$ on $t\ge0$. These bounds use only the stated kernel and the clock weights.

The signed coefficient moment identity from #770 has a sharpened local form
$$
H(s)=\int_0^\infty e^{-(s-2)t}p(t)\,dt+J(s),\qquad \operatorname{Re}s>2,
\tag{6}
$$
where $J$ is holomorphic for $\operatorname{Re}s>1$. In the moment integral put $\xi(t)=e^t[-\log(1-e^{-t})]$. The difference from the right-hand Laplace term has integrand $e^{-(s-2)t}(\xi(t)^{s-1}-1)p(t)$. On compact subsets of the indicated half-plane, $\xi(t)^{s-1}-1=O(e^{-t})$ as $t\to\infty$. Near zero $\xi(t)=O(1+|\log t|)$, and powers of $|\log t|$ are integrable on bounded intervals adjoining zero. These bounds give local uniform convergence of the difference integral and holomorphy. Only the explicitly given correction $J$ extends to this half-plane.

Fix any open interval $I$ about zero. Use Fourier convention $\widehat f(y)=\int e^{-iyt}f(t)\,dt$ with inverse factor $1/(2\pi)$, in the distributional sense when needed. As $\sigma\downarrow0$, $H(2+\sigma+iy)$ converges in distributions on $I$ to $\widehat{p_+}(y)+J(2+iy)$. This follows from (6) by dominated convergence against Schwartz inverse transforms of test functions. Suppose this boundary is locally integrable on $I$. Multiplication by any smooth compactly supported function on $I$ then yields an integrable function, whose inverse Fourier transform tends to zero by the Riemann–Lebesgue lemma. A weaker sufficient condition is this same vanishing for the localized distributions, called a local pseudofunction boundary.

Choose a real smooth function $\psi$ supported in an interval sufficiently short around zero, with nonzero integral. Put $\widetilde\psi(y)=\overline{\psi(-y)}$, $\chi=\psi*\widetilde\psi$ supported in $I$, and $k=\mathcal F^{-1}\chi$. The function $k=2\pi|\mathcal F^{-1}\psi|^2$ is nonnegative, integrable, and positive in a neighborhood of zero. Inverse-transforming the localized boundary gives $(k*p_+)(T)\to0$ as $T\to+\infty$, since the smooth correction tends to zero. Positivity and the Lipschitz bound now force $p(T)\to0$. Specifically, if $p(T_j)\ge a>0$ for $T_j\to\infty$, choose $r>0$ with $4Cr\le a/2$ and $k>0$ on $[-r,r]$. Then the convolution at $T_j$ is at least $(a/2)\int_{-r}^r k$. Conversely, if $p(t)\to0$, convolution with any Schwartz kernel vanishes at both infinities. Thus the local pseudofunction condition is equivalent to vanishing selected energy, and one such positive test kernel suffices.

There is also an individual-test formulation using only points inside the original half-plane. For the same $\chi$, an estimate
$$
\frac1{2\pi}\int_I e^{iTy}\chi(y)H(2+T^{-1}+iy)\,dy=o(1)
\quad(T\to\infty)
\tag{7}
$$
suffices. The Laplace part of the left side of (7) is exactly
$$
\int_0^\infty k(T-t)e^{-t/T}p(t)\,dt.
$$
Uniform integration by parts in $y$ bounds the correction from $J$ by $O(T^{-1})$. For $|t-T|\le r$ and large $T$, the positive damping is at least $e^{-2}$, so the same spike argument applies. Conversely if $p(t)\to0$ the integral tends to zero by the integrable kernel and boundedness of $p$. This test requires a localized oscillatory estimate of the source-defined $Z$, with no claimed analytic continuation of $H$. The estimate remains open for the selected seed.

The boundary condition genuinely tolerates nonintegrable radial defects in the positive Laplace instrument. For example $p(t)=C/(1+t)$ has infinite integral. Its Laplace transform equals $C\int_0^\infty e^{-u}(\sigma+u+iy)^{-1}du$ for $\sigma>0$. For $0<|y|\le1$, the integrand majorant $C e^{-u}(u^2+y^2)^{-1/2}$ gives a bound $O(1+|\log |y||)$, uniform in $\sigma$. Dominated convergence gives a locally integrable distributional boundary, while the transform diverges along real $\sigma\downarrow0$. This Laplace test input measures the strength of the analytic condition.

## AN-04. Same-forcing controls for overly strong and overly weak analytic attacks

### A normal orbit with linear exceptional anti-diagonals

Fix any normal base-$b$ digit word. At stage $j$, append its initial $M_j$ digits and then those $M_j$ digits in reverse order. At even stages, apply the permutation $a\mapsto (a+8)\bmod16$ to the reverse half. If $P_j$ is the number of digits already emitted, take $M_j\to\infty$ with $P_j/M_j\to0$. The resulting word is normal. To verify this for any fixed factor, discrepancies in initial segments of the reference word are $o(m)$ for prefix length $m$. A reversed or permuted reversed partial block corresponds to a suffix of length $m$ in the finite reference word, with discrepancy $o(M_j)$ uniformly in $m\le M_j$ by subtracting two prefix counts. The full forward half of length $M_j$ already exists at that point. Forward partial blocks retain the prefix discrepancy bound $o(m)$. Completed stages contribute $o(P_j)$ in total since an $o(M_i)$ bound holds as $i\to\infty$, and the number of factor crossings at stage boundaries is $O(j)$ for a fixed factor. Dividing by current total length proves normality at every prefix endpoint.

Let $x$ be the resulting digit number, and put $n_j=2P_j+2M_j-1$. For each of the $2M_j$ orbit clocks corresponding to stage-$j$ digits, reflection $i\mapsto n_j-i$ lands in that stage and pairs the leading digits. At odd stages the paired digits coincide, placing the phase difference within circular distance $1/16$ of zero. Formula (3) gives $K_*\ge55/512$. At even stages the two leading digits differ by $8\bmod16$, placing the phase difference between $7/16$ and $9/16$, where (3) gives $K_*\le-41/512$. The remaining $2P_j$ terms have modulus at most $C$. The completed anti-diagonals therefore have
$$
\limsup_{n\to\infty}\frac{a_n}{n+1}\ge\frac{55}{512},\qquad
\liminf_{n\to\infty}\frac{a_n}{n+1}\le-\frac{41}{512}.
\tag{8}
$$
To realize the same four-pole forcing, set $R_0=x-\beta$. Raw phases differ from completed phases by at most $15T_i$ in circular distance. The error across the whole $n$-th anti-diagonal is at most $30\operatorname{Lip}(K_*)\sum_{i\ge0}T_i=O(1)$, so (8) survives in raw coordinates. A pointwise sublinear coefficient bound would overpay the normality objective.

### A nonnormal orbit with a vanishing normalized real Dirichlet boundary

Start from a normal reference word and replace digits at positions $M_j+1,\ldots,2M_j$ by zero, where $M_j=2^{j^2}$ for $j\ge2$. In the $j$-th edited block, for every fixed depth $d$, all but $d$ leading windows consist of $d$ zeros. The phase laws from those blocks converge to $\delta_0$, excluding normality. At $q_j=1-1/M_j$, the Abel mass of these edited clocks tends to $e^{-1}-e^{-2}>0$. Thus every subsequential weak limit of the Abel laws at $q_j$ has an atom at zero, by first fixing a closed neighborhood of zero, passing to the weak limit, and then shrinking the neighborhood. The completed Abel laws have invariant weak limits under $x\mapsto b x\bmod1$, by the weighted shift and its $O(1-q)$ error. On such invariant laws $E_*=(1-b^{-2})E$, where $E$ is the total Green energy. The latter is zero only for Haar. Compactness therefore gives $\liminf_j p(\log M_j)>0$, since any subsequence tending to zero energy would contradict the atom.

Nevertheless the logarithmic scale average of $p$ tends to zero. A single edit at digit position $\ell$ moves each earlier phase at clock $n<\ell$ by at most $(b-1)b^{n-\ell}$. For $q\ge1/2$, summing against $(1-q)q^n$ gives at most $c_b(1-q)q^\ell$, where $c_b$ is a constant. The total transport cost of one edited block is at most $c_b(M_j/B)e^{-M_j/B}$, with $B=(1-q)^{-1}=e^t$. Define $u_j=\log M_j$ and $\phi(v)=e^v e^{-e^v}$, whose integral on the real line is one. The kernel Lipschitz estimate bounds
$$
|p(t)-p_{\rm ref}(t)|\le c'_b\sum_j \phi(u_j-t).
$$
For $u_j\le T$, the integral of each summand over $0\le t\le T$ is at most one and there are $O(\sqrt T)$ such indices. For $u_j>T$, that integral is at most $e^{-e^{u_j-T}}$. These bounds sum to $O(1)$ over later indices since their $u_j$ are separated by more than one. The reference energy tends to zero, so $\int_0^T p(t)\,dt=o(T)$. Choosing the same-forcing raw seed $R_0=x-\beta$ for the edited digit number changes energy by $O(e^{-t})$, which preserves both the spikes and the logarithmic average. By (6) and integration by parts in the Laplace term,
$$
\lim_{\sigma\downarrow0}\sigma Z(2+\sigma)=0 .
$$
This proves that the normalized real-axis test permits a nonnormal seed with the same forcing, even though the localized positive test (7) would detect it.

## Verification and remaining estimate

The independent exact finite replay is [analytica_probe.py](analytica_probe.py) with [analytica_receipt.json](analytica_receipt.json). Run from repository root
```sh
python research/2026-12-09/operation_causal_vacuum/analytica_probe.py
```
The default maximum degree $384$ gives 384 exact source phase replays, 66 independent Bernoulli checks with rational arithmetic, 346 first-lane valuations per series including 10 higher prime powers, 39,908 residue checks, and 406 guaranteed nonzero individual windows. A second execution at degree $513$ passed 442 first-lane valuations per series, 69,014 residue checks and 526 guaranteed nonzero windows. Both executions evaluate the frozen forcing and need no digit oracle. The proof of the asymptotic inequalities is on paper.

Dependencies are the frozen zero-seeded BBP lanes, the exact spline from #772 for (2) and (5), the published irrationality measure and inherited whole-block coercivity for (1), and the analytic seam and positivity bridge from #770 for (6)–(7). The classical PNT in arithmetic progressions enters only (4). The counterexamples enter the calibration rather than the selected derivations. The next analytic task is to bound the localized transform (7) for one nonnegative smoothing kernel in the logarithmic clock, or to rule out all strictly positive subcapacity double-pole behavior by an authentic selected argument. Proving global algebraicity would contradict (2), and real-axis normalized averaging alone cannot pay this step.
