# Designing four chronological Mellin–Gamma samples

**Which integer times minimize the certified error constant?** At
$k=g=B=1$, among designs ending by time 465, the best times are
$(296,326,407,465)$ with scale $H=42$. The four-node design constant
falls by a factor between 194723 and 194724 relative to the consecutive
example $(462,463,464,465)$ with $H=64$. There is a further, independent
gain of more than $10^{15}$ from recomputing two analytic constants.
Conditioning still limits what the certificate can say.

## Question and scope

Use [SCG-01 through SCG-03](README.md)
at `241b037fadb281c9c4f15d72e14f624cbec2b93b`. This work extends the
proof and tests on base `f2e10db515b189e82545fa21dbdea99d840706f8`.
Keep the fixed preparation, complex phase convention, generator scaling,
rectangle law and complete complex measurements of that packet. Every
candidate is a probability entirely supported on at most two frequencies
in $[-B,B]$, with no other component. All $k,g,B,H$ are positive integers.
The four nonnegative sampling times are distinct. The comparison error
$\epsilon$ is the largest *pairwise* absolute complex response difference.
If two fits each have tolerance $\eta$, one may use $\epsilon=2\eta$.

Write $C=8(g-1)+5+8k$, $m_i=E[c^i]$ for the native rectangle moments,
$z_n=1/(8n+1)$, $u=C\max z_n$. Keep the original sufficient test

$$
1-(6+B+H)u>0,\qquad
q+1=\frac{\prod_{j=0}^2 (1+(3+B+j)/H)}{1-(6+B+H)u}<2.
$$

For $m$ distinct frequencies in the union of the two supports, SCG-02
bounds $W_1$ by $(m-1)(K_m\epsilon)^{1/(m-1)}$ for $2\le m\le4$.
With one union node the probabilities coincide. The optimization below
targets **$K_4$**. Other objectives, including the best schedule for a
particular separated support or the minimax risk of an estimator, remain open.

## SCG-04 · Exact reduction and the integer optimum

Put the samples in chronological order and abbreviate their decreasing
coordinates as $z_0,z_1,z_2,z_3$ in this proof. Define

$$
S_i=\sum_{j=0}^i\prod_{0\le l\le i,\ l\ne j}|z_j-z_l|^{-1}.
$$

Adding a node multiplies every old summand by more than $1/\max z_n$.
The sufficient gate gives $1/\max z_n>CH$. Thus the ratio of consecutive
bounds $i!S_i/(4kH)^i$ exceeds $iC/(4k)\ge1$. The same conclusion holds
for the exact-moment bounds $i!S_i/(m_i H^i)$ since $m_i\le C m_{i-1}$.
Consequently **the final row dominates** for any ordering. In SCG-02
the scale cancels except in $q$, and for $D=2(B+4)3^{B+4+(B+4)^2}$

$$
K_4=24D\left(\frac{B}{2k}\right)^3\frac{S_3}{1-q}.
$$

For a fixed first time $n$, only $1\le H\le\lfloor 8n/C\rfloor-6-B$
can pass. The logarithm of $1+q$ is strictly convex in real $H$ here.
Each $\log(H+b)-\log H$ has positive second derivative for $b>0$, as
does minus the log of the positive affine denominator. Compare consecutive
rationals to locate the first integer minimum. If it fails, no scale at
that $n$ suffices.

The final time must equal the permitted horizon $N$. Increasing that time
strictly decreases *every* summand of $S_3$ with $q$ unchanged. Hence an
unrestricted finite optimum is impossible. For the limiting problem set
$z_3=0$ and later take the last time to infinity. This coordinate denotes
a limit of bounds only.

Write $a,b,c$ for the successive positive gaps and $L=a+b+c$. Directly
adding the four reciprocal products gives

$$
S_3=\frac{2(a+c)}{abcL}\ \ge\ \frac{32}{L^3}.
$$

Indeed $ac\le(a+c)^2/4$ and $b(a+c)\le L^2/4$. Equality requires
$a=c=L/4$, the extrema of the rescaled cubic Chebyshev polynomial together
with the endpoints. A chronological integer grid need not attain them.
Rounding both desired times independently is not a proof of optimality.

For fixed $a$ the derivative with respect to $c$ has the sign of
$(a+c)^2-aL$. Thus it suffices to compare the two grid neighbors of
$c_*=\sqrt{aL}-a$, or the nearer endpoint when outside the grid. The
continuous minimum for that $a$ is

