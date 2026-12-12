# Two white tapes, sparse carries, one BBP constant

**Steelman.** Can the apparatus always return the same number when its input and one output pass *every* distributional test for fresh uniform noise? Yes, through their coupling and a sparse integer channel. There is a Gaussian fluctuation theorem even if the selected digits of $\pi$ fail normality. A second, phase-sensitive test retains precisely that open question.

**Verdict and dependencies.** LM1–5 are local proofs for the given abstract experiment. [VACUUM](VACUUM.md) gives a model source by grouping fresh independent fair signs four at a time. Actual preparation, independence and repeatability are unverified. The deterministic arithmetic comes from the [BBP identity and proof spine](../../../docs/principia/PROOF_SPINE.md). See the [pinned sibling audit](FRONTIER.md) for #888 SO-07–09's marginal trap, #889 AN-06–07's horizon, #890 FD-08's odd conductors, #891 PT-06's clock and #892 IN-01–03,08's counter and primitive tests. The following proofs use the explicit recurrence. Classical [stochastic rounding](https://doi.org/10.1098/rsos.211631) describes each individual marginal. Here the *joint* law at all precisions matters. No claim of historical priority.

## LM1 · A pathwise sum and a distributional optimum

Write $b=16$, $\theta=\pi/16$, $s=8j-7$ for $j\ge1$, and
$$
 r_j=\frac4s-\frac2{s+3}-\frac1{s+4}-\frac1{s+5}
 =\frac6{s(s+3)}+\frac4{s(s+4)}+\frac5{s(s+5)}.
$$
Set $U_0=0$, $U_j=bU_{j-1}+r_j$, $\theta_n=b^{-n}U_n$, $x_n=\{U_n\}$, $z_n=\{b^n\theta\}$ and
$T_n=b^n\theta-U_n=\sum_{k\ge1}b^{-k}r_{n+k}<(8n+1)^{-2}$.
Only $r_j$ is supplied to the transducer.

Start two registers at the **same** $X\in[0,1)$, taken uniform for law statements. Update
$$
 X_j=\{bX_{j-1}\},\qquad R_j=\{bR_{j-1}+r_j\}=\{X_j+x_j\}.
$$
Read $A_j=\lfloor bX_{j-1}\rfloor$, $B_j=\lfloor bR_{j-1}\rfloor$ and
$W_j=\lfloor\{bR_{j-1}\}+r_j\rfloor$. The two digit tapes $A,B$ each have the exact iid uniform law. Indeed, partitioning a uniform register into its $b$ equal branches makes the branch index independent of the uniform fractional remainder. Adding a prescribed rotation to that remainder preserves this product law. Iterate conditional on each tape's own past. The tapes are coupled, already $A_1=B_1$. Also $W_1=3+\operatorname{Bernoulli}(2/15)$ in law and each $W_j$ for $j\ge2$ is Bernoulli with mean $r_j$.

For **every seed**, telescoping the two recursions gives
$$
 M_n=\sum_{j=1}^n b^{-j}(B_j+W_j-A_j)
 =\theta_n+b^{-n}(X_n-R_n)=b^{-n}\lfloor X_n+U_n\rfloor .
$$
Thus $|M_n-\theta|\le b^{-n}(1+T_n)$ and the infinite signed digit sum equals $\theta$. Even all-zero input gives this bound. Deleting $W$ loses at least $3/b$ on every path. Replacing $R_0$ by a different seed $X'$ adds $X'-X$ to the limit. Setting the drive to zero preserves both white marginals with zero limit. These interventions locate the information in the programmed response and preparation.

With uniform seed, $E M_n=\theta_n$ and $\operatorname{Var} M_n=b^{-2n}v(x_n)$ for $v(t)=t(1-t)$. This is minimal among all unbiased $b^{-n}\mathbb Z$-valued reports of $\theta_n$. For any such report scaled to integer $m$, take expectations of $(m-a)(m-a-1)\ge0$ with $a=\lfloor U_n\rfloor$. Equality forces the adjacent-point law. This optimum applies at each precision simultaneously, with no independence across precisions.

## LM2 · Last correction and its heavy tail

