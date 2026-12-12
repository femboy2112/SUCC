# How often can a selected orbit hide a short period?

**Q1–Q4 · PROVED LOCAL / DISCLOSED.** A quantitative Subspace Theorem
bounds the number of exceptional scales without locating the exceptional
subspaces. The constants are deliberately loose. The numerical onset below
is far outside computational reach.

Use [P1 and the algebra of P3](PARALLAX.md) for the shortened map
$T(x)=(3^b x+b)/2$, $b=x\bmod2$, on signed integers. Write $x_i=T^i x_0$,
$b_i=x_i\bmod2$, $\theta=\log_2 3$, $\mu=\theta-1$ and
$$
 H_N(p)=\#\{0\le i<N:b_i\ne b_{i+p}\}.
$$
Here $p\ge1$ is an integer shift. Logs have base two unless marked $\ln$.
**Nonmerger** $x_N\ne x_{N+p}$ implies nonmerger at every earlier cut.

## Q1. A uniform bound including arbitrary shifts on separate scales

Let $M=\max(1,p,\log(1+|x_0|))$ and $J=\log(N/M)$. Then

$$
 \boxed{\quad J\ge2^{512},\quad x_N\ne x_{N+p}
   \quad\Longrightarrow\quad H_N(p)\ge J\log J/1536.\quad} \tag{Q1}
$$

For fixed start and $p\le N^{1-\epsilon}$ this is
$\gg_\epsilon\log N\,\log\log N$. In particular it holds on every
escaping positive integer orbit. This excludes being within
$o(\log N\,\log\log N)$ Hamming changes of **any** such periodic word,
since each edit can affect at most two comparisons (supply the word
through $N+p$). Both the lag and the comparison word can vary with $N$.

A stronger intermediate statement is useful. For each integer $r\ge1$,
write $R=r+1$. There are at most **$2^{128R}$** different powers of two
$L\ge4096R^2$ for which *any* signed integer start $x$ and *any* lag $p$
satisfy all of

$$
 \log(1+|x|)\le 5L/8,\qquad 1\le p\le L/(1024R^2),\qquad
 T^Lx\ne T^{L+p}x, \tag{Q2a}
$$

and the mismatches on $[0,L)$ lie in at most $r$ integer intervals of
**total length at most $L/64$**. This counts exceptional dyadic lengths,
independent of the source. It allows arbitrary parity patterns inside each
interval, including unequal odd counts across the two compared strings.

## Q2. Turn such a window into a large-height integer vector

Merge overlaps, trim intervals to their first and last disagreements,
and discard empty ones. Join consecutive intervals if the gap
is at most $g=L/(128R)$. If the trailing gap to $L$ is at most $g$,
remove the last joined interval and cut the window at its start. Call the
remaining length $l$, with $k$ intervals $[t_j,t_j+l_j)$ in time order.
If no trailing cut is needed take $l=L$. If there were no disagreements
take $k=0,l=L$. Joining and the possible trailing cut add at most $rg$,
so

$$
 L-l+\sum_j l_j\le3L/128,\qquad
 t_{j+1}-t_j>g,\qquad l-t_k>g\ \text{if }k>0.
$$

Thus $l\ge125L/128$ and the two states at $l$ remain distinct.
Use the exact P3 quantities at length $l$,
$$
 X=3^s D z_0,\quad U_j=2^{t_j}3^{s_j^+}D B_j,\qquad
 Z=2^l D z_l=X+\sum_{j=1}^k U_j .
$$
Here $d_i=2^p-3^{\sum_{a=i}^{i+p-1} b_a}$,
$z_i=(x_i-x_{i+p})/d_i$, $D=|d_0|\prod_j|d_{t_j}d_{t_j+l_j}|$,
$B_j=2^{l_j}z_{t_j+l_j}-3^{h_j}z_{t_j}$, and $s,h_j,s_j^+$ count
ones in the earlier string on the whole, the interval, and the part
after it. All displayed coordinates are nonzero integers. The first
disagreement in each interval is at its left endpoint, so $D B_j$ is
odd by P1, $v_2(U_j)=t_j$ and $v_2(Z)\ge l$. A comparison of two
unnormalized trajectories would retain the current state at each switch.

