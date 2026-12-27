# ASC-F9. What a deep ternary contact costs before a crossing

**PROVED LOCAL.** [ASC-F6](SUFFIX.md) constructs local controls for
each of 602 words by taking their starting state close to 1 in the
ternary metric. To test whether that state could itself be a crossing,
attach the actual preceding word. The comparison below keeps the
ordered word fixed and changes only the terminal mark. It uses
[ASC-F1–2](FRONTIERS.md), the [affine cylinder](AFFINE.md) and
[RC-01's reserve](../../research/2026-12-27/principia_reservae_causalis/README.md).
[Finite certificates](../../tests/test_crossing_prefix.py) cover the
small costs, the first failure and all 602 terminal residues.

## 1. A necessary condition on the actual prefix

Suppose $x\ge 2^{70}$ is the least positive odd source failing to reach 1.
Write $y_i=T^i(x)$ for the accelerated states, $V_i$ for total binary
valuation, and $R=1051/1000$. A crossing means $2^{V_i}>3^i$.
Take a crossing $i$ through the **first repeated cut inclusive**, or
any crossing if there is no repeat. Let $t=0$ or any earlier crossing.
Put $Y=y_i$, $d=i-t$, $r=v_3(Y-1)$. Then

$$
 r<d,\qquad x\le Y<Rx,\qquad
 R^{-1}<3^d/2^{V_i-V_t}<R .
$$

The last two facts and $x\le y_t<Rx$ follow from ASC-F1–2, using
only distinct inputs before each cut. We prove the first and sharpen it.

For any $1\le l\le\min(r,d)$ let $w$ be the actual last $l$ letters
into $Y$, $B=V_i-V_{i-l}$ and $h=3^l/2^B$. Reverse those same letters
from 1 alongside the actual reversal from $Y$. The starting difference
is divisible by $3^l$ and each step multiplies it by $2^a/3$.
Every shadow predecessor is therefore integral, positive and odd by
induction, and executes its stated letter exactly. This proves

$$
 T^l(u)=1,\qquad T^l(y_{i-l})=Y,\qquad
 y_{i-l}=u+(Y-1)/h
$$

with a common lawful word from the two inputs. If $u=1$ all letters are
2, so $h=(3/4)^l$. Otherwise $u\ge3$ and positive carry gives $hu<1$.
Hence $h\le3/4$. Taking $l=d$ if $r\ge d$ would give
$y_t\ge1+4(Y-1)/3>Rx$, impossible.

In particular a control $Y$ at the **start** of an ASC-F6 word
constructed with extra lag $L$ has $Y\equiv1\pmod{3^{\max(2,L)}}$.
To make this start a crossing would require the seed and every
earlier crossing to lie more than $\max(2,L)$ steps back. The local
control remains valid. It cannot certify that preceding history.

## 2. The number of possible gaps at fixed remaining distance

For $l\ge1$ let $H_l$ be the maximum gain of a length-$l$ word
executed by a positive odd input into 1. It exists because the loop
word is available and maximizing gain minimizes an integer cost.
For any $\lambda>0$,

$$
 \#\{l\ge1:H_l>\lambda\}\le 4/\lambda.
$$

Indeed a maximizing input $u$ has some **first** hitting time $a$
of 1, possibly zero. At $l=a+j$ the gain is at most
$(3/4)^j/u$, by positive carry before the hit and the exact loop
afterwards. For each $j$ fewer than or equal to $(3/4)^j/\lambda$
positive inputs are eligible and each supplies at most one such
length for that $j$. Sum the geometric series. This argument only
counts inputs that actually hit 1. It assumes no stopping range and
gives $H_l\to0$ without specifying a last eligible length.

For any nonnegative integer $M$, among **all** gaps as in §1 with
$d>M$ and $d-r\le M$, there are at most

$$
 4R(3/2)^M
$$

distinct values of $d$. In fact take $l=d-M\le r$. The initial $M$
letters have gain at most $(3/2)^M$ and the remaining gain is at most
$H_l$. The lower gain bound in §1 forces $H_l>1/(R(3/2)^M)$.
Apply the counting estimate. Consequently along unboundedly increasing
gap lengths the remaining distance $d-r$ tends to infinity. This
constraint concerns the support of gap lengths, without any bound on
the multiplicity of a fixed gap.

## 3. Sharp short-range reserve and the twelve-step survivors

For $1\le l\le21$ one has $H_l=(3/4)^l$. For $l\le17$ only the
root word attains this gain. To check these statements exactly,
a word with $B\le2l$ reaching 1 must start at an odd input satisfying $3^l u<4^l$ by
positive carry. The test enumerates every odd $u$ in this interval,
runs exactly $l$ steps and retains the words reaching 1 at that cost.
Thus any covered contact of length at most 21 has
$B\ge2l$, or equivalently

$$
 (2i-V_i)-(2(i-l)-V_{i-l})\le0.
$$

**REFUTED beyond this range.** At $l=22$ the sole cheaper input in
the same enumeration is 251, with cost 43. This also refutes a
height-only extension. For every positive integer $q$ the same word
from $251+2^{44}q$ reaches $1+2\cdot3^{22}q$ by the binary cylinder
law, with reserve increase one. These examples impose no exceptional
orbit or earlier crossing.

When $d=12$ the cost is 19 by §1 and the integer test of ASC-F2.
Taking $l=r$ when positive gives $19\ge 12-r+2r$, hence $r\le7$.
Equality requires the preceding five exponents all one and the last
seven all two. The endpoint trit depths of the 602 locally surviving
words of ASC-F6 are as follows.

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Words | 130 | 291 | 118 | 38 | 18 | 6 | 1 |

One genuine positive representative per word suffices since endpoint
differences are divisible by $3^{12}$. The unique depth-seven word is
indeed $(1^5,2^7)$. Sharpness here is on the local survivor list.
The trits in this table are measured at the **end** of the twelve
letters, whereas the lag-dependent controls in §1 constrain their
**start**. In particular a start with contact depth at least eight
cannot follow immediately after another twelve-step crossing gap.
This does not exclude all consecutive gaps. The next test is to
price both words against the same earlier source and reserve.
