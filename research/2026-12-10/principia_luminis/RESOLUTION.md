# How much clock information can a small optical response hide?

## L14 · Finite bounds and the optimal power on compatible tables — PROVED LOCAL

Write $S=S_N$ for [L4](OPTICS.md), $T=T_N$ for [L12](LIMITS.md), $K=K(N)$. This comparison is at one horizon, before any stationary limit. It strengthens the elementary L12 comparison. With natural logarithms,

$$
S\le 2(16/15)^2\log16\,(1/16+K^2/N)\,T,\qquad
T\le 10 S^{1/9}.
$$

The first inequality uses the L1 clock counts. The second permits arbitrary joint laws at the active depths. Either statement transfers to the online score with $|T-B_N/N|\le r_N$. An upper estimate for $S$ is useful even when the entropy computation has too many sparse cells.

**Direct bound.** At a depth $k$ let $P$ be the joint probability table, $p,d$ its marginals, $D=P-pd^\top$, and $s_k=(M/(M-1))^2\|D\|_F^2$. Then $S=\sum_{k=1}^K2^{-k}s_k$. For each nonempty row apply the binary KL argument of L12 to the set on which the conditional probability exceeds its reference $d$. This gives $\|P_{i\cdot}/p_i-d\|_1^2\le2D_{\rm KL}(P_{i\cdot}/p_i\Vert d)$. Multiplying by $p_i^2$ and summing bounds $\|D\|_F^2$ by $2\max_i p_i\,I_N(F_k;W_k)$. L1 permits at most $k-1$ startup exceptions, so $\max_i p_i\le1/M+k/N$. Now $k/16^k\le1/16$ and $k\le K$. Sum after dividing and multiplying by $k\log16$.

**Reverse bound.** The total variation distance $\delta_k=\|D\|_1/2$ is at most $M\sqrt{s_k}/2\le2^{(9/2)k}\sqrt S/2$ by Cauchy–Schwarz. Couple $P$ and $pd^\top$ with mismatch probability $\delta_k$ by retaining their common mass. The entropy difference is bounded by the cost of the mismatch bit plus the full replacement label on mismatch. Since that difference is $I_N$,

$$
\frac{I_N}{k\log16}\le
\frac{h_2(\delta_k)}{k\log16}+2\delta_k
\le 3\sqrt{\delta_k}.
$$

Here $h_2$ uses nats. Indeed $-x\log x\le(2/e)\sqrt x$ and $-(1-x)\log(1-x)\le x$. If $S=0$ all tables are products. Otherwise take $J=\lfloor\log_2(1/S)/9\rfloor$. The terms through $\min(J,K)$ sum to at most
$3 S^{1/4}\sum_{k=1}^{J}2^{5k/4}\le 3 S^{1/4}2^{5J/4}/(1-2^{-5/4})$.
The remaining mass is at most $2^{-J}$. These bounds imply the displayed constant, including $J=0$.

**Why $1/9$ cannot be improved on this class.** Fix $J\ge1$. At depth $J$, take two uniform $4J$-bit labels with independent fair bits except that their most significant bit is shared. Lower-depth restrictions are product laws. Exactly one nonconstant pair of Walsh characters has nonzero covariance, equal to one. The joint information is $\log2$. For $N=256^J/2$, $K(N)=J$, so the full table is realizable by listing each allowed pair exactly once. One can impose the extended periodic permutation clock of L1 by assigning to each occurrence of a fixed row a different allowed column. All lower levels are reductions of the same records. Thus

$$
S=\frac{2^{-J}}{(16^J-1)^2},\qquad T=\frac{2^{-J}}{4J}.
$$

For any $p>1/9$, $T/S^p$ diverges with $J$. A clock and winding can hide their only shared bit in a single test at the newest depth. This is an exact limit of the **chosen weighting and family of compatible tables**. It is not a lower bound for the specific BBP source, for all observers, or for spacetime. A better power for the actual source must exploit a property these tables lack or change the detector. This gives a quantitative test of the proposal that causal complexity moves visible correlations out of reach.
