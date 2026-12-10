# Chronos. Short histories and selected temporal bounds

Use the literal zero seed and $b=16$. Set $R_0=0$, $R_n=bR_{n-1}+g(n)$, where $g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)]$. The raw and completed phases are $x_n=\{R_n\}$ and $y_n=\{b^n\beta\}$, where $\beta=15\pi/16$. Their circular distance is $O((n+1)^{-2})$ by the positive four-pole tail. All raw quantities below use the actual recurrence. Write $K=K_*$ for the primitive Bernoulli kernel of QN-06 and $C=K(0)=85/512$. Its Lipschitz constant is at most $\ell=15/16$ by the spline formula in SE-04. Use the real primitive Green feature $V$ with $\langle V(x),V(y)\rangle=K(x-y)$ and complexify it for temporal Fourier sums. For a consecutive block of $N$ phases, indexed locally from zero, define $c_N(d)=N^{-1}\sum_{i=0}^{N-1-d}K(x_{i+d}-x_i)$, $c_N(0)=C$, and $\mathcal L_N=C^2+2\sum_{d=1}^{N-1}c_N(d)^2$.

## CH-01. A quantitative short-history estimate for the full purity

**Proved for arbitrary phase blocks.** For every $1\le H\le N$,

$$
\frac{\mathcal L_N}{N}\le
C\left(1+\frac{H-1}{N}\right)
\left[\frac CH+\frac2H\sum_{d=1}^{H-1}
  \left(1-\frac dH\right)|c_N(d)|\right].
\tag{1}
$$

The signed version keeps $c_N(d)\cos(2\pi d\theta)$ inside the bracket and bounds $\|N^{-1}\sum_i V(x_i)e(i\theta)\|^2$ with the boundary factor $1+(H-1)/N$. To prove it, extend $v_i=V(x_i)$ by zero beyond the block, let $e(t)=\exp(2\pi i t)$, and form $W_s=H^{-1}\sum_{r=0}^{H-1}v_{s+r}e((s+r)\theta)$. The $N+H-1$ starting positions $s=1-H,\ldots,N-1$ satisfy $\sum_s W_s=\sum_i v_i e(i\theta)$. Cauchy–Schwarz bounds the squared norm of the sum by $(N+H-1)\sum_s\|W_s\|^2$. Counting starts shared by each ordered pair gives

$$
\sum_s\|W_s\|^2=\frac NH\left[C+2\sum_{d=1}^{H-1}
\left(1-\frac dH\right)c_N(d)\cos(2\pi d\theta)\right].
$$

For $P_N(\theta)=N\|N^{-1}\sum_i v_i e(i\theta)\|^2$, use $\int P_N=C$ and $\int P_N^2\le C\sup P_N$. This is vector van der Corput with the exact boundary factor. Any controlled width tending to infinity can dispense with every macroscopic lag in QN-08. Equation (1) bounds full purity using short lags. The #769 UNIT_COUNT criterion uses untwisted local squares to establish normality qualitatively.

**Proved selected finite estimate.** On the raw shell $B\le n<2B$ let $a_n=\lfloor b x_n\rfloor$ and $w_n=\lfloor b^H\{b x_n\}\rfloor$. Let $p(a,w)$ and $p(w)$ be their joint and marginal empirical proportions. Define

$$
D_{B,H}=\frac12\sum_{w=0}^{b^H-1}\sum_{a=0}^{b-1}
                  \left|p(a,w)-\frac{p(w)}b\right|,
\qquad
\gamma_B=\max_{B<n\le2B}|g(n)|.
$$

For all integer $1\le H\le B$, the bracket in (1) for $N=B$ is at most

$$
\frac CH+2C D_{B,H}
+\frac{\ell}{(b-1)^2H^2}
+\frac{C(H^2-1)}{3HB}
+\frac{2\ell b^{H+1}\gamma_B}{(b-1)^3H^2}.
\tag{2}
$$

