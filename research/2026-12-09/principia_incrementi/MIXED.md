# The interaction of the two newest digits controls the full increment

**MX-1 through MX-5 · PROVED LOCAL.** Use base $b=16$. In the prime charts of [CH-1](../principia_interferentiae/CHARTS.md) we used to know that at least one of three terms pays for persistent bias. In fact **the last term must always pay**. The proof works even on histograms with zeros. Its constants are independent of the number of bins. We give a second test using just three adjacent rounded masses at a time.

## MX-1. Exact statement and orientation

For a probability $\mu$ on the circle put $T(x)=bx\bmod 1$, $\tau=\operatorname{TV}(\mu,T_*\mu)$ and $M\ge1$ an integer. Let $s_m$ round $mx$ linearly to its two adjacent integers modulo $m$, and write

$$
 p=s_{bM}(\mu),\quad q=s_M(\mu),\qquad
 q_k=\sum_{|u|<b} w_u p_{bk+u},\quad w_u=1-|u|/b .
$$

Indices are cyclic. The coarse hats are linear between fine nodes, giving this composition including at $M=1$. The weights sum to $b$, and the weights on each fine node across all contributions sum to one. Use nats and define $D_m=\log m-H(s_m)$, $\Delta=D_{bM}-D_M$.

In the ideal fine chart take
$\Pr(U'=i,V'=j)=p_{i+j+1}/(bM)$, $0\le i,j<bM$.
Coarsen by integer division by $b$ to $U,V$. For $k=U+V+1\bmod M$ the conditional table of the two remainders $r,s$ is

$$
 H^k_{rs}=\frac{p_{bk-b+1+r+s}}{bq_k},\qquad 0\le r,s<b.
$$

Indeed the offsets have multiplicities $bw_u$. Each coarse pair has mass $q_k/M$, so the total weight for $k$ is $q_k$. Skip zero tables. The marginals at each resolution are uniform. By the chain rule and exchange symmetry,

