# PRINCIPIA POLORUM REGENERATIVORUM

## What the missing ternary outputs actually buy

**Proved here.** On an entire odd cycle confined to the ball
$-1\bmod 3^h$, the first $h$ forbidden-pole digits enforce large binary
gaps between possible visits. The total positive logarithmic correction
over a primitive lap is $O(1/L_h)$ **independently of its length**, where
$L_h$ is the double-exponential height threshold of #1111. This also
bounds the correction on a distinct escaping tail permanently in that
ball. The resulting exact certificates exclude, for example, every
primitive accelerated period through $2^{103}$ for $h=4$ and through
$2^{2511}$ for $h=7$. These are restricted classes.

**Open.** No enforced confinement, unconditional cycle bound at all
periods, or universal rank coercivity. A hostile family below gives
arbitrarily long honest expansion at every fixed depth, even with extra
prime apertures. The requested independent-support hypothesis fails as
a detector on these prefixes. Their arithmetic seam current vanishes.

## PPR-1. Charge the selected exits

Use positive odd $x$, uncut accelerated $T(x)=(3x+1)/2^{v_2(3x+1)}$,
and complete returns $x\to y$ as in #1110. The shortened binary word is
$1^a0^e$, the accelerated valuation word $1^{a-1}(1+e)$, meaning
$a-1$ letters of value one followed by the single letter $1+e$.
Write $X=x+1=2^a3^b u$, $Y=y+1=2^{a'}3^{b'}u'$ with positive units
coprime to six. At an arbitrary odd entry the first run may be a suffix.
Both end at an exit. The retained law and cost are

