# What can an ordered digit report determine?

Fix a shell or prefix of the [literal source](SOURCE_PASSPORT.md). Can two
observers, each retaining the same digit histogram, certify the same signed
spectral discrepancy? Can an observer who keeps the order certify more?
This note answers both questions for the **global** Bernoulli energy. It
does not replace the primitive tent kernel or settle [TARGET PS](PROOF_SPINE.md).

## Source, report and residual

Use $b=16$, $U_0=0$ and

$$
r(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},\qquad
U_n=16U_{n-1}+r(n),\qquad
U_n+T_n=16^n\pi/16.
$$

The last equation uses classical BBP. The [positive pole split](PROOF_SPINE.md)
gives $0<T_n<r(n+1)/15$. This pins the unwrapped source. The report retains
only $N\ge1$ successive overlapping width-$L\ge1$ words starting at clock
$k\ge0$, each $\lfloor16^L z_i\rfloor$ with
$z_i=\{16^{k+i}\pi/16\}$, $0\le i<N$.

For any seed allowed by this **report alone** set

$$
J=\frac1{N^2}\sum_{i,j} B_2(\{z_j-z_i\}),\qquad
B_2(u)=u^2-u+1/6.
$$

Define unresolved debt for this scalar as the diameter of its values over
the report fiber. This is a worst-case deterministic definition. Its half is
the minimax absolute error of a report-only estimate by the midpoint rule.
It differs from both conditional entropy and the value of $J$ itself.
With the entire BBP law, origin and address fixed, the admissible real is a
singleton. Lack of computing time need not imply a positive diameter.
Reattesting the same report cannot shrink the fiber. An extra digit intersects
it with another cylinder. A datum about a different seed does neither without
a justified coupling. These are semantic conditions on observing a common
source, independent of the mechanics of signing a report.

## CD-01 · Sharp finite interval

The overlap checks in [the calculator](../../scripts/chronological_debt.py)
are necessary and sufficient. A consistent list concatenates to one
$m=N+L-1$ digit prefix $p$ including leading zeros. The possible initial
phases form $[(p+0)16^{-m},(p+1)16^{-m})$. Hence all clocks share **one**
unknown $0\le t<1$. Write

$$
q_i=16^{m-i},\quad a_i=(p\bmod q_i)/q_i,\quad b_i=1/q_i,\quad
z_i=a_i+b_i t.
$$

Thus for $i<j$, $D_{ij}=a_j-a_i+(b_j-b_i)t$ is strictly increasing and

$$
J(t)=1/6+\frac2{N^2}\sum_{i<j}(D_{ij}^2-|D_{ij}|).
$$

This follows from evenness and periodicity on $[-1,1]$. Start with the
quadratic valid just right of zero. On passing a root $s$ in $(0,1)$,
subtract $2(b_j-b_i)(t-s)$ inside the sum for that pair. Equal roots add.
The resulting continuous pieces are convex, so compare endpoints and any
interior vertex, including the one-sided limit at $1$. For $N=1$ the
polynomial is constant. This computes the exact infimum and supremum,
with rational witnesses or limiting tails, using $O(N^2\log(N+1))$
rational operations and $O(N^2)$ storage. Bit lengths grow with $m$.
Every interior tail is a compatible real. If restricted to irrational
continuations, density and continuity give the same sharp bounds.

## CD-02 · Order of information loss

Since $D^2-|D|$ is 1-Lipschitz on $[-1,1]$,

$$
\operatorname{diam}J\le\frac2{N^2}\sum_{i<j}(b_j-b_i)
< \frac{2}{15N\,16^{L-1}}.
$$

The last step uses $\sum b_i<16^{1-L}/15$. This scale is sharp uniformly
for $N\ge2$. For the all-zero report compare tails 0 and $1^-$, keep
only pairs ending at $j=N-1$ and use
$15\cdot16^{-L}/16\le b_j-b_i\le16^{-L}\le1/16$. This gives diameter at
least $2(N-1)(15/16)^2 16^{-L}/N^2$.

