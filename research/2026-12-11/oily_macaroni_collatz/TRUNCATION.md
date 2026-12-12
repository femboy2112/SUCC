# Syracuse cancellation with fewer commands than ternary digits

**RT1–RT3 · DISCLOSED / local proof with published inputs.** This optional strengthening addresses a Fourier estimate only. For $q\ge N$ it allows $q-N\le N^{1-\delta}$ excess ternary digits for each fixed $0<\delta<1$, with arbitrary power savings, even after summing absolute values over the total clock. RT3 also identifies a sharp Gaussian transition in the maximum over primitive frequencies when the excess is linear. The logarithmic extension $q-N=O(\log N)$ already follows from Tao's (7.10) by paying a bounded factor per omitted pair. It does not require the stopping argument here.

**Source and scope.** Equation and lemma numbers refer to [T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi 10 (2022), e12, §7](https://doi.org/10.1017/fmp.2022.8). Our $q$ is his $n$. We use the triangle geometry of Lemma 7.4 and the renewal estimates of Lemmas 7.6–7.7. We adapt the proof of Proposition 7.8, retaining the geometry for the **full** conductor while ending the white-point penalties early. We supply the needed fixed-time version of Lemma 7.10 and the subsequent crossing argument below. No priority claim. The randomness throughout is an auxiliary iid law. Selecting a single integer orbit requires a separate argument.

## RT1. Truncated renewal estimate

Let $q\ge1$, $3\nmid\xi$, $L=\lfloor q/2\rfloor$. Use natural logs. For $1\le j\le L$ and $l\in\mathbb Z$, call $(j,l)$ white if
$$
 \left\|\frac{\xi 3^{2j-2}(2^{1-l}\bmod 3^q)}{3^q}\right\|_{\mathbb R/\mathbb Z}>\epsilon
$$
and black otherwise, as in (7.7)–(7.9). Take $\epsilon$ sufficiently small and absolute as in §7, put $\eta=\epsilon^3$, and write $W$ for the white set, empty outside this strip. Let $a_i$ be independent with $\Pr(a_i=t)=2^{-t}$ for integers $t\ge1$, $b_j=a_{2j-1}+a_{2j}$ and $B_j=\sum_{i\le j} b_i$. For every $A\ge1$, uniformly in $q,\xi$ and integers $0\le R\le L$,
$$
 \boxed{\displaystyle
 \mathbb E\exp\left(-\eta\sum_{j=1}^{L-R}
 1_{\{b_j=3\}}1_W(j,B_j)\right)
 \ll_A \left(\frac{1+R}{q}\right)^A .}
 \tag{RT1}
$$
At $R=0$ this is (7.10). Removing $R$ terms from that estimate directly would lose $e^{\eta R}$.

### Renewal and crossing facts

In the infinite sequence, the points $(j,B_j)$ with $b_j=3$ are successive partial sums of iid increments $V_i$ having Tao's law Hold, by (7.25)–(7.28). Indeed, after every success we start afresh and $\Pr(b_j=3)=1/4$. The first coordinate has geometric law with mean 4. Write $(J_i,H_i)=V_1+\cdots+V_i$, with zero at $i=0$, and $X_i=(j,l)+(J_i,H_i)$ for a fresh walk from any given point.

By Lemma 7.4 and (7.11), the black points are disjoint lattice triangles
$$
 x\ge u,\qquad y\le v,\qquad (x-u)\log9+(v-y)\log2\le D
$$
with top left $(u,v)$ and size $D$. The triangles are separated from each other and from the right end of the strip by a distance growing at least as a positive constant times $\log(1/\epsilon)$, up to rounding. From a black $(j,l)$ put $s=v-l$, $m=L-j$ and $K=\min\{i\ge1:H_i>s\}$ as in (7.44). By (7.52), $s\le(\log 9/\log 2)m$ (a rounding error $O(1)$ would also suffice).

We need the following three consequences, always for the full strip.

1. There is an absolute $c_0>0$ such that $\Pr(X_K\in W)\ge c_0$ from **any** black starting point. This is the argument of (7.48)–(7.51), also used for (7.59). By Lemma 7.7, with probability bounded below, $H_K-s=O(1)$ and $J_K=s/4+O(\sqrt{1+s})$, with absolute constants. Since $1/4<\log 2/\log 9$, the landing then lies above the top of the triangle and within bounded distance of it, including when $s$ is small. Indeed $j+s/4\le u+D/\log9-(\log2/\log9-1/4)s$. The separation in Lemma 7.4 makes this landing white for sufficiently small $\epsilon$.
2. For each fixed integer $P\ge1$, $\Pr(J_{K+P}\ge0.9m)\ll_P e^{-cm}$ for large $m$. This is the estimate just below (7.54). Lemma 7.7 gives an exponential tail past $0.8m$ since $s/4\le (\log9/(4\log2))m<0.8m$. The next $P$ first-coordinate increments are independent geometric variables after stopping, with exponential tails.
3. For $s>m/(\log m)^2$ and each fixed $p\ge0$, the size of the triangle containing $X_{K+p}$ is tight as $m\to\infty$, uniformly in the conductor, primitive frequency and start. Assign size zero when the point is outside the black set. Explicitly, for each $\alpha>0$ some fixed $Y=Y(p,\alpha)$ makes the probability of size at least $Y$ less than $\alpha$ for all sufficiently large $m$.

In fact 3 holds whenever $s\to\infty$, without its displayed lower bound involving $m$. Here is a proof following the packing idea of Lemma 7.10, (7.63)–(7.66). By Lemmas 7.6–7.7 and independence of the next $p$ increments, outside an event of probability less than $\alpha/2$ the landing $(x,y)=X_{K+p}$ satisfies
$$
 v<y\le v+C,\qquad |x-(j+s/4)|\le C\sqrt{1+s}
$$
for fixed $C=C(p,\alpha)$. Also $\sup_z\Pr(x=z)\ll (1+s)^{-1/2}$ by summing Lemma 7.7 over the overshoot and convolving with those next increments. Because $s\to\infty$, every such $x$ lies inside the original top edge, at horizontal distance tending to infinity from either endpoint. Use $j\ge u$ for the left endpoint and the strict slope inequality in 1 for the right.

Suppose the landing is in a new triangle with data $(u',v',D')$, $D'\ge Y$. Choose a fixed integer $h>C\log 2/\log 9$. If $u'\le x-h$, then $(x-h,v)$ lies in both triangles, since moving left $h$ compensates for moving down at most $C$. Hence $x-h<u'\le x$. Now $(u',v)$ lies on the old top, so the new lower intercept $v'-D'/\log 2$ belongs to $(v,v+C]$. At height $v+\lfloor Y/(2\log 2)\rfloor$, each such new triangle therefore contains a horizontal lattice interval starting at $u'$ of length $\gg Y$ for sufficiently large $Y$. Disjointness forces the distinct $u'$ to be $\gg Y$ apart. There are $O_C(1+\sqrt{1+s}/Y)$ possible starts, each allowing at most $h$ landing abscissae. The atom bound makes their total probability $O_{C,h}((1+s)^{-1/2}+1/Y)$. Choose $Y$ large and then $s$ large, proving the strengthened 3.

### A fixed number of renewals after a long crossing

If $s>m/(\log m)^2$, then for any $\gamma>0$ there is a fixed $P$ such that for large $m$,
$$
 \mathbb E\left[
 1_{\{J_{K+P}<0.9m\}}
 \exp\left(-\eta\sum_{p=0}^{P-1}1_W(X_{K+p})\right)\right]\le\gamma .
 \tag{*}
$$
This is the part of (7.55) used here. We give a stopping argument to keep every tested point inside the retained strip on the indicated event.

Start trials at time $K$. If the current point is white, score one and advance one renewal. If black, cross its triangle by the same strict vertical passage rule as in 1, score one if the landing is white and zero otherwise, then advance one further renewal. If already outside the strip, assign an artificial score of one and advance one renewal. The latter convention is used only for the unconditional estimate on the trial process. Conditional on the past at a trial start, the chance of score one is at least $c_0$ by 1 and the independence of subsequent increments. Thus the exponential moment of minus $\eta$ times the total score of $M$ trials is at most $(1-c_0(1-e^{-\eta}))^M$. Fix $M$ making this less than $\gamma/2$.

For these $M$ trials some deterministic $P$ suffices to finish by $K+P$ with failure probability less than $\gamma/2$, uniformly for all large $m$. Start with $P_0=0$. Given $P_i$, apply 3 to each $0\le p\le P_i$ and take a union bound to ensure that all black points at those times after $K$ have size below a fixed $Y_i$ except with probability less than $\gamma/(2M)$. On this good event a trial begun by $K+P_i$, at or after $K$, ends by $K+P_{i+1}$ with $P_{i+1}=P_i+\lceil Y_i/\log 2\rceil+2$, since vertical increments are at least one. Set $P=P_M$ and sum the failure probabilities. On success and $J_{K+P}<0.9m$ no artificial score occurs, and the scores count distinct white points among the indicated $P$ renewals. This proves (*), without conditioning the increment law on a successful trial.

### The shortened recursion

For $j\ge1$ define
$$
 Q_R(j,l)=\mathbb E\exp\left(-\eta\sum_{i\ge0}
 1_{\{j+J_i\le L-R\}}1_W(X_i)\right).
$$
The starting point is counted. We claim
$$
 Q_R(j,l)\le
 \left(\frac{C_A(1+R)}{\max(L-j,1)}\right)^A .
$$
This is trivial for $m=L-j\le C_A(1+R)$. Proceed upward in integer $m$, with $C_A\ge 10$ sufficiently large. For any finite positive stopping time $\tau$ below, split the product just before $X_\tau$, as in (7.35), (7.45) and (7.53). By the induction hypothesis at $X_\tau$ it suffices to verify
$$
 \mathbb E\left[
  \exp\left(-\eta\sum_{0\le i<\tau}
   1_{\{j+J_i\le L-R\}}1_W(X_i)\right)
  \max(1-J_\tau/m,1/m)^{-A}\right]\le1 .
 \tag{**}
$$
For $\tau=1$ or $K+P$ with fixed $P$, the part where $J_\tau\ge0.9m$ is $O_{A,P}(m^A e^{-cm})$ by the geometric tail or 2. Otherwise every point before stopping is retained because $m/10>R$. On this event the weight after the exponential is at most $10^A$ and differs from 1 by at most $O_A(J_\tau/m)$.

* From a white point use $\tau=1$. The left side is at most $e^{-\eta}+O_A(1/m)+O_A(m^A e^{-cm})$.
* From a black point with $s\le m/(\log m)^2$, use $\tau=K+1$ to include the landing itself. Since $K\le s+1$, $\mathbb E J_{K+1}\le4(s+2)$. By 1 the left side is at most $1-c_0(1-e^{-\eta})+O_A((s+2)/m)+O_A(m^A e^{-cm})$.
* For a longer black crossing, use $\tau=K+P$ with (*) at $\gamma=10^{-A}/2$. The left side is at most $10^A\gamma+O_{A,P}(m^A e^{-cm})$.

All three bounds give (**) for sufficiently large $C_A$. Finally the left side of RT1 is $\mathbb E Q_R(V_1)$ as in (7.36). If $J_1\le L/2$, use the claim, otherwise use $Q_R\le1$ and the geometric tail. Enlarging the implicit constant for bounded $q$ proves RT1.

## RT2. Joint Fourier bound

Write $S_i=\sum_{h\le i}a_h$, $\beta_N=\sum_{i=1}^N3^{i-1}2^{-S_i}$, and $\chi(x)=\exp(2\pi i\xi x/3^q)$ on the residue group, reading powers of 2 by modular inversion. For $q,N\ge1$ and $3\nmid\xi$,
$$
 \boxed{\displaystyle
 \sum_t\left|\mathbb E\left[\chi(\beta_N)1_{\{S_N=t\}}\right]\right|
 \ll_A\left(\frac{1+(q-N)_+}{q}\right)^A .}
 \tag{RT2}
$$
For $N\le q$, condition on all $\lfloor N/2\rfloor$ pair totals and the final singleton when present. This fixes $S_N$. The conditional splits are independent. Pair $j$ contributes $3^{2j-2}2^{-B_j}(2^{a_{2j}}+3)$ to the offset. For $b_j=3$ the last factor is equally likely 5 or 7. The conditional character factor has modulus at most $e^{-\eta}$ at a white point, by the cosine calculation of Lemma 7.2. All other factors have modulus at most one. Apply the triangle inequality **after** conditioning, then sum over $t$. Each conditioning outcome contributes once, giving the left side of RT1 as an upper bound with $R=L-\lfloor N/2\rfloor$. For $N>q$, $\beta_N=\beta_q\bmod3^q$ and the extra independent clock convolves the complex coefficients with a probability law, contracting their absolute sum. This proves RT2.

For fixed $0<\delta<1$ and $q\asymp N$, $q-N\le N^{1-\delta}$, take $A$ arbitrarily large to obtain $O_{\delta,D}(N^{-D})$ for any prescribed $D$, with dependence on the comparison constants. Any fixed multiple of $N^{1-\delta}$ in the excess is allowed as well.

**Adversarial boundary.** For $N=1$ the left side of RT2 is exactly 1 at every conductor. For any $N$, a trivial character likewise gives 1. Thus arbitrary shortening with decay in $q$ alone, or omission of primitivity at the declared conductor, would fail. At proportional positive excess RT2 alone is only $O_A(1)$. Even RT2 at zero excess gives no pointwise lower bound for a specified offset without further arguments.

## RT3. The sharp transition at linear excess

Let $\theta=\log_2 3$. For $q\ge N$ and any subset $U\subseteq\mathbb Z$, define
$$
 M_{N,q}(U)=\max_{3\nmid\xi}
 \sum_{t\in U}\left|\mathbb E\left[
 e^{2\pi i \xi\beta_N/3^q}1_{\{S_N=t\}}\right]\right|,
$$
with the same modular convention as in RT2. Then, **uniformly in both $q\ge N$ and $U$** as $N\to\infty$,
$$
 \boxed{M_{N,q}(U)=\Pr(S_N\in U,\ S_N\le\theta q)+o(1).}
 \tag{RT3}
$$
For $U=\mathbb Z$, if $(\theta q-2N)/\sqrt{2N}\to z\in[-\infty,\infty]$, the limit is the standard normal distribution function $\Phi(z)$ by the iid central limit theorem, since each command has mean 2 and variance 2. In particular the cutoff in $q/N$ is $2/\theta$. The error here is absolute. No relative estimate on a single rare clock slice follows.

**Lower bound by an explicit primitive frequency.** Take $T=\lfloor\theta q-3\log_2 N\rfloor$, positive for large $N$, and $\xi=2^T$. On $S_N\le T$, all denominators cancel, so the modular phase is the ordinary phase $2^T\beta_N/3^q$ in turns. Its expectation multiplied inside by $1_{\{S_N\le T\}}$ is at most $N^{-3}\mathbb E\beta_N=N^{-2}/3$ since $\mathbb E 2^{-a_i}=1/3$. Use $|e^{2\pi i x}-1|\le2\pi |x|$ and keep only $t\in U$ with $t\le T$. This gives the desired probability with loss $O(N^{-2}+(\log N)/\sqrt N)$, using $\sup_t\Pr(S_N=t)\ll N^{-1/2}$ from $2^{-t}\binom{t-1}{N-1}$ by the ratio test and Stirling's formula.

**Upper bound by the height of finitely many trials.** Start at the first actual renewal $V_1=(J_1,H_1)$ and run the trials used in (*) with the full strip. Write $\tau_M$ for the renewal index at which the $M$th trial finishes, i.e. the starting index of the next trial. We claim that for every fixed $M$ and $\alpha>0$ there is a constant $C=C(M,\alpha)$, independent of $q,\xi$, such that
$$
 \Pr(H_{\tau_M}>\theta q+C)<\alpha .
 \tag{***}
$$

To prove this, first consider a trial begun on a black triangle at vertical distance $s$ from its top $v$. For all sufficiently large $s$, with conditional probability at least $1-\alpha/3$ the trial and up to $M-1$ further trials finish at height at most $v+C_1$, with $C_1$ fixed. Indeed the landing overshoot is uniformly tight by Lemma 7.7. The trial advances one extra renewal beyond that landing. By the strengthened fact 3, the same finite iteration of union bounds used for (*) applies to subsequent trials starting one renewal after the landing, now with $P_0=1$. It bounds the number of renewals needed after landing by a fixed $P$ except with probability less than $\alpha/9$. The total vertical increment over the next $P$ renewals is tight by Lemma 7.6. Taking the overshoot and increment exceptions each below $\alpha/9$ proves the assertion. All these estimates are uniform from the given trial start by independence of the future increments.

Fix $B$ large enough that this assertion applies for $s>B$. Stop at the start of the first such trial among the $M$ trials, or after all $M$ if there is none. Until then each trial consumes at most $\lceil B\rceil+2$ renewals. Thus with probability at least $1-\alpha/3$ the height then is at most a fixed $C_2$, by bounding it by $H_{1+M(\lceil B\rceil+2)}$. If a long crossing occurs, its top is at most $C_2+\theta q$ on this event, because $s\le(\log9/\log2)(L-j)\le\theta q$. Applying the preceding conditional assertion at this first long crossing proves (***) with $C=C_1+C_2$. This controls all trials even when a rare crossing passes the end of the strip.

Let $N'=2\lfloor N/2\rfloor$. On $S_{N'}>\theta q+C$ and $H_{\tau_M}\le\theta q+C$, strict increase of $B_j$ gives $J_{\tau_M}<N'/2$. Thus every trial with score one counts a distinct genuine white point in the first $N'/2$ pairs. For each primitive frequency the same conditional bound as in RT2, restricted to $S_N\in U$, gives
$$
 M_{N,q}(U)
 \le \Pr(S_N\in U,\ S_{N'}\le\theta q+C)
     +\alpha+(1-c_0(1-e^{-\eta}))^M .
$$
Here the bound is uniform before taking the maximum. The first term is at most $\Pr(S_N\in U,\ S_N\le\theta q)+O((C+\log N)/\sqrt N+N^{-2})$ by dropping the event $S_N-S_{N'}>2\log_2 N$ and using the same atom estimate. Take $M$ large, then $\alpha$ small, then $N$ large. This proves RT3.

**Corollary on an individual central clock.** Fix $C>0$ and $0<\delta<1$. Uniformly in $|t-2N|\le C\sqrt N$, for $q\ge N$ the maximum over primitive characters satisfies
$$
 \max_{3\nmid\xi}\left|\mathbb E[\chi(\beta_N)\mid S_N=t]\right|=
 \begin{cases}
 o(1),&\theta q\le(2-\delta)N,\\
 1-o(1),&\theta q\ge(2+\delta)N .
 \end{cases}
$$
For the first range choose $d=\lfloor(1-\delta/4)N\rfloor$. Split at $d$ and sum over $S_d=l$. Given that clock, the tail is independent with its own character dilated by $3^d2^{-l}$. Its coefficient at clock $t-l$ is bounded by the clock probability $O_\delta(N^{-1/2})$. The sum of absolute prefix coefficients is at most $M_{d,q}(\mathbb Z)=o(1)$ by RT3, since $\theta q\le2d-\delta N/2+O(1)$. Divide by $\Pr(S_N=t)\gg_C N^{-1/2}$ from Stirling. For the second range take $\xi=2^t$. Since $2^t\beta_N$ is integral on this slice, the error from 1 is at most $2\pi\,2^{t-\theta q}\mathbb E\beta_N/\Pr(S_N=t)=o(1)$. The transition on a single clock within $O(\sqrt N)$ of the cutoff remains outside this corollary.

**Boundary and next test.** At $\theta q=2N+O(1)$ the full clock sum approaches $1/2$. Thus a uniform vanishing bound there is refuted even though each individual clock coefficient vanishes in absolute size. Strictly below the cutoff the next quantitative issue is whether arbitrary power savings persist all the way through a fixed positive linear excess. Passing from individual frequencies to joint density bounds at those depths requires additional estimates.
