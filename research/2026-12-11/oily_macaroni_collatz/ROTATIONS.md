# Every pair of nonmerging positive orbits must keep separating

**U1–U4 · DISCLOSED / local proof using Evertse–Ferretti.** This removes the small-lag requirement of [Q1](QUANTITATIVE.md) at a cost in the iterated logarithm. It removes the bounded-order exception from Q4. It also treats two entirely different initial integers. The effective threshold is extremely large.

Use $T(x)=(3^b x+b)/2$, $b=x\bmod2$, on positive integers. Write $x_i=T^i x$, $y_i=T^i y$, $\theta=\log_2 3$, $\mu=\theta-1$, and
$$
 H_N(x,y)=\#\{0\le i<N:x_i\not\equiv y_i\pmod2\}.
$$
Logs are base two except $\ln$. A mismatch is a disagreement of bits at the same date. $x_N\ne y_N$ implies nonmerger through every earlier date.

**Main estimate.** Put $M=\max(1,\log(x+1),\log(y+1))$, $J=\log(N/M)$. Then
$$
 \boxed{J\ge 2^{16384},\quad x_N\ne y_N
 \quad\Longrightarrow\quad
 H_N(x,y)\ge J\sqrt{\log J}/4096.} \tag{U}
$$

On a primitive positive integer cycle of period $n$, let $s_n(h)$ count mismatches with rotation by $0<h<n$, and let $m_h=n/\gcd(n,h)$ be its additive order. Uniformly as $n\to\infty$,
$$
 \boxed{
 \begin{aligned}
 s_n(h)&\gg \log n\sqrt{\log\log n} &&\text{for every lag},\\
 s_n(h)&\gg_\epsilon m_h\log n\sqrt{\log\log n}
       &&\text{if }m_h\le n^{1/3-\epsilon},\quad 0<\epsilon<1/3 .
 \end{aligned}} \tag{U'}
$$
In particular no sequence of increasingly long positive integer cycles can have a rotation differing at only $O(\log n)$ dates, including a half-turn.

**Mechanism.** [OM-S1–2 in #884](https://github.com/femboy2112/SUCC/blob/44b36c9c3f89372839aefadbf1e69e559b13428b/research/2026-12-11/oily_macaroni_collatz_moonshot/SELECTED_ORBIT.md) compare two starts on a single agreement. Subtracting two full trajectories directly would reintroduce the large current state at every unequal branch. Instead retain two terminal forms and one copy of each shared affine numerator. Each common block gives two powers of two in the product estimate per date, against a shared cost at most $\theta<2$ bits. The difficulty is whether **both** powers survive if a subspace theorem puts our vectors into a smaller space. The dimension count at each cut below uses ternary divisibility to pay for the second power. In intervals that lose a dimension, the odd count is small enough to absorb the loss.

## U1. Coordinates over the same two trajectories

For integer $r\ge1$ put $d=2r+3$. Call a power of two $L\ge4096d^6$ exceptional if **any** positive integers $x,y$ satisfy
$$
 \log(x+1),\log(y+1)\le L/64,\qquad
 x_L\ne y_L,\qquad H_L(x,y)\le r .
$$
We prove that there are at most $2^{160d^2}$ such powers. Choose one witness per exceptional length, allowing all the data to change. Split the two words into maximal common intervals and individual mismatches. Omit common all-zero intervals. A piece has type $C$ (common, with an odd step), $X$ (bits 10) or $Y$ (bits 01). Its start $t$, length $l$ and end $e=t+l$ can vary. The ordered type list has length at most $2r+1$. Use one list at a time.

For a word $v$ let $u(v)$ be its weight and $P(v)=\sum_{j<|v|} v_j2^j3^{\sum_{i>j}v_i}$. Let $s_x,s_y$ be the two full odd counts and $s_x^+(e),s_y^+(e)$ the counts on $[e,L)$. Form an integer vector $A$ of dimension at most $d$, in chronological order.

* The first two entries are $3^{s_x}x,3^{s_y}y$ with dates 0.
* Each $C$ piece with common word $v$ contributes the entry $2^t3^{s_x^+(e)}P(v)$ at date $t$.
* Each $X$ or $Y$ piece contributes $2^t3^{s_x^+(e)}$ or $2^t3^{s_y^+(e)}$ respectively at date $t$.

Write $Z_x,Z_y$ for the two linear forms giving $2^L x_L,2^L y_L$ on $A$ by the affine formula. The initial and single-mismatch coordinates contribute only to their own sides with coefficient one. A common coordinate contributes with coefficients $1,3^{s_y^+(e)-s_x^+(e)}$. These are fixed rational forms for the chosen list since the exponent difference only counts later mismatch types. Include $Z_x,Z_y$ as extra forms with dates $L$.

For each ordinary coordinate $i$ let $t_i$ be its date, $c_i$ be $\theta$ times its displayed exponent of 3, and $p_i$ be $\log x,\log y,\log P(v)$ or 0 for the respective types. Then
$$
 \log A_i=t_i+c_i+p_i,\qquad v_2(A_i)\ge t_i,\qquad
 \theta v_3(A_i)\ge c_i .
$$
For common pieces $p_i\le l+\mu u(v)$ since moving all ones to the right maximizes $P$, giving $2^{l-u}(3^u-2^u)$. Every coordinate and terminal value is positive and at most $2^{2L}$ by these bounds or by $T(x)+1\le (3/2)(x+1)$.

## U2. A dimension gain at every long common block

Take lengths in increasing order with successive ratios at least $4096d^4$. Let $V$ be the rational span of one or more earlier witnesses of this type list, and suppose the current vector $A$ belongs to $V$. Let $k=\dim V$. On $V$ choose two bases of its dual from the displayed forms by taking each linearly independent new form.

* $E$ scans ordinary coordinates from earliest to latest.
* $F$ scans terminal forms first, then ordinary coordinates from latest to earliest.

Ties use a fixed order, taking the $x$ anchor first in $E$. For a real cut $0\le t<L$ let $P_t$ span the ordinary forms of date at most $t$, and $S_t$ span the remaining forms including the terminals, all restricted to $V$. Then
$$
 G:=\sum_{i\in F}t_i-\sum_{i\in E}t_i
   =\int_0^L\dim(P_t\cap S_t)\,dt . \tag{24}
$$
Indeed the counts of basis dates strictly after $t$ are $\dim S_t$ and $k-\dim P_t$ respectively. Their difference is the intersection dimension since the two spaces generate $V^*$.

The intersection always contains the first terminal's partial sum over the prefix, which evaluates positively. During any common piece $[t_i,e)$, it contains **both** partial sums up through this piece. Each is the full terminal form minus the remaining terms. On the current row their values are
$$
 2^e3^{s_x^+(e)}x_e,\qquad 2^e3^{s_y^+(e)}y_e .
$$
If these forms were dependent on $V$, their ratio would agree on the current row and any earlier generating row at length $L'$. Cancel the power of 3 determined by the list. This gives $x_e/y_e=x'_{e'}/y'_{e'}$ at the respective piece ends. On the current row the common word supplies
$$
 3^{u(v)}\mid x_e-y_e,\qquad 3\nmid x_e y_e.
$$
The divisibility is the forward difference formula. The last common odd step makes both outputs units modulo 3, and halving preserves that. Consequently $3^{u(v)}$ divides the earlier nonzero difference too. Its absolute value is at most $2^{2L'}$. This is impossible for $u(v)\ge L/(64d)$ since $L'\le L/(4096d^4)$.

Let $U$ be the sum of all common odd counts. From $1\le x_L\le 2^{2s_x-L}x$ we get $s_x\ge63L/128$, so $U\ge63L/128-r\ge 0.48L$. Common pieces below the cutoff contribute at most $L/64$ odd steps in total. Thus $k\ge2$. Equation (24) gives at least the length of each piece and the length again for every common piece above or at the cutoff. Consequently
$$
 \begin{aligned}
 G-\sum_{i\in E}p_i
 &\ge (1-\mu)U-L/64-L/32\\
 &>9L/64 . \tag{25}
 \end{aligned}
$$
Here $\mu<3/5$ since $3^5<2^8$. The anchors account for at most $L/32$. The first length of each common piece pays the length part of $p_i$. Its second length, when available, pays at least its odd count. This is where retaining the common contribution only once matters.

## U3. Quantitative subspace descent with changing row spans

We show that for **fixed** $V$ as above, the admissible later rows in $V$ lie in at most $2^{112k}$ proper subspaces of $V$. The earlier rows generating $V$ are fixed for this statement. The later lengths must all be at least $4096d^4$ times the largest generating length $L_0$. No height estimate is required for the subspaces returned by a prior application of the theorem.

**Forms and heights.** Use the $E$ coordinates on $V$. Choose $k$ independent earlier rows, and let $B_E,B_F$ be the $k$ by $k$ matrices whose columns are the lists of their respective $E,F$ values. They are nonsingular integer matrices with entries at most $2^{2L_0}$. Put
$$
 D_0=k!\,2^{2kL_0},\qquad D=k\log(kD_0),\qquad
 M_0=B_F\,\operatorname{adj}(B_E).
$$
Each entry of $M_0$ is a signed determinant bounded by $D_0$, by row replacement. Every minor of $M_0$ has absolute value at most $2^D$. The length conditions imply $kD\le L/512$. Indeed
$kD\le k^2((k+1)\log k+2kL_0)$, with $L\ge4096d^6$ and $L_0\le L/(4096d^4)$.

Let $g$ be the gcd of the current list $A_E$ and $\mathbf u=A_E/g$ the primitive integer vector of height $H=\max|u_i|$, $\lambda=\log H$. Since $M_0\mathbf u=(\det B_E)A_F/g$ is integral, $g$ divides $(\det B_E)2^L x_L$ (the first, nonzero terminal is in $F$). Also $g$ divides $3^{s_x}x$ and $3\nmid x_L$ by the common odd steps. Hence $g\le|\det B_E|x$ and
$$
 L/2\le\theta s_x-\log D_0\le\lambda\le2L .
$$

At infinity and 3 use the coordinate forms on $\mathbf u$. At 2 use the following rational basis. In row order, starting with $M_0$, pivot on an entry of smallest binary valuation in the current row among unused columns, divide that row by the pivot and clear that column **only in later rows**. The normalized rows have 2-integral coefficients and the resulting matrix $M_2$ has determinant $\pm1$. Each normalized row $i$ is a combination of the first $i$ original rows with coefficients of 2-adic norm at most $2^D$. In fact its values on the first $i$ pivot columns are $(0,\ldots,0,1)$, so Cramer's rule on the corresponding nonsingular minor gives this assertion. Its remaining entries are ratios of minors with the same denominator, hence the inhomogeneous coefficient height of the row is at most $2^D$. As the dates in $F$ decrease weakly,
$$
 v_2((M_2\mathbf u)_i)\ge \max(0,t_{F_i}-D-v_2(g)),
$$
taking $v_2(0)=+\infty$.

**Profiles.** For the three places in order $\infty,3,2$ take lists
$$
 f_{i\infty}=1-\frac{t_{E_i}+c_{E_i}+p_{E_i}-\log g}{\lambda},
\quad f_{i3}=\frac{(c_{E_i}-\theta v_3(g))_+}{\lambda},
\quad f_{i2}=\frac{(t_{F_i}-D-v_2(g))_+}{\lambda}.
$$
These are nonnegative. The local ratios of form values to the maximum coordinate norm at each place are bounded by $H^{-f_{iv}}$, using primitivity. By (25) and $\log g\ge v_2(g)+\theta v_3(g)$,
$$
 \lambda\left(\sum_{i,v} f_{iv}-k\right)
 \ge G-\sum_{i\in E}p_i-kD>L/8 .
$$
The sum thus exceeds $k+1/16$. Every list has maximum at most 4 and total variation at most 14. Indeed the dates are monotone with variation at most $L$. Replacing each reference odd count in $c_i$ by the count on the $x$ side after that piece (on the whole word for anchors) gives a nonincreasing list, and costs at most $\theta r$ per entry. Hence the variation of $c_i$ is at most $\theta L+2d\theta r\le2L$. The variation of $p_i$ is at most twice its sum, at most $4L$. Divide by $\lambda\ge L/2$.

Round each $128k f_{iv}$ down to an integer. The total rounding loss in the original scale is at most $3/128$, so the rounded integers can be reduced toward zero in a fixed order to sum to $128k(k+1/32)$. For one place the first rounded entry plus the total variation of the rounded list is at most $(4+14)128k+k<3000k$. Thus before reduction there are at most $2^k\binom{3001k}{k}<2^{16k}$ lists, by coding the first entry and signed differences. The number of three-place profiles is at most $2^{48k}$.

**Classical theorem used.** For each reduced profile apply [Evertse–Ferretti, Annals of Mathematics 177 (2013), Theorem 3.1, equations (3.1)–(3.10)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=12), as in [Q3](QUANTITATIVE.md). Here the field is $\mathbb Q$, dimension $k\ge2$, the coefficient degree is one, there are at most $2k$ different forms, the local determinants have norm one and the exponents are minus the reduced integers divided by $128k$. They are nonpositive with sum $-k-1/32$. The height is above both $(2^D)^{1/(6k)}$ and $k^{32k}$. Thus each profile costs at most
$$
 10^9\,2^{2k} k^{14}32^3\ln(192k)\ln(32\ln(6k)) \le 2^{64k}
$$
proper rational subspaces, using e.g. $192k$ for both logarithms. Combined with the profile count this proves the required covering assertion.

**Counting scales.** For one list, restrict the base-two exponents of the lengths to one residue modulo $\lceil\log(4096d^4)\rceil$. Take any finite sequence of witnesses so separated in increasing order with span of dimension at most $k$. For rank one the sequence has length at most one by U2. Otherwise remove the at most $k$ rows at which the span of the rows seen so far increases. The remaining rows occur in at most $k$ stretches, each lying in the span of earlier fixed generators. Apply the covering assertion separately to each stretch. Each proper subspace captures a subsequence of rank at most $k-1$ with the same scale separation. The maximal count thus satisfies
$$
 B_1\le1,\qquad B_k\le k+k\,2^{112k} B_{k-1}\le 2^{128k^2}
$$
by induction. This argument uses earlier actual rows to bound the new forms at every stage. There are fewer than $3^d$ lists. Multiplying by the number of scale residues and using $k\le d$ gives at most $2^{160d^2}$ exceptional dyadic lengths. This bound on all finite subcollections bounds the full set.

## U4. Sum disjoint windows and pack the cycle

Assume $J\ge2^{16384}$ and put $r=\lfloor\sqrt{\log J}/128\rfloor$. Then $r\ge1$, $d\le5r$ and $2^{160d^2}\le J^{1/4}$. Use powers $L$ of two with exponents divisible by seven and $\sqrt{MN}\le L\le N/2$. The windows $[L/64,L/64+L)$ are disjoint and lie before $N$. Their local starts have log heights at most $M+\mu L/64<L/64$ since $L\ge M2^{J/2}$. Also $L\ge4096d^6$. At least $J/14-2$ powers are available, so at least $J/32$ are nonexceptional. Each contributes at least $r+1$ disagreements. This proves (U).

On a primitive positive integer cycle take $x$ at the minimum and $y=T^h x$. Write $s=s_n(h)$. By [CY-1–2](CYCLES.md) the paired log height is $O(\log n+s)$. If $s\ge(\log n)^2$ the first estimate of (U') holds already. Otherwise $J\ge(\log n)/2$ for large $n$, and the phases can never merge. Apply (U) with $N=n$.

For $m=m_h\le n^{1/3-\epsilon}$ suppose $s<m(\log n)^2$, the other case being immediate. All phases $T^{jh}x$ for $0\le j<m$ have log height $O(\log n+ms)$ by CY-2. These phases are equally spaced chronologically. From each, compare with its shift by $h$ for the next $n/m$ dates. For every such comparison
$$
 J\ge\log\left(\frac{n}{C m^3(\log n)^2}\right)\ge\epsilon\log n
$$
for all sufficiently large $n$ depending on $\epsilon$. The $m$ windows partition the mismatches. Summing (U) proves (U').

## Crucible, comparisons and scope

* [Paper 276, Theorem 1](https://rstation.ai/problems/collatz/papers/276) uses equal local weights, a subspace descent and one terminal difference. [Paper 313](https://rstation.ai/problems/collatz/papers/313) addresses an unequal-weight interval. [Paper 218](https://rstation.ai/problems/collatz/papers/218) and CY-1–5 supply rotation comparisons. The ordered mesh and scale count draw on Q3's sources. U1–4 permit unrelated positive starts and arbitrary individual mismatches. No external preprint is a proof premise here. No priority assertion.
* An unmerged comparison cannot be replaced by distinct starts. The inputs 3 and 10 coalesce after one step. At a very early date they disagree, but their subsequent futures coincide. The 3-adic rank proof also fails if the matched block contains only zeros. In that case its contribution requires no numerator. A pair of proportional even starts can agree arbitrarily long when their heights are allowed to grow.
* A single large common block gains a second dimension only on a span that contains a sufficiently **earlier** row of the same type. Within a single row any two integer partial sums are rationally dependent. Applying the gain directly to one row would be invalid. [rotations.py](rotations.py) and its [receipt](rotations.json) exercise the affine coding, cut dimensions, exact arithmetic of the change of basis and hostile controls. The synthetic low-dimensional spans in the probe test the linear algebra alone. Finite checks do not certify the exceptional-scale count.
* The proof does not require agreement density away from zero and does not force the odd-step frequency below the critical density. Long cycles with many mismatches and escaping positive integers remain open. A next test is a many-source version charging several independent terminal forms against the cost of one common word. For three sources, high 3-adic pairwise closeness does not by itself give rank three.