$$
2^eY=3^{a+b}u+(2^e-1),\qquad
t=\min(a+b,b')=\min(a+b,v_3(2^e-1)).
$$

Indeed reduce the sum at all depths through $a+b$. At equality of
valuations the excess $b'-t$ is the cancellation depth from #1110,
retained in the tape. Define $M_0=1$, $M_h=2\cdot3^{h-1}$ for $h\ge1$.
The order of 2 modulo $3^h$ is $M_h$ since odd powers are $-1\bmod3$
and $v_3(4^r-1)=1+v_3(r)$ by cubing and taking powers prime to 3. Thus

$$
M_t\mid e,\qquad E=\sum e\ge\sum M_t,\qquad
D=2K-3E\le 2K-3\sum M_t,\quad K=\sum a.
$$

This selected inequality gives the proposed $K/5$ slope on any prefix
with $5\sum M_t\ge 3K$. It counts $t$, not the entire landing rank $b'$.
For example 141 gives $e=2,b'=3,t=1$. Charging $M_3$ would be false.
A further restriction on a least counterexample $x_0$ holds at **every**
odd landing $y$. The inverse all-ones word of length $b'$ begins at
$z=(2/3)^{b'}Y-1$, a positive odd integer. Each of its intermediate
steps multiplies the plus coordinate by $3/2$ and stays odd, so
$Y\ge(3/2)^{b'}(x_0+1)$ is necessary. Otherwise $z<x_0$ merges at $y$.
This test needs no common-prefix assumption.

For fixed $h\ge1$, put $M=M_h$. Starting in $b\ge h$, the whole
return stays there iff $M\mid e$. Interior one-letters increase $b$.
Conversely on a cycle with every exit extra divisible by $M$, every
return has $b'\ge\min(h,a+b)$, so after $h$ returns the ball is
permanent. By periodicity the entire cycle is confined. A positive
cycle must have exits since an all-one tail would require $2^n\mid X$
for every $n$.

## PPR-2. Two complementary packing bounds

Use the #1111 threshold

$$
 R=\min\{r\ge1:3^r>(2^r-1)2^M\},\qquad L=3^h2^R.
$$

For a nondecreasing confined return, $2^e y=3^a(X/2^a)-1$ implies
$3^a>(2^a-1)2^e$ since $X/2^a\ge1$. Thus $X\ge L$.
A permanently confined path cannot start below that threshold, since
then every successive return strictly decreases. Apply at every odd
entry. Also $(3/2)^{R-1}\le2^M$ by minimality ($R\ge4$).

**Local theorem.** Take any $s\ge1$ distinct odd starts, each giving one
confined return with $X,Y\ge L$. They need not be consecutive. Let
$B=\lfloor\log_3(s2^M)\rfloor$. Then

$$
\sum_x \frac1x < P_h(s)=\frac{10+18\cdot 2^{B-M}}{L}.
$$

Proof. Fix $a$ and put $d=R-a$. Since $e\ge M$,

$$
 X=2^a3^h v,\qquad v\equiv3^{-a-h}\pmod{2^M}.
$$

These $X$ have spacing at least $G_d=L2^{M-d}$. The converse would
only imply $e\ge M$, which can miss divisibility by $M$.
For $d\le0$, $X\ge L2^{-d}$. For $d\ge1$,

$$
 X= (2/3)^a(2^e y+1)>(L-1)(3/2)^{d-1}.
$$

Hence $x\ge m_d$ with $m_d=(L/2)2^{-d}$ for $d\le0$ and
$m_d=(L/2)(3/2)^{d-1}$ otherwise. Summed over all integer ranks,
$\sum 1/m_d=10/L$ using the two geometric series.

For $d\le B$, summing the decreasing reciprocal function on that
progression costs at most $1/m_d+\ln(1+sG_d/m_d)/G_d$ by integration.
Here $sG_d/m_d\le3s2^M/3^d<3^{B-d+2}$. The logarithm is bounded by
$2(B-d+2)$, using $\ln(1+3^i)\le i\ln4$ for integral $i\ge1$.
Summing the second term costs at most $12\cdot 2^{B-M}/L$ since
$\sum_{i\ge0}2(i+2)2^{-i}=12$. For all $d>B$ together, at most $s$
points cost $2s(2/3)^B/L<6\cdot 2^{B-M}/L$. This proves the bound.
The second term scales as
$s^{\log_3 2}2^{-(1-\log_3 2)M}/L$. The extra factor comes from the
selected binary congruence at the ternary pole.

**Permanent theorem.** For any set of distinct odd starts all of whose
individual futures stay in the ball, including distinct starts from
different trajectories, put

$$
 b_* = \lfloor\log_3 2^M\rfloor,\qquad
 k=\left\lfloor\log_2\left((L-1)(3/2)^{b_*}\right)\right\rfloor.
$$

Let $c_n$ have ordinary generating function

$$
 F(z)=\frac{1+z+\cdots+z^{M-1}}{1-z-z^M}.
$$

Then the uniform bound is

$$
 \sum_x \frac1x \le U_h=\frac{10}{L}
      +2\left(F(1/2)-\sum_{n=0}^k c_n 2^{-n}\right)
      =\frac{10+o(1)}{L}\quad(h\to\infty).
$$

Proof. For $x<2^k$, $X\le 2^k$ forces $d\le b_*$ by the strict
lower bound above. At any one such rank $G_d\ge L 2^{M-b_*}
\ge L(3/2)^{b_*}>2^k$. There is at most one start per rank here,
costing at most $10/L$ total.

For $x\in[2^j,2^{j+1})$ with $j\ge k$, read **exactly** $j+1$
shortened parity bits. Two distinct such $x$ cannot have the same word.
Subtract their carried mark identities. The odd slope numerator is
invertible modulo $2^{j+1}$, forcing the starts equal modulo that
power. Every full zero run is a multiple of $M$, so each legal word
tiles uniquely by a one-bit tile, an all-zero tile of length $M$, and
an optional shorter zero suffix. Allowing leading zero tiles enlarges
the count to $c_{j+1}$. This is a restriction of #1105/#1107's word
bank, not a probability law. The shell costs at most $2^{-j}c_{j+1}$.
Summing gives the stated tail. The actual code evaluates
$F(1/2)=4(2^M-1)/(2^M-2)$ and subtracts an exact dyadic sum.

For the asymptotic, $R=M/\log_2(3/2)+O(1)$ from its two defining
inequalities. Thus $k/M\to1/\log_2(3/2)+\log_3(2)\log_2(3/2)<3$.
Eventually a word of length $k$ has at most two full zero tiles and
one partial suffix, so $c_k=O(M^3)$. The recurrence
$c_0=1$, $c_i=c_{i-1}+(1\text{ if }i<M\text{ else }c_{i-M})$
is nondecreasing. Multiplying the omitted tail by $1-z-z^M$ for
$k\ge M$ leaves $c_kz^{k+1}+\sum_{i=k+1-M}^k c_i z^{i+M}$.
At $1/2$ this gives $O(c_k2^{-k})$ for the tail since the denominator
is at least $1/4$. Finally $L2^{-k}=O((2/3)^{b_*})$.
The argument uses all possible starts in each shell, so countably
many are handled by nonnegative summation.

**Comparison.** [D4](../../2026-12-11/oily_macaroni_collatz/DIAGONAL.md)
and [F1](../../2026-12-11/oily_macaroni_collatz/FLOOR.md) already give
reciprocal summability on general simple trajectories. F1 gives
$O(L^{H_2(1/\log_2 3)-1}/\sqrt{\log L})$ above height $L$.
The stronger hypothesis here gives a faster bound and even permits a
union of distinct starts from different confined tails. The proof does
not assume existence of one infinite confined path.

## PPR-3. Selected carry and primitive period certificates

A complete return has the exact positive correction

$$
 Y/X=(3/2)^a 2^{-e} q,\qquad
 q=1+\frac{2^e-1}{3^{a+b}u}=\frac{y+1}{y+2^{-e}}.
$$

Thus $0<\ln q<1/y$. On a permanently confined simple tail the
landing correction has total natural logarithm at most $U_h$.
If a nonroot path converges to $-1$ in the ternary topology, it cannot
repeat and every fixed depth eventually applies. From any cut where
this confinement starts, **every** later completed prefix satisfies
$0<\ln((Y_{\rm end}/X_{\rm start})2^E(2/3)^K)\le U_h$ for a
nonempty prefix. This quantifies the real carry left after the cut.
The unbounded homogeneous multiplier remains free. No conclusion of
escape or termination follows from this estimate alone.

Take one primitive accelerated positive cycle entirely in the ball,
rotated to an exit landing. Every odd state occurs once, so its $s$
return starts are distinct and equal as a set to the landings. Write
$E=Mn$, $\lambda=\log_2(3/2)$. Then

$$
 0<n-K\lambda/M < (2/M)\min(P_h(s),U_h).
$$

Indeed multiply the plus ratios around the cycle, bound the logarithms
as above, and use $\ln2>1/2$. Also $s\le n\le K/M$ since multiplying
the original odd-step ratios gives
$2^{K+E}=\prod_i(3+1/x_i)\le4^K$.

**Finite arithmetic discriminator.** Fix $Q\ge1$ and rational
$w=p/r\le\lambda/M\le u$ in lowest terms on the left. If

$$
\frac1r-Q(u-w)>
\frac{2}{M}\min\bigl(P_h(\max(1,\lfloor Q/M\rfloor)), U_h\bigr)
$$

then $K>Q$. For $K\le Q$, $n-Kw$ is a strictly positive multiple of
$1/r$, giving a contradiction. This supplies exactly a one-sided
lower separation on the bounded window, with no asymptotic linear
forms or equidistribution assumption. Search uses convergents only to
find a convenient rational. Checking requires no approximation theorem.
In particular there is no replacement here for a Baker-type bound at
unbounded exponents or any general Mahler or Weyl result.

| $h$ | $M$ | $R$ | Certified $Q$ |
|---:|---:|---:|---:|
| 1 | 2 | 4 | $2^1$ |
| 2 | 6 | 11 | $2^{10}$ |
| 3 | 18 | 31 | $2^{32}$ |
| 4 | 54 | 93 | $2^{103}$ |
| 5 | 162 | 277 | $2^{289}$ |
| 6 | 486 | 831 | $2^{845}$ |
| 7 | 1458 | 2493 | $2^{2511}$ |

These bounds are neither optimal nor general. In particular #1112
already has a stronger unconditional finite guard than the first two
rows. The new larger rows concern only the stated confined cycles.

**Independent checks.** At scale $S=2^{\rm bits}$ the generator sums
$2\sum_{j\ge0}1/((2j+1)d^{2j+1})$ for $d=5,3$ to enclose the natural
logs of $3/2,2$. Floor each scaled term. Stop at the first power at
least $3S$, leaving less than one scaled unit by geometric summation.
Add one unit per rounding and one for the tail. This is the integral
of the geometric series for $2/(1-t^2)$ from zero to $1/d$.
The independent checker instead sums $\sum_{j\ge1}1/(j d^j)$ for
$d=3,2$ by integrating $1/(1-t)$. After $d^j>S$ the remaining tail is
less than $1/S$. It separately counts words by placing full tiles and
summing over suffix lengths via the hockey-stick identity. The signed
margin and raw rational witness are in receipt.json. Strict positivity
is mandatory. Increasing the tested cap by a factor $2^{100}$ with the
same witness fails in the controls, which does not imply a cycle.

## PPR-4. Fixed apertures admit expanding legal shadows

Fix arbitrary positive binary and ternary apertures, supplementary
modulus $T$ coprime to six, depth $h$, and length $N$. Choose
$e=\operatorname{lcm}(M,\operatorname{ord}_T 2)$ and
$a>2e$ congruent to one modulo $\operatorname{ord}_T(3/2)$, taking
orders modulo one as one. Then $D=3^a-2^{a+e}>0$ is a unit at
$2,3,T$ since modulo $T$ it equals $2^{a-1}$. The affine return fixes

$$
 x_*=-\frac{3^a-2^a}{D}<-1,\qquad
 x_*+1=-\frac{2^a(2^e-1)}D.
$$

Put $b=v_3(2^e-1)\ge h$ and $W=2^i3^jT$ for the chosen apertures
$i,j\ge1$. Choose positive arbitrarily large integers $x$ congruent
to $x_*$ modulo $W3^b2^{a+N(a+e)}$, possible by the unit property.
Each affine iteration multiplies the difference from $x_*$ by
$3^a/2^{a+e}$. Through $N$ iterations the would-be states are integers
congruent to $x_*$ modulo $W3^b2^a$. In particular each has exact
ranks $a,b$ and identical complementary unit modulo $W$. The next
state being odd proves exact exit $e$ on every claimed edge.
The affine slope exceeds one and the additive offset is positive.
Every return expands, with $5g-a=9a-15e>0$. The full positive lifts
are different at every step.

Consequently even a finite-memory observer of these repeated local
labels (ranks, exits, supplied fixed residues and fixed-depth phases)
cannot support the requested potential on all histories. Take $N$
larger than the number of its possible states on this constant input
stream. A repetition would telescope to positive surplus on a closed
observed path. Fixed periodic phase counters can be included. The
claim excludes unbounded signed wraps, growing adaptive apertures, or
exact high quotients from the restricted observer unless already
determined by these labels. An entire infinite repetition would force
$x=x_*$ by binary divisibility of the initial difference at every
depth. No positive integer follows this specific itinerary forever.

## Transport and reproducibility

For an accelerated edge $x\to y$ of valuation $v$, the output is a
ternary unit. Use #1111's chart $c=1$ for $y=-1\bmod3$, $2$ otherwise,
$k=(v-c)/2$ and $\phi=\log_4(1+3x)$, $\theta=-\log_4(2^cy)$ modulo
$3^m$. The order argument in PPR-1 makes the digit lifts unique.
The equation $k-\phi=\theta+3^m w$ retains the signed wrap. The least
multiple-of-three inverse exponent is $c+2(\theta\bmod3)$, giving
anchor 21 at $y=1$. This is a predecessor, not a second cycle. In the
shadow construction take $j\ge m+1$ to fix these phases at
corresponding positions.

Each run calls #1110's exact cyclotomic lift in
$\mathbb Z[z]/(z^4-z^2+1)$, $i=z^3$, $\omega=z^4$,
$3/2=z^5((1-\omega)/(1+i))^2$, retaining the replay, unit and
valuation tie. Each chronological append uses #1107's Pascal seam
with both high quotients. The finite comparator in `observer` applies
native computational Gamma of order $1/2$ at discount $1/3$ separately
to the accelerated winding and wrap, and to the return surplus,
then checks the inverse. Native Talisman masks the **supplied** signed
surplus sum at a born ternary aperture. A signed Euclidean journal,
the independent binary congruence and a product modulus above twice
the absolute term sum verify exact recovery. These invertible charts
preserve data. The quantitative transfer in PPR-2 comes from the
actual exit divisibility, the binary word injection and the real
height bound. No BBP source is identified with the selected orbit.

From repository root run

```sh
python research/2026-12-26/principia_polorum_regenerativorum/probe.py > /tmp/ppr.json
cmp /tmp/ppr.json research/2026-12-26/principia_polorum_regenerativorum/receipt.json
python -m unittest discover -s tests -p test_principia_polorum_regenerativorum.py
```

## PPR-5. Reopening the guard when the phase can break

The previous result imposes a condition on **every** exit. We now
allow exceptions anywhere in one lap, with no assumed minimum, phase
or state at an exception. Call an exit clean if $M\mid e$, defective
otherwise. This refers only to divisibility. A defect need not be an
incorrect arithmetic seam.

**Theorem.** Suppose a primitive positive odd cycle has at least one
clean exit and at most $D\ge1$ defective exits. Put

$$
 n=\left\lfloor\frac{M-1}{(8/5)^{D+1}-1}\right\rfloor,
 \qquad L'=2^n,\qquad k'=\lfloor\log_2((L'-1)(3/2)^{b_*})\rfloor .
$$

Use $n\ge2$. Write $S(z)=1+\dots+z^{M-1}$ and let $C_j$ count
length-$j$ tiled words with at most $2D$ marked defects, by

$$
 C_j=\sum_{l=0}^{2D}[z^j w^l]\,
 \frac{S(z)}{1-z-z^M-wz(S(z)-1)} .
$$

For the distinct Oily return starts of one primitive lap,

$$
 \sum_x 1/x \le U_{h,D}
 =\frac{10+D}{L'}+2\left((2D+1)F(1/2)-
                  \sum_{j=0}^{k'} C_j 2^{-j}\right).
$$

### Height without confinement

Rotate to the minimum $m$ of $x+1$, attained at a landing because
interior one-steps strictly increase that coordinate. With
$\theta=\log_2 3<8/5$ by $3^5<2^8$, each return has
$2^e y+1=3^a X/2^a\le X^\theta$ and $Y\le X^\theta$. There is a
first clean return after $j\le D$ defective returns. Its source plus
coordinate is at most $m^{\theta^j}$. At that return
$2^{M-1}m<2^M(m-1)+1\le m^{\theta^{j+1}}$, since $m\ge2$.
Consequently $m>L'$ and every $x\ge L'$.

For clean starts repeat the low-height argument of PPR-2 with
$d=n-a$ and $L'$ replacing $L$. No factor $3^h$ is assumed in $X$.
The gap is now $2^{a+M}=L'2^{M-d}$ since $X/2^a\equiv3^{-a}$
modulo $2^M$. For $d\ge1$ the lower bound follows from
$(3/2)^{n-1}\le 2^M$, since $n\le M$ for $D\ge1$.
For $d\le0$ use $X\ge2^a$. The same geometric sum costs at most
$10/L'$ below $2^{k'}$, and defective starts there cost at most
$D/L'$ in all. No claim of a complete phase reset at a single
clean exit is required.

### Count at most two laps of defects

Let $A=K+E$ be the total shortened length. For any cyclic rotation to
an odd state $x$, $(2^A-3^K)x=C>0$. In the expansion of the mark the
$i$-th one, indexed from zero, contributes $3^{K-1-i}2^{t_i}$ with
$t_i\le A-K+i$. Therefore
$C\le 2^{A-K}(3^K-2^K)<2^{2A-K}$ and $x\le C$ by integrality.
In particular the binary length required for the shell injection is
**at most** $2A-K<2A$. The two-lap count does not rely on an
empirical bound on cycle heights.

The binary prefix begins at an odd state. Every internal zero run of
length $e$ parses into full zero tiles and, if its remainder is
$r\in[1,M-1]$, one marked tile $0^r1$ consuming the following one.
Other ones are plain tiles. A trailing zero run has unmarked short
suffix, even when a full exit would be defective. At most $2D$
completed defective runs occur in the observed window. This produces
the generating function in the theorem. At $z=1/2$ the coefficient
of each fixed $w^l$ is $F(1/2)$ since
$z(S(z)-1)=1-z-z^M$ there. Summing the same shell costs as before
proves the bound. The tests reconstruct the coefficients separately
by arranging the three tile types with multinomial counts, then
assigning the marked lengths and suffix.

### Modified period discriminator

Now $E$ need not be divisible by $M$. Use a certified
$w=p/r\le\lambda\le u$ with $\lambda=\log_2(3/2)$.
When $1/r-Q(u-w)>2U_{h,D}$, the primitive accelerated period exceeds
$Q$. Indeed $0<E-K\lambda<2U_{h,D}$, and the same integer separation
applies to $E-Kw$. The test uses the **undivided** log interval.

| $h$ | $M$ | At most $D$ defective exits | Certified $Q$ |
|---:|---:|---:|---:|
| 4 | 54 | 1 | $2^{27}$ |
| 5 | 162 | 1 | $2^{97}$ |
| 5 | 162 | 2 | $2^{48}$ |
| 5 | 162 | 3 | $2^{17}$ |
| 6 | 486 | 1 | $2^{303}$ |
| 6 | 486 | 2 | $2^{153}$ |
| 6 | 486 | 3 | $2^{85}$ |

**Boundary.** These claims require at least one clean exit. If
every exit is defective there is no first-clean height bound. Counting
defects per window on an escaping trajectory would require a separate
budget, since no two-lap bound applies there. A next discriminator
is to retain each remainder in the tile variable and jointly price
the observed residue of $E$ and the size of the binary bank. A bound
only on fixed $D$ leaves the growing-defect channel entirely open.
