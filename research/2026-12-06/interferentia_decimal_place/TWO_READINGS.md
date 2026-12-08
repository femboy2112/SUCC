# One rational observable, two limits, and an exact real readout

Use the zero seed, $S(n)=16^{1-n}U_n$ and $D(n)=(5S(5n)-S(n))/25$. This single rational observable gives both a real endpoint computation and a five-adic permutation at every finite depth. The two physical powers of 16 and the factors of 5 are retained in each calculation.

## The two metrics on the same observations

Write $T_n=16^{n-1}\pi-U_n$ for the positive real BBP tail and $t_n=\pi-S(n)=16^{1-n}T_n$. The exact source and the positive tail bound $T_n<1/[15(n+1)^2]$ are in [RETURN SEAM](../../2026-11-06/adelic_return_bridge/THEOREMS.md). The leading order of the forcing from the rational formula is $r(n)\sim15/(64n^2)$. Summing $16^{-j}r(n+j)$ over $j\ge1$ gives $T_n\sim1/(64n^2)$ by dominated convergence. For example, $r(n+j)\le C/(n+j)^2$ follows directly from its rational expression. Therefore
$$
D(n)=\frac{4\pi}{25}+\frac{t_n-5t_{5n}}{25},
\qquad
D(n)-\frac{4\pi}{25}\sim\frac{16^{-n}}{100n^2}.
$$
So the real readings converge exponentially to $4\pi/25$. At the same time, the five-adic readings visit every word of length $b$ exactly once per $5^b$ consecutive clocks by [the dilation theorem](FIVE_CLOCK.md). On the subsequence $5^j n$ with fixed $n\ge1$, the five-adic value of $D(5^j n)$ tends to zero with exact valuation $j+v_5(n)$, while its real limit is still $4\pi/25$. Both statements concern exactly the same list of rationals.

The real order goes further. For every $n\ge1$, $D(n)>D(n+1)$. Indeed $r(n)$ is strictly decreasing because it is the integral on $[0,1]$ of $x^{8(n-1)}(4-2x^3-x^4-x^5)$, whose parenthesis is positive on the open interval. Put $g_n=S(n+1)-S(n)=16^{-n}r(n+1)$. Then
$$
25(D(n)-D(n+1))=g_n-5\sum_{j=0}^4g_{5n+j}.
$$
The subtracted sum including its factor 5 is less than $(16/3)16^{-4n}g_n<g_n$ for $n\ge1$. Thus an exact real observation of this scalar orders the positive clocks. Distinguishing consecutive clocks by real measurement becomes exponentially demanding. Finite five-adic observations of the same scalar cycle at their respective precisions.

## Two real evaluations determine the original rational state exactly

The rational defect readings at $n,5n$ suffice to reconstruct the state without supplying the limiting constant. Define
$$
Y_n=16^{n-1}\left(\frac{125}{4}D(5n)-25D(n)\right).
$$
Direct substitution, including both large cutoffs, gives
$$
Y_n-U_n=\frac{25}{4}16^{n-1}\big(S(25n)-S(5n)\big).
$$
Every BBP octave is positive: its positive term has smallest denominator in the octave and its weight equals the sum of the absolute negative weights. Thus $0<S(25n)-S(5n)<t_{5n}$, and
$$
0<Y_n-U_n<\frac{25}{4}\,16^{-4n}T_{5n}.
$$
Let $L_n=\operatorname{lcm}(1,\ldots,8n)$, which clears every address denominator in the state. The elementary bound $\operatorname{lcm}(1,\ldots,m)\le4^m$ proved in [the signed-cut calculation](SIGNED_CUT.md) gives $L_n\le16^{4n}$. Hence, for **every** physical $n\ge1$,
$$
0<L_n(Y_n-U_n)<\frac{25}{60(5n+1)^2}<\frac12,\qquad
U_n=\frac{\lfloor L_n Y_n\rfloor}{L_n}.
$$
The same formula works with the known smaller lane envelope in place of $L_n$. Rounded real inputs can instead use nearest-integer decoding: if the absolute errors of the two defect readings are $\eta_n,\eta_{5n}$, it suffices that
$$
L_n16^{n-1}\left(25\eta_n+\frac{125}{4}\eta_{5n}\right)
+\frac{25}{60(5n+1)^2}<\tfrac12.
$$
The outputs $Y_n$ also transfer all fixed-frequency Weyl sums with a uniformly bounded additive error, by summing $2\pi|h|\,|Y_n-U_n|$. These readouts use real precision on the rational defects. Knowing $D(n)\bmod5^b$ for fixed $b$ gives a different input. Producing both defects directly from a chronological source reaches time $25n$; the floor identity is a reconstruction theorem, with no computational speed advantage claimed.

## What survives iteration on the five-adic side

The identical finite telescoping formula reads
$$
5^J S(5^J n)=S(n)+25\sum_{j=0}^{J-1}5^j D(5^j n).
$$
On the five-adic side the summands on the right including 25 have strictly increasing valuations $2+2j+v_5(n)$. The left side therefore has a limit $B(n)$, and its error at depth $J$ has that precise valuation with $j=J$. Also $v_5(B(n))=-\lfloor\log_5(8n)\rfloor$ and $5B(5n)=B(n)$. The five-adic reconstruction from the full sequence of defects reads $S(n)=B(n)-25\sum_{j\ge0}5^jD(5^jn)$. Its boundary term carries the source's actual pole. Dropping it would wrongly turn a five-adic number of negative valuation into a multiple of 25. On the real side $S(5^J n)$ tends to $\pi$, and multiplying by $5^J$ grows. Subtracting the real endpoint before taking that limit gives a different, decaying remaindering procedure. This identifies the additional datum required when the same finite identity is passed to each completion.

[Exact two-reading and boundary checks](two_readings_probe.py)