By the elementary bounds in P3,

$$
 \begin{aligned}
 \log|Dz_0|+\sum_j\log|D B_j|
 &\le 5L/8+\theta\sum_j l_j+
 (k+1)((2k+1)\theta+\mu)p+k\theta\\
 &\le 5L/8+6L/128+L/256+L/512<11L/16 .
 \end{aligned} \tag{Q2b}
$$

The coefficient of $p$ is at most $4R^2$ and $2R\le L/512$.
If $k=0$, $Z=X$ forces $2^l\mid Dz_0$, impossible. Thus $d=k+1\ge2$.
Use variables $\mathbf y=(X,U_1,\ldots,U_k)$ and at $\infty,3$ use the
coordinate forms. At 2 replace the first coordinate by the sum $Z$.
The product of absolute values over all $3d$ forms is

$$
 |X|\,|X|_3 |Z|_2 \prod_j (|U_j|\,|U_j|_2\,|U_j|_3)
 \le 2^{-l}|Dz_0|\prod_j |D B_j|
 \le 2^{-L/4}. \tag{Q2c}
$$

Every coordinate of $\mathbf y$ has absolute value at most $2^{3L}$
since $t_j+\theta s_j^+\le2L$ and (Q2b) holds. Also $|Z|\le2^{4L}$.
Divide by the gcd $a>0$ of the coordinates to give a primitive vector
$\mathbf u$. This divides the product by $(a|a|_2|a|_3)^d\ge1$.
For $H=\|\mathbf u\|_\infty$ and $h=\log H$,

$$
 L/5\le L/4-\log d\le h\le3L . \tag{Q2d}
$$

Indeed for the primitive vector the product is at least
$|Z/a|_2\ge1/|Z/a|\ge1/(dH)$, because the other grouped products are
positive integers. We have $L\ge4096d^2$, so $H>d^{32d}$.

## Q3. A single exponential bound on exceptional scales

**Classical input.** Apply [Evertse and Ferretti, *Annals of Mathematics*
177 (2013), Theorem 3.1, equations (3.1)–(3.10)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=11)
over $\mathbb Q$ with places $\infty,2,3$ and exponent $\delta=1/32$.
The systems above have determinant of absolute value 1 at each place,
at most $d+1$ distinct rational forms and inhomogeneous coefficient
height 1. For fixed nonpositive exponents $e_{iv}$ of sum
$-d-\delta$, that theorem covers all primitive solutions of

$$
 \frac{|L_{iv}(\mathbf u)|_v}{\|\mathbf u\|_v}\le H^{e_{iv}},
 \qquad H>d^{d/\delta},
$$

by at most
$$
 10^9\,2^{2d}d^{14}32^3\ln(96(d+1))\ln(32\ln(3(d+1)))\le2^{60d}
$$
proper rational linear subspaces. The norm at each place is the maximum
coordinate norm. Bound each logarithm here by $96(d+1)$ and use
$\log d\le d$ for the final estimate. This count is for **one** exponent
profile. We now bound the number of profiles needed.

Put $f_{iv}=-\log(|L_{iv}(\mathbf u)|_v/\|\mathbf u\|_v)/h$.
These are nonnegative because the archimedean forms are coordinates and the
other forms have integral coefficients. Their sum is at least
$d+1/12$ by (Q2c)–(Q2d) and primitivity. Set $B=128d$ and
$m_{iv}=\lfloor B f_{iv}\rfloor$. Rounding down costs at most
$3d/B=3/128$, so the exponents $-m_{iv}/B$ have sum less than
$-d-1/32$. Increase them toward zero in fixed lexicographic order
until equality holds. This preserves every valid inequality.

For each place, the sequence of $f_{iv}$ in coordinate order has maximum
at most 20 and total variation (sum of absolute adjacent differences)
at most 40. For the maximum use $|Z|\le2^{4L}$, the coordinate bounds,
and $h\ge L/5$. For the variation, omit the first coordinate temporarily.
On the remaining $k$ entries the numerators $h f_{iv}$, up to constants
independent of $j$, are