Let $Y_n=\{X_n+z_n\}$, the *unforced* orbit from $\{X+\theta\}$. Then $R_n=\{Y_n-T_n\}$. For $i\ge2$ write $q_{i-1}=bT_{i-1}=r_i+T_i<1$. The $i$th digit $B_i$ disagrees with $\lfloor bY_{i-1}\rfloor$ exactly on
$E_i=\{Y_i<q_{i-1}\}$, by subtracting $q_{i-1}$ before the floor and reducing the digit modulo $b$. Also
$$
 \{W_i=1\}=\{R_i<r_i\}=\{T_i\le Y_i<q_{i-1}\}.
$$
For $i\ge3$, $q_{i-1}<1/b$, so on $E_i$ the next step has $Y_{i+1}=bY_i$. Hence $W_i$ marks precisely the *end* of a run of disagreements, $1_{E_i\setminus E_{i+1}}$. The sum of disagreement probabilities is finite, so there are only finitely many a.s. This assertion would be false for the seed $X=1-\theta$, which disagrees forever but emits no further pulses from $i=2$.

Let $L$ be the last nonzero correction, possibly infinite. As $N\to\infty$,
$$
 \Pr(L\ge N)=\Pr(\exists i\ge N:E_i)
 =\sum_{i\ge N}r_i+O(N^{-2})=\frac{15}{64N}+O(N^{-2}).
$$
The equality of events up to null sets holds for $N\ge3$. To prove the estimate, take $j>i\ge2$, $d=b^{j-i}$. If $d q_{i-1}\le1$, a pulse at $i$ forces $Y_j=dY_i\ge bT_i=q_i\ge q_{j-1}$, excluding a second pulse on **all** paths. Otherwise conditional on $Y_j$, the $d$ equally spaced possible predecessors place mass at most $r_i+2/d$ in the pulse interval. This is at most $(1+32/15)r_i$ since $1/d<q_{i-1}\le16r_i/15$. Summing the pair bounds and applying the two-term union inequalities proves the estimate using $r_i=15/(64i^2)+O(i^{-3})$. Consequently the expected pulse count is finite while $E L=\infty$. This gives a limitation for observers hoping to wait out the transient. It gives no last-pulse prediction at seed zero.

## LM3 · Causality, optimal reads and a finite-state cost

Read successive input digits on demand. For $M_n$ alone compare $X_n$ with $1-x_n$ using rational arithmetic. Reduced denominators of $r_j$ are odd since $-2/(s+3)-1/(s+5)=-(3j-1)/((2j-1)(4j-1))$ and $s,s+4$ are odd. The same holds for $U_n$. Thus if $x_n\ne0$ the threshold is never a radix endpoint. For any sequential reader computing that particular coupled report almost surely from the input stream alone, every cylinder through depth $n$ has mixed verdicts. At depth $n+k$, exactly one of the $b^k$ subcells per such parent remains mixed. Reading to resolution attains the lower bound $n+b/(b-1)$ expected digits. For $x_n=0$ no input is needed. Null tie streams can require infinite delay.

For all three tapes through $n$, obtain $A$ directly and at each $j\le n$ also resolve $M_j$ and the carry of $X_j+\{b x_{j-1}\}$, which determines $B_j$ given $A_j$. Recover $W_j$ by differencing $M$. At depth $n+k$ the union bound for unresolved comparisons is $2b^{-k}/(1-b^{-1})$. Capping the $k=0$ term at one, the expected excess over $n$ reads is at most $1+2b/(b-1)^2$. This prices input reads only. In particular finite rational interval comparisons define a causal implementation with buffering and almost sure termination at every finite horizon.

**State lower bound.** A fixed homogeneous transducer starts at one state and reads one fresh uniform hex symbol per microstep. Each state and symbol deterministically specify a successor and either silence or one integer emission. Suppose a next emission occurs a.s. from every reachable state. Just matching $E[\text{emission}_j]=r_j$ through $N$ (for example $W_j$ or $B_j+W_j-A_j$) forces at least $N-o(N)$ states. The clock, pending symbols and persistent arithmetic storage must all be counted. This is a bound on states, logarithmic in bits.

Let $Q$ be the reachable state count, $S$ count silent edges by ordered pair, $F_a$ count edges emitting $a$. The next-emission kernels are
$P_a=(bI-S)^{-1}F_a$ by summing silent paths. Indeed the silent probabilities tend to zero uniformly on the finite state set, giving a convergent matrix geometric series. They have common denominator $D=\det(bI-S)$, with $1\le D\le b^Q$. To see the determinant bound, expand multilinearly in rows by independently choosing an outgoing symbol at each state. The chosen row is $e_i-e_k$ for a silent transition to $k$ and $e_i$ for an emission. A silent cycle gives zero determinant by row dependence. Otherwise a topological ordering gives determinant one. Hence $D$ counts acyclic choices. Multiplying the first $j$ emission kernels shows $D^j r_j$ must be integral.

