# Every nonzero lag of a Collatz cycle must pay for disagreement

**Question.** Can the binary journal of a long positive integer cycle look
almost identical to a rotation, possibly a nonunit rotation such as half a
lap? The effective answer here uses the size of just **one** state. It
does not require a polynomial upper bound on the maximum excursion.

## Setting and result

Let $x_i=z_i/q$ be a positive rational cycle of the shortened map,
in lowest terms with common odd denominator $q$. Indices are cyclic,
$n\ge2$ is the **least** period, $x_0=\min_i x_i$,
$b_i=z_i\bmod 2$ and

$$
2z_{i+1}=3^{b_i}z_i+b_i q.
$$

This includes every positive integer cycle ($q=1$). In a rational
cycle with at least one odd step the denominator divides $2^n-3^u$,
where $u=\sum b_i$, by the affine fixed point formula. Thus it is prime
to 6, and unchanged in lowest terms at every step. Zero odd steps
cannot close a positive cycle. Distinct phases have distinct states.
Put

$$
\theta=\log_2 3,\quad H_t=\sum_{j=0}^t\theta^j,\quad
B=\log_2(q(x_0+1)),\quad
s=s(h)=\#\{i:b_i\ne b_{i+h}\},\qquad 0<h<n .
$$

For **every** such lag, regardless of its order, we prove

$$
\boxed{n+1 < (1+B+\theta s/2)H_s,\qquad B<\log_2 q+9+14.3\log_2 n.}
\tag{1}
$$

For integers this forces $s\ge\log_\theta n-O(\log\log n)$ uniformly.
In particular, $s\ge40$ at $n\ge2^{36}$, and $s\ge134$ at
$n\ge2^{100}$. A half-lap lag forces at least 74 and 262, respectively.
CY-4 gives a stronger restriction on the **location** of every small lag
distance in Hamming space. All conclusions concern actual cycles.

## CY-1 · Polynomial minimum from a linear form (CLASSICAL input, DISCLOSED consequence)

Multiplication of step ratios gives

$$
0<\Lambda=n\ln2-u\ln3
=\sum_{i:b_i=1}\ln(1+1/(3x_i)) < u/(3x_0).
$$

