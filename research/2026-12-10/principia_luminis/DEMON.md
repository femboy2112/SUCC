# Is the talisman paying for itself?

## L10 · A single causal comparison of two observers — PROVED LOCAL

A predictor that can evaluate the entire source can simply compute the next register. That works for any computable sequence. To measure what the clock contributes, compare two specified prediction rules with the same training prefix. We quantify description length in nats. This gives the demon a falsifiable operational meaning without treating a bit as a joule.

At fixed depth $k$, abbreviate $(F_k(n),W_k(n))=(i,j)$, $M=16^k$. The forced label is available before the winding is scored. Keep the contingency table $C$ and margins $c,d$ from clocks strictly before $n$. Two normalized probability assignments to the arriving winding are

$$
q_0(j)=\frac{d_j+1}{n-1+M},\qquad
q_1(j\mid i)=\frac{C_{ij}+1}{c_i+M}.
$$

The first observer learns the marginal. The second also resolves the forced register. Both retain data, neither changes the source, and both assign nonzero mass to unseen labels. These are the classical add-one predictors. The clock-assisted saving for the revealed symbol is $\ell_{n,k}=\log(q_1/q_0)$. It can have either sign.

**Pathwise identity and regret.** For a vector of counts $v$ totaling $t$ let

$$
L(v)=\frac{(M-1)!\prod_j v_j!}{(t+M-1)!}.
$$

Multiplying the scores in chronological order gives

$$
\sum_{n=1}^N\ell_{n,k}=\log\frac{\prod_i L(C_{i\cdot})}{L(d)},\qquad
\left|\sum_{n=1}^N\ell_{n,k}-N I_N(F_k;W_k)\right|
\le (M+1)(M-1)\log(N+M).
$$

Indeed $L(v)$ is the integral of multinomial word likelihood over the uniform probability simplex (integrate one variable at a time using the integer beta integral). It is at most the maximized word likelihood $\exp(-t H(v/t))$, with value one on an empty row. Also it is the reciprocal of the product of the number of possible types $\binom{t+M-1}{M-1}$ and the type class size $t!/\prod v_j!$. The latter is at most $\exp(t H(v/t))$ since the whole class has probability at most one under its own frequency law. This gives the bound after summing rows and the marginal. No independence, random stopping rule, or absence of overlapping digits is needed. This derivation also explains the familiar finite-histogram bias of plug-in information.

**One continuing observer.** Activate depth $k$ from $n_k=256^{k-1}$ onwards, replaying earlier marked data to initialize counts but taking no retrospective credit. Use the same $K(n)$ as L4. Form the signed cumulative advantage

$$
B_N=\sum_{n=1}^N\sum_{k\le K(n)}
\frac{2^{-k}}{k\log16}\ell_{n,k} .
$$

Then on **every** input

$$
\frac{B_N}{N} =
\sum_{k\le K(N)}\frac{2^{-k}}{k\log16} I_N(F_k;W_k)
+O\left(N^{-1/8}\log(2N)\right).
$$

At depth $k$ the missing startup scores have absolute sum at most $n_k\log(N+M)$ since both probabilities lie in $[1/(N+M),1]$. Also $M^2=256^k$ and $M\le16\sqrt N$ when active. The combined unnormalized error is at most a constant times $\log(2N)\sum_{k\le K(N)}128^k=O(N^{7/8}\log(2N))$. This error tends to zero after normalization irrespective of the arithmetic. The fixed-depth information terms on the right are nonnegative and their normalized tail is bounded by $\sum_{k>k_0}2^{-k}$. Mutual information is continuous on each fixed finite simplex, equals zero precisely at product laws, and [L3](QUOTIENT.md) applies. Hence

$$
\boxed{\qquad \pi\ \text{normal in base 16}
\quad\Longleftrightarrow\quad B_N/N\longrightarrow0 .\qquad}
$$

This is a genuine online score. Each step uses only the past, the current permitted clock and then the revealed symbol. An implementation paying for high resolution can cache all tables up to the active depth in $O(\sum_{k\le K}16^{2k})=O(N)$ count slots plus growing bit widths and the source or its replay. One can track the score with rational likelihood factors before taking logs. No autonomous energy bound or optimality against all algorithms follows.

**False friend and control.** When $W_k=F_k$ for all $k$, every fixed label is uniformly distributed in the limit. Both books can keep operating forever. The first pays the full symbol cost, while the second eventually predicts each row. The normalized advantage tends to $\sum_k2^{-k}=1$ by the same bound. At the opposite extreme $W_k\equiv0$ gives zero information advantage although its marginal is degenerate. This second fabricated comparison violates L1–L2 as a completed radix history with the specified clock. It shows exactly why the empirical arithmetic joining is needed in L3. The abstract prediction experiment alone cannot turn independence into a proof about any arbitrary stream.

## L11 · A conditional momentum law and the unpaid step

Suppose a separate physical implementation proves for **this** protocol that the observer reservoir $P_N\ge0$ obeys

$$
P_N=P_0+R_N^{\rm in}-\lambda B_N+e_N,\qquad
\lambda>0,\quad R_N^{\rm in}=o(N),\quad e_N=o(N).
$$

This is a cumulative **signed** balance in consistent units. It allows refunds and a finite initial charge. It implies $\limsup B_N/N\le0$. L10 supplies $\liminf B_N/N\ge0$, so normality follows. The same conclusion holds with an upper bound on $P_N$ by that right side. A positive overhead in the debit can only strengthen this sufficient implication.

**Boundary.** A log-score saving is not an irreversible debit by definition. A device could use it to save work, or maintain a reversible record, or receive an extensive supply. For a literal countermodel outside that balance, let an advancing clock copy its current symbol by modular addition into a fresh blank record, preserve the source, and then uncompute a scratch register. Each finite map has an inverse, the scratch state returns exactly, and the locked input still earns limiting advantage one. The open tape and timing are resources. This construction does not realize a cyclic heat engine. Its logical state transitions supply no positive lower bound on dissipated work. Likewise the exact matter cycles in L5 have a finite unweighted focusing integral even on the lock.

The result isolates two distinct questions. Can the observer keep sorting? Yes on both controls. Does the actual winding allow the clock to earn an extensive *additional* predictive advantage? That is the remaining mathematical question. A proof could bound this signed likelihood ratio directly, with no thermodynamic premise. In a physical proof one would first have to derive the sign, calibration, source of work, memory reset and absence of extensive replenishment independently of the desired conclusion.