In particular, $\gamma_B\le225/[(8B+1)(8B+2)]$ by integrating the four-pole numerator $(1-t)(4+4t+4t^2+2t^3+t^4)$ on the unit interval. To prove (2), replace $x_n$ by the midpoint $x_{a,w}=(a+(w+1/2)/b^H)/b$ in $f_d(x)=K((b^d-1)x)$. This has an error at most $\ell(b^d-1)/(2b^{H+1})$. Every $w$ satisfies $\sum_a f_d(x_{a,w})=0$ because $b^d-1$ is coprime to $b$ and the sum of $b$ evenly spaced translates of $K$ vanishes. The midpoint average over the empirical law is bounded by $2C D_{B,H}$. Restricting to starts with $n+d<2B$ costs $Cd/B$ after the $1/B$ normalization. The authentic unwrapped lag correction is $\sum_{j=1}^d b^{d-j}g(n+j)$, whose modulus is at most $\gamma_B(b^d-1)/(b-1)$. Lipschitz continuity pays this cost before summing. Finally,

$$
\frac2H\sum_{d=1}^{H-1}(1-d/H)b^d\le
\frac{2b^{H+1}}{(b-1)^2H^2},
\qquad
\frac2H\sum_{d=1}^{H-1}(1-d/H)d=\frac{H^2-1}{3H}.
$$

