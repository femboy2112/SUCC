# ST10 · One measurement per clock, almost quadratic bin resolution

**Proved here.** On each date run ST5 once, with the independent tapes specified in [TRIAD](TRIAD.md). Use either the original or the attenuated primitive circuit. The phases may be *any* prescribed sequence. Let $f_i$ denote the resulting date-specific contrast ($f_{x_i}$ or $Q_bf_{x_i}/2$). For an integer $B$ use $i\in[B,2B)$ and let $\bar f=B^{-1}\sum f_i$. Retain only $O_i=F_i A_i$ and the bin $J_i=\lfloor m t_i\rfloor$ of the analog mark. The same tape can be requantized for successive shells. Define the signed coincidence statistic

$$
 C_{B,m}=\frac m{B^2}\sum_{i\ne j} O_i O_j\,1_{J_i=J_j}.
$$

For any integers $m=m_B\to\infty$ with $m_B\le B^{2-\epsilon}$ eventually for some $\epsilon>0$,

$$
 C_{B,m_B}-\|\bar f\|_2^2\longrightarrow 0\quad\text{almost surely}.
$$

The target can move and need never converge. Applied to the actual source this gives an almost-sure test at all growing shells using only rational BBP gates, by ST9. For $\|Q_b\bar f\|^2$ multiply the attenuated estimate by four. For IN-08's unnormalized energy multiply it by $16\pi^2$. Each prescribed shell can use finite marks. A single archived stream can keep $\lceil 2\log_2(i+1)\rceil$ mark bits per date for dyadic choices of $m$ in this range.

## Proof and finite error

Write $Y_i=O_i e_{J_i}$ for a signed unit vector, $a_i={\bf E}Y_i$, $\xi_i=Y_i-a_i$. Each component of $a_i$ is the integral of $f_i$ on the corresponding bin, with absolute value at most $1/(2m)$. Independence gives

$$
 {\bf E} C_{B,m}=\|P_m\bar f\|_2^2-\frac m{B^2}\sum_i\|a_i\|^2
$$

where $P_m$ averages within each bin. The diagonal correction lies in $[0,1/(4B)]$. The missing within-bin variance is at most $1/(4m)$ times the sum of squared oscillations, by the variance bound for an interval. The circle variation of each sawtooth is two and translation averaging does not increase variation, so this term is at most $1/m$ for either circuit. Thus the deterministic bias is downward by at most $1/m+1/(4B)$. Keeping self-pairs would instead add exactly $m/B$.

For every integer $p\ge1$ and $1\le m\le B^2$,

$$
 {\bf E}|C_{B,m}-{\bf E}C_{B,m}|^{2p}
 \le c_p\left(B^{-p}+(m/B^2)^p\right)
$$

with a constant independent of all phases. Indeed the linear term is
$2mB^{-2}\sum_i\langle\xi_i,\sum_{j\ne i} a_j\rangle$.
Its independent centered summands have magnitude at most $2/B$ since $\|\xi_i\|_1\le 3/2$. In the expanded moment there are at most $p$ distinct indices after singletons vanish, giving the first bound.

The quadratic term uses $\langle\xi_i,\xi_j\rangle$ on each ordered edge. In its $2p$-th moment delete all graphs having a vertex of degree one, by conditioning. A remaining loopless multigraph has $v\le2p$ vertices and $c\le v/2$ connected components. The edge magnitude is bounded by $1_{J_i=J_j}+3/m$. Expand these bounds. The probability of simultaneous bin equality on any retained subgraph is $m^{-v+c'}$, counting isolated vertices in its component count $c'$. Deleting an edge increases component count by at most one and pays $3/m$. Consequently each graph costs at most $4^{2p}m^{-v+c}$ before labeling and normalization. There are only constantly many shapes at fixed $p$, each with at most $B^v$ labelings. For each shape

$$
 (m/B^2)^{2p} B^v m^{-v+c}
 \le (m/B^2)^p
$$

because $m^{p-v+c}\le m^{p-v/2}\le B^{2p-v}$. Combining terms proves the bound. Take $p>\max(1,1/\epsilon)$ and apply Markov and the first Borel–Cantelli lemma at each positive rational tolerance. Overlap between shells causes no problem. The same proof with a union bound works simultaneously for any polynomial number of predetermined grids by increasing $p$. In particular take all integers up to $B^{2-\epsilon}$ with $p>3\max(1,1/\epsilon)$. The conclusion holds even for data-dependent grid sizes within the stated range growing almost surely to infinity. The proof uses the deterministic-grid expectations simultaneously, without conditioning on the realized selection.

## Where it stops

For $m\to\infty$ and $m=o(B^2)$ the second moment already gives convergence in probability. Conversely if $m\ge c B^2$ infinitely often for fixed $c>0$, the probability that no bins repeat is
$\prod_{j<B}(1-j/m)$, bounded away from zero on that subsequence by $\log(1-x)\ge-2x$ for small $x$. On this event the statistic vanishes even on the constant-zero phase whose full divergence is $1/12$. Thus the scale is sharp for **this estimator in probability over arbitrary sources**. It is no lower bound on other probes. Fine reporting resolution is also distinct from resolving a small energy below sampling noise.

The statistic estimates a deterministic quantity with fresh ancillary noise. No step here makes that quantity small. [triad.py](triad.py) checks the exact finite means via enumeration, the diagonal mutation, and a no-collision control.
