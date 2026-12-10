# The unique positive reciprocal order of the zero-seeded binary past

For integer $k\ge1$ extend the four-lane force to all binary times by
$$
r_k(t)=4(8t-7)^{-k}-2(8t-4)^{-k}-(8t-3)^{-k}-(8t-2)^{-k},\qquad
F_k(t)=\sum_{j\ge0}16^j r_k(t-j),\qquad B_k=F_k(0).
$$
For each $k$ the four address classes avoid zero in the binary integers. Their reciprocals are bounded, so the series converges uniformly in the binary completion. Let $U_n(k)$ be the forward recurrence started at zero. The [opposed Green measures](https://github.com/femboy2112/SUCC/blob/526481f8aa46a13bb89b4f6f3c9de09849ea6ea0/research/2026-12-08/interferentia_evaluation_germ/OPPOSED_MEASURES.md) give
$$
\int a^{-k}\,d\nu_{2,n}=-F_k(n)=-U_n(k)-16^n B_k,\qquad
\int a^{-k}\,d\nu_{\infty,n}=T_n(k).
$$
The middle identity follows by iterating the recurrence from zero.

**Anchor theorem.** $B_1=0$, whereas $v_2(B_k)=1-2k$ for every integer $k\ge2$. At each binary time the four lane valuations are $2,1-2k,0,-k$ in lane order. For $k\ge2$ the second is uniquely smallest. Each later time block adds another factor $16^j$. This proves the valuation. For nonpositive grades the same past series converges for polynomial tests. EG-05/06 gives $B_{-m}=-X(-m)$, a nonzero odd integer for $m\ge1$, and $B_0=0$. Among integer grades the two binary zero anchors are the trivial zero force at grade zero and the authentic reciprocal at grade one.

**A three-logarithm proof of the known first-order anchor.** The original derivation uses eight roots and a root filter. [BC-0, #646](https://github.com/femboy2112/SUCC/pull/646)

Set $R(y)=(1-y)/[(2-y^2)(y^2-2y+2)]$, so $G(y)=yR(y)$. Write $x=1/y$. The reversed differential is
$$
Q(x)=-x^{-2}R(1/x)=\frac{-x(x-1)}{(2x^2-1)(2x^2-2x+1)}.
$$
In $\mathbb Q_2(i)$ its zero-constant primitive is
$$
8L(x)=\log(1-2x^2)
 -(1+i)\log(1-(1+i)x)
 -(1-i)\log(1-(1-i)x).
$$
Differentiation verifies the rational identity. All three logarithm series converge on the binary closed unit ball in $x$, since $v_2(1\pm i)=1/2$. The reversed address expansion gives $Q(x)=\sum_{j\ge0}16^j\sum_iw_i x^{8j+c_i-1}$, $c=(7,4,3,2)$. Termwise integration to one gives $L(1)=-B_1$. The address denominators have binary depths at most two. At one the three logarithm arguments are $-1,-i,i$. The binary logarithm vanishes there since it is additive under multiplication on $1+\mathfrak m$, with characteristic-zero target, and all three are torsion. Hence $B_1=0$.

At the real place a primitive of $R$ on $[0,1]$ is
$$
\tfrac18\log\!\left(\frac{2-y^2}{y^2-2y+2}\right)+\tfrac14\arctan(y-1).
$$
The ratio equals one at both ends. The arctangent contributes $\pi/16$. These two evaluations locate the quarter turn in the two completions. The backward expansion of the common resolvent supplies its sign. An exponent reflection would need a further symmetry.

## Odd orders separate binary times, even orders fold them in pairs

For $k\ge2$ set $D_k(t)=2^{2k-1}F_k(t)$, an odd binary integer at every binary time. The normalized injection is
$$
 d_k(t)=2^{2k+1}(8t-7)^{-k}-(2t-1)^{-k}
         -2^{2k-1}(8t-3)^{-k}-2^{k-1}(4t-1)^{-k}.
$$
Write $v=v_2(k)$. For distinct $t,u$ of the same parity,
$$
 v_2(D_k(t)-D_k(u))=v_2(t-u)+1+v. \tag{1}
$$
For odd $k$ this also holds across parities. For odd units $A,B$, with $A\equiv B\bmod4$ or $k$ odd, $v_2(A^{-k}-B^{-k})=v_2(A-B)+v$. This follows by factoring out the odd part of $k$ and then its successive squares. Thus the term with $2t-1$ in the initial block has exactly the claimed valuation. The other three terms have strictly greater differences. Block $j\ge1$ has at least four further powers of two. For odd $k$ the map therefore sends the binary integers bijectively onto the odd elements of $\mathbb Z_2$. After subtracting its initial value and dividing by two the map is an isometry onto $\mathbb Z_2$, since it permutes each finite residue ring by injectivity and hence is onto by compactness.

For even $k$ each parity ball maps bijectively onto a ball of depth $2+v$, by (1) and the same finite-ring argument. Both image balls coincide. The unique opposite-parity partner $\iota_k(t)$ satisfies
$$
 D_k(\iota_k(t))=D_k(t),\qquad
 v_2\!\left(\iota_k(t)-(1-t)\right)=\min(k,5). \tag{2}
$$
To prove this, compare $s=1-t$. The initial $(2t-1)^{-k}$ contribution agrees exactly on reflected times, since $k$ is even. In block $j\ge1$ the two units in this lane have difference $2(2t-1)$ and sum $-4j$. For even $k$, the valuation of their inverse-power difference is the sum of those two valuations plus $v-1$. Including the radial weight gives $4j+2+v_2(j)+v$, minimized at $j=1$ with value $6+v$. In the $4t-1$ lane the units in block $j$ have difference $4(2t-1)$ and sum $2-8j$, so the minimal valuation there is $k+1+v$ at $j=0$. The odd-address lanes have sums twice an odd unit and differences $8(2t-1)$, giving valuations at least $2k+2+v$ including their coefficients. The two candidate minima differ for every even $k$. Hence
$$
 v_2(D_k(t)-D_k(1-t))=v+\min(6,k+1).
$$
This is at least $2+v$, proving that both image balls coincide. On the opposite branch (1) gives the exact correction depth in (2). Every output in the indicated ball has exactly two preimages. This fold involves binary time and inverse-power parity. For the genuine $k=1$, [BC-1](https://github.com/femboy2112/SUCC/pull/646) yields an unscaled binary isometry of all times.

The binary zero-seed condition selects one positive inverse order, and this order distinguishes every binary time. Proving that its real winding tape visits each word at its predicted frequency still requires an occupation bound.

## A sharp Taylor law on the original arithmetic register

The positive inverse orders above are the **time derivatives of the actual first reciprocal**. Around every binary integer $n$, geometric expansion of each unit denominator gives
$$
 F_1(n+h)=\sum_{r\ge0}(-8h)^r F_{r+1}(n),\qquad h\in\mathbb Z_2 .
$$
Indeed every untranslated address has binary depth at most two, so $8h/a$ has depth at least one. The two series in the polynomial order and backward radial index may be interchanged by uniform convergence. The anchor valuation theorem at arbitrary time now gives
$$
 v_2\big([h^r]\,F_1(n+h)\big)=r-1\qquad (r\ge1).
$$
The exact binary power-series radius is 2. At any nonzero $h\in\mathbb Z_2$, the terms with $r\ge1$ have strictly increasing binary order $r(1+v_2(h))-1$. For integer clocks $n,n+h\ge0$, and degree $M\ge0$, this gives the exact original-register error
$$
 v_2\!\left(U_{n+h}(1)-\sum_{r=0}^M(-8h)^r F_{r+1}(n)\right)
       =(M+1)(1+v_2(h))-1.
$$
The coefficients for $r\ge1$ can be computed directly to any finite binary precision from the normalized backward blocks, with $(-8)^rF_{r+1}(n)=(-1)^r2^{r-1}D_{r+1}(n)$. At $M=0$ one recovers the genuine binary isometry. This controls low binary digits of the rational register; extracting the integer part requires its real ordering.

The corresponding real Taylor formula is
$$
 T_{n+h}(1)=\sum_{r\ge0}(-8h)^r T_n(r+1),\qquad |h|< n+1/8,\quad n\ge0 .
$$
Here the left side denotes the original future series extended to complex time. Each denominator expands geometrically, and the first future address $8n+1$ gives a simple pole at $h=-(n+1/8)$ from its lone term with weight $4/16$. All remaining future addresses are strictly larger and locally uniformly summable there, proving this precise radius. At $n=0$, $T_0(r+1)=1/4+O(4^{-r-1})$ by the weight of address one and the gap to address four. The same differentiation in chronological time exposes an expanding real radius and a fixed binary radius. Neither uses a functional equation exchanging positive and negative *exponents*.
