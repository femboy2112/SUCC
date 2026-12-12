# A finite inverse construction for the escape subspace

**X1–X5 · DISCLOSED / local proofs.** [H4](HOLONOMY.md) controls tails in the size of the source, with no uniform cutoff on unrestricted inverse depth. Stopping at the first *height* exit instead gives a uniform finite depth, an exact transfer on successive records, and trace-norm convergence to an operator supported on the escape kernel. This construction retains mergers and never deletes an edge because the next label looks too large.

## X1. Exact finite depth

Use the unpinned slope convention of H1 with $a>1$. For an integer cutoff $R\ge1$ and $z\le R$ put $i_R(z)=\inf\{i\ge0:T^i z>R\}$. Keep the first hit of this exterior. Its label $y$ must be $2\bmod3$ with $R<y\le (3R+1)/2$. For $z>R$ assign time zero and $y=z$. Set
$$
 c_{R,y}(z)=y^{-a/2} A_{i_R(z)}(z)^{a/2}
$$
on a finite exit at $y$, zero otherwise. Here $A_j=3^{s_j}2^{-j}$ uses the first $j$ parity bits. Define $C_R$ to have these columns, indexed by all $y>R$. The infinite tail beyond the possible exits is just diagonal. Columns have disjoint supports. For $z\le R$ each finite exit path has distinct inputs, or a repeated label would preclude exit. By [F1](FLOOR.md), all such paths have
$$
 i_R(z)\le R_{\lceil\log_2 R\rceil}
 \ll R^h/\sqrt{1+\log_2 R},\qquad h=H_2(\log_3 2)<1. \tag{16}
$$
This is a uniform depth bound for the stopped problem, independent of the source and the exterior label. The actual computation can start at each allowed $y$ and apply $u\mapsto 2u$ and, only if $u=2\bmod3$, $u\mapsto(2u-1)/3$. Retain only interior predecessors and multiply by the corresponding slope to power $a/2$. No interior label is reached twice, since its first exit has unique time and destination. The forward and backward recursions thus compute the same finite matrix, with at most $R$ interior entries in total. This does not bound the time to a return from the exterior.

## X2. Eliminate one label at a time

Set $C_0$ to the diagonal $z^{-a/2}$. For $w\ge1$ define $P(w)$ as the first label strictly greater than $w$ reached starting at $w$, or a cemetery symbol if none is reached. Use (16) to decide this. For a finite new record $v=P(w)$ at step $j$, write
$$
 t_w=(wA_j(w)/v)^{a/2}
 =\prod_{\substack{i<j\\T^iw\ \mathrm{odd}}}
 (1+1/(3T^i w))^{-a/2}\in(0,1).
$$
Use $t_w=0$ at the cemetery. Let $M_w=\|c_{w-1,w}\|^2$. Increasing the cutoff from $w-1$ to $w$ affects just the column at $w$ and, if it exists, the destination column. Delete the former and add it multiplied by $t_w$ to the latter. Indeed an old first exit above $w$ stays unchanged. Each old exit at $w$ continues by the same fixed path. Normalizing by the new target supplies exactly $t_w$. The old supports are disjoint, so for $K_R=C_RC_R^*$ we have
$$
 \boxed{\begin{aligned}
 M_v&=v^{-a}+\sum_{\substack{w<v\\ P(w)=v}} t_w^2 M_w,\\
 \operatorname{Tr}K_R&=\zeta(a)-\sum_{w=1}^R(1-t_w^2)M_w.
 \end{aligned}} \tag{17}
$$
In particular the trace decreases. The operator need not decrease in quadratic-form order because merging two columns creates cross terms. Every edge of this record graph goes strictly upward, with $P(w)\le(3w+1)/2$ if finite. $M_w$ is a computable finite sum. The one-step record at 1 is legal since this graph is unpinned.

## X3. A trace-norm limit retaining exactly the escaping components

Write $h_{\mathcal C}(z)=z^{-a/2}e^{-aJ(z)/2}1_{\mathcal C}(z)$ as in H3, with natural logarithms in $J$. Then
$$
 \boxed{\lim_{R\to\infty} K_R =
 K_\infty =\sum_{\mathcal C\ \mathrm{escaping}}
 |h_{\mathcal C}\rangle\langle h_{\mathcal C}|}
 \qquad\text{in trace norm}. \tag{18}
$$
In particular the support projection of $K_\infty$ is precisely the null projection of the unpinned **slope** Laplacian. $K_\infty$ itself need not be a projection.

For each fixed $z$ the row has at most one nonzero coefficient, bounded by $z^{-a/2}$ by the product formula in X2. It eventually vanishes if the orbit is bounded. On escape the time to exit tends to infinity, and the coefficient tends to $h_{\mathcal C}(z)$ by D4. Two fixed inputs in an escaping component eventually share their first exterior label, since their futures merge after finite initial strings. Distinct components cannot share that label. This proves entrywise convergence of the Gram matrices. The candidate limit series converges in trace norm by the sum of the squared norms, at most $\zeta(a)$. H3 identifies its support.

For $Q$ the projection on $z\le Z$, each of the operators in (18), including the limit, satisfies
$$
 \|K-QKQ\|_1\le2\sqrt{\zeta(a)Z^{1-a}/(a-1)}. \tag{19}
