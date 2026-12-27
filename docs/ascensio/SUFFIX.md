# ASC-F6. Which twelve-step gaps can cheaper ancestors exclude?

**PROVED LOCAL, with finite integer certificates.** At the first surviving
gap of [ASC-F1 and F2](FRONTIERS.md), a comparison with legal ancestors
eliminates **31,222 of 31,824** ordered valuation words. For every remaining
word and every fixed extra lag there are infinitely many actual local
realizations defeating **all** smaller-source comparisons at that lag.
This sharpness concerns a suffix considered alone. Whether the required
preceding history exists on a least exceptional orbit remains open.

The maps are the actual accelerated odd Collatz branches of
[AX2](AFFINE.md). The comparison is a pair of forward paths into one
object in the lawful category. It descends through a shared suffix by
postcomposition. The search extends the inverse support test of
[SA-6](../../research/2026-12-26/principia_synthesis_arithmeticae/CROSSING.md).
The converse uses a positive dyadic evaluation at 1, adapting the use of
formal affine shadows in [SA-3–5](../../research/2026-12-26/principia_synthesis_arithmeticae/LATE_CUTS.md).
Here the selected twelve letters start immediately at the local source.

## Necessary exclusion on a least exceptional orbit

Suppose $x\ge2^{70}$ is the least positive odd input failing to reach 1.
Let $i,j$ be strict coefficient crossings through the first repeated cut
(inclusive), with $j=i+12$. By ASC-F2 the valuation word $w$ from
$Y=y_i$ to $Z=y_j$ has total cost 19. Write

$$
G=3^{12},\quad P=2^{19},\quad g=G/P,\quad R=1051/1000,
\qquad Z=F_w(Y)=gY+C_w/P.
$$

Here $C_\varnothing=0$ and $C_{va}=3C_v+2^{\sum v}$. We have
$x\le Y$ and $x\le Z<Rx$ by the strict crossing at $j$ and ASC-F1.
Any positive odd source $z$ reaching $Z$ must satisfy $z\ge x$ by
determinism. This includes a multiple of three, even though such a source
cannot be an internal state of an odd trajectory.

A competitor of length $n\le12$ and cost $B$ with gain $h=3^n/2^B\ge R$
would give $Z>hz$ by positive carry, hence $z<x$. To find one, only
$Z\equiv C_w/P\pmod{3^{12}}$ is needed. Reverse one letter by

$$
R_a(t)=(2^a t-1)/3.
$$

At residue 2 modulo three choose odd $a\ge1$, at residue 1 choose even
$a\ge2$. A multiple of three has no further inverse. Check the gain
**before** stopping there. Each division uses one trit. For an actual
positive odd target, each allowed predecessor is integral, positive and
odd, with exact valuation $a$ because $3R_a(t)+1=2^a t$. This argument
applies at every step, regardless of the parity of a residue representative.

After $n$ letters of cost $B$, try a next letter $a$ only if
$1000 G\ge1051\cdot 2^{B+a+11-n}$. Filling the remaining slots with
ones maximizes possible gain even over shorter continuations. Thus
the enumeration is finite and complete. Taking eleven cut positions
among $1,\ldots,18$ gives all words. Exactly **602** words, with 602
distinct terminal residues, have no such competitor.
For an example where stopping at a nonunit would lose a witness, the
word $(1^9,2,3,5)$ ends at $Z\equiv5\pmod 9$. The legal one-step
source $(2Z-1)/3$ is divisible by three.

## Sharp converse for the isolated suffix

For **each** of the 602 words and **each** $L\ge0$, there are infinitely
many positive odd $Y\ge 2^{70}$ realizing $w$ with $Z<RY$ and

$$
\forall k\in\{0,\ldots,12\}\quad
\forall n\le k+L\quad
T^n(z)=T^k(Y)\quad\Longrightarrow\quad z\ge Y
$$

for all positive odd $z$ and nonnegative integers $n$. In contrast, for
an excluded word with $Z<RY$, the terminal competitor already saves
against $Y$ at lag zero.

### A finite certificate controlling arbitrary dyadic inverse paths