$$
 \begin{array}{c|l}
 2&t_j\\
 3&\theta s_j^++\theta v_3(D B_j)\\
 \infty&-t_j-\theta s_j^+-\log |D B_j| .
 \end{array}
$$

The sequences $t_j$ and $\theta s_j^+$ are monotone with total variations
at most $L$ and $2L$. Each perturbation has variation bounded by twice
its absolute sum, at most $2(11L/16)$ by (Q2b). For the archimedean row
the first coordinate adds at most 1 after division by $h$, giving less
than 23 altogether. The ternary row adds at most 20 for its first
coordinate, giving less than 37. The binary row costs at most $5+20$.

For a single place, the first rounded integer plus the total variation
of the rounded list is at most $60B+d<10000d$. Encoding the first entry
and signed successive increments gives at most
$2^d\binom{10001d}{d}<2^{16d}$ lists by stars and bars and
$\binom{m}{d}\le(em/d)^d$. The three places together use at most $2^{48d}$
profiles, hence at most $2^{108d}$ proper subspaces in dimension $d$.
Independently meshing every coordinate with $O(d)$ choices would lose
a factor of order $\log d$ in the exponent.

**Falsifying a common subspace.** Use the fixed invertible linear
change from $(X,U_1,\ldots,U_k)$ to $(U_1,\ldots,U_k,Z)$, ignoring
scalar gcd factors. At scale $L$ the valuations in this new order are
in $[0,4L]$ and increase with adjacent gaps larger than $L/(128R)$.
For $d$ rows at successive scale ratios at least $1024R$, the determinant
is nonzero. In a minimum-valuation product the largest row must receive
the first column. Otherwise exchanging it with the holder of that column
saves more than $L/(128R)$ in the largest row at a cost of at most
$4L/(1024R)$ in the smaller one. Repeat on remaining rows and columns.
The minimum valuation is unique, so cancellation is impossible.

Partition the exponents of dyadic $L$ by their residues modulo
$q=\lceil\log(1024R)\rceil$. Each subspace therefore contains witnesses
from at most $(d-1)q$ scales. Over $2\le d\le R$, the total is at most
$R^2q\,2^{108R}\le2^{128R}$, as asserted. This permits unrelated choices
of $x,p$ and interval data at different scales. No height bound on the
individual subspaces was used.

## Q4. Charge disjoint windows and combine with cycle packing

Take $J\ge 2^{512}$, $R=\lfloor\log J/256\rfloor\ge2$ and $r=R-1$.
Use the powers of two $\sqrt{MN}\le L\le N/2$. There are at least
$J/2-2$, and $L\ge M2^{J/2}\ge4096R^2 M$. In $[L,2L)$ the starting
height satisfies

$$
 \log(1+|x_L|)\le M+\mu L\le5L/8
$$

since $\theta<8/5$ by $3^5<2^8$. Nonmerger holds at $2L$.
At most $2^{128R}\le\sqrt J$ of the scales are exceptional. Thus
at least $J/3$ disjoint windows each require at least $R$ disagreements,
since $r$ singletons would fit within the allowed width. In each such
window greedily taking the earliest disagreement then discarding
$\lfloor L/(64R)\rfloor$ consecutive positions starting there must
select at least $R$ points. Otherwise this gives a forbidden cover.
This conclusion even permits **a different lag at every scale** whenever
it satisfies (Q2a) locally. For the original fixed lag, summation proves
(Q1) since $R\ge\log J/512$.

For a primitive positive integer cycle of period $n$, set $M_h=n/\gcd(n,h)$
for $0<h<n$. Uniformly for all sufficiently large $n$,

$$
 \boxed{\quad s_n(h)\gg \log n\,\min\{M_h,\sqrt{\log\log n}\}.\quad}
 \tag{Q4}
$$

Indeed choose $D=\min(M_h,\lfloor\sqrt{\log\log n}\rfloor)\ge2$.
If $s_n(h)\ge D\log n/4$ we are done. Otherwise [CY-1 and CY-4](CYCLES.md)
give $1\le j<D$ with