$$
F(a)=\frac{2}{a L(\sqrt L-\sqrt a)^2}.
$$

This decreases up to $L/4$ and increases thereafter. Starting on either
side of $L/4$, stop on that side once $F$ strictly exceeds the incumbent.
For incumbent $M$ this comparison is exact. With
$d=L+a-2/(MaL)$, prune if $d<0$ or $d^2<4aL$. All bracketing searches
use squared rational inequalities. The open-ended search also terminates,
since $c_*>0$ for each fixed $0<a<L$ and $F(a)$ diverges as $a$ tends
to $L$.

Finally scan first times in increasing order. The lower bound $32/L^3$
for $S_3/(1-q)$ increases with the first time. In the limiting problem it
equals $32(8n+1)^3$ and tends to infinity. A feasible initial design exists
by SCG-01. Once this lower bound exceeds the best score so far, no further
first time can improve it. This proves attainment in the **limiting**
problem. Every finite design exceeds its own limiting score, and appending
larger last times to the minimizing prefix approaches that score. Thus the
limiting minimum is exactly the infimum over all finite schedules.

### Independent integer check at $k=g=B=1$

The [search](design.py) uses the monotonicity arguments above.
The [verification](../../../tests/test_chronological_design.py) separately
enumerates every feasible scale before the first-time cutoff. For a target
$S_3\le T$ and $p=TaL$, an admissible $c$ requires

$$
-p c^2+(p(L-a)-2)c-2a\ge0.
$$

The verifier checks positive linear coefficient and nonnegative
discriminant, then sums the original four reciprocal products directly.
The counts below include only scales with $q<1$ and positive denominator.
The cutoff itself is excluded.

| Horizon | First-time cutoff | Feasible first-time and scale pairs | Pair surviving $32/L^3$ | Second time surviving discriminant | Third time |
|---|---:|---:|---|---:|---:|
| 465 | 372 | 4091 | $(296,42)$ | 326 | 407 |
| Unrestricted limit | 606 | 27737 | $(353,47)$ | 471 | 1412 |

The verifier uses the same analytic reductions and a different enumeration.
No independent review or priority claim is implied. The finite winner has
$q=1224218/1336671$. The analogous search with horizon 267 finds no
certificate. The horizon 268 first permits $(265,266,267,268)$. Failure
of this sufficient criterion leaves actual identifiability undecided.

## SCG-05 · Replacing the disk and moment bounds

For $\omega$ in any complex unit disk centered in $[-B,B]$, let
$x+it=3+i\omega$. Then $x\ge2$ and $|t|\le B+1$. The classical
Weierstrass product for reciprocal Gamma, divided by its value on the
real axis, gives

$$
\frac{\Gamma(x)^2}{|\Gamma(x+it)|^2}
=\prod_{j=0}^{\infty}\left(1+\frac{t^2}{(x+j)^2}\right).
$$

Also $\Gamma(x)\ge1$ by Jensen applied to $V^{x-1}$ for a unit-mean
exponential random variable $V$. Put $T=(B+1)^2$ and $J=3T$. The tail
of the square root product with integer denominators beyond $J$ is at
most $\exp(T/(2J))\le6/5$ by the integral test. For $G=\Gamma(3+i\omega)/2$
this gives

$$
|1/G|^2\le \frac{144}{25}\prod_{j=2}^{J}(1+T/j^2).
$$

Take $D'$ to be the smaller of $D$ and one plus the integer part of
the square root of this rational. At $B=1$ the rational is
$2777538829/77800338<36$, hence $D'=6$. The tempting replacement by
2 would be false. At $\omega=1+i$ the Gamma argument is $2+i$, and
the first factor of the product alone gives $|1/G|^2\ge5$.

SCG-02 uses this disk bound in Cauchy's estimate and the moment bound
in the norm of the divided-difference matrix. Replacing both, using
last-row dominance again, gives the same Wasserstein inequality with

$$
K'_m=K_m\frac{D'}D\frac{(4k)^{m-1}}{m_{m-1}},\qquad 2\le m\le4.
$$

The new factor is independent of the schedule. At $k=g=B=1$ direct
rectangle integration gives $m_3=6721/20$, and the fourth-row factor is
$256/461264766269378643$. The exact infimum of $K'_4$ over all
admissible finite schedules is

