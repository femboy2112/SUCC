# Entropy, primitive innovation and changes of prime chart

Use [CH-1 to CH-4](CHARTS.md). All results below are local mathematical proofs. They are statements about empirical laws and changes of coordinates, with the literal seed held fixed.

## CH-5. A positive cost at every sufficiently fine resolution

For a circle law $\mu$ let $s_m$ denote its stochastic rounding law at resolution $m$ and $D_m=\log m-H(s_m)$, in nats. Here $D_m$ is a relative entropy, distinct from the energy $\mathcal D_m$ in CH-4. For $L$ of law $s_{bM}$ write $L=AM+C$, where $0\le A<b$ and $0\le C<M$. Let $U$ average the $b$ translations by multiples of $M$ on this grid. Put

$$
 K_M(\mu)=\operatorname{KL}(s_{bM}\Vert U s_{bM})=\log b-H(A\mid C).
$$

This is the actual branch entropy deficit of the **rounded** law. In particular, $0\le K_M\le\log b$. The law of $C$ is $s_M(T_*\mu)$ by CH-4. The entropy chain rule gives

$$
 D_{bM}(\mu)-D_M(\mu)=K_M(\mu)+H(s_M(\mu))-H(s_M(T_*\mu)). \tag{1}
$$

For invariant $\mu$ the last difference vanishes. For a completed shell $\mu_B$ its absolute value is at most $h_2(1/B)+(\log M)/B$ for $B\ge2$ by a one-endpoint coupling.

**Monotonicity.** $K_M(\mu)\le K_{rM}(\mu)$ for every positive integer $r$, without any stationarity. Stochastically round fine nodes at resolution $brM$ to coarse nodes at resolution $bM$. This Markov kernel sends the fine rounded law to the coarse one because the coarse interpolation hats are linear on every fine interval. It also intertwines the two translation averages, since each shift by $1/b$ sends nodes to nodes on both grids. Relative entropy contracts under this map. Explicitly, lift the two fine laws to joint fine/coarse laws by the common kernel. Their relative entropy is unchanged and equals the relative entropy of the coarse marginals plus their mean posterior relative entropy. This also quantifies the increment.

For invariant laws, $D_{b^l}$ is thus convex in the discrete index $l$. Its successive differences tend to $\log b-h$, where $h$ denotes the limiting per-digit entropy of the stationary base-$b$ tape with the half-open convention. Indeed block entropies are subadditive by stationarity, so their normalized limit exists, and stochastic rounding changes a block entropy by at most $\log 2$ (a single binary choice in either direction). Average the monotone bounded increments in (1). If $h=\log b$ then every fixed block has maximal entropy by subadditivity, forcing Haar. This argument makes no assertion of a stationary law for the literal tape itself.

**A finite lower bound on the cost.**

$$
 \boxed{K_M(\mu)\ \ge\ 4\mathcal D_{bM}(\mu)
 =4\left[\mathcal E_{bM}(\mu)-b^{-2}\mathcal E_M(T_*\mu)\right].} \tag{2}
$$

Indeed CH-4 identifies $\mathcal D_{bM}$ with the squared Green norm of the signed difference $s_{bM}-U s_{bM}$ on the grid. If the TV distance is $v>0$, the difference is $v$ times a difference of two probabilities by positive and negative parts. The Green feature diameter is $1/\sqrt2$, since the squared distance at separation $x$ is $2x(1-x)$. Averaging pair differences bounds the energy by $v^2/2$. The bound $2v^2\le K_M$ follows by projecting onto the positive set of that difference and using that binary relative entropy has second derivative $1/(p(1-p))\ge4$ in its first argument, with minimum zero at equality. At $v=0$ the result is immediate. No optimality of the factor four is assumed.

Now let $\widehat I_m(B)$ be the median chart information from CH-2 at resolution $m$. Set $\widehat I_1=0$. For every $bM\le B^\delta$ in the CH aperture,

$$
 \widehat I_{bM}(B)-\widehat I_M(B)=K_M(\mu_B)
 +O\left((B^{-\xi}+B^{-1})\log(2B)\right). \tag{3}
$$

The same holds for the information increment of every individual good chart simultaneously. Taking the median separately is allowed because each quantity is close to a common scalar on a strict majority. No fixed chart is guaranteed good across shells.

Suppose $J(\mu_B)\ge\eta>0$ on some subsequence. The primitive sum at full resolution is at least $(1-b^{-2})\eta-O(1/B)$ by CH-4. Then **at every resolution** $M$ in (3) the empirical increment is at least

$$
 4(1-b^{-2})\eta-\frac{2}{bM}
 -O\left((B^{-\xi}+B^{-1})\log(2B)\right).
$$

Here we used the sharp uniform bound after CH-3 (4a). Each observed information increment also has an exact nonnegative decomposition. For nested bins $U',V'$ refining $U,V$ in the same chart, the chain rule gives

$$
 I(U';V')-I(U;V)=I(U';V\mid U)+I(U;V'\mid V)+I(U';V'\mid U,V).
$$

