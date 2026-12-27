# A rate obstruction for synchronized BBP lifts

[ASC-F3–4 and the signed source](FRONTIERS.md) · [Two-block calculation](../../observational_succ/deck_switch.py) · [Hostile controls](../../tests/test_deck_switch.py) · [Ledger](LEDGER.md)

**ASC-F5 · PROVED LOCAL, paper proof.** Use the exact original-zero BBP
recurrence $U_n=16U_{n-1}+r(n)$ of ASC-F3. Set $u_n=U_n/16\bmod1$.
Use the circular distance $d$ with circumference one. On $1,\ldots,2^k$
take the **unique** permutation $J_k$ incrementing $U$ by one modulo
$2^k$ in the binary ring. Charge the real cost

$$
 \beta_k=2^{-k}\sum_{n=1}^{2^k} d(u_{J_k(n)},u_n+1/16).
$$

The forced real errors obey

$$
 \sum_{k\ge4}\beta_k\log(k+1)=\infty,\qquad \sum_{k\ge4}\beta_k^p=\infty\quad(0<p<1).
$$

In particular $\beta_k=O(k^{-1-\epsilon})$ is impossible for any
$\epsilon>0$, even though each finite binary square commutes exactly.
A partial matching satisfying the same binary condition is a restriction
of $J_k$. Its normalized cost plus half the omitted fraction obeys
the same obstruction. Replacing $u_n$ by the true BBP shadow
$16^{n-2}\pi\bmod1$ works too, since ASC-F4 bounds the change in
$\beta_k$ by $1/(320\cdot 2^k)$.

This leaves $\beta_k=o(1)$ **OPEN**. It imposes no rate on matchings
with more times per binary class or a different grammar. It gives no
verdict on normality.

## 1. The missing square on a common source