Work first in $\mathbb Z[1/2]$ and set $s=F_w(1)=(G+C_w)/P$.
There is no requirement that 1 executes $w$. Call an inverse step allowed
here if its result stays dyadic. For every path of these steps from $s$,
write $u$ for its final value and $h=3^n/2^B$ for its forward gain. We
prove $u\ge1$ and $h\le g$ for **all finite lengths**.

The following finite checks use integer arithmetic in
[shadow_certificate](../../observational_succ/crossing_suffix.py). For
every survivor, $G+C_w\equiv2\pmod4$ and $G+C_w<4G$, so $s<4g$.
Start at $(r,d,n)=((G+C_w)/2,18,0)$. While $d=18-B\ge0$ the value
is $r/2^d$. Stop if $3\mid r$. Otherwise enumerate the positive $a$
satisfying $2^a r\equiv2^d\pmod3$. They comprise one parity class.

* For each $a\le d$ recurse to $((r-2^{d-a})/3,d-a,n+1)$.
* For the first $a>d$ record the odd integer $u=(2^{a-d}r-1)/3$ at cost
  $B+a$ and length $n+1$. This is a boundary visit.

At every visit, including the root and all stopping points, check
$u\ge1$ and $3^n P\le G 2^B$ with the current length and cost.
At the boundary also check $h\le g/2$ whenever $u=5$.

| Paths counted with multiplicity | Visits over all words |
|---|---:|
| Cost at most 18 | 155,773 |
| First exponent beyond the remaining cost | 104,416 |

All larger boundary exponents are covered by iterating
$(u,h)\mapsto(4u+1,h/4)$. This preserves the bounds, including the
stronger bound when the new value is 5.

Beyond the boundary every further allowed dyadic inverse of a positive
odd integer is a positive odd integer executing the exact forward letter.
Let $v$ be the starting point of such a nonempty additional segment
ending at boundary value $u$. Its full forward path to $s$ has gain
$h'$ and positive carry, so if $v\ge5$ then $h'<s/5<g$.
If $v=1$, the segment consists of loops with gain $3/4$. If $v=3$,
its only forward orbit is $3\to5\to1\to1\to\cdots$. The one-step
gain $3/2$ to boundary 5 is covered by $h\le g/2$. The gain to boundary
1 is $(3/2)(3/16)(3/4)^m\le1$ for $m\ge0$. These cases exhaust the
possible extensions, proving both bounds.

### Transfer to the original positive odd machine

Choose any sufficiently large $Y$ in the simultaneous classes

$$
Y\equiv(P-C_w)G^{-1}\pmod{2P},\qquad
Y\equiv1\pmod{3^{\max(2,L)}}.
$$

The moduli are coprime. The first class makes $Y$ and $Z$ positive odd
integers. At every intermediate cut the formal value has a power-of-two
denominator from the start and a power-of-three denominator from the
end. Thus it is integral, positive by forward iteration and odd by
backward iteration. Every valuation is exact. Since $g<R$ and
$C_w<3G$, already $Y\ge2^{70}$ ensures $Z<RY$.

For any actual competitor ending at $Z$ in $n\le12+L$ steps, reverse its
letters in parallel from $Z$ and $s$. The initial difference
$g(Y-1)$ belongs to $3^{12+L}\mathbb Z[1/2]$. Each step multiplies
the difference by $2^a/3$, losing at most one trit. Thus at **every**
step the formal value is an integer minus a dyadic rational. The entire
shadow path is allowed. Its final value $u$ and gain $h$ satisfy the bounds
just proved. The actual source is therefore

$$
z=u+(g/h)(Y-1)\ge Y.
$$

A competitor at cut $k$ in at most $k+L$ letters can append the actual
remaining $12-k$ letters. This proves the assertion at every cut.

The [tests](../../tests/test_crossing_suffix.py) independently enumerate
forward competitor supports by ordered carry, replay an actual witness
for every exclusion and directly search positive inverse trees at all
cuts of all 602 controls for $L=2$. The proof for arbitrary lag uses
the boundary argument above. The choice of $Y$ depends on $L$.
No preceding strict crossing, least exceptional seed or infinite
surviving path has been constructed. The [actual prefix estimate](PREFIX.md) now uses additional
information, for example the ternary phase forced by an actual prefix
or a lookback growing with that prefix.