In particular a one-digit **chronological** report already localizes every
prefix energy with error $O(1/N)$ regardless of normality. The locked zero
stream attains $J=1/6$ for all $N$ while its diameter vanishes. The same
diameter estimate holds for a normal control, for example hexadecimal
Champernowne (concatenated positive integers, classical normality theorem).
After any given finite prefix append that control or all zeros. Finite
prefix changes preserve the respective limiting verdicts. Vanishing diameter
does not certify uniformity.

## CD-03 · A lost distinction and the remaining obligation

The triples 018 and 108 have identical single-digit counts, hence identical
coincidence energy and Shannon histogram statistics. Nevertheless

$$
\sup J(018)=23417/589824 < 241/4914=\inf J(108).
$$

These exact bounds follow from CD-01 and are regression-tested. Agreement
on counts can hide a distinction that **every** continuation preserves on
this window. The ordering supplied by another observer has value if verified
against the same clocks. A wrong origin $1/16$ shifts the lift by $16^{n-1}$
and aliases every fractional phase for $n\ge1$. The coherent mutation
$-\pi/16$ locks every completed phase to zero with identical forcing.
Neither a word trace nor this energy authenticates the origin.

By the [Bernoulli series and Weyl argument](../../research/2026-12-08/opposed_green_reflection/BERNOULLI_GAPS.md),
$J=\sum_{h\ne0}|N^{-1}\sum_i e^{2\pi i h z_i}|^2/(2\pi^2h^2)$.
Thus on the actual prefixes ($k=0$), normality is equivalent to **either**
endpoint of CD-01 tending to zero at any one fixed width, by CD-02 and
summability of the weights. The same holds for integer doubling shells
$k=N$ by subtracting or bisecting prefixes. The diameter estimate is a
new finite restriction here, with no claim of historical priority. It gives
no vanishing estimate for the endpoint itself. The [prime-complement
diagonal](../PI_NORMALITY_FRONTIER.md) and the [selected carry inequality](PROOF_SPINE.md)
remain equivalent arithmetic obligations. The [parallel CT-03/04 draft](https://github.com/femboy2112/SUCC/blob/5a17cdb3b5329a893b0893d7d247f900a2609e97/research/2026-12-24/principia_consensus_tomographiae/README.md)
uses a histogram and an all-width criterion. No result or executable code
from that branch is required here.

## CD-04 · The exact threshold for gaps in the clock schedule

Let $A=\{a_1<\cdots<a_N\}$ be **any** finite set of nonnegative integer
clocks. Read the exact $L$-digit word at each of the $N$ clocks from a common
seed $x\in[0,1)$ using the floor convention. Average $J$ over those same
clocks, with $z_i=\{16^{a_i}x\}$. The positions observed in the fractional
digit string are

$$
S=\bigcup_{i=1}^N\{a_i+1,\ldots,a_i+L\}.
$$

Let $C$ count the maximal consecutive components of $S$. Touching blocks
belong to the same component. There is a break precisely when
$a_{i+1}-a_i>L$. Write $D(A,L)$ for the supremum of $|J(x)-J(y)|$ over
**pairs agreeing at all reported words**, with no arithmetic seed promise.

For $N=1$ every energy is $1/6$ and $D=0$. For $N\ge2$,

$$
\frac{35}{96}\frac{C}{N16^L}
\ \le\ D(A,L)\ \le\
\frac{32}{15}\left(1-\frac1N\right)\frac{C}{N16^L}.
$$

These bounds are uniform in clock positions, component sizes, gaps and
width. They give the sharp order, without claiming optimal constants.

**Upper bound.** Within a component ending at digit position $e$, the two
phases at clock $a_i$ share $e-a_i$ initial digits. Their distance on
the line is at most $16^{-(e-a_i)}$. Within each component these exponents
are distinct integers at least $L$, so the sum of the phase errors across
all clocks is at most $C(16/15)16^{-L}$. Each phase occurs in $2(N-1)$
off-diagonal terms. The periodic Bernoulli kernel is 1-Lipschitz. This gives
the stated upper bound without assuming independent component tails.

**Lower bound.** Put $s=\min(C,\lfloor N/2\rfloor)$. Choose any $s$
different components. Compare the all-zero seed to one with digit 15
immediately after the end of each chosen component and zero everywhere
else. These positions are free, even with just one missing digit between
components. Both reports are entirely zero. At the final clock of each
chosen component the new phase is at least $(15/16)16^{-L}$. At every
other clock its first $L+1$ digits are zero, so it is at most
$(1/16)16^{-L}$. Every phase is below $16^{-L}$. Each of the $2s(N-s)$
ordered cross pairs loses at least

$$
\frac{14}{16}16^{-L}(1-16^{-L})
$$

from the zero-seed energy since the loss at line distance $d$ is $d(1-d)$.
The remaining pair losses are nonnegative. For $C\le N/2$ the cross
fraction $2s(N-s)/N^2$ is at least $C/N$. Otherwise it is at least $4/9$
(the worst odd case is $N=3$), hence at least $(4/9)C/N$. Multiplication
by $(14/16)(15/16)$ gives $35/96$. The witnesses are terminating rationals.
An arbitrarily small positive irrational continuation beyond the free digits
preserves each word and approaches the same energy, so restricting to
irrational rivals gives the same lower bound.

**Consequence.** Along schedules with $N\to\infty$, fixed $L$, uniform
identifiability of this scalar to vanishing error holds **if and only if**
$C=o(N)$. A stride of $L$ leaves a single component. A stride of $L+1$
can keep the uncertainty bounded below. Those conclusions describe the
measurement contract. They say nothing about the energy of omitted clocks,
the diameter for every individual report, or a lower bound for the specific
BBP report. An authenticated ledger could bind the schedule, but cannot
supply its unobserved digits.

The calculator's `gap_certificate` returns the component count, the
one-based free digit positions of a witnessing seed and rational bounds.
It stores one end clock per component. The test independently rebuilds
the digit union and uses the sorted-rank energy formula from
[the earlier Bernoulli calculation](../../research/2026-12-08/opposed_green_reflection/BERNOULLI_GAPS.md).
It checks all 762 combinations of a nonempty proper subschedule of clocks
0 through 7 with width 1, 2 or 3, plus imbalanced and widely separated
components. The rank formula and the proof share the kernel definition.

## CD-05 · Pooling reports with different scopes

The [CT report model](../../research/2026-12-24/principia_consensus_tomographiae/README.md)
distinguishes access to the source from access to a finite report. Here the
target and the reports may use different clocks. Fix distinct nonnegative
integer target clocks $a_i$ and positive weights $p_i$ summing to one.
Use $J=\sum_{i,j}p_i p_j B_2(\{z_i-z_j\})$, $z_i=\{16^{a_i}x\}$.
Let $S$ be any finite union of observed digit positions of one common seed
with the floor convention. The windows may overlap, have unequal widths,
or miss the target clocks altogether. The schedule is fixed before observing.
Let $D$ be the supremum of the absolute difference in $J$ over two seeds
agreeing on $S$. Define

$$
 f_i=\min\{d>a_i:d\notin S\},\qquad b_i=16^{-(f_i-a_i-1)},\qquad
 W=\sum_i p_i(1-p_i)b_i.
$$

Then $\frac{15}{128}W\le D\le2W$. Thus $W\to0$ is necessary and
sufficient for vanishing **worst-case** ambiguity across varying finite
schedules. The number of distinct reports alone has no such implication.

**Upper.** The two phases at clock $i$ differ by at most $b_i$. Apply
the 1-Lipschitz bound to each off-diagonal pair and sum. Self-pairs cost zero.

**Lower.** Compare zero to a terminating seed with independent equiprobable
digits 0 or 8 at the *distinct* positions in $\{f_i\}$ and zero elsewhere.
This is an average over finitely many explicit rivals, with no random-digit
hypothesis. Both reports are zero. For a pair of distinct clocks choose
$i$ so $b_i\ge b_j$. Condition on every free bit except that at $f_i$.
Flipping it increases $z_i$ by $b_i/2$. If $a_j<a_i$ the increase at
$j$ is at most $b_i/32$. If $a_j>a_i$ then necessarily $a_j\ge f_i$,
since otherwise $f_i$ is free after $a_j$ and $b_j>b_i$. In this case
$z_j$ does not change. The two possible pair differences therefore have
circle distance between $15b_i/32$ and $b_i/2\le1/2$. This argument includes
pairs sharing the same first free digit.

By the circle triangle inequality their distances to zero sum to at least
$15b_i/32$. At distance $v\in[0,1/2]$ the loss from zero energy is
$B_2(0)-B_2(v)=v(1-v)\ge v/2$. The mean loss for this pair is at least
$15\max(b_i,b_j)/128$. Sum the weighted inequalities and use
$\sum_{i\ne j}p_i p_j\max(b_i,b_j)\ge W$. At least one seed attains
the mean or better. This also explains why replacing shared tails with
independent per-clock noise is unnecessary.

**Complementary observers.** For even $N$ take clocks $0,\ldots,N-1$
of equal weight. One observer retains the odd digit positions in $1,\ldots,N$
and the other the even ones. Each alone leaves at least half the clocks
with $b_i=1$, so $D\ge(15/256)(1-1/N)$. Their union gives
$\sum b_i<1/15$ and $D<2/(15N)$. A second copy of either report leaves
$S$ unchanged. Pooling presumes the same marked seed and compatible
reports. It establishes a gain in resolving this scalar, independently of
whether its value approaches zero. The locked zero source still has $J=1/6$.

The calculator's `coverage_certificate` merges overlapping or adjacent intervals
and returns first free positions in sorted clock order. It normalizes exact
positive rational weights. When the known run exceeds the arithmetic cap
$t$ it encloses $b_i$ in $[0,16^{-t}]$, preserving validity with weaker
bounds. The theorem uses the uncapped $W$. Tests enumerate every subset of
seven observed positions and every binary assignment on its distinct free
bits for a weighted four-clock control. They also check repeated reports,
pooling, a nested window and $10^{20}$-digit compression.

## CD-06 · Deterministic adaptive digit budgets

Take the $N$ consecutive clocks $0,\ldots,N-1$ of equal weight in CD-05.
The only oracle returns one requested positive-index digit of the **same**
unknown $x\in[0,1)$, with the floor convention. Reading a digit costs one
unit, independent of its address. The number of queries is at most $m$ on
every run. Fix the policy in advance. Choices, stopping and output use
only the transcript. A free advice tape depending on the seed would change
the question.

With $h=\min(N,m)$ define

$$
 W_* = \frac{N-1}{N^2}\left(N-h+\frac{16^h-1}{15\cdot16^m}\right).
$$

The optimal deterministic worst-case absolute error lies between
$15 W_*/256$ and $2W_*$. Thus along $N\to\infty$ this error vanishes
exactly when $(N-m)_+=o(N)$. The all-zero path alone forces the lower
bound. The statement is about uniform estimation from digits. The seed
could be completely specified under a different observation contract.

**Proof.** Write $r_i$ for the length of the observed run starting at
position $i+1$. For every $j\ge1$, at most $\min(N,(m-j+1)_+)$ clocks
have $r_i\ge j$. The first digit of such a run must precede at least
$j-1$ more observed positions. Taking positions $1,\ldots,m$ attains every
bound simultaneously. It therefore minimizes $\sum 16^{-r_i}$, and the
geometric sum gives exactly $W_*$. Read that prefix and return the energy
of its zero extension. CD-05 bounds the error above. Now run any
deterministic policy on zero and call its set of probed positions $S_0$.
Every seed zero on $S_0$ generates the same transcript by induction.
The lower proof of CD-05 constructs the required pair **in this very
fiber**, with separation at least $15W(S_0)/128$. A common answer must
err by half that separation on at least one input. The lower bound uses
neither independent clock tails nor a uniform lower bound on every fiber.

## CD-07 · Randomized estimation at a hard query cap

Keep precisely this oracle. Supply fresh independent randomness, with
no access to unqueried digits. Change the loss to
$R=\sup_x E_{\rm coins}|\widehat J-J(x)|$. For $m\ge4$, put
$k=\lfloor m/4\rfloor$. There is an estimator with

$$
 R\le\frac1{4\sqrt{k}}+2^{-k-4} .
$$

For $1\le m\le N/2^{20}$ every randomized policy has
$R\ge 1/(1024\sqrt m)$. These constants are sufficient, without any
claim to optimality. In particular for $m\to\infty$ with $m=o(N)$ the
minimax rate is $m^{-1/2}$, while the deterministic worst-case error
stays bounded away from zero.

**Upper bound.** In an ideal trial draw two independent uniform clock
indices with replacement. Draw two independent uniform points on $[0,1)$.
If exactly one point lies between the two phases, return $1/6-1/2$,
otherwise $1/6$. At absolute phase difference $v$ the event has probability
$2v(1-v)$. The conditional mean is $B_2(v)$, also valid for equal phases.
Averaging $k$ independent trials is unbiased with variance at most
$1/(16k)$ by the range bound. Cauchy–Schwarz gives the first term.

Resolve the four phase versus random point comparisons by successive
digits. Their XOR gives the event, even when the two phases coincide.
Read both phases at each level and charge repeated positions. For the
maximum depth $T$ in one trial, the union bound gives
$P(T>l)\le4\cdot16^{-l}$ for $l\ge1$. This holds conditional on any
fixed seed and chosen clocks, since each random point must match a fixed
prefix to cause a tie. Hence
$E4^T=1+3\sum_{l\ge0}4^lP(T>l)\le4+12\sum_{l\ge1}4^{-l}=8$.
Couple to the capped computation, which aborts before exceeding $m$
and returns $1/6$ with an explicit failure flag. Independence of ideal
trials, integer depths and Markov's inequality give
$P(2\sum T>m)\le P(\sum T\ge2k+1)\le8^k/4^{2k+1}=2^{-k-2}$.
On failure the absolute error is at most $1/4$ by the kernel range.
This proves the upper bound counting **all** trials, including aborts.

**Refuted shortcut.** Even conditioning on a completed estimate need not
restore unbiasedness. For $x=1/2,N=2,m=4$ the energy is $1/24$. Among
$4\cdot256^2$ equally likely index pairs and two-digit coin prefixes,
$2(256^2-255^2)+2(256^2-254^2)=3062$ overflow. The two equal-phase
pairs have a single forbidden prefix, and the unequal pairs have two.
The event occurs $4\cdot127^2$ times. The mean exceeds the target by
$255/131072$ including fallback and by $509/1036328$ after discarding
failures. No particular return value is a certified interval. A predictable or correlated coin tape voids the risk
guarantee.

**Lower bound.** Use two input distributions only as adversarial test
families. The first $N$ digits are eight times independent Bernoulli bits
with parameter $t$, and later digits are zero. Compare $p=1/8$ with
$q=p+\delta$, $\delta=1/(16\sqrt m)$. Write $\mu_t=E_t J$.
Three estimates suffice.

1. **Separation.** Drop all but each phase's leading digit. For distinct
   clocks the expected loss $v(1-v)$ is then $t(1-t)/2$. Its increase
   from $p$ to $q$ is at least $11\delta/32$. Couple the bits by the
   same independent uniforms at each position. Each phase tail lies in
   $[0,1/30]$ and increases by at most $\delta/30$ in expectation.
   The correction to a pair loss has modulus at most $1/30$ by Lipschitz
   continuity. On unchanged leading bits its absolute change is at most
   the sum of the two tail increments. On a change of either leading bit
   (probability at most $2\delta$), use $2/30$. Thus the change in the
   expected correction costs at most $6\delta/30$, even with shared
   digits. The off-diagonal fraction is at least $1/2$, giving
   $\mu_p-\mu_q\ge\delta/16$.
2. **Concentration.** Flipping a single bit moves the phases by a total
   distance at most $\sum_{j\ge1}8/16^j=8/15$. The change in $J$ is
   at most $16/(15N)$ by the pair sum. Reveal the bits in order. Each
   increment of the conditional expectation has conditional variance
   at most one quarter of this squared bound, since its two possible
   values differ by at most the bound. The increments are orthogonal
   by conditioning. Hence $E_t|J-\mu_t|\le8/(15\sqrt N)$.
3. **Indistinguishability.** Simulate the policy by supplying a fresh
   bit on each new query in range, caching repeats and returning zero
   out of range. Use the same law of independent algorithm coins.
   The output distance in total variation is bounded by that of $m$
   independent bits. For the likelihood ratio $L$ of the $q$ product
   against the $p$ product,
   $E_p(L-1)^2=(1+\delta^2/[p(1-p)])^m-1\le e^{1/28}-1\le1/27$
   by multiplying the one-bit second moments. Thus total variation
   is at most $E_p|L-1|/2<1/10$ by Cauchy–Schwarz.

The two output laws share mass at least $9/10$. Integrating the triangle
inequality on their common part, the sum of the expected distances from
the respective means is at least $0.9|\mu_p-\mu_q|$. Subtract the two
concentration errors and divide by two. Worst-case risk dominates this
average over seeds, giving $R\ge0.9/(512\sqrt m)-8/(15\sqrt N)$ and
the asserted bound.

**Boundary.** Digit probes, random bits and the cost of computing distant
digits of a specified BBP source have different accounting. This result
counts only the first. The priors give no hypothesis on $\pi$. The
estimator resolves a finite scalar in expectation. It does not prove
energy decay, fixed-character cancellation or normality.

Run `python -m unittest discover -s tests -p 'test_green_budget.py' -v`.
The exact controls include all masks on nine positions at seven clock
counts, adaptive replays, all 65,536 two-digit coin pairs at one fixed
phase pair, permanent ties and finite two-prior calculations. The
fixed-width estimator in the tests is a separate comparator with
truncation bias. The [calculator](../../scripts/chronological_debt.py)
caps exact powers in `prefix_budget` at 4,096 probes. The mathematical
formula has no such cap.

## CD-08 · The entire randomized digit budget curve

Does the sampling advantage of CD-07 persist as the budget approaches
the cost of reading the whole prefix? What if distant digits cost more?
Keep the CD-06 seed, clock set and single-digit oracle, and the CD-07
worst-input expected absolute loss, counting **every** run. Charge
$c_j=1$ or $c_j=j$ for a call at position $j$, including repeated reads.
Allow arbitrary computation and independent coins. Bound the sum of
charges by an integer $B$ for every run. Set

$$
 C(t)=\sum_{j=1}^t c_j,\quad T=C(N),\quad u=c_N,\quad
 s=\max\{t:C(t)\le B\},\qquad K=\lceil(T-B)/u\rceil.
$$

For $N\ge64$ the infimum risk over all adaptive randomized policies
is bounded above and below by universal positive constants times

$$
\begin{cases}
 (1+B/u)^{-1/2} & 0\le B\le T/2,\\
 \sqrt K/N & T/2<B<T,\\
 16^{N-s}/N & B\ge T .
\end{cases}
$$

In particular, missing $K$ unit-price digits near the threshold costs
order $\sqrt K/N$ with randomization versus order $K/N$ deterministically.
For either price, deterministic risk is of order the CD-06 expression
at $m=s$. Indeed $s$ is the largest possible number of distinct probes
and the first $s$ digits are affordable. When $c_j=j$ and $B=N$, even
randomized risk stays bounded below as $N$ grows. With unit charges at
the same budget it is of order $1/N$.

### A prefix with a sampled correction

Above or at threshold, use the first $s$ digits followed by zeros and
CD-02. Otherwise let $L=\max(0,N-4K)$, read the first $L$ digits
and return the contribution from the first $L$ clocks against each
other using this zero extension. Sample the remaining ordered pairs
uniformly **outside** that square, including any remaining self-pairs.
Weight the sampled average by $\alpha=1-(L/N)^2$. Use the CD-07
comparison procedure with a cap of $b=\lfloor(B-C(L))/(2u)\rfloor$
calls. If $b<4$ return $1/6$ for the sampled average and flag that the
sampling plan did not complete. Otherwise the same fallback applies on
overflow. No query exceeds position $N+b\le2N$, so each sampled
digit costs at most $2u$.

The deterministic contribution has error at most
$(L/N)^2\,2/(15L)$ for $L>0$ and zero for $L=0$. CD-07 bounds
expected error on the other contribution by $O(\alpha/\sqrt{1+b})$.
Its proof worked conditionally on the pair and needs only independent
draws of pairs with the desired law. If $B\le T/2$, then $L=0$ and
$1+b$ is comparable to $1+B/u$. Otherwise $\alpha\le8K/N$.
If $L>0$ the saved $4K$ positions cost at least $2Ku$ in total, hence
$B-C(L)\ge Ku$. If $L=0$ then $B>T/2\ge Nu/4$. In both cases
$1+b\ge K/8$. This proves all upper bounds. The sample and prefix can
refer to the same digits. Their errors need no independence.

### Lower bound below threshold, including one missing digit

Use independent bits of probability $p=1/64$ in the first $N$ positions,
encoded as 0 or 8, and zeros thereafter. Two ingredients are essential.

**One-bit slope.** With at most $3N/16$ nonzero digits, turning one
additional zero into eight decreases $J$ by at least $1/(10N)$.
To see this, move the phase led by that digit first. It moves by $1/2$.
Every other zero-led phase initially differs from it by at most $1/30$
in absolute value. Its pair loss $v(1-v)$ increases by at least
$1/4-1/30^2-1/30>1/5$. At least $3N/4$ such other phases exist.
The other partners can each cost at most $1/4$. The preceding phases
also move, by at most $1/30$ in total. By Lipschitz continuity this
last correction costs at most $2/(30N)$ in $J$. Thus the net decrease
is at least $(2/N)(3/20-1/16-1/30)>1/(10N)$. The same calculation
works with one extra fixed leading digit 4 among the other partners
when the number of eights is at most $N/8$.

**Posterior spread.** Fix all policy coins and condition on a transcript.
Unqueried bits are still independent with the original law. Their number
$r$ is at least $K$ since every missing position saves at most $u$.
With probability at least $3/4$ the revealed ones number at most $N/16$,
by Markov applied to all ones in the input. On each such transcript
couple two completions by a common uniform permutation of the $r$
remaining positions. Use independent counts $U,V$ of law
$\operatorname{Bin}(r,p)$ and set the first $U$ or $V$ positions to
eight. Each marginal is correct. On $\max(U,V)\le N/8$ the supports
are nested and the slope gives energy separation at least $|U-V|/(10N)$.

Here $E[|U-V|\,;\,\max(U,V)\le N/8]\ge\sqrt r/512$.
For $r<64$ use counts 0 and 1 in either order, of probability
$2rp(1-p)^{2r-1}\ge r/512$ by $(1-p)^{32}\ge1/2$.
For $r\ge64$ put $D=U-V$ and $v=2rp(1-p)>1$. Expanding the fourth
moment of the sum of independent centered bit differences gives
$ED^4\le v+3v^2$. Hölder then gives $E|D|\ge\sqrt v/2$.
The discarded event has probability at most $128/(49N)$ by Chebyshev
on each count, since $N/8-rp\ge7N/64$. Cauchy–Schwarz bounds its
contribution by $\sqrt{128/(49N)}\sqrt v$, leaving at least
$\sqrt v/4\ge\sqrt r/24$.

A single output has average error at least half the expected separation
of the coupled completions. Average over transcripts and policy coins.
Worst-input risk dominates this prior average, proving the lower bound
of order $\sqrt K/N$ for all $B<T$.

### Small budgets with expensive far digits

When $B\le T/2$ we still need a stronger lower bound for small $B/u$.
Vary only the last $\lceil N/2\rceil$ of the first $N$ positions,
using the two CD-07 priors with $m$ there replaced by
$h=\max(1,\lfloor 2B/u\rfloor)$. The remaining digits are zero.
The policy can see at most $h$ distinct bits because each costs at
least $u/2$. The same product comparison gives total variation below
$1/10$, and the same concentration bound applies.

For clarity, let $\delta=1/(16\sqrt h)$. A pair of distinct variable
leaders gains at least $(11/32-6/30)\delta$ in expected loss by CD-07.
For one variable leader and one fixed zero, its leading-digit loss gains
$\delta/4$. The correction costs at most $(2/30+2/30)\delta$ because
only one leader can change. For two fixed zeros, both tails may move,
costing at most $2\delta/30$. The ordered fractions of these three
classes, excluding the diagonal, are at least $1/4-1/(2N)$, at least
$0.49$, and at most $1/4$, respectively. Thus the energy means are
separated by at least $\delta/16$. For $h\le N/2^{20}$ the CD-07
risk argument now applies directly. Otherwise $K\ge N/4$ and
$h>N/2^{20}$ make the preceding posterior bound sufficient, since
$h\le 2(1+B/u)$.

### More probes than clocks

Take $B\ge T$. Fix digit $N$ to 4. At all other positions through
$s+2$ place independent 0 or 8 digits with eight probability $1/64$.
Later digits are zero. Reading all variable positions would cost
$C(s+2)-u\ge C(s+1)>B$. Fix policy coins and a transcript, select
the least unqueried variable position $j$, then reveal all remaining
bits except this one. Its posterior is unchanged. The event of at most
$N/8$ eights among the other first $N$ positions has unconditional
probability at least $7/8$ by Markov.

On this event, if $j<N$ the one-bit slope applies. For $j>N$ the
last phase moves by $d=8\cdot16^{N-1-j}\ge16^{N-s}/512$.
It stays in $[1/4,1/4+1/30]$. At least $4N/5$ other phases start
with zero and are at most $1/30$. Holding partners fixed, pair loss
against each of these increases by at least $13d/30$, by the derivative
of $v(1-v)$ on that interval of distances. Remaining partners can cost
at most $d$ each and the total motion of earlier phases is at most
$d/15$. The net decrease is at least
$(2d/N)((4/5)(13/30)-1/5-1/15)>d/(10N)$.
The same output serves both bit values and incurs conditional mean
error at least $1/64$ times the gap. This completes the lower bound.
The fixed digit 4 prevents flat or cancelling sensitivity of the
last phase to a deep tail. An all-zero adaptive path alone need not
supply one hard seed for all random tapes.

### What the bound measures

This is a query theorem under two hypothetical prices. A BBP computation
may reuse work across positions. Its actual running time and the literal
zero-origin energy remain separate obligations. The controls in
[the tests](../../tests/test_green_prices.py) use direct ordered pairs
and exact rational arithmetic. Run
`python -m unittest tests.test_green_budget tests.test_green_prices -v`.
The [estimator](../../scripts/chronological_debt.py) reports actual cost
and completion, including fallback runs. Its exact arithmetic is intended
for finite probes. Neither minimax rate certifies an individual output.

## Local claim ledger

| ID | Verdict | Receipt and next falsifier |
|---|---|---|
| CD-01 | DISCLOSED · PROVED LOCAL for completed chronology | Affine common tail and piecewise quadratics above. Check simultaneous crossings and endpoint aliases against direct ordered-pair sums. |
| CD-02 | DISCLOSED · PROVED LOCAL uniformly over reports | Upper and lower rates above. REFUTED as a normality test by the zero stream. See CD-04 for the exact gapped threshold. |
| CD-03 | REFUTED for histogram sufficiency · DISCLOSED for the endpoint equivalence | Disjoint exact intervals and Weyl above. A source-specific bound on the actual endpoint is OPEN. |
| CD-04 | DISCLOSED · PROVED LOCAL for exact words and common-seed clocks | Component upper bound and two zero-report rivals above. CD-05 covers unequal widths. CD-06 treats deterministic adaptive prefix estimation. |
| CD-05 | DISCLOSED · PROVED LOCAL for fixed weighted clocks and digit scopes | Two-point circle bound and complementary reports above. Falsify an adaptive extension with schedules encoding unreported digits. |
| CD-06 | DISCLOSED · PROVED LOCAL for digit-only adaptive deterministic queries | A policy beating the zero path bound under the stated oracle would refute it. |
| CD-07 | DISCLOSED · PROVED LOCAL for independent coins and a hard cap | Test the lower bound when the budget approaches the number of clocks. Worst-input certification from a single sample remains unsupported. |
| CD-08 | DISCLOSED · PROVED LOCAL under the two specified digit prices | A cheaper policy with uniformly smaller order would refute the bounds. Check the nested posterior coupling and the marked last digit. Shared extraction cost remains open. |

Run `python -m scripts.chronological_debt` and
`python -m unittest discover -s tests -p 'test_chronological_debt.py' -v`.
The tests compare the compact forcing to an explicit signed recurrence and
the interval witnesses to direct pair sums. These share BBP and the same
mathematical model. They do not constitute independent proof review.
