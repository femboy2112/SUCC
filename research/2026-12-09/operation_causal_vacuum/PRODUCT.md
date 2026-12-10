# Selected rational product bounds

Use the literal $R_0=0$, $R_n=16R_{n-1}+15r_P(n)$ and the completed phase $z_n=\{16^n\beta\}$, where $\beta=15\pi/16$. The raw phase $x_n=\{R_n\}$ differs in circular distance from $z_n$ by at most $15(8n+1)^{-2}$. Take the definitions $b=16$, $D$, $\Lambda=255D$, $K_*$, $C=85/512$, $u_{i,d}$, $S_d$, and $M_{s,L}$ (the SELECTOR product on $[s,s+L)$) from SE-01/04/05. For both literal and comparison trajectories, use the corresponding exact phases in the product. All logarithms are natural. [Source passport](../../../docs/principia/SOURCE_PASSPORT.md) · [Pinned SELECTOR proof](../../2026-12-08/principia_selector/PROOFS.md)

## CVP-01. A real saving in at least one of six half-shells

**Paper proof.** For every sufficiently large dyadic $B$, at least one half-block of $[B,2B)$, $[2B,4B)$, or $[4B,8B)$, of length $L$, satisfies
$$
\log M_{s,L}\le \sum_{d=1}^{L-1}(L-d)\log\!\left(1+\frac{L-d}{2L}\right)-\frac{L}{87040}.
$$
For the comparison orbit with seed $R_0=-\beta$ and identical forcing, all six half-blocks have a deficit $O(1)$ from the displayed maximum. The same comparison applies to a sequence of rational same-forcing seeds approximating the lock to $o(B^{-2})$ in phase uniformly through $8B$. The cutoff in the selected claim uses the published bound $\mu(\pi)<8$. This estimate separates the literal product from the locked reference at linear scale along a set of half-blocks with bounded multiplicative gaps.

**Real inequality.** With $m=L-d$, put $X_i=K_*(x_{s+i+d}-x_{s+i})/C$ and $a=\sum_{i<m} X_i$. The spline has slopes $(2j+1-b)/b$ on $[j/b,(j+1)/b)$ and is even. It decreases strictly on $[0,1/2]$, with minimum $-43/512$ at $1/2$. Therefore $-43m/85\le a\le m$. Each factor $1+aX_i/(2L)$ is between $1/2$ and $1+m/(2L)$. The derivative of the logarithm on $[1/2,3/2]$ is between $2/3$ and $2$. Subtract the log factors from the corresponding maximum, sum over $i$, and use $\sum_i(m-aX_i)=m^2-a^2$. Factoring $m^2-a^2=(m-a)(m+a)$ gives
$$
\frac{14}{85} V_{s,L}\le
\log\!\left(\frac{M_L^{\max}}{M_{s,L}}\right)
\le 2 V_{s,L},\qquad
V_{s,L}=\sum_{i<j<L} \left(1-\frac{j-i}{L}\right)
\left(1-\frac{K_*(x_{s+j}-x_{s+i})}{C}\right),
$$
where $M_L^{\max}=\prod_{d=1}^{L-1}(1+(L-d)/(2L))^{L-d}$. This is the exact maximum over phase lists because equal phases attain it. For $L\ge8$ divisible by four, one raw pair at circular distance $\eta$ gives $V_{s,L}\ge L\eta/(32C)$. In fact for each of the $L/2$ middle indices $k\in[L/4,3L/4)$, distances to the two selected indices sum to at least $\eta$. Both clock weights are at least $1/4$. A diagonal pair contributes zero. The only possible edge counted twice is the pair between the two selected indices. The spline is convex on $[0,1/2]$ and lies below the chord joining its endpoints, so $1-K_*(t)/C\ge \|t\|/(2C)$. Dividing by two for the possible duplication proves the lower bound.