$$
 p=\|jh\|_n \le (1+O(\log n)+O(D^2\log n))
               \sum_{i=0}^{\lfloor s_n(h)/D\rfloor}\theta^i
               \le n^{1/2}
$$

for sufficiently large $n$, since $\theta<2$. The lag $p$ is positive
by $j<M_h$. Start at the minimum, of logarithmic height $O(\log n)$,
so $J\ge(\log n)/2$ with $N=n$. By primitivity (Q1) applies. Cyclic
invariance and the Hamming triangle inequality give

$$
 D s_n(h)\ge s_n(p)\gg\log n\,\log\log n .
$$

As $D^2\le\log\log n$ the conclusion follows. This quantifies P5 and
retains only a logarithmic guarantee at bounded order. The elementary
finite thresholds in CY-4 are far more useful at modest sizes.

## Provenance, limitations and replay

The proof uses P1, P3's elementary identities, Evertse–Ferretti and,
only for (Q4), CY-1 and CY-4. It does not require the qualitative
Subspace descent P2.

* [rStation 15](https://rstation.ai/problems/collatz/papers/15) already
  uses ordered meshes. The latest Theorem 9 even allows **adaptive**
  dictionaries. In fact on an aperiodic positive orbit it gives a second
  route to the growth order in (Q1). Cut the binary prefix just after each
  mismatch with lag $p$. Each resulting block is a factor of a
  $p$-periodic binary word, by equality at all internal pairs a distance
  $p$ apart. For a mixed periodic word the successive spacings between
  ones form a valuation template of total cost $p$. All-one blocks give
  free spacings of one and zero blocks have no internal spacings. Charge
  one singleton per inter-block spacing if needed, skipping empty blocks.
  Thus $s=H_N(p)$ costs at most $2s+1$ counted pieces, with dictionary
  budget $\le(s+1)p+2$ (add the template $(2)$ if needed). Begin at the
  first odd seed, whose height does not exceed the starting height. There
  are $\gg N$ complete spacings when $N/M$ is large, since for $u$ ones
  the positive orbit step bound $x_{i+1}\le 2x_i$ on odd inputs and
  exact halving on even inputs gives $2u\ge N-\log x_0$.
  The dictionary theorem then gives
  $J\ll(s+1)/\log(s+2)$ after absorbing the logarithm of the budget
  factor $s+1$. Its stop restriction is harmless on that aperiodic
  domain. This comparison claims no novelty for the growth order.
  [rStation 174, Theorems 1 and 3, §4](https://rstation.ai/problems/collatz/papers/174)
  already gets the logarithm times log-log scale for groups of rising
  accelerated steps, with a dyadic exception count, mesh and separated
  determinant. [rStation 269](https://rstation.ai/problems/collatz/papers/269)
  uses the latter idea in a characteristic-function problem. The rate and
  these tools are precedented. Here we bound the mismatch support of a
  **moving lag**, uniformly over windows and periods growing with the
  input, without a fixed dictionary. This also yields the order-sensitive
  cycle bound via CY-4.
* [rStation 276](https://rstation.ai/problems/collatz/papers/276) allows
  distinct starting trajectories and requires equal local weights.
  [rStation 313](https://rstation.ai/problems/collatz/papers/313) treats
  a single unequal-weight interval with effective shifted-unit estimates.
  Our count compares two shifts of the **same** trajectory. These
  manuscripts are comparison points, not assumed theorems.
* The bound does not force a small odd-step frequency, pointwise Green
  finiteness, or even a positive density of disagreements. A next target
  is a corresponding determinant using more places without paying an
  exponential number of subspaces in the dimension. For repeated rows
  the determinant is zero. Without scale separation the present argument
  cannot force linear independence.

Run **python quant.py** in this directory and compare with
[quant.json](quant.json). The replay tests arithmetic, deterministic
rounding, coverage and mutations at finite scales. Formal rows inserted
to stress-test the large-height mesh are not asserted to be Collatz
windows. Finite events are **OBSERVED**. Neither the classical theorem
nor its consequences are certified by computation.