Thus at least one of these three terms must pay a third of any positive lower bound. This lower bound pays the rounding cost just once. Thus persistent bias cannot be financed by isolated jumps of information at a few deep resolutions. It would force a positive increment at every sufficiently fine level within the aperture on those shells. For the constant lock $K_M=\log b$ and $\mathcal D_{bM}=(1-b^{-2})/6$ at every level, whereas both quantities vanish for Haar.

**A single moving test.** For any $M_B\to\infty$ with $bM_B\le B^\delta$, the vanishing of (3)'s left side suffices for normality. At a preassigned rapidly growing resolution the converse has not been used. With the quantifier **there exists** such a schedule the converse is true. For every fixed $M$, normality makes both rounded laws converge to uniform by continuity of the hats, so the increment tends to zero. A diagonal schedule can increase $M_B$ slowly enough. Equivalently,

$$
 \pi\text{ normal in base }16\quad\Longleftrightarrow\quad
 \liminf_{l\to\infty}\limsup_{B\to\infty}
 [\widehat I_{b^{l+1}}(B)-\widehat I_{b^l}(B)]=0 .
$$

**Hostile order of limits.** Even the rounded-law increment can tend to its maximum on a normal tape if the depth is prescribed. On dyadic shells take any $M_B=b^{l_B}$ with $l_B\to\infty$, $l_B=O(\log B)$. Fill positions $B+2,\ldots,2B+1$ by repeating a prefix of length $k_B=\lfloor\sqrt{l_B}\rfloor$ of a normal reference, truncating the final copy. This new tape is normal by the same complete-copy argument as [ST-4](STRIDES.md). The infinite periodic orbit for this shell has denominator dividing $b^{k_B}-1$, hence distinct points are separated by at least its reciprocal. For large $B$ this exceeds $2/M_B$. At each of the two resolutions $M_B,bM_B$ the stochastic rounding neighborhoods of distinct orbit points are disjoint. Its rounded entropy equals orbit entropy plus the mean binary entropy of the within-cell fraction. That mean is unchanged under refinement by $b$ by invariance. The periodic increment is therefore exactly $\log b$. At either resolution the actual rounded histogram differs from this one by $O((k_B+l_B)/B)$ in TV. Incomplete periods cost $O(k_B/B)$. An endpoint with $j$ digits remaining differs from its periodic phase by at most $b^{-j}$, costing at most $\min(1,bM_B b^{-j})$ in TV by linear interpolation. Sum and divide by $B$. Entropy continuity now gives $\log b-o(1)$ for the actual rounded increment. This is a comparison tape, with no assertion of the selected arithmetic boundary. It shows why fixed depth before the shell limit matters.

These tests include all dyadic shells as a valid choice of $B$. The missing upper bound is explicit. A sufficient estimate would control even one growing level of the actual shared information increment. Neither the capacity of a communication channel nor its stability supplies this estimate.

## CH-6. The exceptional chart fraction is smaller than every inverse power at fixed resolution

Keep $Q$ and allow an arbitrary subset of the $m=|\mathcal P|$ old primes to be retained, always using the full formula of CH-1 for the resulting divisor. All $2^m$ charts represent the same rational terminal $R_N$ and the same completed source up to the uniform error in CH-1 (1). In particular arbitrarily many retained primes introduce no accumulating error in that formula.

Fix any positive integer $k$, and start at **any** vertex of this cube. For each destination obtained by toggling exactly $k$ coordinates, the new primary is the starting primary plus a signed sum of its $k$ local characters in phase coordinates. The signs are fixed by the starting vertex. For two distinct destinations, subtraction cancels the arbitrary starting primary and leaves a nonempty symmetric difference of at most $2k$ primes. For every frequency $0<|j|<R<B$ the remaining coefficients are units at their primes. Therefore AR-1 at sparsity $2k$ gives the same Gram bound in CH-1, uniform in the starting vertex. The rest of that argument is unchanged. At most $\lceil B^\epsilon\rceil$ destinations in each sphere fail the common TV bound, now with exponents allowed to depend on $k$.

A bad destination is intrinsic to the chart because the comparison law and its numerical threshold are independent of the starting vertex. Each bad destination is reached from exactly $\binom m k$ vertices. Double counting gives

$$
 \frac{\#\{\text{bad charts}\}}{2^m}\le
 \frac{\lceil B^\epsilon\rceil}{\binom m k}.
$$

Consequently for every fixed $M$ and fixed positive tolerance, the fraction violating (2) of CH-1 is $O_A(B^{-A})$ for **each** fixed $A>0$ by choosing $k>A+2$. This is a counting statement. No random chart is being taken as a model of π. At a polynomially increasing resolution the exponents must be chosen for the desired $k$. The same counting works on a fixed-cardinality slice with $l$ retained primes by swapping $r$ in and $r$ out, using degree $\binom l r\binom{m-l}r$ and AR-1 at sparsity $4r$ whenever this degree is at least $\lceil B^\epsilon\rceil$.

**Boundary.** All those comparisons allow the same arbitrary diagonal signal. An exponentially rare distinguished chart could also fail the joint approximation. This counting argument cannot discard the hard origin. Even knowing (2) of CH-1 for every chart would leave the diagonal law $s_M$ to control. The next falsifiable target is the upper bound in (3) under the actual root constraint, tested against the matched-denominator comparison of [O1](OBSTRUCTION.md).