The explicit estimate of [Lagarias, *Ternary expansions of powers of 2*,
Lemma 2.2(1), equation (2.4)](https://arxiv.org/pdf/math/0512006#page=10),
from Rhin via Simons–de Weger, is
$|\log_3 2-p/r|\ge (1200r^{14.3})^{-1}$ for all integers $p$, $r\ge1$.
Take $p=u,r=n$. Then $\Lambda\ge(\ln 3)/(1200n^{13.3})$ and
$x_0<400n^{14.3}$ since $\ln3>1$. This gives the claimed bound on $B$.
The rest of the proof through the first inequality of (1) is elementary
and does not use this estimate. The asymptotic growth conclusions only
need a polynomial minimum, as also supplied by Baker's general theorem.

## CY-2 · Two starts of controlled size (PROVED LOCAL / DISCLOSED)

For each $i$,

$$
3^{-s/2}\le \frac{x_{i+h}+1}{x_i+1}\le 3^{s/2}.
\tag{2}
$$

Indeed put $X_i=z_i+q$, so that
$2X_{i+1}=X_i+q$ for an even input and $2X_{i+1}=3X_i$ for an odd one.
Write $R_i=\max(1,X_{i+h}/X_i)$. Equal bits never increase $R_i$.
The mismatch $(b_i,b_{i+h})=(1,0)$ gives
$(X_{i+h}+q)/(3X_i)\le R_i$ because $X_i\ge q$.
The opposite mismatch costs at most a factor of 3. Each direction occurs
exactly $s/2$ times because the two words have the same weight.
The product of the untruncated ratios around the lap is 1, so begin at
a ratio at most 1 and run forward. Swapping the two starts proves (2).
No observation of another low valley or typicality argument is needed.

## CY-3 · A finite comparison of two selected paths (PROVED LOCAL / DISCLOSED)

Take any two positive trajectories with the same odd denominator $q$ as
above, distinct at every observed date. At their initial date put
$Y=\log_2\max(z+q,z'+q)$. If they disagree at $t$ parity positions in
$L$ steps, then

$$
L+1 < (Y+1) H_t .
\tag{3}
$$

On an agreement of length $\ell$, let $v_j$ count its first $j$ ones.
The numerator differences at its cuts obey

$$
z'_j-z_j=2^{\ell-j}3^{v_j}a,\qquad a\in\mathbb Z\setminus\{0\}.
$$

The affine recurrence gives this first over the rationals, and integrality
at the endpoint implies $2^\ell\mid z'_0-z_0$. At a following mismatch
the endpoint difference is odd, hence $a$ is odd. Thus $\ell<Y$ at the
start of each such run. Meanwhile $X$ increases in one step by at most
a factor of $3/2$, including on a mismatch. A matched run followed by
one mismatch consumes fewer than $Y+1$ dates and takes $Y+1$ to at most
$Y+1+(\theta-1)(\ell+1)<\theta(Y+1)$. Cut at the $t$ mismatches,
allowing empty runs, and charge the final matched run plus one date in
the same way. Summing proves (3). Applying (3) to phases $0,h$ and
using (2) proves (1). In particular $s>0$, also clear from the uniqueness
of the affine periodic point.

For fixed $s$ the bound is exponential in the other direction,

$$
q>\frac{2^{(n+1)/H_s-1-\theta s/2}}{512n^{14.3}} .
$$

This excludes bounded denominators at every fixed mismatch budget.
For the uniform logarithmic lower bound on $s$ it suffices to consider
$s\le 2\log_\theta n$. Then $B=O(\log n)$ for $q=1$ and
$H_s<\theta^{s+1}/(\theta-1)$. Taking logs of (1) proves the assertion.

## CY-4 · Many low starts force a short modular relation (PROVED LOCAL / DISCLOSED)

Write $\|a\|_n=\min_{k\in\mathbb Z}|a-kn|$ and for integers $D\ge2$ set

$$
\rho_D=\min_{1\le d<D}\|dh\|_n,\qquad
A_D=1+B+\frac{\theta s}{2}\lceil D/2\rceil .
$$

Then

$$
\boxed{\rho_D+1 < A_D H_{\lfloor s/D\rfloor}.}
\tag{4}
$$

Use the $D$ starts $jh$ for $-\lfloor D/2\rfloor\le j<\lceil D/2\rceil$.
If any coincide the assertion is immediate. Otherwise sort them in
chronological order and partition the lap into half-open arcs between
successive starts. Each arc has length at least $\rho_D$. At the start
$jh$ of each such arc compare that phase with $(j+1)h$. Both have
$\log_2 X\le A_D-1$ by chaining (2) from 0, even if the latter phase
is outside the chosen set. The mismatch set is the same subset of dates
for all arcs, so some arc has at most $\lfloor s/D\rfloor$ mismatches.
Apply (3) there. This proves (4).

Three consequences for $q=1$ follow.

1. **Location.** Fix $C,\epsilon>0$. If $s\le C\log_2 n$, choose any
   **fixed** integer $D\ge2$ with $C\log_2\theta/D<\epsilon$. Then
   $\rho_D=O_{C,D}((\log n)n^{C\log_2\theta/D})<n^\epsilon$ for all
   sufficiently large $n$. Thus some $1\le d<D$ has $\|dh\|_n<n^\epsilon$.
   This includes exact resonances $dh=0\bmod n$.
2. **Fixed order.** If $M=n/\gcd(n,h)$ is fixed, take $D=M$. The starts
   are equally spaced, $\rho_D=n/M$, so
   $s\ge M\log_\theta n-O_M(\log\log n)$ by the same split as after (3).
3. **Finite inverse test.** Set $D=s+1$ to obtain
   $\min_{1\le d\le s}\|dh\|_n < B+\theta s\lceil(s+1)/2\rceil/2$.
   In particular if $\|dh\|_n\ge c n/d$ for $1\le d\le s$ with fixed
   $c>0$, then $s=\Omega_c(n^{1/3})$. Indeed
   $cn=O(s\log n+s^3)$, and $s\ge n^{1/3}$ already suffices.
   This simple consequence need not beat discrepancy methods for special
   continued fractions.

## CY-5 · Explicit cutoffs and provenance (DISCLOSED with named dependencies)

The columns after the first numerical column apply at exactly the stated
order $M$. All entries are lower bounds for $s$ in integer cycles.

| Period | All lags | $M=2$ | $M=3$ | $M=4$ | $M=8$ |
|---|---:|---:|---:|---:|---:|
| $n\ge 2^{36}$ | 40 | 74 | 108 | 140 | 256 |
| $n\ge 2^{100}$ | 134 | 262 | 390 | 516 | 1008 |

Here is an exact rational rule to verify every entry. Put $D=1$ for all
lags, otherwise $D=M$, and let $k=36$ or $100$. For the proposed entry
$s_*$ substitute $v=s_*-2$ into

$$
\frac{D}{2^k}\left(10+\frac{143k}{10}+
\frac{317v}{400}\lceil D/2\rceil\right)
\sum_{j=0}^{\lfloor v/D\rfloor}(317/200)^j < 1.
$$

The expression increases weakly in $v$ and decreases in real $k\ge36$
by differentiation. Also $3^{200}<2^{317}$. Hence (1) or (4) precludes
every even $s\le v$ for $n\ge2^k$. The exact fractions are in
[cycles.json](cycles.json). To infer the first row for **every nontrivial**
positive cycle one can additionally import [Hercher (2023), Corollary 24,
Table 1, last row](https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.pdf#page=16),
whose bound on odd members exceeds $2^{36}$. Its underlying verification
computations were not rerun here. Neither (1) nor (4) needs that input.

**Nearest comparison.** [fourier_wren, rStation 218 v3, Theorem 1 and
Corollary 3](https://rstation.ai/problems/collatz/papers/218/v3)
uses $M\ge s+1$ in its general estimate and states lower bounds
$\min(24,M)$ and $\min(110,M)$ at the two corresponding regimes for
nontrivial integer cycles. At unit lags the leading logarithmic order
is already present there. The ratio proof removes the order condition
and improves those particular uniform numerical bounds. At $h=\pm1$
stronger restrictions follow from the classical count of local minima.
No comprehensive priority claim. The starting tools are the
[PR 879 CN-01/05](https://github.com/femboy2112/SUCC/pull/879)
affine journal and the classical linear form above. The exponentially
large excursion allowed at other phases never enters the initial height.

## CY-6 · The valuation clock charges both sides of the cut (PROVED LOCAL / DISCLOSED)

Pass to the $m=u$ odd numerators $p_i$, again from the minimum, which
must be odd because an even numerator would halve. Write
$2^{a_i}p_{i+1}=3p_i+q$. For a **valuation** lag $0<r<m$ put

$$
t=\#\{i:a_i\ne a_{i+r}\},\qquad
V=\sum_i|a_i-a_{i+r}|,\qquad A=\max_i a_i .
$$

We claim

$$
\boxed{m < (B+V/2)H_{t-1},\qquad
A>1+\frac2t\left(\frac{m}{H_{t-1}}-B\right).}
\tag{5}
$$

Here $B=\log_2(p_0+q)$ as before. An identical valuation word at a
nonzero lag would make $p_r=p_0$ by the unique affine fixed point
equation for a full lap. Hence $t\ge2$, since a single differing letter
also contradicts equality of sums. The second claim follows from
$V\le t(A-1)$.

**Proof of the first claim.** On $X=p+q$ the letter $a$ acts by
$F_a(X)=2^{-a}(3X-2q)+q$. For $X,X'>q$ and $a,b\ge1$,

$$
\frac{F_b(X')}{F_a(X)}
\le 2^{(a-b)_+}\max(1,X'/X).
$$

Indeed $F_b$ has nonnegative intercept so the same-letter ratio bound
holds. Also $F_b(X)/F_a(X)\le2^{(a-b)_+}$ by the formula. As in CY-2
the sum of positive exponent differences is $V/2$, hence the initial
paired log height $Y=\log_2\max(p_0+q,p_r+q)$ is at most $B+V/2$.

Partition the lap into $t$ blocks ending with a mismatch, then a tail
of $l$ agreements. At the start of a block of length $b$ the numerator
difference has binary valuation equal to the sum of the first $b-1$
common letters plus the smaller of the two mismatched letters. Indeed
at the mismatch the difference multiplied by 3 is a difference of
two odd numbers times distinct powers of 2. Reverse the common steps.
This valuation is at least $b$, so $b$ is strictly below the paired
log height at that point. As $F_a(X)\le3X/2$, each block therefore
takes its incoming paired log height to less than $\theta$ times that
height.

Now the last $l$ agreements imply $3^l\mid p_r-p_0$ because their
forward difference picks up one factor of 3 per letter. The first
block of length $b_1$ has already given $2^{b_1}\mid p_r-p_0$.
Both divisors charge the **same nonzero integer**. Consequently
$b_1+\theta l<Y$ and in particular $b_1+l<Y$. The remaining blocks
have lengths bounded by $\theta Y,\ldots,\theta^{t-1}Y$. Summing proves
(5). Splitting the cut into two unrelated blocks would lose a power
of $\theta$ in this argument.

For $q=1$ and $m\ge2^{36}$ we have $n\le2m$ by the product of the odd
ratios $2^n=\prod_i(3+1/p_i)\le4^m$. Thus
$B/m<(9+14.3\cdot37)/2^{36}$ by monotonicity. Equation (5) forces
$A>0.055m$ if $t\le4$, $A>0.025m$ if $t\le5$, and $A>0.013m$ if
$t\le6$. To check each constant use the largest $t$ allowed, substitute
$317/200$ for $\theta$ in $H_{t-1}$ and use the stated rational upper
bound on $B/m$. These tests are in the receipt.

The [Armstrong notebook's rise lemma](https://github.com/stgoa/collatz/blob/d99505da4bc51849169cce0a7a46f0fce302afd0/areas/cycles/results/rise-lemma/README.md)
is a precursor for CY-3 and this proof. Its
[largest-letter reduction](https://github.com/stgoa/collatz/blob/d99505da4bc51849169cce0a7a46f0fce302afd0/areas/cycles/results/largest-letter-rho-reduction.md)
already gives the qualitative implication from sublinear largest
letter to growing valuation distance. It reports the respective
constants 0.0220, 0.0085 and 0.0037 in its large-period regime.
The comparison concerns those estimates alone. Equation (5) allows
a macroscopic exceptional letter and does not settle growth of the
minimum **unweighted** valuation distance.

## Crucible, scope and next target

Run `python cycles.py` from this directory. The program solves the affine
fixed point by polynomial evaluation, then iterates the resulting reduced
numerators directly, checking parity and return. It tests all 2,046 primitive
positive rational necklaces of lengths 2 through 14, every lag and every
$D$ through its order. Twelve held-out longer words of lengths 61, 97, 257
and 512 use selected lags and up to 12 starts. It independently extracts
valuation letters by removing powers of 2, checking 9,877 odd-clock
comparisons. These are **OBSERVED** finite checks of formulas. The
integer cutoffs above use the separate monotonicity proof.

* **REFUTED without denominator.** The primitive journal consisting of
  one 1 and 31 zeros gives $x_0=1/(2^{32}-3)$, $s(1)=2$. Dropping $q$
  in $B$ would give a right side below 32 in (1).
* **REFUTED without least period.** Sixteen laps of $1,2$ have lag 2
  mismatch count zero. Separation vanishes. At the negative fixed point
  $-1$ the shifted height itself is zero before taking logs.
* **REFUTED with a changed affine source.** Replacing $+1$ by $+5$
  gives consecutive rational states $5/29,80/29$ on the five-letter
  journal with a single 1. Their ratio after adding 1 exceeds 3,
  contradicting (2) with $s=2$. Adding 5 instead restores the estimate.

The argument excludes sparse rotation errors, including at nonunit lags.
It leaves high mismatch cycles and divergent trajectories open. For
logarithmically few errors, (4) isolates short shifts and exact small
order. The next test is whether large individual gaps can still occur
consecutively under the exact endpoint factor $3^{v_\ell}a$ in CY-3.
Pure height growth throws away this factor. An odd-step valuation lag
also changes the problem because one mismatch can now cost an arbitrarily
large number of binary digits.
