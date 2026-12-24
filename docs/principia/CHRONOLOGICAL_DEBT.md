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

## Local claim ledger

| ID | Verdict | Receipt and next falsifier |
|---|---|---|
| CD-01 | DISCLOSED · PROVED LOCAL for completed chronology | Affine common tail and piecewise quadratics above. Check simultaneous crossings and endpoint aliases against direct ordered-pair sums. |
| CD-02 | DISCLOSED · PROVED LOCAL uniformly over reports | Upper and lower rates above. REFUTED as a normality test by the zero stream. See CD-04 for the exact gapped threshold. |
| CD-03 | REFUTED for histogram sufficiency · DISCLOSED for the endpoint equivalence | Disjoint exact intervals and Weyl above. A source-specific bound on the actual endpoint is OPEN. |
| CD-04 | DISCLOSED · PROVED LOCAL for exact words and common-seed clocks | Component upper bound and two zero-report rivals above. CD-05 covers unequal widths. Adaptive schedules remain open. |
| CD-05 | DISCLOSED · PROVED LOCAL for fixed weighted clocks and digit scopes | Two-point circle bound and complementary reports above. Falsify an adaptive extension with schedules encoding unreported digits. |

Run `python -m scripts.chronological_debt` and
`python -m unittest discover -s tests -p 'test_chronological_debt.py' -v`.
The tests compare the compact forcing to an explicit signed recurrence and
the interval witnesses to direct pair sums. These share BBP and the same
mathematical model. They do not constitute independent proof review.
