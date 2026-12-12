# What the variance rail can see about one integer

**D1–D4 · DISCLOSED / PROVED LOCAL.** Here we hold the arithmetic readings of **one chosen seed** fixed to increasing precision. There is no sampling law. Read [GREEN G1](GREEN.md) for the pinned capacity and [EDGE E1–2](EDGE.md) for the two incidence operators. The proofs below include the necessary steps. This is an extension of [#879 CN-03/04](https://github.com/femboy2112/SUCC/pull/879) and [#880 RCX-04/05](https://github.com/femboy2112/SUCC/pull/880). We claim no literature priority.

Take $a>1$, $x\ge1$ an integer, $y_j=T^j x$ and
$$
 A_j(x)=3^{\sum_{i<j}(y_i\bmod2)}2^{-j},\qquad
 S_k(x)=\sum_{j<k}A_j(x)^a,\qquad S(x)=\lim_k S_k(x).
$$
$A_0=1$. Continue iterating the shortened map past 1 and 2 in this definition. For a basin vertex $n>2$, the Green value is
$G_a(n)=\sum_{j<\tau_n}(T^j n/n)^a$ with first pin hit $\tau_n$.
Elsewhere above 2 it is infinite. For $n>2$ write $\sigma_n$ for the probability spectral measure at the normalized vertex of the actual infinite pinned operator $H$.

The notation $n\rightsquigarrow x$ means $n\to+\infty$ in ordinary size and $n\to x$ in **both** $\mathbb Z_2$ and $\mathbb Z_3$. We may even require all $n$ to hit the pins. Two different experiments then give

$$
 \boxed{\operatorname{Cluster}_{n\rightsquigarrow x,\ n\ \mathrm{hits}}G_a(n)
      =[S(x),+\infty],\quad
 \lim_{s\downarrow0}\lim_{n\rightsquigarrow x}
     \langle e_n,(H+sI)^{-1}e_n\rangle=S(x).} \tag{D}
$$

Use the extended half-line. If $S(x)=+\infty$, the interval is the singleton $\{+\infty\}$. In fact the spectral measures have one weak limit $\sigma_x^\infty$. It has a **zero atom precisely for an escaping seed**. For a hypothetical nontrivial positive cycle the original measure at its vertices has an atom while the limiting measure has none. These claims distinguish three logical cases. They exclude neither exceptional case by themselves.

## D1. Terminating lifts and the complete interval

First prescribe any length-$m$ binary journal $w$ and any input class modulo $3^r$, $r\ge0$. Let $u$ be any positive representative with both marks, found by the parity bijection and CRT. If $w$ has $h$ ones, all other representatives with the same marks are
$$
 n=u+2^m3^r t,\qquad T^m n=T^m u+3^{h+r}t .
$$
Set $V_j=(4^j-1)/3$. As $v_3(V_j-V_i)=v_3(j-i)$ for $j>i$ by cubing $4^d$ or LTE, these values visit every class modulo $3^{h+r}$ periodically. Choose arbitrarily large $j$ in the indicated terminal class and solve for $t$. These lifts hit $V_j$, then a power of two, then the pins. For fixed $m$ and large $j$ none of the first $m$ labels can be a pin because $T^i n\ge n2^{-i}$. The limit of their Green values is
$$
 \sum_{i<m} A_i(w)^a+A_m(w)^a C_a,\qquad
 C_a=1+3^a/(2^a-1).
$$
Indeed the slopes give the limits of $T^i n/n$, and the halving tail from $V_j$ gives $C_a$ by geometric summation. We have retained the state term of the affine convolution.

For these fixed marks the **exact cluster interval** as $n\to\infty$ through terminating lifts is
$$
 \left[\ \sum_{i<m}A_i^a+A_m^a c_a,\ \infty\right],
 \qquad c_a=(1-2^{-a})^{-1}. \tag{6}
$$
For the lower bound append arbitrarily many further observations. A forward ratio is never less than $1/2$, so even the cheapest tail pays $c_a$ in the limit. For attainability put $q_0=2^{-a}$, $q_1=(3/2)^a$. Given a finite normalized target $v\ge c_a$, repeatedly choose
$$
 b=1\ \text{if }v\ge1+q_1 c_a,\quad b=0\ \text{otherwise},
 \qquad v\leftarrow (v-1)/q_b .
$$
All residuals stay in $[c_a,\max(v_{\rm initial},q_1 c_a/q_0)]$. At every depth the initial target equals the partial sum of products of the $q_b$ plus the last product times the residual. Thus those partial sums are bounded, their individual terms tend to zero, and the residual contribution vanishes. Replace each residual by $C_a$ and use the terminating lifts just constructed on the extended word. A diagonal choice with error below $1/k$ at extension depth $k$ realizes the desired point of (6). Unbounded targets realize infinity. No infinite choice of $t$ is treated as an actual integer.

Now take the first $m$ bits of $x$ and $r=m$. The left endpoints in (6) tend to $S(x)$ since $A_m^a\to0$ when the series converges. They are nondecreasing by the minimal-tail recursion. Choose increasing terminating lifts approximating a desired value at successively finer marks. This proves the first half of (D).

**Consequence for Lyapunov searches.** Even within one fixed CRT cylinder the normalized cost $F(n)/n^a$ of any nonnegative supersolution $F(n)\ge n^a+F(Tn)$ off the pins is unbounded, by telescoping along these terminating lifts. This excludes bounded normalized predictors using any fixed binary and ternary aperture. More strongly, even as the aperture grows along any fixed diagonal with $S(x)<\infty$, the same limiting coordinates allow *every* excess above the lower endpoint. A regulator or a genuine size constraint is essential.

## D2. The local limit on a fixed arithmetic diagonal

In normalized coordinates $C f(n)=(Tn/n)^{a/2} f(Tn)$ with pin values zero, $B=I-C$, $H=B^*B$. These are bounded, with $\|H\|\le(1+\sqrt{2^{-a}+3^a})^2$. Each fixed diagonal moment at $n\rightsquigarrow x$ converges. Expand the corresponding bounded-length walks. Any given route consists of forward or inverse affine steps. Parity, divisibility and equality of its labels to the starting label eventually stabilize: legality uses only fixed powers of 2 and 3, and affine equality is either identical or holds for at most one $n$. Every intermediate label tends to positive infinity on a legal route, and weight ratios converge to powers of slopes. Fixed pin tests thus disappear. The finitely many terms converge, giving the claimed weak limit by uniform polynomial approximation on the common compact spectral interval. In particular the regulated diagonal has limit
$$
 R_s(x)=\int(t+s)^{-1}\,d\sigma_x^\infty(t)\quad(s>0).
$$

Here is the essential integer constraint. For a *positive ordinary integer* $y$, set
$$
 W(y)=\sum_{i\ge0}\ \sum_{w:\ |w|=i,\ w\ {\rm ends\ at}\ y} A_i(w)^a ,
$$
where a word ends at $y$ if some positive integer of that parity prefix maps there in $i$ steps. At fixed $i$ the necessary output coset modulo $3^{h(w)}$ is sufficient. Indeed the affine integer cylinder gives an integral predecessor, and reversing legal steps $v\mapsto2v$ or $(2v-1)/3$ preserves positivity whenever integral. The unique predecessor $z$ for this word satisfies $A_i(w)\le y/z$. When $y$ is nonperiodic, each predecessor label occurs at most once over all lengths. For periodic $y$, subsequent occurrences append full laps with slope $\gamma<1$, since a positive lap has a strictly positive offset. In fact $\gamma\le(1+1/(3y))^{-1}$ by the first odd input of the lap, at most $y$. Hence
$$
 W(y)\le\zeta(a)y^a
 \begin{cases}
 1& y\text{ nonperiodic},\\
 3y+1& y\text{ periodic}.
 \end{cases} \tag{7}
$$
For the periodic line sum the geometric series and use $a>1$. For large $n\rightsquigarrow x$ and fixed $i,j$, the limiting squared norm of $C^i e_{T^j n}$ is precisely the depth-$i$ term of $W(y_j)$. The congruence for each reverse word stabilizes to the one for the integer $y_j$. This use of the actual positive integer at **every** fixed cut differs from an assumption about ternary Haar measure.

## D3. Resolvent bounds at a specified source

For every $s>0,\ k\ge1$,
$$
 \boxed{\frac{S_k(x)}{1+s\sum_{j<k}W(y_j)}
 \le R_s(x)
 \le \left(\sqrt{S_k(x)}+s^{-1/2}A_k(x)^{a/2}\right)^2.} \tag{8}
$$
For the upper bound put $\eta=\sum_{j<k}(C^*)^j e_n$. For fixed $k$ and sufficiently large $n$ there is no collision or pin in this path, since every positive-length affine word has slope different from one. Thus $\|\eta\|^2\to S_k(x)$. Use $e_n=B^*\eta+(C^*)^k e_n$ and the norm bounds of $(H+s)^{-1/2}B^*$ and $(H+s)^{-1/2}$ by 1 and $s^{-1/2}$ respectively.

For the lower bound use $f_d=\sum_{i<d}C^i\eta$ with $d\ge k$ fixed through the limit in $n$. Then $\langle e_n,f_d\rangle=\|\eta\|^2$ since the forward labels are distinct, and $Bf_d=\eta-C^d\eta$. For each $j$ the vectors $C^i e_{T^j n}$ at different $i<d$ have disjoint supports for all large $n$ (an overlap would make $T^j n$ periodic with bounded period). By Cauchy–Schwarz over $j$ and (7),
$$
 \limsup_{n\rightsquigarrow x}\|f_d\|^2
 \le S_k(x)\sum_{j<k}W(y_j).
$$
Likewise $\lim_{d\to\infty}\limsup_{n\rightsquigarrow x}\|C^d\eta\|=0$ by the vanishing depth terms of (7). Test the inverse quadratic form with $|\langle e_n,f_d\rangle|^2/(\|Bf_d\|^2+s\|f_d\|^2)$, first take $n$ to infinity, then $d$ to infinity. This gives (8). The lower bound gives $\lim_{s\downarrow0}R_s\ge S_k$ for each $k$. When $S$ is finite the upper bound gives $R_s\le S$ by sending $k$ to infinity at fixed $s$. This proves (D).

## D4. A zero atom for escape and a computable finite-horizon alternative

The following deliberately elementary estimate suffices. On any simple positive trajectory segment including its endpoint, at most $3\cdot 2^k (99/100)^k$ labels are at most $2^k$, for $k\ge1$, **plus at most $k$ terminal labels** if one cannot extend the segment injectively. Indeed, among the $2^k$ possible starts up to $2^k$, each parity word of length $k$ occurs once. Words with more than $3k/5$ ones number at most
$(5/2)^k(3/2)^{-3k/5}$ by evaluating the binomial generating polynomial at $3/2$. For the other starts the $k$-step images are distinct integers at most $3^{3k/5}+(3/2)^k$, using the all-odd upper bound on the additive offset. Each of the three bases is below $2(99/100)$, checked by fifth powers. This is an elementary orbit-sparsity estimate, not a claim to improve [stronger interval results](https://rstation.ai/problems/collatz/papers/28).

Consequently $\sum_j1/y_j\le 605$ on every such segment. Charge label 1 once, then use the dyadic shells $(2^{k-1},2^k]$ and sum $6(99/100)^k+2k/2^k$ over $k\ge1$. For every prefix whose input labels are distinct,
$$
 y_j=x A_j\prod_{i<j,\ b_i=1}(1+1/(3y_i))\le x A_j\,e^{605/3}.
$$
For example, $S_k<(x e^{605/3})^{-a}\sum_{i=1}^k i^a$ forces a repeat among the first $k$ inputs. The constant is deliberately crude. This finite criterion certifies eventual periodicity, not a particular cycle.

If $x$ escapes, the infinite orbit is injective and each $y_j$ nonperiodic. Now $S_k\to\infty$, and (7) gives $\sum_{j<k}W(y_j)\le\zeta(a)(x e^{605/3})^a S_k$. Taking $k\to\infty$ in (8) yields
$$
 \boxed{\sigma_x^\infty(\{0\})=\lim_{s\downarrow0}sR_s(x)
 \ \ge\ \frac{1}{\zeta(a)(x e^{605/3})^a}>0.} \tag{9}
$$
If $x$ repeats, its eventual cycle has slope strictly below one, so $S(x)<\infty$ by geometric summation. Then $sR_s\to0$. Thus the two atom tests for $x>2$ separate the cases:

| Fate of $x$ | Original $\sigma_x(\{0\})$ | Diagonal limit $\sigma_x^\infty(\{0\})$ |
|---|---:|---:|
| Hits 1 or 2 | 0 | 0 |
| Enters a different cycle | positive | 0 |
| Escapes | positive | positive |

The original column follows from the component kernel in RCX-03. Both exceptional rows are conditional implications. Even a limit taken solely through terminating lifts could have a zero atom: the mass of a closed singleton need not converge under weak convergence. Thus one cannot argue away the escape row by noting every approximant has zero atom.

**Hostile controls.** For $x=1$ the lower endpoint at $a=2$ is $(1+9/4)/(1-9/16)=52/7$, whereas the actual pinned cost is zero by convention. At $x=-1$ every odd step returns to $-1$. Both the positivity bound on inverse labels and the contracting-cycle argument fail, and the formal all-odd series diverges. A finite observation of either sign does not authenticate the whole source. D1 uses arbitrarily large ordinary lifts, never an identity between those lifts and $x$. A future proof must bound the low spectral mass **uniformly down to zero along the selected lifts**, or force a small $S_k$ at some cut. Neither the limiting empirical trace nor finite checks do so.

## Reproduction and finite error

[diagonal.py](diagonal.py) verifies every journal through length five with all nine input marks modulo 9 by literal evaluation. The larger targets in [diagonal.json](diagonal.json) are arithmetic **addresses**, not materialized integers. For each, let $l$ be the extended word length and $j$ its terminal rail index. The congruence for $V_j$ is checked by modular exponentiation. For $a=2$, each slope and additive offset in the extended word is at most $2^l$. Also $n\ge V_j/2^l\ge2^{2j-2-l}$, since $T(u)\le 2u$ for positive integers. Thus replacing each squared ratio by the squared slope costs at most $3\cdot 4^l/n$ per time. At the endpoint use $G_2(V_j)=4+2/V_j-5/V_j^2$, and $V_j/n\le2^l$. The total error is at most $(3l+40)4^l/2^{2j-3-l}$ for the listed indices. The replay verifies this plus the greedy tail error within the reported tolerance. The loop and first-visit controls concern [H1–4](HOLONOMY.md). The mutation replaces the halving of powers of two by doubling on that ray to show how an escape signal defeats any bounded inverse depth.
