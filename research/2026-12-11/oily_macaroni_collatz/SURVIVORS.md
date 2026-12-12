# What survives projection to a ternary endpoint?

This note gives two different estimates. **SV-1–3** control all finite moments
of ternary fibre weights on the surviving language. **SV-4–5** count actual
positive starts at a prescribed target, even in boxes shorter than the binary
aperture. All are PROVED LOCAL / DISCLOSED under the hypotheses below.
SV-6 records falsifiers. The arithmetic conclusions do not assign a probability
law to a selected integer orbit.

## Coordinates and provenance

Group the shortened steps from an odd input $x$ through the next odd input
$U(x)=(3x+1)/2^{v_2(3x+1)}$. Write $w=(a_1,\ldots,a_m)$ for the positive
division counts, $K_j=\sum_{i=1}^j a_i$, $K=K_m$, $K_0=0$,
$\theta=\log_2 3$, $H_j=\theta j-K_j$. All logarithms here are base two
unless marked. For $B\ge0$ fixed let $D_m(B)$ require $H_j\ge-B$ for
$1\le j\le m$. Irrationality of $\theta$ makes $D_m(0)$ the strict
coefficient survivors. Define

$$
 C=\sum_{i=0}^{m-1}3^{m-1-i}2^{K_i},\qquad
 L=C/3^m=\tfrac13\sum_{i=0}^{m-1}2^{-H_i},\qquad
 Y=[2^{-K} C]_{3^m}.
$$

Brackets select the least nonnegative residue. The three quantities refer to
the *same* word. For an actual input,

$$
 2^K U^m(x)=3^m x+C,\qquad
 U^m(x)\equiv Y\pmod{3^m},\qquad
 \frac{U^m(x)}{3^m}=\frac{x+L}{2^K}. \tag{1}
$$

Induction gives the affine formula. The surviving condition alone never
silently selects a source. An exact word occupies one odd class
$x\equiv 3^{-m}(2^K-C)\pmod{2^{K+1}}$. Indeed the final congruence
forces $v_2(3^m x+C)=K$. Reducing it modulo $2^{K_j+1}$ for $j<m$,
the first term of the suffix has valuation $K_j$ and all later terms
have higher valuation. Thus the same exact test holds at every earlier
cut, which proves sufficiency by successive divisions.

