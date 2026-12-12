# Arbitrary power savings up to a fixed distance from the clock cutoff

**RT4 · DISCLOSED / local proof with classical inputs.** Keep the notation of [RT1–RT3](TRUNCATION.md), in particular $\theta=\log_2 3$. For every fixed $\delta>0$ and $A\ge1$, uniformly for integers $q\ge N\ge1$ with $\theta q\le (2-\delta)N$, and $3\nmid\xi$,
$$
 \boxed{\displaystyle
 \sum_t\left|\mathbb E\left[
   e^{2\pi i \xi\beta_N/3^q}1_{\{S_N=t\}}
 \right]\right|
 \ll_{\delta,A} N^{-A}.}
 \tag{RT4}
$$
The dyadic rationals in this display are read by modular inversion. We actually bound the positive renewal majorant itself. In particular the same arbitrary power saving holds on conditioning on a single $t=2N+O(\sqrt N)$, by increasing $A$ and dividing by its probability. [RT3](TRUNCATION.md) refutes a uniform vanishing estimate for the full absolute sum at $\theta q=2N+O(1)$.

**Inputs and strategy.** We use [Tao, §7, Lemmas 7.2, 7.4, 7.6 and 7.7](https://doi.org/10.1017/fmp.2022.8) as in RT1, and the [Schlickewei $p$-adic Subspace Theorem in Evertse's formulation, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1). No priority claim. The constants are ineffective. A single unusually large triangle can consume most of a renewal path. We first show that rapid passage from one large triangle to another has a polynomial cost, using the geometry behind Tao's Lemma 7.10 at several scales simultaneously. Then a putative long path with only boundedly many such triangles produces an impossible small product at the places $\infty,2,3$. All probability statements concern the auxiliary iid law.

## 1. Trials and the exceptional event to exclude

Put $L=\lfloor q/2\rfloor$, $n=\lfloor N/2\rfloor$. Write $(J_a,H_a)$ for the successive renewals, starting with $(J_0,H_0)=(0,0)$. Thus $H_a=B_{J_a}$, where $B_j=S_{2j}$, and the renewal indices are precisely the pairs with total 3. By the conditional calculation of RT2 it suffices to show
$$
 \mathbb E\exp\left(-\eta\sum_{a\ge1:J_a\le n}
    1_W(J_a,H_a)\right)\ll_{\delta,A} N^{-A},
 \qquad \eta=\epsilon^3 .
$$
Use the trials in RT1 beginning at the first renewal. At a white point count one success and advance one increment. At a black point $(j,l)$ let $v$ be the top height of its triangle and $s=v-l$. Advance to the first renewal with height strictly above $v$, score one if this landing is white and zero otherwise, then advance one further increment. At a trial start beyond $L$ count an artificial success and advance one increment. These are stopping rules for the unconditioned walk. Each trial has conditional probability of success at least $c_0>0$ by RT1, crossing fact 1. Take
$$
 M=\lceil C_A\log N\rceil
$$
with $C_A$ large enough that $(1-c_0(1-e^{-\eta}))^M\le N^{-A}$. Here and below unmarked logs are natural and $N$ is sufficiently large. Thus the exponential moment of minus $\eta$ times the number of successes in $M$ trials is at most $N^{-A}$. If the point reached after these trials has first coordinate at most $n$, all successes count genuine distinct white renewals. It remains to bound the probability of reaching first coordinate $>n$ by then.

For this last event consider just the trials through the first one ending beyond $n$, including that trial. If the first renewal is already beyond $n$ its probability is exponentially small. We may impose the following regularity conditions at total exceptional probability $O_{\delta,A}(N^{-A})$.

* $S_{2n}\ge(2-\delta/4)N$.
* Every vertical increment among the first $5N$ renewals is at most $D_A\log N$, with $D_A$ sufficiently large.
* For any two indices in $[0,5N]$, their horizontal displacement differs from one quarter of the vertical displacement by at most $N^{2/3}$.

The first follows by the exponential moment of the geometric law. For the others use Tao's Lemma 7.6. The increments have exponential tails and mean $(4,16)$. Apply exponential Markov with parameter $\pm cN^{-1/3}$ to sums of the centered horizontal-minus-quarter-vertical increments and take a union bound. A trial starting at first coordinate at most $n$ has renewal index at most $n$. A black crossing from there uses at most $s+1$ increments before the additional advance, with $s\le\theta q\le 2N$ by the triangle bound of RT1. Hence the indicated index range suffices. Horizontal increments are positive and at most the vertical ones.

Call a trial **large** if it starts at a black point with $s\ge N^{4/5}$. Size here refers to the vertical distance still to cross at that point. We will prove that, with a further exceptional probability $O_A(N^{-A})$, only a bounded number of the trials under consideration are large.

## 2. A polynomial cost for fast transitions

Here is the needed local assertion. At any large trial start, condition on its entire past, including that point $(j,l)$. For absolute $c_1,c_2>0$, the conditional probability that another large trial starts within the next $\lfloor c_1\log N\rfloor$ trial positions, with all vertical increments through that second start bounded by $D_A\log N$ from the present start onward, is $O_A(N^{-c_2})$. We impose no conditioning on future regularity.

Let $(x,y)$ be the first landing strictly above the present triangle's top $v$. Tao's Lemma 7.7 gives
$$
 \sup_z\Pr(x=z)\ll s^{-1/2},\qquad
 |x-(j+s/4)|\le \sqrt{s}\log N
$$
where the second assertion holds outside an event of probability smaller than every inverse power of $N$. These statements are conditional on the starting point. We may require $y-v\le D_A\log N$ on the event in question.

Set $T=2^{\lfloor(\log_2 N)/5\rfloor}$. The possible $x$ in this window are inside the old top edge by a margin $\gg s$ on each side, since $1/4<\log 2/\log9$ as in RT1. In particular $T=o(s)$. A later trial start $(x',v+h)$ with $1\le h<T$ has $0\le x'-x\le h$.

### Local spacing

Fix integers $1\le r\le T$ and $4r\le R\le T$. Suppose such a later start is black, $h\le r$, and its triangle extends to height at least $v+R$. Write its data as $(u',v',D')$ in the notation of RT1. Then
$$
 |x-u'|\le 2r,\qquad
 v<v'-D'/\log 2\le v+r .
$$
Indeed if $u'\le x'-r$ then $(x'-r,v)$ lies in both triangles. Moving left by $r$ compensates for moving down by $h$ in the defining inequality, and the old top has the stated margin. Thus $x'-r<u'\le x'$. In particular $(u',v)$ belongs to the old triangle and is excluded from the new one. This gives the strict lower bound on the intercept. The upper bound follows because the new triangle contains $(x',v+h)$.

For fixed $r,R$ take **all** triangles with this intercept restriction and top at least $v+R$. At height $v+\lfloor R/2\rfloor$ each contains a horizontal lattice interval starting at its own $u'$ of length at least $cR$ for a fixed $c>0$ and large $R$. In fact the width before rounding is at least $(\lfloor R/2\rfloor-r)\log2/\log9$. These intervals are disjoint by Lemma 7.4. Hence the possible left endpoints form a $cR$-separated set, fixed before the landing is sampled. This gives a restriction on $x$ itself even if the trial at which it is used is selected after seeing the walk.

### Skipped scales

Take
$$
 a_{\min}=\lceil 2\log_2\log N\rceil,\quad a_{\max}=\log_2 T,\quad D=a_{\max}-a_{\min} .
$$
Record the heights relative to $v$ of trial starts beginning with the trial immediately after the present crossing. The first is at most $2D_A\log N<2^{a_{\min}}$. Stop the record when the height reaches at least $T$. A second large trial among the next $m_0$ positions forces this to happen within $m_0+1$ positions, since crossing that next triangle adds at least $N^{4/5}$. If the record ends by crossing the second large triangle itself, we need only its prescribed top height for the final jump. No bound on increments after the second large start is needed. Equivalently append the value $T$ at once when a new large trial starts below $T$.

On this event, among the $D$ levels $[2^a,2^{a+1})$, $a_{\min}\le a<a_{\max}$, at most $m_0$ are occupied. Consider any maximal run $a,\ldots,b$ of unoccupied levels. Some jump crosses from $h<2^a$ to at least $2^{b+1}$. A white or artificial trial advances by at most $D_A\log N$. Thus this is a black crossing whose triangle has top height at least $v+2^b$, since the overshoot and the additional advance together cost at most $2D_A\log N$ for an ordinary jump. The same conclusion holds for the appended terminal value by largeness. If $b-a\ge2$, local spacing with $r=2^a,R=2^b$ puts $x$ within $2r$ of a fixed $cR$-separated set.

To count all constraints simultaneously fix the set of occupied levels. Write the skipped runs in ascending order as $[a_i,b_i]$, $1\le i\le u$. Inside the original landing window of length $W_0=2\sqrt{s}\log N+2\ge T$, the number of possible integer $x$ is at most
$$
 C^{u+1} W_0 \prod_{i=1}^u 2^{a_i-b_i}
$$
with an absolute $C$. To see this, impose the restrictions from largest scale to smallest. In an interval of length $w\ge 2^{b_i}$ the $i$th restriction leaves a cover by at most $Cw/2^{b_i}$ intervals of length $4\cdot 2^{a_i}$, by spacing. For the next smaller restriction this length still exceeds the required spacing scale. Multiply the counts and use the length of the final intervals to count integers. Ignoring runs of one or two levels costs at most a further factor 2 per run in the displayed upper bound. If all levels are occupied the empty product gives the trivial bound.

Choose a sufficiently small fixed $\kappa>0$ and $m_0=\lfloor\kappa D\rfloor$. There are at most $2^{H_2(\kappa)D}$ occupancy profiles by the binomial bound, with $H_2$ binary entropy. For each profile, $u\le m_0+1$ and $\sum_i(b_i-a_i)\ge D-m_0-u$. Since $H_2(\kappa)\to0$, the total number of possible $x$ is $O(W_0 2^{-D/2})$ for small enough $\kappa$. Multiply by the maximal atom bound to obtain $O((\log N)2^{-D/2})=O(N^{-c_2})$ for an absolute $c_2>0$. As $D\sim(\log_2 N)/5$, this proves the local assertion for some $c_1>0$.

### Bounded number of large starts

List the large trial positions in order among the at most $M$ considered trials. At most $M/\lfloor c_1\log N\rfloor=O_A(1)$ consecutive gaps exceed $\lfloor c_1\log N\rfloor$. If there are $k$ short gaps, specify $k$ ordered pairs of trial positions for them, at most $M^{2k}$ choices. Each pair ends no later than the next pair starts. For any such fixed specification the probability that all pairs begin and end at large starts with the required local increment bounds is at most $(C'_A N^{-c_2})^k$. Condition at the last specified start and iterate backwards, since all earlier pair events are known by then. We may use the infinite sequence of trials and drop the terminal restrictions here. Take a fixed $k$ with $kc_2>A+1$ and sum over specifications. This proves the asserted bounded count outside $O_A(N^{-A})$, including on the regularity event in §1.

## 3. Arithmetic exclusion of the remaining event

Suppose such regular walks with a bounded number of large starts can pass beyond $n$ within $M$ trials for arbitrarily large $N$. Take a subsequence with a fixed number of large starts and with each corresponding $s/N$ convergent. The sum of the vertical distances of all other trials is $O_A(N^{4/5}\log N)=o(N)$ before accounting for the overshoots and single steps, which together contribute only $O_A((\log N)^2)$. Discard from the list of large starts those with $s/N\to0$. Their total vertical distance is also $o(N)$ because the list has bounded length.

Relabel the remaining starts $(j_i,l_i)$, $1\le i\le d$, with tops $v_i$ and $s_i=v_i-l_i$. Thus $s_i/N$ has a positive limit for each $i$. The height when we pass beyond $n$ is at least $S_{2n}\ge (2-\delta/4)N$, so $d\ge1$. The first renewal height is $O_A(\log N)$. The bounds above, and the horizontal displacement estimate in §1, give
$$
 l_1=o(N),\quad v_d\ge(2-\delta/4)N-o(N),\quad
 0<l_{i+1}-v_i=o(N),\quad j_{i+1}-j_i=s_i/4+o(N).
$$
All heights under consideration are $O(N)$. Each of the boundedly many retained distances is at most $\theta q$, and everything else costs $o(N)$. If $d=1$ the bound $s_1\le\theta q$ is already a contradiction. Hence $d\ge2$.

### Exact phase representatives

Let $Q_i=3^{q-2j_i+2}$ and take $A_i$ to be the centered integer representative of $\xi 2^{1-v_i}$ modulo $Q_i$. Then
$$
 3\nmid A_i,\qquad A_i\text{ is odd},\qquad
 |A_i|\le\epsilon Q_i\,2^{-s_i}.
$$
Indeed at the fixed horizontal coordinate $j_i$ all points from $l_i$ through $v_i$ are black, so the successive doublings from the top down give exact centered numerators, with no wrap since $2\epsilon<1/2$. If $A_i$ were even, $A_i/2$ would be the centered numerator one step above the top, again black. This is excluded by the top of the triangle and separation by more than one lattice step in Tao's Lemma 7.4, taking $\epsilon$ small. Primitivity of $\xi$ excludes divisibility by 3.

Since $Q_{i+1}\mid Q_i$, we have
$$
 2^{v_{i+1}-v_i} A_{i+1}=A_i+k_i Q_{i+1},\qquad k_i\in\mathbb Z .
$$
Every $k_i$ is odd by reduction modulo 2. Moreover
$$
 |k_i|\le\epsilon\left(2^{l_{i+1}-v_i}
             +2^{2\theta(j_{i+1}-j_i)-s_i}\right)=2^{o(N)}
$$
in the sense of a subexponential upper bound, since $1-\theta/2>0$. These are exact congruences between the retained points even when there were arbitrarily many intervening renewals.

### The product at three places

Form the $d$ integers
$$
 X_0=A_1,\qquad X_i=k_i Q_{i+1}2^{v_i-v_1}\quad(1\le i<d).
$$
They are all nonzero, and telescoping gives $\sum_{i=0}^{d-1}X_i=2^{v_d-v_1} A_d$. At $\infty$ and 3 take the coordinate forms. At 2 replace the zeroth form by the sum of all coordinates. These are fixed rational systems of determinant one. With $|p|_p=p^{-1}$, their product at the vector $X$ satisfies
$$
 \begin{aligned}
 \prod_{w\in\{\infty,2,3\}}\prod_i |L_{i,w}(X)|_w
 &\le |A_1|\,2^{-(v_d-v_1)}\prod_{i=1}^{d-1}|k_i| \\
 &\le 2^{\theta q-s_1-(v_d-v_1)+o(N)}
 \le 2^{-\delta N/2}
 \end{aligned}
$$
for large $N$. The powers of 3 and 2 in $X_i$ for $i\ge1$ cancel against their respective finite places. Also $\|X\|_\infty\le 2^{C N}$ for a fixed $C$. Dividing out a common positive integer divisor $g$ multiplies the product by $(g|g|_2|g|_3)^{-d}\le1$. The primitive vector therefore satisfies the inequality of the cited Subspace Theorem with $d$ variables, $d$ forms per place and exponent $\delta/(2C)>0$. The vectors lie in a finite union of proper rational linear subspaces.

This is impossible. For $1\le i<d$,
$$
 \log_2|X_i|-\log_2|X_{i-1}|
 \ \ge\ (1-\theta/2)s_i+o(N).
$$
For $i=1$ use the upper bound on $|A_1|$ and $Q_1/Q_2=3^{2(j_2-j_1)}$. For $i>1$ use $v_i-v_{i-1}=s_i+o(N)$, $Q_i/Q_{i+1}=3^{2(j_{i+1}-j_i)}$ and $1\le |k_i|\le 2^{o(N)}$. Each successive ratio thus tends to infinity. In any fixed nonzero linear relation the last coordinate having nonzero coefficient dominates all earlier ones along the subsequence. No fixed proper subspace can contain infinitely many of the vectors.

This contradiction excludes the remaining event for all sufficiently large $N$. Together with §§1–2 it proves RT4.

## Boundaries and discriminating tests

* A single landing constrained to one short interval can have probability of order at most $s^{-1/2}$ per lattice site by Lemma 7.7. Merely taking a union over possible post-crossing times would lose the spacing gained at smaller scales. The dyadic count constrains the **same** first landing at every skipped run. The conditional iteration between large trials samples a fresh landing each time.
* The Subspace Theorem is applied only after bounding the dimension independently of $N$ and discarding the finitely many distances with zero limiting proportion. An estimate for a dimension growing like $\log N$ would require another justification. Removing the 2-adic sum form from the product would lose the saving $2^{-(v_d-v_1)}$.
* The fixed positive margin $\delta$ pays for the sublinear errors in the product. RT3 shows the failure at the central transition. The next quantitative tests are a shrinking margin and effective thresholds. No pointwise integer descent or count follows from Fourier decay alone.