By [#981 TR](../../research/2026-12-21/principia_turris_radicalis/TURRIS.md)
and its #960 and #963 inputs, the clock
$F(x)=\sum_{i\ge0}16^i r(x-i)$ is a surjective isometry of $\mathbb Z_2$
with $F(n)=U_n$. Write $H=F^{-1}$, $J(x)=H(F(x)+1)$ and $T(x)=x+1$.
Both $J$ and $T$ preserve Haar probability, since they permute every
finite quotient. $J$ is ergodic, being conjugate to addition by one.
For example the latter has only constant invariant functions on each
finite quotient, and locally constant functions are dense in $L^2$.

Pull $u_1,\ldots,u_N$ back to $f_k$ on $\mathbb Z_2$ by the representative
in $1,\ldots,N$ with $N=2^k$. Its mean error in
$f_k J=f_k+1/16$ is $\beta_k$. The mean error in
$f_k T=16 f_k$ tends to zero by the recurrence, since
$r(n)=O(n^{-2})$ and only the final address wraps. If $f_k$
converged in mean circular distance with $\beta_k\to0$, its measurable
limit $f$ would satisfy both equations almost everywhere. This uses
the Lipschitz bounds 1 and 16 for the target operations. But then

$$
 f(TJx)=16 f(Jx)=16 f(x)=f(Tx)
$$

almost everywhere. Ergodicity makes $f\circ T$ constant, hence $f$
constant, contradicting the first equation. Thus it suffices to
force convergence from a proposed cost rate. A limiting distribution
of readouts alone would give no such conclusion.

The [Lean proof](../../formal/AscensioDeck.lean) `no_joint` checks the
abstract obstruction on observables. Take them modulo almost-everywhere
equality, with time and deck acting by pullback. Time reflects constancy
by Haar invariance. The analysis giving the two limiting equations and
the ergodicity input are separate paper proofs.

## 2. A switch between two lifts

Let $\Delta_k=N^{-1}\sum_{n=1}^N d(u_n,u_{n+N})$.
The mean distance between $f_k$ and $f_{k+1}$ is $\Delta_k/2$.
Under $J_{k+1}$ the pair $n,n+N$ always has the same projection
at depth $k$ and remains in opposite halves, by bijectivity. At
the first step $j$ where the orbit starting at $n$ enters the upper
half, the one starting at $n+N$ agrees **as a time in the original
record** with $J_k^j(n)$.

The [two-sheet theorem](../../formal/AscensioDeck.lean) `meeting` checks this
last equality for any cover with a section and sheet exchange,
provided the full action respects projection and exchange.

Follow the lower-depth orbit from $n$ and the higher-depth orbit from
$n+N$ to that meeting. Their comparison rotations are identical at
every step. Bound the sum of their errors through the meeting by
the sum through $L$ steps, paying $1/2$ instead if there is no meeting
by $L$. Averaging over all $n$ yields

$$
 \Delta_k\le L(\beta_k+2\beta_{k+1})+\tfrac12 P_k(L).
$$

Each lower-depth iterate permutes the lower block. Each higher-depth
iterate injects these $N$ records into $2N$, accounting for the two.
$P_k(L)$ is the probability of no switch in the first $L$ steps,
the same for either starting half by the paired lifts.

## 3. The arithmetic input to translation estimates

Write $v=v_2$, $|2|_2=1/2$, and $s_2(n)$ for the binary digit sum.
The following argument uses the actual four poles. By the coefficient
bounds in ASC-F3 the formal series $2F(X/2)$ is integral. Its reduction
modulo two is $X/(1-X)$, by direct substitution into
$2r(X/2)$ and the extra factors $16^i$ on the later terms.
The constant term vanishes exactly by the original-zero identity.
The linear term is a unit, so the inverse series $2H(X/2)$ is
integral by triangular recursion. It has the same reduction, since
$X/(1-X)$ is self-inverse in characteristic two. Thus every coefficient
of positive degree $n$ in $H$ has valuation exactly $n-1$.
This also proves convergence and the inverse identity on the entire
binary ring, by substitution of the convergent series. In particular

$$
 v(H^{(n)}(0))=2n-1-s_2(n)\quad(n\ge1)
$$

by summing the valuations in $n!$.

**Independence including collisions.** For finitely many distinct
$a_i\in\mathbb Z_2$ and any finite positive orders at each, the functions
$H^{(j)}(y+a_i)$, $1\le j\le m_i$, are linearly independent over
$\mathbb Q_2$. Indeed a nonzero relation gives the nonzero formal series

$$
 Q(z)=\sum_i P_i(z)\exp(a_i z)=\sum_j q_j z^j
$$

with polynomials $P_i$ of zero constant term. To isolate any nonzero
summand apply $\prod_{\ell\ne i}(\partial_z-a_\ell)^{m_\ell+1}$.
Each remaining polynomial operator on $P_i$ has nonzero constant
term and is invertible on polynomials of bounded degree. Differentiating
the relation $n$ times at zero and Taylor expanding the translations
gives $\sum_j q_j H^{(n+j)}(0)=0$ for every $n\ge0$.
The expansions converge by the displayed valuations and
$v(q_j)\ge-j-O(1)$ from factorials.

Put $A_n=H^{(n)}(0)/4^n$ and $C_j=4^j q_j$. Then
$\sum_j C_j A_{n+j}=0$. The $|C_j|_2$ decay exponentially while
$|A_n|_2=2^{1+s_2(n)}$ for positive $n$ is unbounded with at most
linear growth. Take $m$ the last index maximizing $|C_j|_2$.
For every sufficiently small $\eta>0$, $m$ uniquely maximizes
$|C_j|_2 2^{\eta j}$ by the exponential tail. A maximizing index $l$
of $|A_n|_2 2^{-\eta n}$ exists and must be at least $m$ for small
enough $\eta$, by unboundedness. Use $n=l-m$. Then $C_m A_l$
strictly dominates every other term in the binary norm, contradicting
the equation. This proves the independence without assuming a
generic nondegeneracy of the clock.

## 4. Uniform cancellation on moving time sets

Take $M=2^{k+1}=2^b$, $L=\lceil 2\log_2 b\rceil$.
For any distinct integers $d_i$ in $[0,L]$, $1\le i\le h\le L+1$,
and odd integer frequencies $c_i$, put $\Phi(y)=\sum_i c_i H(y+d_i)$.
We will bound the binary exponential sum uniformly in these choices.
Even independence for each fixed number of translates would not by
itself give the needed rate. Here the exact valuations from section 3
give quantitative control.

**A small nonzero Taylor coefficient.** Set
$m_j=\sum_i c_i d_i^j$ (including $0^0=1$), and
$D=3L$. Some $m_j$ with $0\le j<h$
has valuation at most $L$. Indeed the weighted sum of
$\prod_{i<h}(X-d_i)$ on the nodes is $c_h\prod_{i<h}(d_h-d_i)$,
an integer whose valuation is at most $L$. Indeed the product of
absolute differences divides $d_h!(L-d_h)!$, and $c_h$ is odd.
The weighted sum is an integral linear combination of the stated moments.

Minimize $w_j=v(m_j)+j+s_2(j)$ over $j\ge0$ and let $l$
be the first minimizer. Thus $l\le w_l\le D$. Choose $A$ least
with $2^A>8D$ and set $n=2^A-2-l$, so $1\le n\le16D$.
At **every** center $y\in\mathbb Z_2$ the valuation formula for
$H^{(i)}(0)$ in section 3 also holds for $H^{(i)}(y)$ when $i>0$.
Translation of the coefficient of degree $i$ only adds multiples
of $2^i$ to a coefficient of valuation $i-1$. In the expansion

$$
 (\Phi')^{(n)}(y)=\sum_{j\ge0} m_j H^{(n+j+1)}(y)/j!,
$$

the term valuations are $2n+1+w_j-s_2(n+j+1)$.
The unique minimum is at $j=l$. Indeed there the digit sum is $A$.
For $j<l$ it is strictly smaller. For $l<j<4D$, write $r=j-l$.
Then $s_2(2^A+r-1)\le 1+s_2(r-1)\le A-1$. For $j\ge4D$
the same first inequality and $s_2(r-1)\le r/2$ give
$w_j-s_2(n+j+1)\ge j/2-1>D-A$. The last digit inequality follows
from $r\ge2^{s_2(r-1)}\ge2s_2(r-1)$. Thus the order-$n$ Taylor
coefficient of $\Phi'$ has valuation at most $U=34D$, even before
subtracting $v(n!)$.

**Sublevel bound.** Partition $\mathbb Z_2$ into $2^{U+1}$ balls of
depth $U+1$. On any $n+1$ distinct points of a ball the order-$n$
divided difference of $\Phi'$ has valuation at most $U$. Expand at
the center. Lower terms vanish, the degree-$n$ term gives the
coefficient just estimated, and every higher term contributes a
multiple of $2^{U+1}$. Indeed all coefficients are integral and the
divided difference of the monomial of degree $j\ge n$ in centered
coordinates is the complete homogeneous symmetric polynomial of
degree $j-n$ in those coordinates, by the geometric sum recursion.

For $s=\lfloor b/2\rfloor>U$ let $a=\lceil(s-U)/n\rceil$.
In one such ball the set where $v(\Phi'(y))\ge s$ cannot occupy
$n+1$ distinct classes modulo $2^a$. Otherwise the divided difference
$\sum_i\Phi'(y_i)/\prod_{\ell\ne i}(y_i-y_\ell)$ would have valuation
at least $s-n(a-1)>U$. Its sublevel set therefore has Haar measure
at most $n2^{U+1-a}$ over the whole ring.

**Average the upper digits.** With $r=\lceil b/2\rceil$,
$\Phi(y+2^r z)\equiv\Phi(y)+2^r z\Phi'(y)\pmod M$ by integral
Taylor coefficients. Averaging uniformly over $z$ kills the
character unless $v(\Phi'(y))\ge s$. Hence, interpreting the exponent
using the residue of $\Phi$,

$$
 \left| M^{-1}\sum_{y\bmod M}\exp(2\pi i\Phi(y)/M)\right|
 \le n\,2^{U+1-a}.
$$

This is an asymptotic bound. It can exceed one or have $s\le U$
at small depths, where one uses the trivial bound.

## 5. Count the switches and close the argument

Write $\sigma$ for $+1$ on $1,\ldots,M/2$ and $-1$ on the other
half. Its normalized finite Fourier coefficients vanish at even
frequencies by antisymmetry. The sum of their absolute values is
$O(1+\log M)$, by bounding the geometric sums at frequency $t$
by $1/\min(t,M-t)$ after normalization. Change coordinates by
$y=F(x)$, a permutation. By section 4, for every nonempty subset of
the times $0,\ldots,L$,

$$
 \left|\mathbb E_x\prod_i\sigma(J^{d_i}x)\right|
 =\left|\mathbb E_y\prod_i\sigma(H(y+d_i))\right|
 \le (Cb)^{L+1} 16D\,2^{U+1-\lceil(s-U)/(16D)\rceil}=O(b^{-3}).
$$

Indeed $D=O(\log b)$ and $a$ is at least a positive
constant times $b/D$ for sufficiently large $b$. This dominates
$U+O((\log b)^2)$ uniformly in the subset. Expand the indicator

$$
 2^{-(L+1)}\left[
 \prod_{j=0}^L(1+\sigma(J^j x))+\prod_{j=0}^L(1-\sigma(J^j x))
 \right].
$$

Its constant term is $2^{-L}$ and the total absolute coefficient
mass is one. Thus $P_k(L)=2^{-L}+O(b^{-3})=O(b^{-2})$.
Section 2 gives

$$
 \Delta_k\le\lceil2\log_2(k+1)\rceil(\beta_k+2\beta_{k+1})
          +O((k+1)^{-2}).
$$

If $\sum_k \beta_k\log(k+1)<\infty$, then $\beta_k\to0$ and
$\sum_k\Delta_k<\infty$. Almost every address has summable successive
distances by integration, hence a limit on the complete circle.
Bounded convergence gives mean convergence, the contradiction in
section 1. A small adjustment also excludes $\sum_k\beta_k^p<\infty$ for
$0<p<1$. The log-weighted sum alone would
allow sparse large costs. Instead use the switch estimate with the smaller of $L$ and
$\max(1,\lceil 2\log_2(1/B)\rceil)$ for $B=\beta_k+2\beta_{k+1}>0$,
keeping $L$ at zero cost. All subset bounds still apply, giving
$\Delta_k=O_p(B^p+(k+1)^{-2})$ since $B\log(1/B)=O_p(B^p)$ near zero.
In fact this proves divergence with the weight
$\beta_k\log(e/\beta_k)$, zero by continuity at zero. For small
$B$ the cost $B\log(e/B)$ is at most the sum of the corresponding
costs of its summands.

## Controls and next test

An isometry alone cannot supply section 4. For $F(x)=x$,
$P_k(L)=1-L/2^k$ for $L\le 2^k$. Conversely the real deck square
alone can be made exact on **every** block by taking
$u_n=(U_n\bmod16)_2/16$. This gauge drops the signed real carry and
fails the chronological equation, since $16u_n=0$ on the circle while
the next residue is uniform over a complete block. The tests compare
the true projection, paired lifts, switch counts, moments and signed
costs against separate calculations. They check finite identities only.

The loss from following a path until a switch is logarithmic.
A next test is whether chronology prevents the errors from concentrating
on rare long runs in one half. Removing that loss would exclude
summable $\beta_k$. Another test is to quantify the cost when each
forced residue has several possible representatives. The exact meeting
used in section 2 is then missing. A new argument must price that ambiguity.