The reference pressure, valuation cylinders and cap distinction come from
[SUCC #881, ST-01–06](https://github.com/femboy2112/SUCC/tree/9b0712340f6aef43639e9f87c795d8268d2c850c/research/2026-12-11/principia_superstitum).
The numerator is [#879, CN-01](https://github.com/femboy2112/SUCC/blob/c4c3efe097f2517ab7e2dd1dd51975fd1c7eedfe/research/2026-12-11/principia_convolutionis/README.md)
evaluated at 3 for the $K$ shortened steps. Compare [Tao, §6](https://doi.org/10.1017/fmp.2022.8)
on the Syracuse residue and offset injectivity. The closely related
[Weaver, paper 9, Lemma 3 and Theorem 5](https://rstation.ai/problems/collatz/papers/9)
uses numerator recovery and proves bounded decoding entropy for *unrestricted*
iid gaps of law $3\cdot4^{-a}$. Its drift and conditioning differ here.
[Paper 28, Theorems 1 and A](https://rstation.ai/problems/collatz/papers/28)
gives strong unconstrained-target interval compression and halving bounds.
A logarithmic-boundary approach to interval compression independently explored
during this work was retired after that comparison. No priority claim or
reliance on the external preprints' proofs. The target here is simultaneous
control of a real carry, a **killed** word law and the actual ternary mark,
including arbitrary odd lift strides.

## SV-1. Exponential control of the real carry

For $t\ge0$, put $Z_m(t)=\sum_{D_m(B)}2^{-tK}$ and $Q_t(w)=2^{-tK}/Z_m(t)$,
suppressing $B,m$. With
$s_*=\log_2(\theta/(\theta-1))$ and
$E=\theta\log_2\theta-(\theta-1)\log_2(\theta-1)$, one has

$$
 Z_m(t)\asymp_{B,t}
 \begin{cases}
 2^{(E-t\theta)m}(m+1)^{-3/2},&t<s_* ,\\
 (2^t-1)^{-m}(m+1)^{-1/2},&t=s_* ,\\
 (2^t-1)^{-m},&t>s_* .
 \end{cases} \tag{2}
$$

For every fixed $B,t$ there exist $c>0,C_0<\infty$ independent of $m$ with

$$
 \mathbb E_{Q_t} e^{c L}\le C_0. \tag{3}
$$

For $t<s_*$ one may replace $L$ by $L+H_m+B$.
The trivial $L\le 2^B m/3$ allows linear carry. Equation (3) is a tail
estimate and does not exclude individual linear carries.

### Proof

At $t=s_*$ use the probability on a gap $G$ proportional to $2^{-s_*G}$.
It is geometric of mean $\theta$. The centered step $\xi=\theta-G$
has positive variance and finite fourth moment. Write $P_j(h,d)$ for the
probability of a walk started at $h\ge0$, staying nonnegative for $j$ steps
and ending exactly at $d\ge0$. The following bounds also hold for the
reflected increments, with absolute constants.

$$
 \Pr_h(\text{survive }j)\ll (1+h)(1+j)^{-1/2},\qquad
 P_j(h,d)\ll (1+h)(1+d)(1+j)^{-3/2}. \tag{4}
$$

Here are details to avoid a hidden ballot assumption. For either sign,
the expected overshoot at the first negative position conditional on
crossing from any given height is bounded uniformly. One sign has bounded
downward steps and the other has geometric memorylessness. The mean of
the unshifted sum $S_j$ is zero. Its second and fourth moments are
$v j$ and $O(j^2)$, $v>0$, so Hölder gives
$\mathbb E(S_j)_+=\mathbb E|S_j|/2\gg\sqrt j$.
The event of survival is increasing in the independent signed increments.
Its indicator and $(S_j)_+$ have nonnegative covariance, by conditioning
one coordinate at a time and the one-variable monotone covariance identity.
Stopping $h+S$ at the earlier of ruin and $j$ therefore gives
$\Pr_h(\text{survive }j)\mathbb E(S_j)_+\le
\mathbb E[(h+S_j)1_{\text{survive }j}]\le h+O(1)$.
For the second estimate split into three nearly equal independent chunks.
Use survival from $h$ in the first, reverse the last with reflected signs
from $d$, and use the largest unrestricted atom $O((j+1)^{-1/2})$
for the middle sum. For $r$ geometric gaps the atom at $k\ge r$ is
$p\Pr(\mathrm{Bin}(k-1,p)=r-1)$ with $p=1/\theta$, so this follows from
Stirling at the binomial mode. Adjust constants for $j<3$.

Critical survival from $B$ is also $\gg_B (m+1)^{-1/2}$. At the earlier
of ruin and $m$, the expected position equals $B$, and the negative
contribution from first-step ruin alone has strictly positive magnitude
for $m\ge1$. The surviving positive first moment thus has a positive
lower bound. The stopped second moment, by the quadratic martingale, is
$B^2+v\sum_{j=0}^{m-1}\Pr_B(\text{survive }j)=O_B(\sqrt{m+1})$.
Cauchy–Schwarz gives the lower bound.

For $t\le s_*$ put $\lambda=s_*-t$, and use heights $d_i=B+H_i$.
After factoring out $2^{(E-t\theta)m+\lambda B}$, the partition function
is critical survival weighted by $2^{-\lambda d_m}$. For $\lambda>0$,
summing (4) on the endpoint lattice of spacing one gives $O_B((m+1)^{-3/2})$,
with dependence on $\lambda$. For a lower bound take total
$K=\lfloor\theta m\rfloor$. The unrestricted critical probability of that
total is $\gg (m+1)^{-1/2}$ by Stirling. At least $1/m$ of these compositions
survive from zero by rotation just after the minimum of the partial sums,
and $d_m<B+1$. This proves the first two lines of (2).

To prove (3) for $t\le s_*$, insert a mark $2^{-d_i}$ at a selection
$1\le i_1<\cdots<i_r<m$, put $i_0=0$, and keep the final weight.
Write $b_j=(j+1)^{-3/2}$, and $a_j=b_j$ for $\lambda>0$,
$a_j=(j+1)^{-1/2}$ for $\lambda=0$. Under the critical law the expectation
on survival of this marked product times $2^{-\lambda d_m}$ is at most

$$
 A^{r+1} a_{m-i_r}\prod_{\ell=1}^r b_{i_\ell-i_{\ell-1}}.
$$

Indeed use (4) up to each mark, and the terminal bound from the preceding
paragraph (the upper bound with variable start has factor $1+h$).
At a mark the sum of $(1+d)^2 2^{-d}$ over its translated lattice is
uniformly bounded. By splitting the discrete convolution at half the
index, $b*a\le C a$ pointwise. Summing over marks therefore costs at most
$A^{r+1} C^r a_m$. Expand the product of
$\exp(u2^{-d_i})\le1+(e^u-1)2^{-d_i}$ for $u>0$ small enough that
$AC(e^u-1)<1$. The time-zero mark is deterministic.
Divide by the lower bound of order $a_m$ and use
$L=(2^B/3)\sum_{i<m}2^{-d_i}$. For $\lambda>0$, the same argument
with terminal weight $2^{-\lambda d_m/2}$ controls a simultaneous
exponential moment of $d_m$.

Finally when $t>s_*$ the gap law $(2^t-1)2^{-tG}$ has positive mean
height increment $\mu$. For some $u>0$ small,
$\mathbb E e^{-u(\xi-\mu/2)}<1$, so
$\Pr(H_j<j\mu/2)\le e^{-c' j}$ for a $c'>0$.
Survival has uniformly positive probability by starting with enough
ones to build height $R$ and summing
$e^{-u R}(\mathbb E e^{-u\xi})^j$ over future ruin times.
This gives the last line of (2). The number of times up to $m$ below
the line $j\mu/2$ has an exponential tail by the union bound over
$j\ge r$ for at least $r$ such positive times. On survival each costs
at most $2^B$ in $\sum 2^{-H_i}$ and the rest cost a bounded geometric
series. Conditioning costs at most a constant, proving (3).
## SV-2. Ternary fibre moments and source information

Write $F_s(y)=\sum_{w\in D_m(B): Y(w)=y}2^{-sK(w)}$.
For **every** fixed $s\ge0$ and $0\le q<\infty$,

$$
 \boxed{\sum_{y\bmod3^m} F_s(y)^q \asymp_{B,s,q} Z_m(sq).} \tag{5}
$$

At zero order count the support. Thus the normalized projected law has
Rényi entropies within $O_{B,s,q}(1)$ bits of the killed word law at all
fixed finite orders $q\ne1$. The constants need not be uniform near
$q=1$. In particular at $s=1$ the collision probability is
$\asymp_B 3^{-m}/Z_m(1)^2$, including the $m^3$ polynomial factor
from (2), and the change of regime is at $q=s_*$.
At Shannon order for $0\le s<s_*$,

$$
 H_{Q_s}(W\mid Y)=O_{B,s}(1),\qquad
 H_{Q_s}(Y)=E m-\tfrac32\log_2(m+1)+O_{B,s}(1). \tag{6}
$$

Here $W$ is the word, and $H(\cdot)$ with parentheses denotes entropy.

**Proof.** At fixed $K,Y$ and integer $j=\lfloor L\rfloor$, there is at most
one word. The congruence $C\equiv2^K Y\pmod{3^m}$ and $j$ fix the integer $C$.
To recover $K_1,\ldots,K_{m-1}$ subtract $3^{m-1}$, take the binary
valuation to get $K_1$, subtract its term, and repeat. For $m=1$ only
$K$ is needed. This decoding is the reason the real carry is useful.

For $s>0$, group words by $j$ and write $F_{s,j}$ for their contribution.
At fixed $j,y$ the total weights have distinct $K$ and form a subset of
a geometric series. For $q>0$ this implies
$F_{s,j}(y)^q\asymp_{s,q}\sum_{w:j,y}2^{-sqK}$ by comparing both expressions
to the largest weight raised to $q$. Summing over $y$ gives an upper bound
$O(e^{-c j} Z_m(sq))$ from (3). For $q\ge1$ the triangle inequality in
$\ell^q$ over $j$ now gives the upper bound in (5), and the lower bound
is pointwise superadditivity. For $0<q<1$ subadditivity gives the upper
bound. A fixed finite set of $j$ carries at least half the $Q_{sq}$ mass
by (3), so at least one such $j$ contributes $\gg Z_m(sq)$ in $q$-power
sum, giving the lower bound.

At $s=0$, put $R=\lfloor L\rfloor+\lfloor H_m+B\rfloor$.
There are at most $r+1$ words with fixed $R=r,Y=y$, since the second
floor fixes $K$. By (3), the total number at level $r$ is
$O(e^{-cr}Z_m(0))$. Thus each level's count function has $q$-power sum
$O((r+1)^{q-1} e^{-cr}Z_m(0))$ for $q\ge1$. The triangle inequality
and superadditivity suffice again. A bounded range of $r$ contains at
least half the words with uniformly bounded multiplicity. This proves
the support lower bound and all the missing lower bounds for $0<q<1$.
The corresponding upper bounds follow by counting words.

For (6), give the decoder the two floors defining $R$ as side information.
They have bounded means by SV-1. A nonnegative integer of mean $a$ has
entropy at most $\log_2(e(1+a))$ by comparison with a geometric law.
Now use $H(W)=\log_2 Z_m(s)+s\mathbb E K$ and (2)–(3). This proves (6).
In fact on **any** nonempty event of $Q_s$ probability $p$, those two
means under conditioning are $O(1+\log(1/p))$, by Jensen applied to (3).
Thus even after this selection the word entropy lost to the ternary
projection is $O_{B,s}(1+\log(1+\log(1/p)))$. It is possible for the
selected word entropy itself to be zero.

**SV-3. The largest atom.** For every fixed $s>0$,

$$
 \max_y F_s(y)\asymp_{B,s} 2^{-sm}. \tag{7}
$$

Set $d=K-m\ge0$. Since $K_i\le i+d$,
$3L\le\sum_{i\ge0}\min(2^B,2^d(2/3)^i)=O_B(d+1)$.
Sum the first $\lceil d/(\theta-1)\rceil$ terms by the constant bound
and the rest geometrically. The decoder gives $O_B(d+1)$ choices for
each $y,d$. Sum against $2^{-s(m+d)}$. For the lower bound use the all-one
word, with $Y=-1\bmod 3^m$ and weight $2^{-sm}$.

## SV-4. Actual short boxes with a ternary target

Consider $N$ consecutive indices of $x=x_0+2d\ell$ with $d>0$ odd,
all starts positive odd. This includes consecutive lifts of an arbitrary
fixed past after advancing through that past, for which the stride
parameter is a power of three. Require $x\ge\max(3,m)$ and
$U^j(x)\ge x$ for all $1\le j\le m$. These are actual first-descent
survivors. Demand also $U^m(x)\bmod 3^m\in A$, for a specified set
of residues. Let $M(A)$ count the selected starts, $m\ge1$.

Use $B=1$ in the following bounds. With $q\ge1$ fixed and finite,

$$
 M(A) \ll_q |A|^{1-1/q}
 \bigl[Z_m(0)^{1/q}+N Z_m(q)^{1/q}\bigr]. \tag{8}
$$

There are also pointwise and small-set versions, writing $D=Z_m(0)$,
$a=\min(|A|,D)$ and assuming $a>0$,

$$
 M(A)\ll a(1+\log(D/a))^2+N\min(Z_m(1),|A|\,2^{-m}). \tag{9}
$$

In particular **one specified residue** gives $O(m^2+N2^{-m})$ even for
arbitrary lift stride. The $N2^{-m}$ order is necessary when this term
dominates, by the all-one class $x\equiv-1\bmod 2^{m+1}$, with target $-1$.
Among starts $x<m$ discarded here there are at most $m$ more.
The bound $M(A)=0$ is understood when $A$ is empty.

**Proof.** Telescoping (1) in product form gives
$2^{-H_j}\le(1+1/(3x))^j\le e^{1/3}<2$ on these actual survivors.
Thus all are in $D_m(1)$, even if their homogeneous coefficient crossed
below one. Each exact word has at most $1+N2^{-K}$ representatives
by its source congruence and odd stride. Therefore

$$
 M(A)\le\sum_{y\in A}(F_0(y)+N F_1(y)). \tag{10}
$$

Hölder and SV-2 give (8). For (9), bound the second sum by SV-3 or total
mass. For the first, levels $R\le r$ as in SV-2 contribute
$O(|A|(1+r)^2)$, larger levels $O(D e^{-cr})$. Take
$r=\lceil c^{-1}\ln(D/a)\rceil$, or use total mass when $a=D$.
For example, (8) at $q=2$ gives
$M(A)\ll\sqrt{|A|}(\sqrt D+N3^{-m/2})$.

Moreover if $M=M(A)>0$ and one samples these **actual** sources uniformly,
then $H(W\mid Y)\ll 1+\log(1+\log((D+N Z_m(1))/M))$.
Indeed (10) holds with the very same weight bound on each word.
Apply (3) for $s=0,1$ to bound the sum of $e^{cR}$ over these sources
by $O(D+N Z_m(1))$ and use the same Jensen argument as in SV-2.
This counts entropy of the word. Different source lifts realizing
one word are not recovered by that statement.

**Hereditary interpretation.** If past length $r$ takes odd lifts
$x'+2^{K_r+1}\ell$ to $u+2\cdot3^r\ell$, (8)–(10) apply to the latter
when survival is measured against the *current* start. If the past
permits a fixed future drop by a factor $2^b$, $b\ge0$, and current starts
are at least $2^b m$, use $B=b+1$ by the same product proof.
Arbitrarily large drop allowances do not have uniform constants.

## SV-5. One target on a dyadic shell

Let $X\ge1$ and count all odd starts $x\ge3$ in $[X,2X)$ surviving
against $x$ at all $m$ accelerated steps. **There is no $x\ge m$ restriction
here.** Put $M=\min(X,m)$. Uniformly in the specific residue $y$ one has

$$
 \#\{x: U^m(x)\equiv y\bmod3^m\}
 \ll X\,2^{-m} + \frac{M^{h}}{(1+\log M)^{3/2}},
 \qquad h=E/\theta=H_2(\log_3 2)<1. \tag{11}
$$

Here $H_2$ is binary entropy. In particular at $m\ge\log X$ the first
term is bounded, well past the full $3^m$ source period scale.
The last term is a bound and no optimality is asserted.

**Proof.** First take $X\ge m$, so $x\ge m$. When $2^K\le4X$, absorb the per-word rounding error into
$O(X2^{-K})$ and apply (7). Otherwise (1) and $L\le2m/3$ give

$$
 X\le x+L<2X+4X/3<4X<2^K,
$$

since $m\le x<2X$ whenever a start is eligible. Consequently $U^m(x)$
is **exactly** $y$, and $2^K y/3^m$ lies in $[X,10X/3)$.
There are at most two possible $K$ because the ratio of the bounds is below four. For each,
$x\in[2^K y/3^m-2m/3,2^K y/3^m]$.
It remains to count survivors in two intervals of length $O(M)$.
In the other case $X<m$, take the entire initial shell as one interval
of length $M$ without the target restriction. In both cases use just
$r=\lfloor\log_3 M\rfloor$ accelerated letters (allow $r=0$).
Now $r\le x$ and $r\le m$, so their words belong to $D_r(1)$.
By (10) without the endpoint restriction their count is
$O(Z_r(0)+M Z_r(1))$.
By (2) this has the asserted order. Constraining the target at the long
horizon and reusing a *shorter* source count inside the resulting narrow
interval does not assume independence of the two filters.

**SV-5b. A whole terminal interval.** If $m\ge\log_2 X$ and
$A$ is an interval of $a$ consecutive residues mod $3^m$, $1\le a\le3^m$,
put $V=\min(X,m+a)$. Then under the same survival test

$$
 \boxed{\#\{x:U^m(x)\bmod3^m\in A\}\ll
 V^h/(1+\log V)^{3/2}.} \tag{12}
$$

This avoids multiplying the single-target estimate by $a$.
If $m+a\ge X$, use the whole shell and the shorter prefix count in
the preceding proof (in this case $\lfloor\log_3 X\rfloor\le m$).
Otherwise $x\ge m$, and $0<U^m(x)/3^m=(x+L)2^{-K}<4$ since $K\ge m$.
Only a bounded number of lifts of $A$ meet this range. Restrict each lift
to terminal values at least $X$, by actual survival. In each nonempty
lift the ratio of largest to smallest allowed value is at most
$1+a/X\le2$. Since $X\le x+L<4X$, (1) now permits at most four integers
$K$ for this lift. For each, $2^K/3^m\le 2$ by the height buffer.
The starts are therefore confined to an interval of length at most
$2a+2m/3$. Use the same shorter count with
$r=\lfloor\log_3 V\rfloor\le m$. This proves (12).
In particular, if $a=O(m)$ and $m=\lceil\log_2 X\rceil$, the bound
is of order at most $(\log X)^h/(1+\log\log X)^{3/2}$ for large $X$.

A pointwise exclusion follows already from (1). If $x\ge m$ is a survivor,
$x\ge3$, and $x+2m/3<2^K$, its ternary endpoint cannot be in
$[0,x)$ or in $(3^m(x+2m/3)/2^K,3^m)$. The left constraint uses
actual survival. The right uses the real carry. No selected trajectory
has been shown to enter a forbidden region.

## SV-6. Crucible, limits and next test

* REFUTED. The full ternary mark alone identifies the word. At $m=4$,
  $x=39,79$ have respective words $(1,1,2,1),(1,1,1,3)$ in $D_4(0)$.
  Both end at 101 and $Y=20$. Retaining the binary clock resolves this
  particular pair. The proof of (5) keeps the real carry too.
* REFUTED. A ternary target costs its uniform fraction $3^{-m}$.
  The all-one class in SV-4 forces at least $2^{-m}$ mass before
  normalization. The 2-adic limit of the growing positive realizers is
  $-1$. This test does not demonstrate a fixed positive infinite survivor.
* REFUTED. The $L$ bound can be made uniformly constant on every word.
  Choosing $K_i=\lfloor\theta i\rfloor$ gives legal positive gaps and
  $L>m/6$. Equation (3) controls the frequency of such words.
* OPEN / UNVERIFIED. A **specified** integer could in principle keep
  selecting exceptional residues. The estimates bound the number of starts
  per target. Summing (11) over all targets is useless for universal
  descent. A next discriminator is to test whether a long orbit near its
  running floor forces an independently sparse set of admissible *future*
  residues after the binary clock has been spent. The set must be certified
  without reading the same trajectory's endpoint back as a definition.

Run `python survivors.py` in this directory. Its JSON receipt records exact
finite comparisons, including the ordinary integer and ternary arithmetic
in two directions, deliberate mutations and large lifts. Those tests are
OBSERVED, with mathematical proofs above independent of enumeration.
