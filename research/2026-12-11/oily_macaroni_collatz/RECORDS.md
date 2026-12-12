# Consecutive record highs pay for both time and logarithmic error

**R1–R6 · DISCLOSED / local proofs under the named inputs.** The question in [X4–X5](EXIT.md) is whether the weighted count of records can be made sublogarithmic. We improve its unconditional polynomial upper bound from exponent $h=H_2(\log_3 2)=0.949955\ldots$ to an exponent below $0.765$, using a published logarithmic form. A second result uses just integers and the two real logarithms. Beyond a square-root count, almost all the record gaps must have the **same reduced ratio of odd steps to elapsed steps**. One ratio suffices for all selected starts at a given scale. At an unbounded sequence of common height cutoffs the square-root bound itself holds. There is still a large gap to sublogarithmic control.

This packet studies successive maxima **within** an orbit. These are distinct from maxima of an excursion ranked across different seeds. [#884 OM-S1–4](https://github.com/femboy2112/SUCC/blob/44b36c9c3f89372839aefadbf1e69e559b13428b/research/2026-12-11/oily_macaroni_collatz_moonshot/SELECTED_ORBIT.md) supplies a second time budget from chronological windows. We use its elementary separation identity below. Compare [rStation 224](https://rstation.ai/problems/collatz/papers/224) on contractions before descent relative to one supplied source. Here a gap can dip far below the previous high, and the sum runs across the whole record list. We claim no priority.

## R1. Two budgets for one orbit

Use $T(x)=(3^{x\bmod2}x+(x\bmod2))/2$ on positive integers, $x_j=T^j z$, and $\alpha=\log_3 2$. Include $z$ as the first record. The next record is the first later value strictly exceeding the present high. Take all record labels in $[X,2X)$, $X\ge2$, and consider consecutive gaps of this list. For each gap $i$ let $\ell_i$ count shortened steps, $s_i$ odd inputs, and $\delta_i=s_i-\alpha\ell_i$. Write $w_i,w_{i+1}$ for its endpoints. Then

$$
 \sum_i \ell_i\le L_X=R_{\lceil\log_2(2X)\rceil}
 \ll X^h/\sqrt{\log X},\qquad
 \sum_i|\delta_i|\le C=\frac{\ln 2+605/3}{\ln 3}<203. \tag{R1}
$$

The $R_k$ are [F1's integer recurrence](FLOOR.md). Empty lists and singletons have zero gaps. Up to and including the last record in the shell the inputs are distinct, since one repetition precludes further records. All intervening labels are below $2X$. This proves the first bound. The exact real transport gives

$$
 \ln(w_{i+1}/w_i)=\delta_i\ln3+J_i,\qquad
 J_i=\sum_{\text{odd inputs }u\text{ of gap }i}\ln(1+1/(3u)).
$$

Both the left side and $J_i$ are nonnegative. The left sides telescope to at most $\ln2$ and $\sum_i J_i\le605/3$ by [D4](DIAGONAL.md) on the **same simple list**. This proves the second bound even if the homogeneous slope contracts. For instance the first new high of 386 is 395 after 27 steps and 17 odd inputs, yet $3^{17}<2^{27}$.

For a list of all records through height $Y\ge2$ take instead $L=R_{\lceil\log_2 Y\rceil}$ and $C_Y=(\ln Y+605/3)/\ln3$. More generally all arguments with these two budgets apply to any increasing subsequence of a simple orbit segment lying entirely below the stated height, with the logarithmic range of the subsequence replacing $\ln 2$. For a specific source one may also replace $R_k$ by the smaller of $R_k$ and the number of distinct length-$k$ parity windows in its full future, provided the labels lie in $[1,2^k]$. Indeed equal windows imply divisibility of the difference by $2^k$ by iterating the common branch with odd numerator multiplier. The difference in this interval has absolute value less than $2^k$. This is the selected-window input from OM-S2.

## R2. A uniform bound and its exact transfer to X5

Suppose $|s-\alpha\ell|\ge c\ell^{-\rho}$ for integers $0\le s\le\ell$, $\ell\ge1$, with $c,\rho>0$. If there are $N$ gaps, convexity gives

$$
 c\,N^{1+\rho}/L_X^\rho\le c\sum_i\ell_i^{-\rho}\le C.
$$

Hence, writing $\eta=\rho/(1+\rho)$, every such trajectory has at most $1+(C/c)^{1/(1+\rho)}L_X^\eta$ records in the shell. This bounds the actual pair sum. In the notation of X1–X5, for every $a>1$, uniformly over integer delays $d\ge0$,

$$
 \boxed{\displaystyle
 \sum_{w\le Y} B_{w,d}\le \frac12\sum_{w\le Y}M_w(2a)
 \ll_a \left(\frac{Y^h}{\sqrt{1+\ln Y}}\right)^\eta.} \tag{R2}
$$

The constant also depends on the logarithmic-form estimate. A source $z$ contributes to $M_w(b)$ precisely when $w$ is a strict record of that source, including time zero. Its contribution is at most $z^{-b}$ by positivity of the additive offset. Thus for any $b>1$ a uniform list bound transfers with factor $\zeta(b)$ by interchanging finite sums. Apply X5 and sum the shell bounds geometrically, absorbing the initial labels. For this last summation one can split the dyadic exponents at half the final exponent, using geometric decay on the lower half and comparable logarithms on the upper half.

**Dependencies of the exponents.**

* The explicit [CY-1](CYCLES.md) input gives $c=1/1200,\rho=13.3$ and $h\eta=0.883525\ldots$.
* [Bondareva, Luchin and Salikhov (2018), Theorem 1, p. 18](https://doi.org/10.22405/2226-8383-2018-19-1-15-25) bounds the full form $|h_1\ln 2+h_2\ln 3+h_0|$ from below by $H^{-4.116201}$ for sufficiently large $H=\max(|h_1|,|h_2|)$. Use $(\ell,-s,0)$ and divide by $\ln3$. We use the weaker $\rho=4.117$, so $h\eta=0.764308\ldots$. Finitely many small heights admit a positive constant since $2^\ell\ne3^s$. This application uses the stated **linear form theorem**, not its single-logarithm corollary. No numerical onset is assumed.
* **Separate preprint-dependent strengthening.** [Chudnovsky, arXiv:2610.28079, Corollary 11.5, p. 46](https://arxiv.org/pdf/2610.28079#page=46) states a homogeneous two-logarithm bound for fixed multiplicatively independent positive rationals. For 2 and 3 this gives $\rho=2+\epsilon$ for each $\epsilon>0$ and hence $O_{a,\epsilon}(Y^{2h/3+\epsilon})$ in (R2), $2h/3=0.633303\ldots$. The author identifies a Lean endpoint in review 23. The external proof and Lean build are **UNVERIFIED locally**. The preceding two bounds are independent of this input.

## R3. Fewer record increments caused by the additive correction

Among the gaps with $\delta_i<0$, put aside all gaps having any input below $U\ge2$. There are $O(U^h/\sqrt{\ln U})$ of these by F1, since the gaps are disjoint on one simple list. For all the others, $|\delta_i|\le J_i/\ln3$. Apply F1's reciprocal tail (13) to get a **combined** budget $O(U^{h-1}/\sqrt{\ln U})$. Thus the number of gaps with negative homogeneous increment is bounded by

$$
 O_\rho\left(
 \frac{U^h}{\sqrt{\ln U}}+
 \left(\frac{U^{h-1}L^\rho}{\sqrt{\ln U}}\right)^{1/(1+\rho)}\right),
$$

with dependence on $c$ understood. This works for the full list up to $Y$, with $L=R_{\lceil\log_2 Y\rceil}$, since no log-range cost occurs. Set $U=\max(2,Y^{h\rho/(1+h\rho)})$. By F1 the bound becomes

$$
 O_\rho\!\left(Y^{h^2\rho/(1+h\rho)} / \sqrt{1+\ln Y}\right). \tag{R3}
$$

The exponent is $0.756519\ldots$ with $\rho=4.117$. The same order bounds $\sum M_w(b)$ over $w$ whose next record $P(w)\le Y$ has a contracting homogeneous multiplier from $w$, for $b>1$, by the same source summation. The question of how many rising records have **positive** homogeneous increments is harder.

## R4. A common reduced ratio and a determinant test

Write $L,C'$ for either pair of time and error budgets in R1. For every reduced rational $p/q$ with $q>0$ put $e=|q\alpha-p|$. Then

$$
 \#\{i:q s_i\ne p\ell_i\}
 \le\sum_i |q s_i-p\ell_i|\le q C'+e L,\qquad
 N\le q C'+e L+\min(L/q,C'/e). \tag{R4}
$$

The first inequality charges a nonzero **integer**. Expand $q s_i-p\ell_i=q\delta_i+(q\alpha-p)\ell_i$ for the second. Every remaining gap is a positive integer multiple of $(q,p)$ in the order (length, odd count), paying at least $q$ dates and $e$ error. This proves the count. It includes giant blocks with matching proportions and unrelated bit patterns.

For the shell take $Q=\lceil\sqrt{L_X}\rceil$. Among the $Q+1$ fractional parts of $j\alpha$, $0\le j\le Q$, two fall into the same one of $Q$ equal subintervals. Their difference, reduced if necessary, gives $1\le q\le Q$, $e\le1/Q$. The same $p/q$ now works for **all** sources in this shell. At most $O(\sqrt{L_X})$ gaps per list fail to have that ratio. Consecutive gaps changing reduced ratio number at most twice this many, since one of them fails. This also bounds, up to $\zeta(b)$, the $M_w(b)$-weighted count of changes starting at $w$ with $w,P(w),P(P(w))$ in the shell.

One may avoid choosing a ratio at all. Attach to each gap starting at $w$ its weight $M_w(b)$, for $X\le w<P(w)<2X$. Write $V_i$ for these weights, $\ell_i,s_i$ for the corresponding deterministic gap data, $A=\sum_i V_i$ and $A_r=\sum_{i:s_i/\ell_i=r}V_i$. Source summation gives $\sum_i V_i\ell_i\le \zeta(b)L_X$ and $\sum_i V_i|\delta_i|\le\zeta(b)C$. Consequently

$$
 \frac{A^2-\sum_r A_r^2}{2}
 \le\sum_{i<j}V_i V_j |\ell_i s_j-\ell_j s_i|
 \le \zeta(b)^2 L_X C. \tag{R5}
$$

The left side counts unordered unequal ratios and each determinant there has magnitude at least one. The right side follows from $|\ell_i\delta_j-\ell_j\delta_i|\le\ell_i|\delta_j|+\ell_j|\delta_i|$. For $A>0$ one ratio thus carries at least $A-2\zeta(b)^2 L_X C/A$ by $\sum A_r^2\le A\max A_r$. Large concentration gives a sharper description than simply counting dates. It still permits a single dominant ratio at a scale.

## R5. A common unbounded subsequence of better height cutoffs

The pigeonhole construction in R4 gives infinitely many reduced $p/q$ with $e\le1/q$ because $\alpha$ is irrational. For every such large denominator put
$Y_q=(q(\ln q)^{3/4})^{2/h}$. In the full list $L\ll q^2\ln q$, $C_{Y_q}\ll\ln q$. R4 and the source summation therefore give

$$
 \boxed{\displaystyle
 \sum_{w\le Y_q} B_{w,d}\le \frac12\sum_{w\le Y_q} M_w(2a)
 \ll_a q\ln q\asymp Y_q^{h/2}(\ln Y_q)^{1/4}.} \tag{R6}
$$

Here $h/2=0.474977\ldots$. This is a cumulative bound at **the same cutoffs for every source and delay**. On shells alone take $X_q=(q(\ln q)^{1/4})^{2/h}$ to get $O_a(X_q^{h/2}/(\ln X_q)^{1/4})$. Neither estimate needs an external irrationality measure. Taking (R6) to all heights at the same exponent would require a further argument about the spacing of the cutoffs or about the exceptional common ratio.

## R6. Finite certificates, hostile examples and the remaining gap

At $Y=2^k$ an explicit reciprocal bound for the simple list is
$$
 H_k=\min\left(605,1+\sum_{j=0}^{k-1}2^{-j}(R_{j+1}-R_j)\right).
$$
Charge 1 at most once and charge $2^{-j}$ per entry in $(2^j,2^{j+1}]$. Partial summation has nonnegative coefficients on the cumulative counts, so their F1 upper bounds may be used even though the differences of two upper bounds need not bound a single shell. In R4 use $L=R_k$, $C'=(k\ln2+H_k/3)/\ln3$. The [probe](records.py) evaluates $\ln((r+1)/(r-1))$ at $r=3,2$ by $2\sum_{j\ge0}r^{-2j-1}/(2j+1)$. Each included term is rounded down to a multiple of $2^{-1536}$, with one such unit added per term to the upper bound. The omitted sum after $n$ terms is at most $3/r^{2n+1}$, checked below one unit. Continued fractions propose candidates only. Their errors are checked against the rational enclosures. Each [stored bound](records.json) uses the upper estimate $1+qC'+eL+L/q$ for the number of records, rounded down. For example, **every** positive orbit has at most $20\,374\,592\,502$ successive highs of height at most $2^{64}$ and fewer than $2^{126}$ up to $2^{256}$. These also bound the corresponding cumulative $B_{w,d}$ since $\zeta(2a)<2$ for $a>1$.

**A real obstruction to a time-only improvement.** There are arbitrarily large $q$ with $0<p-q\alpha<1/q$ by upper continued-fraction convergents. Indeed consecutive convergents straddle $\alpha$ with determinant one, so an upper convergent's error in ratio is smaller than $1/(q q_{\rm next})$. For such $p/q$ form a word with prefix weights $\lfloor jp/q\rfloor$, $1\le j\le q$. Every proper prefix has weight below $j\alpha$ because $jp/q-\lfloor jp/q\rfloor\ge1/q>j(p/q-\alpha)$. Delaying all ones to the end also works, as that only lowers each prefix weight. Concatenate $\lfloor q/4\rfloor$ such blocks in any order. The homogeneous slope is strictly below one on each block's proper prefixes and greater than one at each end. Across the full concatenation it is less than $3^{1/4}<2$. The parity bijection supplies arbitrarily large positive lifts of the complete word. On sufficiently large lifts all these finitely many strict inequalities persist for the actual ratios, by the affine formula. Thus one real list stays below twice its initial height and has order $\sqrt L$ new highs in $L$ steps. A uniform $o(\sqrt L)$ bound in terms of **elapsed time alone** is REFUTED. The lifts may have enormous starting height, so this does not preclude stronger results at a specified height. The probe checks two such lifts and the 386 correction example, and compares the source calculation of X5 with direct distinct-pair multiplication through 1,024.

**Next test.** Apply the real-size constraint before summing contributions from the single rational ratio left by R4. The soft budgets cannot control the cost of realizing the concatenation from a small source. Even a square-root upper bound at all heights would still be much larger than the sublogarithmic target. Neither escape nor a nontrivial cycle is excluded.