Every prime $7\le p\le4N-1$ divides $D$. For $p\equiv1,5\bmod8$ take $s=p$ or $s+4=p$, respectively. For $p\equiv3,7\bmod8$ take $s+5=2p$. In each case $1\le j\le N$, the coefficient is a unit at $p$, and the other denominators differ by at most five, so cancellation is impossible. The same proof includes primes up to $8N-7$ in classes $1,5$. To see the asymptotic without prime distribution estimates set $m=2N-1$. In $\binom{2m}m\ge4^m/(2m+1)$ the exponent of $p$ is at most $\lfloor\log_p(2m)\rfloor$ by the factorial floor formula. Extra prime powers contribute at most $\sqrt{2m}\log(2m)$ to the log. Removing the first three primes costs $O(1)$. Hence $Q\log b\ge\log D\ge(4N-o(N))\log2$. A time-dependent table supplies extra state outside this model. Matching one rounded scalar or approximate moments is a different task.

## LM4 · A Gaussian law without a digit hypothesis

Set $C_n=b^n(M_n-\theta_n)=X_n-R_n$, $H_n=b^n(M_n-\theta)$, and $Z_n=X_n-Y_n$. With uniform input,
$$
 H_n=C_n-T_n=Z_n-1_{\{Y_n<T_n\}},\qquad
 Z_n=1_{\{X_n\ge1-z_n\}}-z_n .
$$
Thus both replacements of $Z$ have summable expected absolute errors. Write $\beta=1/b$, $V_N=\sum_{n=1}^N v(z_n)$. Then
$$
 \frac{\sum_{n=1}^N C_n}{\sqrt{(1+\beta)V_N/(1-\beta)}}
 \ \Longrightarrow\ \mathcal N(0,1),
$$
and the same holds for $H,Z$. This is a law over the common seed with the actual deterministic $V_N$. It presumes no limiting empirical distribution or linear variance growth for the selected orbit.