$$
Indeed factor $K=CC^*$, expand the difference as $(I-Q)CC^*+QCC^*(I-Q)$, and use the Hilbert–Schmidt product bound with $\|(I-Q)C\|_2^2\le\sum_{z>Z}z^{-a}$. Finite blocks converge in trace norm by their entries. Now let $Z$ increase. This proves (18) without assuming that truncation and a singular resolvent limit commute. Estimate (19) controls a **source truncation**, with no rate in $R$ for the retained block.

## X4. Where a new estimate would decide the issue

On each dyadic shell,
$$
 \sum_{X\le w<2X} M_w \ll_a X^h/\sqrt{1+\log_2 X}.
$$
Indeed a fixed start contributes at most $z^{-a}$ per record. All record labels up to $2X$ occur on a simple list, counted by F1 (stop at the first repeat), then sum over $z$. Hence the weighted series $\sum M_w w^{-s}$ converges for $s>h$. On the other hand **one escaping start** forces an infinite chain of records of mass at least $z^{-a}e^{-605a/3}$ at every vertex, by D4. Each sufficiently large dyadic shell contains a vertex of that chain because the growth factor is below two once $w>1$.

More precisely
$$
 \limsup_{w\to\infty}M_w=
 \max\big(\{0\}\cup\{\|h_{\mathcal C}\|^2:\mathcal C\text{ escaping}\}\big). \tag{20}
$$
For the lower bound follow the records of one escaping source. Every fixed source in its component eventually joins those records, and the tail is dominated by $\sum z^{-a}$. For the upper bound a sequence with masses bounded below must draw on some fixed source along a subsequence, by the same summable tail. Its records force escape and the preceding limit applies. The maximum exists because the squared norms sum to at most $\zeta(a)$.

A useful next arithmetic objective is a sublogarithmic bound on $\sum_{w\le X}M_w^p$ for **one** fixed finite $p\ge1$. It would exclude every escaping source by the dyadic chain argument. For $p=2$ this counts two sources sharing a record, including equal sources. The test should first separate the diagonal and distinct-source terms. The diagonal already includes the persistent contribution of any one escape. Dropping it would require a comparison, which X5 supplies. The present upper bound is polynomial. Even vanishing of (18) would still require a separate exclusion of nontrivial cycles.

**Controls.** A new cycle at 3 is invisible to the limiting escape operator, but visible to the original pinned kernel. Doubling instead of halving the powers of two gives an escaping chain with persistent mass when its multiplier is also changed to two. A finite radius then sees prefixes of that chain. Treating a boundary exit as a proof of escape would give false positives on ordinary Mersenne starts. See [exit.py](exit.py) and [exit.json](exit.json) for exact forward, backward and record-transfer comparisons.

## X5. Charge every diagonal term to two distinct sources

In fact the diagonal can be tested using just pairs that merge at an arbitrarily prescribed finite delay. Fix $d\ge0$, $w\ge1$, and write $m(z)=|c_{w-1,w}(z)|^2$ for the individual contributions to $M_w(a)$. Thus $\sum_z m(z)^2=M_w(2a)$. Consider only the pairs
$$
 r=2^{d+1}y,\qquad s=2^d(2y-1)/3,\qquad y\equiv2\bmod3,\qquad r<w .
$$
Their first $d$ steps halve. At time $d$ they have opposite parity and meet at $y$ at time $d+1$. The assertion concerns synchronous time. At unequal dates even this pair can overlap when $y=2$, which contributes zero since $w>4$ on those pairs. Define
$$
 B_{w,d}=\sum_{\text{these pairs}} m(r)m(s).
$$
We have the uniform estimate
$$
 \boxed{2B_{w,d}\le M_w(2a)\le
 \frac{4(3\cdot2^{2d+2})^a}{1-2^{-2a}}\,B_{w,d}
 +(16\cdot2^d)^{2a}w^{1-2a}.} \tag{21}
$$
The error is summable over all records for every $a>1$.

For the lower bound all $r$ are different and all $s$ are different, with distinct binary valuations between the two sets. Apply $2uv\le u^2+v^2$. For the upper bound discard $z>w/(16\cdot2^d)$ at the stated cost using $m(z)\le z^{-a}$ and at most $w$ labels. Write each remaining source as $2^j u$ with $u$ odd. Put $x=u$ unless $3\mid u$, in which case take $x=T(u)$. Thus $x\le 2u$ is a unit modulo 3. Take $y=x$ or $2x$, whichever is 2 modulo 3. Now $r\le 8\cdot2^d u<w$. All these short connecting paths precede the record without crossing it. By following the actual coefficients,
$$
 m(z)=2^{-aj}m(u),\qquad
 m(u)\le (3/2)^a m(x),\qquad m(x)\le2^a m(y),\qquad
 m(r)m(s)=\left(3/2^{2d+2}\right)^a m(y)^2.
$$
Each $y$ has at most two choices of $x$, each $x$ at most two choices of $u$. Sum the squared bound over $j$ to obtain (21). In particular a sublogarithmic bound on $\sum_{w\le X} B_{w,d}$ at **one fixed delay** would suffice to exclude escape. This does not require estimates on unrelated source pairs. Conversely, the constructed pairs share a deterministic suffix, so an independent-pair probability estimate would be unjustified. The constant grows with $d$. This construction pays for the missing diagonal and gives no free decorrelation at large delay.
