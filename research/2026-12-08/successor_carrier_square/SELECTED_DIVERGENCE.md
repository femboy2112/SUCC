# A convergent locked sum, a divergent selected sum, and the unit-rate target

Use the first summable Oily quadrant, anchored at $(1,0)$ in the [Pascal square](PASCAL_SQUARE.md). Its depth-$N$ observer first samples $u=t^8$ with density $w_1(u)=u^{1/8}R(u^{1/8})/(8T_1)$ and then forms the local probability law of the actual phases $p_{1+k}=\{U_{1+k}\}$ with binomial weights $b_k=\binom Nk u^k(1-u)^{N-k}$. Only the clock index is averaged. The zero seed and the four-lane forcing are deterministic.

Let $\Phi(p)$ be the centered Green point amplitude, with $\|\Phi(p)\|^2=1/6$ and $\|\Phi(p)-\Phi(q)\|^2=2d(1-d)$, $d=\|p-q\|_{\mathbb T}$. Define the depth deficit and its cumulative value

$$
 D_N=\frac16-V_{N,1}
 =\int\sum_k b_k\left\|\Phi(p_{1+k})-\sum_l b_l\Phi(p_{1+l})\right\|^2 w_1(u)\,du,\qquad
 G(X)=\sum_{N=1}^{X}D_N .
$$

Here $X$ is a positive integer. This is dispersion of genuine phases around a local mean. Complete lock gives zero dispersion. Different lag depths or a different point kernel produce different instruments. [Original Green normalization](../principia_operatoris/OBSERVER_ALGEBRA.md) · [Earlier conditional-variance identity](../principia_virtualis/VIRTUAL_FIELD.md)

| Source using the same four-lane forcing | Growth of $G(X)$ |
|---|---|
| Raw locked seed $-\pi/16$ | Converges to a finite value. In fact $D_N\sim c_{\rm lock}N^{-9/8}$ with $c_{\rm lock}>0$. |
| Actual zero seed | $G(X)\ge c\log X-O(1)$ with $c>0$ for all sufficiently large $X$. |
| Any completed seed $x$ | $G(X)$ is bounded exactly when $15x$ has denominator a power of two. |
| Actual zero seed, criterion for normality | $\pi$ is base-16 normal exactly when $G(X)/X\to1/6$. |
| Sparse-digit comparison seed | $G(X)=\Theta(\log X)$ on an explicitly nonnormal completed orbit of finite irrationality exponent. |

## The true seed incurs a cost at every sufficiently large depth

