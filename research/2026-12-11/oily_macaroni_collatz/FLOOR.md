# A height-dependent bound on the real carry before a repeat

**F1–F3 · DISCLOSED / local proofs.** This combines the selected path estimate of [D4](DIAGONAL.md) with [SV-4 and SV-5b](SURVIVORS.md). It improves the width in SV-5b at very long horizons for prefixes with distinct inputs. We use a short elementary sparsity proof below. Stronger results on the sparsity input exist, for example [paper 28, v3, §§1, 6](https://rstation.ai/problems/collatz/papers/28/v3). We need no power improvement from that preprint.

Write $\theta=\log_2 3$, $\alpha=1/\theta$ and $h=H_2(\alpha)=0.94995\ldots$, with $H_2$ the binary entropy in bits. A simple list is a list of distinct positive integers in successive orbit order. For a simple list of **inputs** the very next output may repeat an input.

## F1. A computable bound for a single list

For $k=0,\ldots,4$ put $R_k=2^k$. For $k\ge5$ put
$$
 R_k=\min\left(2^k,\ R_{k-1}+k+
    \sum_{\substack{0\le u\le k\\3^u>2^{k-2}}}\binom{k}{u}\right).
$$
There are at most $R_k$ entries $\le 2^k$ on any simple shortened list, regardless of the height or length of that list. Discard at most its last $k$ entries. Each remaining input below the cutoff has a distinct image $k$ dates later. The exceptional words in the sum cost at most one label each by the binary parity bijection on $[1,2^k]$. For every other word the image is at most
$3^u+(3/2)^k\le2^{k-1}$, using the all-odd additive offset bound and $k\ge5$. Count these images by induction **inside the same list**. The same count applies to a simple list of odd accelerated inputs, by working on the odd subsequence of the shortened path. In detail, the shortened path from the first odd through the last odd, inclusive, cannot repeat an even input, since equal even inputs force the same next odd label. An even input can appear only once in any one halving run. Infinite simple lists follow by exhaustion.

By Stirling and a geometric bound on the ratio of successive binomial coefficients above $\alpha(k-2)$ (uniformly below one for large $k$), the sum is $O(2^{hk}/\sqrt{k+1})$. The shift of the cutoff by $O(1)$ only costs a bounded factor. Summing the recurrence preserves this order by geometric decay. Consequently for $X\ge1$, $k=\lfloor\log_2 X\rfloor$,
$$
 \sum_{u\text{ in list},\,u\ge X} u^{-1}
 \le B_k:=\sum_{j\ge k}2^{-j}R_{j+1}
 \ll X^{h-1}/\sqrt{1+\log_2 X}. \tag{13}
$$
This sum has a certified finite evaluation. With $d=39/20$, $R_i\le 6d^i$ for all $i$. Indeed the binomial sum is bounded by $(5/2)^i(3/2)^{-(5/8)(i-2)}\le 2d^i$, since $\alpha>5/8$ and $(5/2)^8/(3/2)^5<d^8$. Also $i\le d^i/2$ for $i\ge5$ and $6/d+2+1/2<6$. Check the initial cases directly. The tail starting at $j=J$ is therefore at most
$$
 6d(d/2)^J/(1-d/2).
$$
For use at small $X$ take the better of this approach and D4's constant.

## F2. The survivor buffer shrinks, even at unbounded time

Use the accelerated coordinates of SV-1. Let $x_i=U^i(x)$ for odd $x\in[X,2X)$, $x_i\ge X$ for $0\le i<m$, with these **inputs** distinct. No hypothesis yet on the final output. For the actual gaps and carry of this one word,
$$
 1+\frac{L}{x}=\frac{2^K x_m}{3^m x}
 =\prod_{i<m}(1+1/(3x_i))\le e^{B_k/3}.
$$
Thus uniformly in the horizon,
$$
 \boxed{0\le L\ll X^h/\sqrt{1+\log_2 X}.} \tag{14}
$$
If the inputs are all at least $x$, we also have $L\le (m/3)e^{B_k/3}$ by $1-e^{-v}\le v$ applied to the logarithm of this product. In particular, $2^K/3^m>e^{B_k/3}$ forces $x_m<x$. A rational sufficient test for $B_k<3$ replaces the right side with $1/(1-B_k/3)$ or uses any certified upper bound for $B_k$ below 3 in that expression. This applies even when the last output is the first repetition. For a surviving first lap it gives a height-dependent strip $0<K-\theta m\le B_k/(3\ln 2)$ whenever the homogeneous coefficient has dropped below one. There is no assertion that such a drop must occur at the required size.

For example [the exact integer recurrence](floor.json) with $J=1024$ certifies $B_{256}\le0.002880224787$. A surviving list of distinct inputs above $2^{256}$ therefore cannot have $2^K/3^m\ge1.001$ since $1/(1-0.002880224787/3)<1.001$. The height is deliberate. Small heights need the actual prefix information.

The same estimate gives the correction to the slope kernel in [H3](HOLONOMY.md). At an escaping label $y$ with entire future $\ge y$, the kernel vector there satisfies
$$
 e^{-a B_{\lfloor\log_2 y\rfloor}/6}\le y^{a/2}h_{\mathcal C}(y)\le1
$$
where $h_{\mathcal C}$ denotes H3's vector, unrelated to the entropy exponent. Such labels would recur arbitrarily far out by taking minima of successive escaping tails. This controls the amplitude at those labels, without supplying their existence.

## F3. A second compression for narrow ternary targets

Take $X\ge 2$, $m\ge\log_2 X$ accelerated steps and an interval $A$ of $a$ consecutive residues modulo $3^m$, including a possible wrap. Count odd $x$ in $[X,2X)$ for which the first $m$ inputs are distinct, $x_i\ge x$ for $1\le i\le m$, and $x_m\bmod 3^m\in A$. Put
$$
 V=\min\left(X,\ a+\min\left(m,\frac{X^h}{\sqrt{1+\log_2 X}}\right)\right).
$$
Then the count is
$$
 \boxed{\ll V^h/(1+\log_2 V)^{3/2}.} \tag{15}
$$
In particular for one specified residue the upper bound is
$O(X^{h^2}/(1+\log_2 X)^{(3+h)/2})$ uniformly over **all** such horizons. Here $h^2\simeq0.9024$. Use the smaller value in (15) for early times.

**Proof.** For $V=X$ use the short prefix count in SV-5. Otherwise, for sufficiently large $X$, (14) gives $X\le x+L<3X$ and $2^K/3^m\le2$ by survival. Now $0<x_m/3^m=(x+L)2^{-K}<3$. The lifted intervals containing possible targets number at most five. In each lift, intersect with $[X,\infty)$. The ratio of largest to smallest possible value is at most two since $a<X$. Therefore $2^K=3^m(x+L)/x_m$ ranges over a factor at most six, giving at most four possible $K$. For fixed $K$ and lift, the identity $x=2^K x_m/3^m-L$ confines every start to an interval of length $O(V)$ by both bounds in F2. Apply the SV-4 source estimate without a target to the first $r=\lfloor\log_3 V\rfloor$ steps in each such interval. All starts exceed or equal $r$, and $r\le m$. The result is $O(Z_r(0)+V Z_r(1))$, which gives (15) by SV-1. Small or bounded $V$ uses just the interval length. Bounded $X$ can be absorbed uniformly. No independence of the two restrictions was used.

**Crucible.** Repeated laps of the accelerated fixed point 1 have $L=(4/3)^m-1$. They violate (14) without simplicity. Formal words with $K_i=\lfloor\theta i\rfloor$ have growing carry despite surviving the homogeneous floor. They have no right to a realization at small height with distinct inputs for arbitrarily long horizons. A surviving source may select different $A$ at every cut, so (15) still leaves the escape case open. The next target is to bound the *union* over a sequence of compatible targets, keeping the binary time $K$ and the real carry, instead of repeatedly summing the bound over fresh residue sets.

[Exact tests](floor.py) verify the recurrence and tail constants, literal product and inverse reconstructions, long Mersenne prefixes, repeat failure and finite shell counts. [Receipt](floor.json) uses rational upper bounds, not floating extrapolation.