$$
 \Delta=2I(U';V\mid U)+C,\qquad
 C=I(U';V'\mid U,V)=\sum_k q_k\operatorname{KL}(H^k\Vert H^k_1\otimes H^k_2).
$$

Here $H^k_i$ denote the marginals. For $a_j=\sqrt{p_j}$ put

$$
 G=\sum_j(a_{j+1}-a_j)^2,\qquad
 L=\sum_j\frac{(p_j-a_{j-1}a_{j+1})^2}{p_{j-1}+p_j+p_{j+1}},
 \qquad 0/0=0 .
$$

With $\alpha=(b^2-1)/6$, $d_*=b-1-2\sqrt\alpha>0$ the quantitative result is

$$
 \boxed{\quad
 L\le\frac{8b}{7}C,\qquad
 C\le\Delta\le 4(1+\log b)\alpha G,\qquad
 G\le\frac{16\tau+34b^2\alpha L}{d_*^2}.\quad} \tag{1}
$$

The constants are deliberately loose. For the completed shell $\mu_B$ of CH-1, $\tau\le1/B$ by cancellation of the common clocks. The same proof actually needs only $\operatorname{TV}(q,s_M(T_*\mu))\le\tau$.

## MX-2. Relative entropy detects adjacent minors

Form $W^k_{rs}=a_{bk-b+1+r+s}$. Approximate it by the rank-at-most-one matrix with entries $\sqrt{bq_k H^k_1(r)H^k_2(s)}$. Its squared Frobenius error $E_k$ satisfies

$$
 \sum_k E_k\le b C .
$$

Indeed $\sum(\sqrt P-\sqrt Q)^2\le\operatorname{KL}(P\Vert Q)$ by $-\log t\ge1-t$ applied to $\sqrt{Q/P}$ on the support of $P$. At $q_k=0$ take both matrices zero.

Assign the fine centers $j=bk+u$ with $-7\le u\le8$ to $k$. The adjacent square with rows $(a_{j-1},a_j)$ and $(a_j,a_{j+1})$ occurs at least seven times in $W^k$, since its top left indices sum to $b-2+u$ in $\{0,\ldots,b-2\}^2$. Its determinant squared is the product of the squared singular values. The larger squared singular value is at most twice the denominator in $L$. The smaller one is bounded by the squared error on this patch, by testing the matrix on a unit vector in the kernel of the approximant. Each entry participates in at most four adjacent squares. Summing yields $7L\le8\sum_k E_k$.

## MX-3. A cyclic second difference estimate

We need a bound that rules out locally geometric sequences with changing slope. For **any** cyclic nonnegative vector $a$,

$$
 D^{(2)}:=\sum_j(a_{j-1}-2a_j+a_{j+1})^2\le17 L,
 \qquad p_j=a_j^2. \tag{2}
$$

To prove it put $x=a_{j-1}$, $y=a_j$, $z=a_{j+1}$, $d=x+z-2y$, $m=xz-y^2$, $S=x^2+y^2+z^2$ and $W=(x+y)(y+z)$. Expansion with $F(x,y)=(y-x)^3/(x+y)$ gives

$$
 F(y,z)-F(x,y)=d^2-2m(yd+m)/W.
$$

Work first with strictly positive entries. If $x+z\le4y$, the subtracted term is at most
$d^2/2+2m^2(1/W+y^2/W^2)$ by Young's inequality. For $s=(x+z)/y\in[0,4]$,

$$
 2S(1/W+y^2/W^2)\le 2(1+s^2)(2+s)/(1+s)^2\le17/2.
$$

The last inequality follows from $9+30s+9s^2-4s^3\ge9+30s-7s^2\ge0$.
If $x+z>4y$ then $0\le(yd+m)/W\le1$ and $S/d^2\le17/4$. Use
$2|m|\le d^2/2+2m^2/d^2$. In both cases

$$
 d^2\le2[F(y,z)-F(x,y)]+17m^2/S.
$$

Sum cyclically to cancel the flux. Continuity gives the result with zeros, since the homogeneous degree-two expressions vanish at the origin of their arguments.

## MX-4. The expanding map supplies the missing first difference

Let $g_j=a_{j+1}-a_j$, $h_k=\sqrt{q_k}$, $\ell_k=\sqrt b\,a_{bk}$, and $\nabla$ the cyclic forward difference. Two bounds are

$$
 \|h-\ell\|_2^2\le\alpha G,\qquad
 R^2:=\sum_{k=0}^{M-1}\sum_{i=0}^{b-1}(g_{bk+i}-\bar g_k)^2\le\alpha D^{(2)},
 \qquad \bar g_k=b^{-1}\sum_{i=0}^{b-1}g_{bk+i}.
$$

Here $0\le k<M$, $0\le i<b$. For the first, the reverse triangle inequality on weighted vectors gives the upper bound $\sum_{k,u}w_u(a_{bk+u}-a_{bk})^2$. Apply path Cauchy–Schwarz. Edge $bk+j$, $0\le j<b$, gets coefficient
$\sum_{u=j+1}^{b-1}u w_u+\sum_{u=b-j}^{b-1}u w_u=\alpha$
by symmetry of $u w_u$ about $b/2$. For the second, express each block variance as $1/b$ times the sum of pairwise squared differences over $i<j$. Apply path Cauchy–Schwarz again and use $b^{-1}\sum_{0\le i<j<b}(j-i)=\alpha$.

Folding gives $\widetilde q_k=\sum_{j\equiv k\bmod M}p_j=s_M(T_*\mu)_k$.
The reverse triangle inequality on these fibers gives
$\|\nabla\sqrt{\widetilde q}\|_2\le\sqrt G$, pairing fine indices by a unit shift even at the wrap. Thus $\|\nabla h\|_2\le\sqrt G+2\sqrt{2\tau}$ by the TV bound. The block orthogonal decomposition gives the exact identity

$$
 b^2G=\|\nabla\ell\|_2^2+b^2R^2 .
$$

Taking roots, using $\|\nabla\|\le2$, and moving $(1+2\sqrt\alpha)\sqrt G$ to the left gives
$d_*\sqrt G\le2\sqrt{2\tau}+b\sqrt{\alpha D^{(2)}}$. Square with factor two and apply (2). This is where approximate stationarity enters.

To finish (1), set $\Phi(x)=x\log x-x+1$. Directly,

$$
 \Delta=\sum_{k,u}w_u(q_k/b)\Phi(bp_{bk+u}/q_k).
$$

The argument is at most $b^2$ since $w_u\ge1/b$. The function $\Phi(y^2)$ and its derivative vanish at 1, and its second derivative is $4(1+\log y)\le4(1+\log b)$ for $0<y\le b$. Hence

$$
 \Delta\le 2(1+\log b)\sum_{k,u}w_u(a_{bk+u}-\sqrt{q_k/b})^2
 \le4(1+\log b)\alpha G.
$$

For the last step the squared error about the weighted root mean square is at most twice the variance, since the mean lies between zero and the root mean square. Bound the variance by the cost about $a_{bk}$ computed above.

## MX-5. Actual arithmetic consequence and quantifiers

On the completed shell of [CH-5](../principia_interferentiae/INCREMENTS.md) write $\widehat C$ for the median **actual** conditional information over the old primes at fine resolution $bM$. Let $\widehat\Delta$ be the difference of the two resolution medians of actual mutual information. In the CH-1 aperture $bM\le B^\delta$, with $e_B=(B^{-\xi}+B^{-1})\log(2B)$,

$$
 |\widehat C-C|+|\widehat\Delta-\Delta|+|K_M-\Delta|\ll e_B,\qquad
 K_M\ll_b \widehat C+e_B . \tag{3}
$$

Indeed the fine joint law controls every coarsening by TV contraction. Conditional mutual information is a sum of four signed entropies on alphabets of size at most $(bM)^2$. The CH-1 TV bound therefore costs $O(B^{-\xi}\log(2B))$ by entropy continuity simultaneously on a strict majority. Each median separately inherits its ideal comparison. The endpoint correction in CH-5 is at most $h_2(1/B)+(\log M)/B$. The last assertion now follows from (1).

For example $4(1-b^{-2})J(\mu_B)\le K_M+2/(bM)+O(1/B)$ by CH-4 and CH-5. Thus if the Green score stays above any $\eta>0$, the two newest digits retain positive conditional information at **every** sufficiently large admissible resolution on those shells, also in every good chart. With $B$ ranging over dyadic shells, the following are equivalent by (1), (3) and CH-5.

1. $\pi$ is normal in base 16.
2. For **some** $M_B\to\infty$ with $bM_B\le B^\delta$, $\widehat C(B,M_B)\to0$.
3. For some such schedule $L(B,M_B)\to0$. The same holds replacing $L$ by $G$.

Necessity uses convergence at each fixed depth followed by a slow diagonal schedule. For general tapes the hostile example in CH-5 rules out upgrading the rounded-law argument from “some” to “every”. No control of the two other chain rule terms is required as an extra hypothesis.

**A complementary upper bound on pooled clocks.** Apply [EN-9](ENTROPY.md) on its own longer interval and aperture. In each of its good charts the exact chain rule gives
$\sum_{l<j}(C_l^{\rm obs}+A_l^{\rm obs}+B_l^{\rm obs})\le j(\log b-c_2\log B/(7B))$,
where the last two terms at each level are the one-sided conditional informations of CH-5 and $C_l^{\rm obs}$ conditions on both coarse bins. All three terms are nonnegative. This gives an upper bound on the mean fresh interaction even before any idealization. EN-7 conditions on **remainders** modulo $M$ whereas MX-1 coarsens by **division** by $b$. They must not be interchanged when $M>1$.

**A signed version at a cost of one level.** The unnormalized signed sum
$L_s=\sum_j(p_j-a_{j-1}a_{j+1})=\tfrac12\sum_j(a_{j+2}-a_j)^2$
is nonnegative. By contraction of squared square-root distance under the coarse hat kernel and a path of $b/2$ two-step shifts,
$G(q)\le\sum_j(a_{j+b}-a_j)^2\le b^2 L_s/2$, writing $G(q)$ for the same gradient on the coarse law. For $b\mid M$ this controls $\Delta$ at $M/b$ by MX-4. Conversely $L_s\le2G$. This gives another equivalent existence test with $b\mid M_B$. An alternating fine law supported uniformly on even indices has $L_s=0$ and $\Delta=\log2$, so omitting the level loss for arbitrary laws fails. The example has no invariance guarantee.

## Failed shortcut and the next falsifier

**REFUTED.** Two neighboring tables alone need not control the intervening slope by their rank-one errors and the change in their masses. On $-b+1\le j\le2b-1$ take $a_j=\lambda^{\min(j+b-1,2b-1-j)}$ for $0<\lambda<1$, zero pad on a cycle with $M\ge4$, then normalize in $\ell^2$. By reflection $q_0=q_1$. Each of $W^0,W^1$ has a geometric rank-one approximation with squared error $O_b(\lambda^{2b})$, by extending its outer geometric tail through the overlap. Yet the edge $0\to1$ alone costs $\gg_b (1-\lambda)^2\lambda^{2b-2}$ in squared slope. Their ratio diverges. The same holds for the particular errors of MX-2. Rescale each geometric approximant to the Frobenius norm of the table, at most doubling the error. Its row and column norm vectors are each within the new error of the true ones by the reverse triangle inequality. Replacing these two factors in their outer product divided by the common norm costs at most twice that new error, yielding the canonical approximant. Equation (2) keeps the boundary flux until the full cycle is available.

**OPEN.** Bound the sum $L$ for the authenticated source. In particular $L$ includes triples with tiny central mass between two large neighbors. Small absolute errors in unweighted minors do not suffice. The [finite replay](mixed_probe.py) keeps zeros, the wrong parity, the opposing tails and a rational BBP leader separate. None of the inequalities above forces decay for the zero seed.