Write $x=\pi/16$, $z_j=\{16^j x\}$, and $\alpha=15x$. The published irrationality bound for $\pi$ gives $\mu(\alpha)<8$ by nonzero rational scaling. For every sufficiently large integer $m$ there is a $j\in[m,8m]$ with $\|16^j\alpha\|\ge1/17$. Otherwise the signed representatives $v_j\in(-1/17,1/17)$ satisfy $v_{j+1}=16v_j$ there: their possible integer difference has absolute value less than one. Then $\alpha$ lies within $16^{-8m}/17$ of a rational with denominator $16^m$. Infinitely many such approximations contradict the irrationality bound, also after fraction reduction. This is the established long-gap argument, used here on the adjacent phases of the positive Pascal observer. [Zeilberger and Zudilin](https://arxiv.org/abs/1912.06345) · [Earlier SUCC gap estimate](../../2026-11-04/europa_weyl/boundary/PROOFS.md)

Take $m=\lceil N/20\rceil$. For this $j$, $d(z_j,z_{j+1})\ge1/17$. The true $d_j=d(p_j,p_{j+1})$ is at least $1/20$ eventually, since $d(p_i,z_i)\le T_i=O(i^{-2})$. Put $k=j-1$. For all sufficiently large $N$, $k/N\in[1/25,1/2]$. At each $u$, minimizing the two squared errors at a common center shows that the variance integrand is at least

$$
 \frac{b_kb_{k+1}}{b_k+b_{k+1}}\,\|\Phi(p_j)-\Phi(p_{j+1})\|^2
 \ge \min(b_k,b_{k+1})\,d_j(1-d_j).
$$

On $I=[1/64,3/4]$ the ratio $b_{k+1}/b_k=[(N-k)/(k+1)]u/(1-u)$ is at least $1/126$. The probability density $(N+1)b_k(u)$ is beta$(k+1,N-k+1)$, with mean a fixed distance from both ends of $I$ and variance at most $1/[4(N+3)]$. Its mass in $I$ is at least $1/2$ eventually, uniformly over the indicated $k$. The positive minimum of $w_1$ there is independent of $N$. This proves $D_N\ge c/N$ on the genuine raw tape for every sufficiently large $N$, hence the logarithmic cumulative lower bound. Disjoint pairs can be charged simultaneously against the same variance. The proof also gives a lower bound proportional to the count of separated adjacent pairs in this interior clock range, divided by $N$ (use one parity to keep pairs disjoint).

## The identical forcing at the locked seed gives a finite sum

Here $p_{1+k}=\{-T_{1+k}\}$. Variance is bounded above by the squared error around any constant center. Choosing $\Phi(0)$ bounds it by $2E[T_{1+K}\mid u]$ with $K$ binomial$(N,u)$. The source tail bound gives $T_{1+k}\le C/(k+1)^2$. Since $(k+1)^{-2}\le2/[(k+1)(k+2)]$, integrating the binomial expansion, or shifting factorials, gives $E[(K+1)^{-2}]\le\min(1,2/[(N+1)(N+2)u^2])$. The density obeys $w_1(u)\le C u^{1/8}$. Substitution $v=Nu$ gives $D_N=O(N^{-9/8})$ and absolute summability.

More precisely let $K_v$ be Poisson of mean $v$. For fixed $v$, binomial$(N,v/N)$ converges to this law. Boundedness of the Hilbert amplitudes gives convergence of their means and variances (truncate the counting variable and use its uniformly bounded mean). Moreover $w_1(v/N)N^{1/8}\to v^{1/8}/(32T_1)$. The previous bound gives the integrable majorant $Cv^{1/8}\min(1,v^{-2})$ after scaling. Thus

$$
 c_{\rm lock}=\lim_N N^{9/8}D_N
  =\frac1{32T_1}\int_0^\infty v^{1/8}
       \operatorname{Var}\!\left(\Phi(-T_{1+K_v})\right)\,dv .
$$

The integrand is positive for $v>0$ because both $K_v=0,1$ occur and $0<T_2<T_1<1/2$. At the completed lock all phases are zero and every $D_N$ is exactly zero. Distinguish the two preparations when reporting a finite reading.

## Exactly which completed seeds give a convergent sum?

Allow any real initial value $s$ in the same four-lane recurrence. Its completed rotation starts at $x=s+\pi/16$ and $p_j=16^j x-T_j\pmod 1$. Then

$$
 \boxed{\quad \sum_{N\ge1}D_N(s)<\infty
 \quad\Longleftrightarrow\quad
 15x\in\mathbb Z[1/16].\quad}
$$

The right side means the completed phase eventually settles at one of the fifteen fixed points $c\in\{0,1/15,\ldots,14/15\}$. The classification applies to a particular starting seed with the original forcing. Every irrational completed seed gives divergence. For $s=0$ the published irrationality exponent supplies the additional logarithmic growth bound above.

**Every adjacent jump can be charged.** Let $d_j=d(p_j,p_{j+1})$. Apply the two-point variance inequality above simultaneously to $j$ with $3j\le N\le4j$. For all large $N$, their $(j-1)/N$ stay inside the same beta concentration interval, so each integrated weight is at least $c_1/N$, independently of $j$ and $s$. Choose at each depth whichever parity of $j$ contains at least half the sum of $d_j(1-d_j)$. The chosen pairs are disjoint. Positivity, followed by changing the order of finite summation, gives

$$
 G(X)\ \ge\ c_2\sum_{j_0\le j\le X/4}d_j(1-d_j)
 \sum_{N=3j}^{4j}\frac1N
 \ \ge\ c_3\sum_{j_0\le j\le X/4}d_j .
$$

Here $1-d_j\ge1/2$ and the inner harmonic sum is at least $1/4$. Convergence forces $d_j\to0$. The raw/completed distances tend to zero, so $v_j$, the signed representative of $15\cdot16^j x$ modulo one, tends to zero as well. Eventually $|v_j|,|v_{j+1}|<1/17$; the integer $16v_j-v_{j+1}$ has absolute value less than one. Hence $v_{j+1}=16v_j$ on that entire tail. A bounded sequence satisfying this recurrence there must be identically zero there. This proves necessity.

**All eventual fixed points have the same decay exponent.** Suppose $p_{1+k}=c-T_{1+k}\pmod1$ for $k\ge k_0$. Write $A_k=\Phi(p_{1+k})$. For late $k$, $\|A_k-\Phi(c)\|^2\le2T_{1+k}\le C/(1+k)^2$. For the finitely many early $k$ the point-kernel bound is $\|A_k-\Phi(c)\|^2\le1/2$. Enlarging $C$ to at least $(1+k_0)^2/2$ covers *every* $k$. Equivalently the marginal weight of any fixed early index is at most $C_w(N+1)^{-1}[(k+1)/(N+2)]^{1/8}$ by the integrated beta bound, giving total early-index cost $O_{k_0}(N^{-9/8})$. Centering at $\Phi(c)$ now supplies the same integrable Poisson majorant as for the locked seed. Consequently

$$
 \lim_{N\to\infty}N^{9/8}D_N(s)
 =\frac1{32T_1}\int_0^\infty v^{1/8}
   \operatorname{Var}(A_{K_v})\,dv\in(0,\infty),
 \qquad K_v\sim\operatorname{Poisson}(v).
$$

For each $v>0$ there is positive Poisson probability on any two consecutive late indices, whose raw phases $c-T_j$ differ since $0<T_{j+1}<T_j<1/2$. The point amplitude separates these phases, proving strict positivity. The coefficient can depend on the early orbit. In particular a denominator-17 completed point lies outside the convergence class (its orbit has period two), while $x=1/240$ enters the fixed point $1/15$ after one tick.

For every rational completed seed outside this subgroup, its eventual nonconstant cycle gives positive linear growth. The [periodic rate calculation](PERIODIC_RATES.md) gives its coefficient and an explicit sequence of periodic orbits whose limiting slopes approach the normality target arbitrarily closely. Removing the finite transient from each binomial distribution costs vanishing mass at every interior $u$.

## Why the unit-rate target is exact

The unit successor contributes $1$ at each depth, so the reference mass at depth $X$ is exactly $X$. If $\pi$ is normal, the Pascal theorem yields $V_{N,1}\to0$ at all integer depths; Cesàro averaging gives $G(X)/X\to1/6$. Conversely this rate means $\sum_{N\le X}V_{N,1}=o(X)$. For any prefix length $M$ choose a depth $N\in[2M,4M]$ minimizing $V_{N,1}$ there. Positivity implies that its value tends to zero as $M\to\infty$. The proof of the [Pascal criterion](PASCAL_SQUARE.md) applies to those depths: the binomial mixture weights approach integrated $w_1$ on the unit mesh, and $w_1$ is positive on every closed interior interval. All limiting unweighted angular laws on proportional interior intervals are consequently absolutely continuous with respect to Haar and radix invariant, hence Haar. Taking a subsequence with $M/N\to a\in[1/4,1/2]$, then dropping an initial interval of length $\epsilon N$ and sending $\epsilon\downarrow0$, gives uniform distribution at arbitrary prefixes. The raw and completed mean discrepancies differ by $o(1)$ there. This proves the converse. Testing the normalized cumulative mass only at dyadic $X$ also suffices by positivity of $V$ and doubling.

## A comparison showing the size of the unpaid estimate

Put $\xi=\sum_{l\ge0}16^{-3^l}$ and change the initial state to $\xi-\pi/16$, so the completed phases are $\{16^j\xi\}$. Its nonzero digits have zero density. The rational-separation argument in the cited gap paper gives $\mu(\xi)=3$. One can see the upper bound by comparing a rational $a/q$ with the first truncation of denominator $d=16^{3^l}$ for which $d^2\ge4q$: unequal rationals are separated by $1/(qd)$ while the truncation error is at most $2d^{-3}$. Also $d\le(4q)^{3/2}$ for large $q$. Equal truncations have errors at least $d^{-3}$. The truncations give the matching exponent. The previous jump proof therefore gives $D_N\ge c_\xi/N$ for this raw tape as well.

For the upper bound the mixed binomial probability of each $k$ is at most $C(N+1)^{-1}[(k+1)/(N+2)]^{1/8}$ by the beta identity above and concavity of $u^{1/8}$. Bound the variance by twice the mean circular distance to zero. The raw tail correction contributes $O(N^{-9/8})$ as for the lock. In the completion, each isolated digit at position $s=3^l\le N+1$ contributes at most $C(s/N)^{1/8}/N$, after summing its preceding geometric distances $16^{j-s}$ for $j<s$. These bounds sum to $O(1/N)$ over the geometric sequence $s=3^l$. All digits with $s>N+1$ together contribute $O(1/N)$ by summing the double geometric tail and using the uniform $C/N$ bound on weights. Consequently $D_N=\Theta(1/N)$ for this explicitly changed seed. Pure source closure and a finite irrationality exponent cannot guarantee a positive linear rate of dispersion. [Sparse-digit construction](../../2026-11-04/europa_weyl/boundary/PROOFS.md)

**Verdict.** Convergence characterizes the full set of eventual fixed phases, and the genuine zero seed incurs at least logarithmic cumulative dispersion. The open step is the selected *rate*, equivalently $\sum_{N\le X}V_{N,1}=o(X)$. The finite probe checks signs, source indices, and quantitative jump charges; it supplies no universal limit for $\pi$. [Probe](selected_divergence_probe.py) · [Receipt](selected_divergence_receipt.json)