**Divergence.** For any irrational starting angle, infinitely many $z_n$ lie in $[1/(2b),1-1/(2b)]$, since outside this interval the distance to the nearest integer multiplies by $b$ at the next step. Hence $V_N\to\infty$. Additionally for $\pi$ the [Zeilberger–Zudilin irrationality measure bound](https://arxiv.org/abs/1912.06345) gives $V_N\gg\log N$. Indeed avoiding that interval throughout $h,\ldots,8h$ would imply $\|b^h\theta\|<b^{-7h}/(2b)$, giving an approximation to $\pi$ of denominator at most $b^{h-1}$ with error below $b^{-8h}$. Their exponent below eight precludes this for large $h$ (reduced denominators must tend to infinity). Take disjoint blocks $h=9^j$. Only divergence is needed for the limit.

**Reverse conditioning.** For $i<j$ let $\mathcal F_j=\sigma(X_j)$. The conditional law of $X_i$ is uniform on $(k+X_j)/b^{j-i}$ over the allowed integers $0\le k<b^{j-i}$. Counting crossings of $1-z_i$ yields
$$
 E[Z_i\mid\mathcal F_j]=\beta^{j-i} Z_j,\qquad
 E[Z_i Z_j]=\beta^{j-i}v(z_j).
$$
In particular $D_n=Z_n-\beta Z_{n+1}$ is a centered Bernoulli difference conditional on $\mathcal F_{n+1}$. Its conditional variance is
$$
 Q_n=v((d_{n+1}+I_{n+1})/b),\qquad
 d_{n+1}=\lfloor bz_n\rfloor,\quad I_{n+1}=Z_{n+1}+z_{n+1}.
$$
Consequently $Q_n-EQ_n$ is a bounded deterministic multiple of $Z_{n+1}$. Summing the geometric covariance formula gives $\operatorname{Var}(\sum Q_n)=O(V_N+1)$ and orthogonality gives
$s_N^2=\sum EQ_n=(1-\beta^2)V_N+O(1)$.

**Limit proof.** Take $s=s_N$ and expose steps $N,\ldots,1$ in reverse order, freezing before accumulated predictable variance would exceed $2s^2$. The probability of freezing is $O(s^{-2})$ by Chebyshev. Denote stopped sums by $D^*,Q^*$. For fixed real $t$, track the product with successive factors $\exp(itD_n/s+t^2Q_n/(2s^2))$ until freezing. The modulus stays at most $\exp(t^2)$. Since $|D_n|\le1$, Taylor expansion gives conditional expectation $1+O_t(Q_n/s^3)$ for each active factor. Telescoping expectations gives
$E\exp(itD^*/s+t^2Q^*/(2s^2))=1+O_t(1/s)$.
The stopped variance divided by $s^2$ differs from one in $L^1$ by $O(1/s)$ by the variance and freezing bounds. The exponential on this bounded real range is Lipschitz for fixed $t$. Removing the variance factor and the stop gives characteristic function $e^{-t^2/2}+O_t(1/s)$. Apply the continuity theorem and use
$(1-\beta)\sum Z_n=\sum D_n+\beta(Z_{N+1}-Z_1)$.
The summable replacement errors finish the proof.

**Hostile orbit.** The $Z$ result applies also to the irrational hex fraction concatenating runs of $3m$ fives then $25m$ threes for $m=1,2,\ldots$. Within each run the shifted fraction differs from the corresponding repeating fraction by at most $b^{-\ell}$ when $\ell$ run digits remain. Each run costs $O(1)$ in cumulative variance error. Incomplete final pairs cost $O(\sqrt N)$. Hence $V_N/N\to(3/28)(2/9)+(25/28)(4/25)=1/6$, exactly the normal-orbit variance rate, while fourteen digits never occur. Even Gaussian fluctuations at that specific rate cannot certify normality.

## LM5 · The test which keeps the selected phase

For every continuous $f$ on $[-1,1]$, simultaneously almost surely,
$$
 \frac1N\sum_{n=1}^N \big[f(C_n)-(1-x_n)f(-x_n)-x_n f(1-x_n)\big]\longrightarrow0 .
$$
The summand is $C_n$ times the bounded deterministic coefficient $f(1-x_n)-f(-x_n)$. Conditional on $\mathcal F_j$ for $j>i$, grid counting gives $|E[C_i\mid\mathcal F_j]|\le b^{i-j}$ for arbitrary shifts $x_i$. Hence partial sums have variance $O_f(N)$. Apply Chebyshev and summability on the squares, interpolate by boundedness, and take a countable uniformly dense family before extending by continuity.

Thus base-16 normality of $\pi$ is equivalent to a.s. weak convergence of the single-stream empirical law of $C$ to $(1-|u|)\,du$ on $[-1,1]$. In the forward direction $x_n$ is equidistributed since $x_n,z_n$ have vanishing circle distance, and integrating the two-point kernel gives that triangular density. Conversely, writing $e(t)=\exp(2\pi i t)$,
$$
 e(-hC_n)=e(hx_n)\qquad(h\in\mathbb Z)
$$
holds **for every seed and time**. The triangle projects to uniform measure modulo one. Weyl's criterion and the radix-shift characterization of normality finish the converse. In particular *any* one seed with triangular convergence suffices. At finite horizon the same identity transfers all primitive Fourier energies with identical weights and indices. Computing $C_n$ requires the rational head. This readout exposes the selected phase by design. Neither the Gaussian law nor the two iid marginals bound that energy.

## Crucible and replay

Run Python 3 on [lamina.py](lamina.py) with no arguments and compare standard output to [lamina.json](lamina.json). The code integrates complete rational partitions for the two tapes, independently evaluates four-pole drives, checks a buffered reader and the conditional kernel on a periodic angle, and counts necessary denominator primes. At depth three the observed joint support has 8,448 pairs against 16,777,216 for independent tapes. At 1,024 emissions the necessary-prime certificate forces at least 2,183 states. A dropped carry, independent preparations, a zero drive and missing digits supply controls. The proofs carry universal quantifiers. All machine receipts are finite. The next discriminating hardware test is a buffered implementation reporting input consumption, pulses and cross-tape phases under a shared preparation, independent reset and forced zero drive. A physical claim would additionally require validating the preparation itself. The next mathematical target is a nontrivial bound on selected primitive phases after LM5, which the stochastic argument leaves open.
