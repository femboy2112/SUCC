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

## Local claim ledger

| ID | Verdict | Receipt and next falsifier |
|---|---|---|
| CD-01 | DISCLOSED · PROVED LOCAL for completed chronology | Affine common tail and piecewise quadratics above. Check simultaneous crossings and endpoint aliases against direct ordered-pair sums. |
| CD-02 | DISCLOSED · PROVED LOCAL uniformly over reports | Upper and lower rates above. REFUTED as a normality test by the zero stream. Try irregular, gapped address sets, where one-tail cancellation can fail. |
| CD-03 | REFUTED for histogram sufficiency · DISCLOSED for the endpoint equivalence | Disjoint exact intervals and Weyl above. A source-specific bound on the actual endpoint is OPEN. |

Run `python -m scripts.chronological_debt` and
`python -m unittest discover -s tests -p 'test_chronological_debt.py' -v`.
The tests compare the compact forcing to an explicit signed recurrence and
the interval witnesses to direct pair sums. These share BBP and the same
mathematical model. They do not constitute independent proof review.