**Selected excursion.** Write $\delta_j=\|(b-1)b^j\beta\|=d(z_{j+1},z_j)$. If $\delta_j<1/(b+1)$ for every $B\le j\le8B-2$, the signed representatives $v_j$ of $(b-1)b^j\beta$ in $(-1/2,1/2)$ obey $v_{j+1}=b v_j$. Indeed $bv_j-v_{j+1}$ is an integer of absolute value less than one. Thus $(b-1)\beta$ is within $b^{-(8B-2)}/(b+1)$ of a rational with denominator at most $b^B$. An irrationality exponent strictly below eight excludes this for all sufficiently large $B$. More explicitly, choose $\nu$ with $\mu(\pi)<\nu<8$. A nonzero rational multiple has the same exponent and the reduced denominators of these approximants tend to infinity. The upper error is eventually less than $(b^B)^{-\nu}$, hence less than the reduced denominator to the power $-\nu$. [Zeilberger and Zudilin, *The irrationality measure of pi is at most 7.103205334137…*](https://msp.org/moscow/2020/9-4/p02.xhtml)

There is consequently some adjacent completed pair with $\delta_j\ge1/17$. If it crosses a half-block boundary, use the previous pair, internal to the preceding half-block, for which $\delta_{j-1}\ge\delta_j/16$. The raw tail bound leaves a pair at distance at least $1/544$ for all sufficiently large $B$. Inserting this in the real inequality proves the constant $1/87040$ (with room). The lock has all raw gaps $O(B^{-2})$ on the six half-blocks and therefore $V_{s,L}=O(1)$ by Lipschitz continuity. The rational near-lock comparison has the same bound under its stated accuracy.

**Uniform height refinement.** Fix \(\nu\) with \(\mu(\pi)<\nu<8\), and any \(0<\delta<8/\nu-1\). The same six-half-shell estimate holds uniformly for rational changes of seed \(a=u/q\) of reduced denominator \(q\le b^{\delta B}\), even if the seed varies with the shell. In the no-excursion case replace the rational approximant to \((b-1)\beta\) by \(j/b^B-(b-1)a\). Its reduced denominator is at most \(b^B q\). The inequality \(|(b-1)\beta-r|\ge c_\nu\operatorname{den}(r)^{-\nu}\) holds for all rational \(r\) with some \(c_\nu>0\), by absorbing the finitely many small-denominator exceptions. The upper error is \(O(b^{-8B})\), contradicting the lower bound \(c_\nu b^{-\nu(1+\delta)B}\) uniformly. Any same-forcing rational seed tracking the lock through all six half-shells must therefore use an exponentially large denominator. This rules out that finite near-lock foil uniformly when the free complementary denominator has \(\log Q=o(B)\).

**Scope and challenge.** The irrationality input is about the actual completed seed. The completed lock violates it. A fixed rational change of initial seed still has the same irrationality exponent, and the conclusion remains valid for that fixed change with its own onset. Shell-dependent rational rivals need not obey a uniform onset. This is a real upper saving against a quadratic maximum, while the required absolute estimate is $\log M_{s,L}=o(B^2)$ on both halves. The quantitative excursion argument is shared with [CHRONOS](CHRONOS.md) and the prior canonical-tent excursion in [#752](https://github.com/femboy2112/SUCC/pull/752). See also the general radix-shadow approach in [AZG-04](../../2026-11-22/analytic_symbolic_gate/THEOREMS.md). The fresh implication is from one authenticated excursion to a real bound on the exact rational product.

## CVP-02. No repeated large exterior prime powers within a lag

**Paper proof.** For both half-blocks of every sufficiently large dyadic shell, the $\binom{L}{2}$ values $u_{i,d}$ are all distinct, including across lags. For a fixed lag set $A=2L\Lambda^2$ and $N_i=A+S_du_{i,d}$, the numerator before reducing its factor $N_i/A$. For distinct rows $i,j$ of that lag, the part of $\gcd(N_i,N_j)$ supported on primes outside $A$ divides $|u_{i,d}-u_{j,d}|$. Consequently any exterior prime power $p^k>2\Lambda$ can divide at most one factor numerator per lag. An exterior numerator prime never divides $S_d$. These restrictions concern the selected integers and include new primes outside the source denominator.

To prove distinctness, suppose two $K_*$ values agree. Strict radial monotonicity gives equality of the two oriented gaps up to sign mod one. By SE-01 each frozen $p\mid P$ has an exact nonzero phase at $s$. Its transport implies that $p$ divides
$$
F= b^i(b^d-1)\;\pm\; b^j(b^e-1).
$$
The positive terms are less than $b^{L-1}$. A difference vanishes only for the same pair, since its two terms have $2$-valuations $4i$ and $4j$, and equality after canceling the equal power fixes $d=e$. Thus for distinct pairs $0<|F|<2b^{L-1}$. The PNT gives $\log P=(2+o(1))B$, exceeding $\log(2b^{L-1})$ for $L=B/2$. Divisibility by $P$ is impossible. If $p$ is outside $A$ and divides $N_i$, the identity $N_i=A+S_du_{i,d}$ implies $p\nmid S_d$. Dividing $N_i-N_j=S_d(u_{i,d}-u_{j,d})$ by this $p$-unit proves the claim at every power $p^k$.

The same reasoning works for any interval and frozen packet meeting the displayed product threshold and exponent-one source hypotheses. The locked limit of a constant phase list repeats every kernel value. Rational near-locks can still satisfy distinctness because this is an exact arithmetic test. The estimate rules out explaining the cubic compensation by repetitions of sufficiently large prime powers within a lag. The remaining logarithmic mass may be carried by different numerator primes, shallow shared prime powers, or correlations across different lags. A bound on that mass at the *residual quadratic scale* is still needed. [Expanded packets and valuation sectors](SELECTOR.md)

## CVP-03. Repeated factor numerators have the same start clock in the second half

**Paper proof, independent Crucible deduction.** In the second half of each sufficiently large dyadic shell, if two selected numerators \(A+S_d u_{i,d}\) and \(A+S_e u_{j,e}\) are equal, then \(i=j\). If in addition \(d,e\ge\lceil(L+1)/3\rceil\), then \(d=e\). For this comparison use the expanded second block packet of [SELECTOR S1](SELECTOR.md). Its log size is \((3061/630+o(1))B\), exceeding \(\log(2(b-1)b^{2L-1})\). It freezes at the actual start \(s\) with all phase residues nonzero.

For each prime of this packet, reduce equality of the numerator factors and divide by the common square of \(6b(D/p)Z_p(s)\) modulo \(p\). The resulting equality modulo the packet is between the integers
$$
b^i(b^d-1)^2 k_{i,d}W_d(b),\qquad b^j(b^e-1)^2 k_{j,e}W_e(b).
$$
Each has absolute value less than \((b-1)b^{2L-1}\) by \(i\le L-d-1\) and \(|W_d(b)|<b^{L-d}\). Hence the congruence is equality over the integers. Both signed slopes and polynomials are odd, so the two valuations at 2 are \(4i,4j\), proving the start restriction. If \(d>e\) set \(g=\gcd(d,e)\). The integer \(\big((b^d-1)/(b^g-1)\big)^2\) must divide \(k_{i,e}W_e(b)\) because \(\gcd(b^d-1,b^e-1)=b^g-1\). This divisor is strictly greater than \(b^{2(d-g)}\ge b^{2e}\), using \(g\mid d-e\). If \(3e\ge L+1\), it exceeds \(b^{L-e+1}>|k_{i,e}W_e(b)|\), a contradiction. Interchanging \(d,e\) finishes the proof.

The result bounds multiplicity of entire selected numerator values across lags and identifies a region without repeats. Prime factors can still be shared by distinct values. This uses the expanded second packet and differs from the within-lag prime-power divisibility restriction in CVP-02.

The independent integer replay in `product_probe.py` checks the exact upper and lower derivative certificates, distinctness when the packet-size condition holds, common exterior divisors for a fixed lag, and near-lock separation between finite arithmetic and real deficit.

Three abstract integer steps of CVP-02 were kernel-checked in Lean 4.14.0. The declarations verify the exterior common-divisor step with a Bézout witness, uniqueness inside a short integer interval, and frozen-packet signed equality. The source CRT and PNT premises and the analytic estimate remain paper deductions. [Lean file](ProductArithmetic.lean)