Equations (1) and (2) transport one empirical conditional digit balance to a quantitative purity bound with an explicit history cost. Any $H\to\infty$ with $b^H\le B$ and $D_{B,H}\to0$ suffices on the dyadic shells by QN-06. The estimate uses arbitrary retained-history marginals and overlapping clock samples. The arithmetic step to bound $D_{B,H}$ is **open**. One can also use (1) without resolving bins by bounding the signed spline averages for lags $d<H$. [QN-06/08](../../2026-12-08/principia_quanta/PROOFS.md) · [#769 UNIT_COUNT](https://github.com/femboy2112/SUCC/blob/bccacd194260d4c552561a9f3f0daa193fb84d00/research/2026-12-08/successor_carrier_square/UNIT_COUNT.md)

**Adversarial scope.** A completed lock for the same forcing has $x_n=\{-15T_n\}$. For $b^H\le B$ all late raw samples fall in a single $(a,w)$ cell, giving $D_{B,H}=1-1/b$. An order-$k$ de Bruijn cycle passes the conditional balance at depths $H<k$ when complete periods are sampled. At depths $H\ge k$, the successor history specifies the predecessor digit and the statistic is $1-1/b$. A diffuse iid comparison with all digit probabilities positive and nonuniform gives $D_{B,H}\ge\frac12\sum_a|p(a)-1/b|$, so conditioning preserves a lower bound from the tilted marginal. The locked, periodic, and diffuse examples are comparisons or changed seeds.

**A normal orbit with an exceptional moving lag.** Fix a normal base-$b$ digit tape. In each dyadic block of digit positions $B+1,\ldots,2B$ with $B\ge2$, use two copies of the same first $B/2$ digits from that fixed tape. Choose the first two digits arbitrarily. For any fixed word, all prefix counts within each copy differ from the uniform count by $o(B)$, uniformly over the cut position. The original prefix error is $o(t)$, whose maximum in absolute value over $t\le B/2$ is $o(B)$. Summing errors over the geometrically sized blocks and adding $O(\log B)$ fixed-word boundary losses proves normality at every prefix. For $d=B/2$, the phases at clocks $B+i$ and $B+i+d$ share $B/2-i$ leading digits for each $0\le i<B/2$. By the geometric sum and the kernel Lipschitz bound their lag average is $c_B(B/2)=C/2+O_b(B^{-1})$. If represented with identical four-pole forcing and the corresponding changed real seed, the raw-to-completed error adds $O(B^{-2})$. Thus a pointwise moving-lag decay requirement would reject a normal orbit.

## CH-02. Full-shell denominator retention for each chronological pair

**Proved selected arithmetic estimate.** Uniformly over all $B\le n<m<2B$,

$$
\log\operatorname{den}\bigl(\{R_m-R_n\}\bigr)
\ge \frac{11}{3}m-(m-n)\log16-o(B)\ge \frac{11}{3}B-o(B).
\tag{3}
$$

The uniform $o(B)$ comes from the prime number theorem in a fixed modulus, as in SE-01. Take primes $p\equiv1\pmod4$ in $(2m,8m-7]$. For sufficiently large $B$, only $p$ itself can hit an active lane through clock $m$. The residues of $2p$ and $3p$ modulo 8 are inactive, $4p>8m$, and $p^2>8m$. At the unique clock $n_p=(p+7)/8$ or $(p+3)/8$, the residue of $pg(n_p)$ modulo $p$ is 60 or −15. Also take primes $p\equiv3\pmod4$ in $(8m/3,4m-1]$. Their only active address through $m$ is $2p\equiv6\pmod8$, so $n_p=(p+1)/4\le m$ and the residue of $pg(n_p)$ is $-15/2$ modulo $p$.

In either class, if $n_p>n$, then $p(R_m-R_n)\bmod p$ is the nonzero inherited primary numerator at $m$. If $n_p\le n$, then it is the nonzero old primary numerator times $16^{m-n}-1$. Across both classes the discarded prime product divides $16^{m-n}-1$, which costs at most $(m-n)\log16$ in logarithmic prime mass. The initial mass is $(3+2/3)m+o(B)$ by subtracting the fixed-progression Chebyshev functions. The error is uniform since the interval endpoints are all comparable to $B$. Since $11/3>\log16$, the last inequality in (3) follows. This establishes denominator retention across the full shell, including large lags where the new prime addresses matter. It gives no real lower separation at a fixed tolerance. A fixed rational seed integral at large $p$ preserves the proof, so this mechanism does not distinguish all same-forcing rational seeds. [SE-01/04](../../2026-12-08/principia_selector/PROOFS.md)

**Sharp short-lag extension using PF-04/05.** For every function $J(B)=o(B)$ with $J(B)\ge1$, uniformly over $B\le n<m<2B$ and $m-n\le J(B)$,

$$
\log\operatorname{den}\bigl(\{R_m-R_n\}\bigr)=6m+o(B).
\tag{3a}
$$

PF-05 proves that each active source prime $p>\epsilon m$ occurs once in $\operatorname{den}(U_m)$ for every fixed $\epsilon>0$ and all sufficiently large $m$. It also proves that the full source denominator envelope through clock $m$ has logarithm $6m+o(m)$. These apply to $R_m=15U_m$ at large $p$, and the envelope clears both $R_n$ and $R_m$. For the lower bound apply PF-05 with $\epsilon/2$ and retain $p>\epsilon B$ in the genuine support at $m$. Fix $\epsilon$ first. A prime in this set that receives any source pulse in $(n,m]$ must occur within one of the finitely many intervals

$$
\frac{8n-h}{k}<p\le\frac{8m-h}{k},
\qquad
1\le k\le 16/\epsilon,\quad h\in\{7,4,3,2\}.
$$

Each such interval has length $O_\epsilon(J(B))$ and both endpoints are comparable to $B$ as $B\to\infty$ at fixed $\epsilon$. Their total logarithmic prime mass is $o_\epsilon(B)$ by the ordinary prime number theorem. Discard them, and also discard primes dividing $16^{m-n}-1$ at cost at most $J(B)\log 16=o(B)$. Each remaining $p$ is passive between $n$ and $m$, so $pR_m\equiv16^{m-n}pR_n\bmod p$. Its nonzero numerator at $m$ therefore yields a nonzero difference. The prime mass below $\epsilon B$ is at most $(1+o(1))\epsilon B$, and the original active simple prime mass is $6m+o(B)$ by PF-05. Taking $B\to\infty$ and then $\epsilon\downarrow0$ gives (3a). Thus the sharp inherited one-clock exponent persists through every sublinear lag bank. The proof pays the extra difference-state cancellation and moving-address checks. It gives no bound on the magnitude of any centered residue. [Frobenius prime saturation, PF-04/05](../../2026-11-04/frobenius_prime_saturation/PROOFS.md)

## CH-03. A signed polynomial for all lags in an even local square

**Proved selected arithmetic estimate.** Let $Q=[s,s+H)\subseteq[B,2B)$ have even length $2\le H\le B$. Let $D,A_n,\Lambda=(b^2-1)D$ and $P$ be as in SE-01/04, so $P$ is the product of primes $p\equiv1\pmod4$ with $4B<p\le8B-7$. For $0\le i<j<H$, use SE-04's integer $u_{ij}$ with $u_{ij}/\Lambda=K(R_{s+j}-R_{s+i})/C$, and slope digit $k_{ij}=2\lfloor b[A_{s+j}-A_{s+i}]_D/D\rfloor+1-b$. Define the nonnegative local time square

$$
E_Q=\left\|\frac1H\sum_{i=0}^{H-1}V(R_{s+i})\right\|^2
=\frac CH+\frac{2C}{H^2\Lambda}\sum_{i<j}u_{ij}.
$$

Then

$$
\log\operatorname{den}(E_Q),\quad
\log\operatorname{den}(E_Q-C/H)
\;\ge\;\log P-H\log b-\log(H-1).
\tag{4}
$$

Indeed for $p\mid P$, $\sum_{i<j}u_{ij}\equiv6b(D/p)Z_p(s)W_Q(b)\pmod p$, where

$$
W_Q(X)=\sum_{0\le i<j<H}k_{ij}(X^j-X^i).
$$

This follows from the frozen-primary formula separately on each pair. The prefactor is a unit for sufficiently large $B$. The constant coefficient is a sum of $H-1$ odd integers with a minus sign, hence $W_Q(b)$ is odd. Each coefficient has magnitude at most $(H-1)(b-1)$, so $0<|W_Q(b)|\le(H-1)(b^H-1)$. A prime of $P$ that does not divide $W_Q(b)$ occurs exactly once in both reduced denominators, since $p\nmid H$ and the $C/H$ term is $p$-integral. The discarded product divides $|W_Q(b)|$, proving (4). This proves logarithmic denominator retention $(2-o(1))B$ within the frozen packet for width $H=o(B)$. Odd $H$ lacks the parity argument. The estimate applies block by block. [SE-04](../../2026-12-08/principia_selector/PROOFS.md)

**Sharp local square extension using PF-04/05.** For every $J(B)=o(B)$, uniformly over even $2\le H\le J(B)$ and $B\le s\le 2B-H$, both logarithmic denominators in (4) equal $6m+o(B)$ for $m=s+H-1$. To prove this, use the common denominator envelope through $m$ in place of the shell envelope $D$. The exact spline and $W_Q$ do not change since they depend on the raw phase differences. For fixed $\epsilon>0$, start with the active source primes $p>\epsilon B$ at $m$. Remove those receiving any source pulse in $(s,m]$. The same finite interval enumeration as in (3a) removes $o_\epsilon(B)$ logarithmic mass. Each remaining $p$ occurs once in the new envelope and survives at $m$ by PF-05. For every $0\le i<H$, the residue $pR_{s+i}$ therefore equals $b^i pR_s$ with a unit $pR_s\bmod p$. This reproduces the congruence for $\sum u_{ij}$ with the same $W_Q$ and the unit $pR_s$ in place of $Z_p(s)$. Discarding the prime divisors of $W_Q(b)$ costs at most $H\log b+\log(H-1)=o(B)$, and eventually $p>H$ for fixed $\epsilon$. The exact denominators divide the envelope times $O(H^2)$, giving the upper bound. Sending $\epsilon\downarrow0$ after $B\to\infty$ gives the matching lower bound. Thus essentially the entire available logarithmic denominator survives the signed combination over all pairs in each even short local square. The argument eliminates equality with the exact primitive Haar reference $C/H$ while allowing arbitrarily close real approximation. The short-window PF step and the signed polynomial parity address separate cancellations.

## CH-04. A selected purity deficit on one of six consecutive half-shells

**Proved one-per-scale selected real saving.** For any block of $N\ge16$ phases write
$L_N^{\max}=C^2(2N^2+1)/(3N)$ for the purity of constant phases. The periodic spline is symmetric and decreasing on $[0,1/2]$, with slopes of absolute value at least $1/b$ there and minimum $-43/512$. Consequently $C-|K(t)|\ge\|t\|_{\mathbb T}/b$ for every $t$. When $K(t)\ge0$, integrate the slopes from zero. When $K(t)<0$, use $C-|K(t)|\ge42/512\ge 1/(2b)$. For each $d$ put $a_d=C(N-d)/N$. Then $a_d-|c_N(d)|$ is at least $(bN)^{-1}\sum_i\|x_{i+d}-x_i\|_{\mathbb T}$, while $a_d+|c_N(d)|\ge a_d$. Summing their products yields

$$
L_N^{\max}-\mathcal L_N
\ge\frac{2C}{bN^2}
\sum_{0\le i<j<N}(N-(j-i))\,\|x_j-x_i\|_{\mathbb T}.
\tag{5}
$$

If any pair of phases is separated by $\delta>0$, take at least $N/4$ other positions in the middle half of the block. Each middle position has a chronological weight at least $N/4$ to both members of the pair. The two circular distances add to at least $\delta$ by the triangle inequality. Summing these distinct pairs in (5) gives $L_N^{\max}-\mathcal L_N\ge C\delta/(8b)$.

Now divide the three consecutive dyadic shells $[B,2B),[2B,4B),[4B,8B)$ into six halves. For all sufficiently large dyadic $B$ one of the halves has an internal pair with raw circular separation at least $1/(34b)$. To see this, set $\alpha=(b-1)\beta$ and use the peer-reviewed bound $\mu(\alpha)=\mu(\pi)<8$. There is some $j\in[B,8B-2]\cap\mathbb Z$ with $\|b^j\alpha\|_{\mathbb T}\ge1/17$. Otherwise the signed representatives at these clocks all have magnitude strictly less than $1/17$. Their adjacent differences after multiplication by $b$ are integers of modulus less than one, so the representatives multiply by $b$ throughout the interval. This gives $|\alpha-a/b^B|<b^{-(8B-2)}/17$ for an integer $a$. Infinitely many such approximations would contradict the irrationality-exponent bound (after fraction reduction, their denominators tend to infinity). The separation of $y_j,y_{j+1}$ is $\|b^j\alpha\|_{\mathbb T}$. If this adjacent pair crosses a half-shell boundary, move it one clock back. The preceding pair lies inside the preceding half and its separation is at least $1/(17b)$ because multiplication by $b$ is $b$-Lipschitz. The raw tail error $O(B^{-2})$ leaves the claimed separation. The same argument also gives a full shell with that separation.

Thus on at least one of the six half-shells the selected purity is below its exact maximal value by at least $C/(272b^2)$ for every sufficiently large dyadic $B$. On the identical-forcing completed lock all raw phases are within $O(B^{-2})$ of the same point, so the Lipschitz bound on every lag gives a maximal-purity deficit of $O(NB^{-2})=O(B^{-1})$ on all six halves. The one-of-three-shell clock escape and its use for canonical tent reflectivity already appear in #752. Here the backshift handles half-block boundaries and (5) gives the separate transfer to fourth-order temporal purity. Sparse nonnormal numbers of finite irrationality exponent can still have only $O(1)$ purity deficit on each late dyadic shell. For example, the truncations and denominator separation for $\sum_{k\ge0}b^{-3^k}$ give a finite irrationality exponent as in #769. Its completed phases have total circular distance from zero $O(1)$ on each dyadic shell, since there are at most two nonzero digit positions in $(B,2B]$, and all positions beyond $2B$ contribute a bounded geometric sum. The kernel Lipschitz bound then gives $|c_N(d)-C(1-d/N)|=O(1/N)$ uniformly in $d$ there. Summing squared differences against the maximal coefficients gives the stated $O(1)$ deficit, also on transferring through the identical forcing with the changed seed. A constant deficit from an order-$B$ maximum does not pay the selected sublinear upper bound. [Zeilberger–Zudilin](https://doi.org/10.2140/moscow.2020.9.407) · [#752 chronological tent](https://github.com/femboy2112/SUCC/blob/0fef4c27bd0191354959e0fa30a7808a6897d35f/research/2026-12-08/chronological_tent/SEED_REFLECTION.md) · [#769 sparse control](https://github.com/femboy2112/SUCC/blob/bccacd194260d4c552561a9f3f0daa193fb84d00/research/2026-12-08/successor_carrier_square/SELECTED_DIVERGENCE.md)

## CH-05. Quantitative loss from the full short-history envelope

**Proved composition with an inherited endpoint estimate.** Write $M_m$ for the least common multiple of the denominators of the original $r(j)$ through $m$. The genuine endpoint theorem of Europa Weyl, equation (3), gives $\log(M_m/\operatorname{den}(U_m))=O(m^{2/3})$. Multiplying by 15 changes this loss by at most $\log15$. For $B\le n<m<2B$ one has

$$
0\le \log\frac{M_m}{\operatorname{den}(R_m-R_n)}
\ll B^{2/3}+(m-n)\log B.
\tag{6}
$$

For every even $Q=[s,s+H)$ inside $[B,2B)$ with $m=s+H-1$, each $F\in\{E_Q,E_Q-C/H\}$ satisfies

$$
\log M_m-O(B^{2/3}+H\log B)\le\log\operatorname{den}(F)
\le\log M_m+O(\log H).
\tag{7}
$$

Indeed remove from the inherited endpoint factors the entire mass of primes at most $\sqrt{8m}$. It is $O(\sqrt B\log B)$ because the available power of each such prime is at most $8m$ and there are at most $\sqrt{8m}$ such integers. All remaining factors are simple. Then remove all primes dividing an actual forcing denominator in the intervening window. This costs at most $4(m-n)\log(8m)$ or $4(H-1)\log(8m)$, respectively, by the four source addresses at each clock. In (6) the remaining possible losses divide $16^{m-n}-1$. In (7) they divide $W_Q(16)$ or enter fixed spline denominators or $H$, with logarithmic cost $O(H+\log H)$. The denominator upper bounds follow directly from $M_m$ and the kernel formula via $H^2\Lambda$. At the doubly logarithmic #769 width this leaves an $O(B^{2/3})$ deficit for every individual even local square. The novelty is a uniform quantitative retained-prime estimate after summing a signed two-time statistic, using the inherited single-state loss as a separate arrow. The qualitative (3a) and sharp extension of (4) still apply for all sublinear widths. [Europa Weyl, Prime Layers](../../2026-11-04/europa_weyl/primal/PRIME_LAYERS.md)

**Proved all-lag refinement of (3).** One can improve the first constant in the full-shell bound by retaining ten windows in which the original source has the same primary history at both clocks, along with its newborn primes. Let $t=(m-n)/n\in[0,1]$, $\mathcal W_1=\{(1,4),(4,5),(5,6),(6,9),(9,12)\}$ and $\mathcal W_3=\{(2,3),(3,4),(4,7),(7,10),(12,15)\}$. Then

$$
\log\operatorname{den}(R_m-R_n)
\ge n\!\left[6t+4\sum_{(k,l)\in\mathcal W_1\cup\mathcal W_3}
\left(\frac1k-\frac{1+t}{l}\right)_+\right]-o(B)
\ge \frac{1301}{252}n-o(B).
\tag{8}
$$

The same bracket divided by $1+t$ is at least $79/21$, giving the alternative lower bound $(79/21)m-o(B)$. To prove (8), take the indicated pairs $(k,l)$ of consecutive active multiples for primes $p\equiv a\pmod4$ in the open-closed window $(8m/l,8n/k]$, with $a=1,3$. Use only nonempty windows. The entire set of source addresses divisible by $p$ is then the same through $n$ and through $m$, since $kp\le8n$ and $lp>8m$. The windows are disjoint within each congruence class. Their log mass is the corresponding sum multiplied by $4n$, up to $o(B)$ uniformly by the fixed-modulus PNT. Separately, take the newborn primes in $(8n,8m]$ of class 1 and $(4n,4m]$ of class 3, which contribute $6(m-n)+o(B)$ before losses. All these primes have $p\gg B$, so every one that occurs in a forcing denominator is simple. At the first active isolated address its coefficient is a unit for large $B$. The inherited endpoint loss removes only $O(B^{2/3})$ mass across all windows. The remaining newborn primes divide the pair denominator. Each remaining shared prime divides it unless $p\mid16^{m-n}-1$.

To control this last set, apply the order sieve of Europa Weyl. For $p\le16B$ with $\operatorname{ord}_p(16)=q\mid(m-n)$, the log prime mass is at most $\min(q\log16,(1+16B/q)\log(16B))$. The first bound uses $p\mid16^q-1$, the second uses $p\equiv1\pmod q$. Summing over divisors gives $O_\eta(B^{1/2+\eta})$ for every fixed $\eta>0$ by the elementary divisor-function bound. Choosing $\eta<1/2$ pays this loss uniformly. The bracket in (8) is linear between the breakpoints $0,1/5,1/4,1/3,3/7,1/2,3/4,1$, and its minimum is $1301/252$ at $t=1/4$. The ratio to $1+t$ is monotone on each of those intervals, with minimum $79/21$ at $t=1/2$. The order-sieve method and shared-window construction are inherited from the projected carrier and earlier primordial pair bounds. The two lists and constants here use the literal four-lane pulse pattern.

These two constants exhaust what this count can certify from passive and newborn prime mass alone. In class 1 the active indices are $1,4,5,6\bmod8$, with representatives $1,4,5,6$, and in class 3 they are $2,3,4,7\bmod8$. Successive active multiples have gap at most 3, so at $t=1/4$ no further window with $k\ge12$ has positive length. The only omitted active index $k<12$ in either class is $k=10$ or $11$ in class 3, giving consecutive pairs $(10,11)$ and $(11,12)$ whose windows are empty there. Likewise at $t=1/2$ only $k<6$ can yield a positive shared window, and both lists already cover all such indices. Small repeated prime powers have $o(B)$ mass, so these endpoint ratios bound any gain from adding more passive or newborn windows. A larger all-lag leading constant by this strategy needs control of primes whose active history is already nonempty at $n$ and changes before $m$. The centered residues remain uncontrolled. [Earlier all-lag bounds and sieve](../../2026-11-04/europa_weyl/primal/PRIME_LAYERS.md)

## Dependencies and verdict

QN-06 plus vector van der Corput gives (1). The selected recurrence and exact primitive translate cancellation give (2). SE-01/04 and fixed-progression PNT give (3) and (4), with different prime windows for the two statements. The PF-05 primary survival theorem and the finite moving-address count give the sharp short-history denominator conclusions. The irrationality measure supplies the clock escape for (5), independently of the primary prime counts. Europa Weyl supplies the endpoint loss and order sieve for (6)–(8), combined here with the short-history signed polynomial and the original four-lane shared and newborn windows. Proof of a uniform conditional predecessor-balance estimate for the literal raw source, or a direct signed estimate for the short lag averages in (1), would change the temporal verdict. Conditional averages over embeddings and denominator rigidity leave that estimate unpaid. The work gives a finite quantitative transport step, sharp exact short-history denominator control, and an unnormalized selected saving against the lock maximum. Normality remains open.

Run the exact replay from the repository root.

~~~sh
python research/2026-12-09/operation_causal_vacuum/chronos_probe.py
~~~

The saved receipt covers dyadic and non-dyadic shells $B=16,31,48,67$. It checks 20 short-history inequalities, four weighted purity-defect inequalities, 209,579 singleton pair-prime tests, 51,006 passive-prime short-pair tests, 68,823 newborn prime tests, 188,360 shared-window prime tests, and 6,224 primary denominator predictions across 63 even local squares. The passive, newborn and shared-prime checks start from the exact observed primary support at the last clock. The asymptotic support theorem comes from PF-05 and the moving-address proof, independently of the finite counts. [Probe](chronos_probe.py) · [Receipt](chronos_receipt.json)