$$
\frac{15132472218642905724658500}{1214804521201}.
$$

For four union nodes the improved bound falls below the trivial diameter
2 exactly when $\epsilon<(2/3)^3/K'_4$. The supremum of these thresholds
lies strictly between $2.378\cdot10^{-14}$ and $2.379\cdot10^{-14}$.
This is a limitation of this bound. It places no lower bound on the
performance of other inversion methods. At pairwise tolerance $10^{-14}$,
the finite schedule $(353,471,1412,10000)$ with $H=47$ gives $W_1<1.56$
for every allowed union size. Tests compare powers using exact fractions.

For two explicit exact rational atomic probabilities, `separation_floor`
inverts this inequality for a lower bound on the maximum complex response
difference. It computes $W_1$ by summing absolute cumulative imbalance
times gap length. Positive masses must sum to one and all nodes must be
in the band. Declaring a list cannot establish the support of a real
preparation. SCG-03's reflected pair agrees in magnitude and real part.
The continuous rivals in SCG-01 also survive if hidden mass is allowed.

## SCG-06 · Independent interval enclosure on four frequencies

[The enclosure](enclosure.py) evaluates the actual matrix $PAT-I$ from
SCG-01 after factoring out the nonzero Gamma and normalization factors.
It does not evaluate Gamma numerically. It integrates a rectangle by
its four corners, using $p=-1-i\omega$ and the mixed antiderivative
$(1+cz)^p/(z^2p(p-1))$. Exact multinomial averages of independent
uniforms give the moments. The tests check these separately by power
antiderivatives.

For $y=cz$ between 0 and $1/8$, the first 48 terms of the alternating
logarithm series have error at most $y^{49}/49$. Round the approximate
angle $\omega\log(1+y)$ down to a multiple of $2^{-256}$. Include
the absolute rounding error and the log error times $|\omega|$.
The unit complex exponential on the real line is 1-Lipschitz. At the
rounded angle $t$, its degree-48 Taylor polynomial has error at most
$|t|^{49}/49!$ by the integral remainder. Round each coordinate down
on the same grid and add two grid units to the upward-rounded radius.
Divide the disk by $1+y$. Linear combinations use the triangle inequality
with $|\Re v|+|\Im v|$ for a complex multiplier $v$. Real divided
differences in frequency acquire the factor $(-i)^j$ at order $j$.
Compute center moduli by integer square roots with one grid unit of
slack. Sum lower and upper bounds by row, then maximize.

For frequencies $(-B,1/10,100001/10^6,B)$ the following are exact
enclosures. The integer column gives $r$ with defect strictly between
$r/10^{20}$ and $(r+1)/10^{20}$. The internal intervals have width
below $10^{-44}$ and upper endpoints strictly below the rational $q$.

| $(k,g,B)$ | $H$ | Times | $r$ |
|---|---:|---|---:|
| $(2,3,4)$ | 64 | 1370 through 1373 | 23492639052979722097 |
| $(1,1,1)$ | 42 | 296, 326, 407, 465 | 35707083479605809105 |

This checks the original four-node diagnostic and the new design by a
route independent of the rising-polynomial computation. Two finite
enclosures cannot establish a uniform band inequality.

## Claim ledger and continuation

| Local ID | Verdict | Falsifying probe and remaining debt |
|---|---|---|
| SCG-04 | DISCLOSED · PROVED LOCAL for the four-sample constant under SCG-01 | A passing quartet below the exact optimum or global infimum would refute it. Test six samples with an independent discrete search. |
| SCG-05 | DISCLOSED · PROVED LOCAL for probabilities supported on at most two nodes on a calibrated band | A reciprocal Gamma disk value above the bound would refute it. REFUTED for disk bound 2 by the point above. Sharper constants and actual inversion remain open. |
| SCG-06 | OBSERVED · TESTED MODEL with rational error bounds for two explicit matrices | A disjoint rigorous enclosure would refute the implementation. Check tighter frequency collisions using independent quadrature. |

Reproduce with `python -m unittest discover -s tests -p 'test_chronological_design.py' -v`
and the existing `test_sparse_chronological_gamma.py`. The calculations add
no mandatory dependencies. No claim about hidden operator components,
physical sparsity or an arithmetic source follows.
