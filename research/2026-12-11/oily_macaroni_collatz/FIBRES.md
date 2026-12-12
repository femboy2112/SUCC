# Every component occupies every fixed binary and ternary cylinder

**Y1–Y3 · DISCLOSED / local proofs.** A late sibling, [#882 SU-06a, pinned at 52a2dd02](https://github.com/femboy2112/SUCC/blob/52a2dd027713ecda2ae9e6e6a69854c178b26594/research/2026-12-11/principia_subtractionis/BAKER_MAHLER_WEYL.md), describes the Mahler odometer on the accelerated inverse fibre of any odd unit. Combining that formula with [D1](DIAGONAL.md) and the annulus estimate of [I2](INVERSE.md) gives a component-by-component obstruction to separating fates by congruences. The only part of SU-06 needed here is proved again below.

Let $\mathcal C$ be **any** weak component of the ordinary positive shortened graph, before pinning. Fix a chronological word $w$ of length $m$, weight $s$, offset $c=P_w(3)$, and an input mark $b\bmod3^r$, $r\ge0$. Write $\mathcal A$ for this simultaneous cylinder. Equivalently one may prescribe any input residue modulo $2^m3^r$ by the parity bijection. Set
$$
 D=2\cdot3^{s+r},\qquad E=2m+3+D,\qquad L=2^{m+E}.
$$

## Y1. A bounded-cost embedding

For every positive $v$ prime to 3, even or odd, in $\mathcal C$, one can produce $n\in\mathcal C\cap\mathcal A$ with $n\le Lv$. On odd units this construction is injective. On all units its multiplicity is at most $D$.

Indeed put $Y=2^{-m}(3^s b+c)\bmod 3^{s+r}$, using the sole class if the modulus is one. Choose the unique $e$ in $[2m+4,E]$ for which
$$
 2^e v\equiv1+3Y\pmod{3^{s+r+1}}.
$$
The order of 2 modulo $3^{k+1}$ is $2\cdot3^k$: the order is even and $v_3(4^j-1)=1+v_3(j)$. Thus this block traverses the full unit group. Equivalently with fixed exponent parity the odd predecessors vary by the shifted variance rail in SU-06a. Set
$$
 y=(2^e v-1)/3,\qquad n=(2^m y-c)/3^s.
$$
Then $y$ is positive odd, $n$ is integral with mark $b$, and $n>0$ by $c\le3^m$ and $e\ge2m+4$. The unique inverse word from $y$ is legal because every cut has the required congruence, or directly by D1's affine progression. Thus $T^m n=y$, $T^e y=v$ and $n\le Lv$. Given $n$, recover $y$ by actual iteration. Each possible $e$ specifies at most one $v$. If $v$ is odd then $e=v_2(3y+1)$ is unique. This proof needs no mixing law and no assumption about the future of $v$.

## Y2. Many representatives, even with growing precision

Choose one odd unit $u$ in $\mathcal C$. Such a unit exists by stripping powers of two and, if needed, taking one accelerated step. For every $X>2^{20}Lu/3$,
$$
 \boxed{\#(\mathcal C\cap\mathcal A\cap[1,X])
         \ \gg\ (X/(Lu))^{5/6}.} \tag{22}
$$
The implied constant is absolute. Use I2 at threshold $Z=3X/(2^{20}L)>u$. It produces $\gg (Z/u)^{5/6}$ distinct odd unit ancestors $v$ of $u$ in $[Z,2^{20}Z/3]$. They are odd units because every retained inverse step in I1 has that property. Inject by Y1. The bound holds for every cylinder with the indicated $m,s,r$, without averaging over words. The exponent $5/6$ uses the integer certificate in [inverse.py](inverse.py). No asymptotic lower density is asserted.

For fixed $\mathcal C$, if $m+3^{s+r}=o(\log X)$, this gives at least $X^{5/6-o(1)}$ representatives, uniformly subject to that growth envelope. In particular all words and ternary marks with $m+r\le(1-\epsilon)\log_3\log X$ satisfy it for fixed $0<\epsilon<1$. The size cost $L$ prevents extrapolating the conclusion to arbitrary precision at fixed height.

## Y3. The entire summability threshold is common to all fixed cylinders

For $p>0$ and any set $S$ write $Z_S(X;p)=\sum_{z\in S,\,z\le X}z^{-p}$. Then
$$
 \boxed{Z_{\mathcal C\cap\mathcal A}(4LX;p)
 \ge \frac{1-2^{-p}}{D(4L)^p}\,Z_{\mathcal C}(X;p).} \tag{23}
$$
To prove it write $z=2^j t$ with $t$ odd. Replace $t$ by $v=t$ if $3\nmid t$ and by $v=3t+1$ otherwise. This stays in the component since $3t+1$ halves to $Tt$. The map $t\mapsto v$ is injective by parity and $v\le4t$. Summing the factors $2^{-jp}$ gives
$Z_{\mathcal C}(X;p)\le4^p(1-2^{-p})^{-1}\sum_{v\in\mathcal C,\,v\le4X,\,3\nmid v}v^{-p}$.
Use Y1 and its multiplicity bound on this last sum. The opposite convergence implication is immediate by inclusion. Hence at **each** fixed $p>0$, including any borderline exponent, the series converges on the component exactly when it converges on its portion inside a given fixed cylinder. In particular I2's divergence at $5/6$ holds inside each such cylinder. Equation (23) itself is elementary and independent of the computational certificate.

**Verdict.** Every component is dense in the entire paired arithmetic completion. If an exceptional component exists it must have the same full support there as the basin of 1. Any real-valued continuous function of these two coordinates that is constant along each actual edge must be globally constant, since the basin of 1 alone is dense. This obstructs continuous component labels and empty-cylinder exclusions. It says nothing about equality of relative frequencies between components, nor does it supply an exceptional component. A sharper test would control the size cost of simultaneously imposing a **long surviving forward path** and an inverse attachment within the same real shell. The sparse inverse representatives used here can have an unrelated early descent.

[Exact replay](fibres.py) and [receipt](fibres.json) test legal inputs, even and odd unit multiplicities, the finite partial-sum bound, and the failure of a missing exponent choice. Y1 and Y3 use no series law for randomly chosen clocks.
