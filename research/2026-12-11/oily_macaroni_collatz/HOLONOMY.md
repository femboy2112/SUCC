# Detecting the difference between an actual loop and its unfolding

**H1–H4 · DISCLOSED / PROVED LOCAL.** The high-label limit in [D2](DIAGONAL.md) loses the closing edge of a literal cycle. Here is a second experiment on the actual integers that retains it. It also supplies a pointwise inverse estimate at the **edge** port without assuming termination. This section uses the parity multiplier, D2's positive inverse lift and D4's elementary reciprocal bound. Compare the composition-operator questions in [Leventides–Poulios](https://arxiv.org/abs/2010.12987) and [rStation 47, Theorem 5](https://rstation.ai/problems/collatz/papers/47). The normalization and operator tested below are specified separately.

## H1. Remove the additive correction only in the transport coefficient

On ordinary $\ell^2(\mathbb N_{>0})$, without pins, set
$$
 m_z=3^{z\bmod2}/2,\quad Df(z)=m_z^{a/2} f(Tz),\quad
 B=I-D,\qquad L=B^*B,\quad E=BB^*,\qquad a>1 .
$$
In particular the target is the actual integer $Tz$, including its $+1$. Boundedness follows from the at most two predecessors and bounded coefficients. This $D$ differs from the normalized unpinned RCX composition operator by a Hilbert–Schmidt operator: each changed row has just one entry, of magnitude $O_a(1/z)$ by the mean value theorem on $[1/2,2]$. An edge carries the positive multiplier $m_z^{a/2}$. Its product around a lap is invariant under a change of vertex basis by nonzero diagonal scalars. Here it is $q=\gamma^{a/2}<1$ on any positive cycle, with $\gamma$ the slope of the lap. Under the original coefficients it is exactly one by telescoping. This is the sense of holonomy here, with no claim of a physical gauge field.

The squared norms $\|D^i e_y\|^2$ are precisely the terms of $W(y)$ in (7) of D2. Hence $\ker B^*=0$: if $D^*g=g$, then $|g(y)|\le\|g\|\|D^i e_y\|\to0$ for every positive integer $y$. In particular $B$ has dense range.

For any bounded $J$, write $\mathcal G_{J^*J}(y)$ for the zero-regulator limit of the inverse diagonal. It equals the least $\|v\|^2$ with $J^*v=e_y$, or infinity if unsolvable. Indeed the variational formula gives the best squared constant in $|f(y)|\le C\|Jf\|$, by sending the positive regulator down to zero for each $f$ and taking the supremum. The finite bound defines a bounded linear functional on the range of $J$. Extend by continuity and by zero on its orthogonal complement, then apply Riesz representation. This also proves minimality.

## H2. A pointwise inverse at every edge, and the loop factor at a vertex

For every $y\ge1$,
$$
 \boxed{\mathcal G_E(y)\le4\zeta(a)y^a(3y+1)^2.}
$$
If $y$ is nonperiodic, $\zeta(a)y^a$ suffices. Indeed $v=\sum_{i\ge0}D^i e_y$ has nonnegative coordinates. At any $z$ the first visit to $y$ contributes at most $(y/z)^{a/2}$. Further visits, if any, give a geometric factor $(1-q)^{-1}$. Here $q\le(1+1/(3y))^{-a/2}$. Hence $(1-q)^{-1}\le 2(3y+1)$, by $1-\sqrt t\ge(1-t)/2$ for $0\le t\le1$. For $a\ge2$ one can drop the factor 4 in the squared bound. The partial sums converge in $\ell^2$ by dominated convergence and $Bv=e_y$ by telescoping. This is a sufficient norm bound, whether or not $v$ is the minimum-norm solution.

For a start $x$ entering a cycle after exactly $l$ steps, let $p$ be the least period, $\gamma=A_{l+p}/A_l$ and $q=\gamma^{a/2}$. Then
$$
 \boxed{\mathcal G_L(x)=S_l(x)+
 \frac{S_{l+p}(x)-S_l(x)}{(1-q)^2}
 =S_l(x)+\frac{1+q}{1-q}\big(S(x)-S_l(x)\big).} \tag{10}
$$
Indeed $\sum_{i\ge0}(D^*)^i e_x$ solves $B^*v=e_x$ by geometric convergence and is unique by H1. Each phase of the lap is visited with successive amplitudes in ratio $q$. Squaring the **sum** gives the first formula. The second uses the geometric series for squared amplitudes defining $S(x)$. For $x=1,a=2$, this gives $52$ on the actual unpinned slope graph versus $52/7$ after unfolding. This factor is distinct from pinning the original vacuum, which gives zero cost there.

## H3. Exact atom on an escaping component

On a weak component with a cycle the equation $Df=f$ forces zero around the lap, then on all incoming branches. A component with no cycle consists of escaping orbits, since a positive orbit either repeats or leaves every finite set. If such a component $\mathcal C$ exists, put
$$
 J(z)=\sum_{i\ge0,\ T^iz\ \mathrm{odd}}\ln(1+1/(3T^iz)),\qquad
 h(z)=z^{-a/2} e^{-aJ(z)/2}.
$$
By D4, $0\le J(z)\le605/3$. Direct substitution gives $Dh=h$ on $\mathcal C$. Extending by zero elsewhere gives a square-summable vector. Edge transport determines every value from any one value on the weak component, so its kernel is one-dimensional. Thus the dimension of $\ker L$ counts **escaping components only**. At $x\in\mathcal C$ the zero atom is exactly
$$
 \frac{x^{-a}e^{-aJ(x)}}{\sum_{z\in\mathcal C} z^{-a} e^{-aJ(z)}}. \tag{11}
$$

This is also the atom of $\sigma_x^\infty$ in D4. For a proof, the weak graph of this component is a tree. Any undirected simple cycle would exhaust the available outgoing edges of its vertices and be directed. Each fixed finite ball about $x$ therefore embeds, with corresponding rooted directed edges, about every sufficiently large $n\rightsquigarrow x$. In detail, follow each reduced path as a composition of affine forward and inverse maps. Integrality and choices of incident edges stabilize by congruences. They agree with those at $x$ because every integral inverse of a positive label is positive and the component never meets a pin. Different vertices have different values at $x$, so their affine expressions cannot coincide identically and hence are distinct for all large $n$. The return step along any edge is its exact inverse. These observations give all walks of any fixed length, including diagonal predecessor contributions. Along each edge the normalized coefficients tend to the slope weights in H1. The moments coincide, hence so do the compactly supported spectral measures. This gives (9) a second proof and the exact normalization.

The zero atom in (11) is conditional on actual escape. Dense range and the pointwise edge estimate hold in **both** alternatives. Solving for every basis vector does not establish injectivity. A concrete hostile model is the backward unilateral shift on $\ell^2(\mathbb N_0)$, which has a norm-one right inverse and a one-dimensional kernel.

## H4. Every nonzero direction surviving at infinity is an escape component

The columns in H2 actually **do** span a dense subspace. If $V e_y=v_y=\sum_i D^i e_y$ on finite inputs, $VBf=f$ for every finitely supported $f$ since $Bf$ has finite support, the series telescopes and $D^i f\to0$ by (7). This observation does not prove injectivity on the completion. In fact the closure of the graph of $V$ is exactly $\{(Bf,f): f\in\ell^2\}$ by boundedness of $B$, density of finitely supported $f$ and $BV=I$ on finite inputs. Thus closability is precisely the missing injectivity. This paragraph is a reformulation. The following compactness and limit calculation gives a more informative obstruction.

Normalize by the target and count only first visits. With $i=\tau_y(z)$ the first time $T^i z=y$ including time zero, put
$$
 k_y(z)=y^{-a/2} A_i(z)^{a/2}
$$
and set the value to zero when there is no such time. This is $y^{-a/2}v_y$ for nonperiodic $y$, multiplied by $1-q$ in the periodic case to undo repeated arrivals. Then
$$
 \boxed{\operatorname{Cluster}_{y\to\infty}^{\ell^2} k_y
       =\{0\}\cup\{h\,1_{\mathcal C}:\mathcal C\ \text{an escaping component}\}.} \tag{12}
$$
The cluster vectors other than zero are pairwise orthogonal and their squared norms sum to at most $\zeta(a)$. There is an explicit uniform tail:
$$
 \sum_{z>R}|k_y(z)|^2\le R^{1-a}/(a-1)\qquad(R\ge1\text{ integral}).
$$
Indeed $|k_y(z)|\le z^{-a/2}$ since affine offsets are nonnegative. This yields the tail bound and relative compactness by finite-dimensional truncation. For $y=3^j$, $j\ge1$, all incoming labels are successive doubles of $y$, so $k_y\to0$. Along the orbit of any escaping $x$, each $z$ of its component eventually merges with the chosen orbit, by propagation of the common-future property across an undirected path. Its coefficient tends to $h(z)$ by the finite product formula in D4. Off the component the coefficients vanish. Dominated convergence gives strong convergence. Conversely, a nonzero limit must have some nonzero coordinate $z$, so eventually every target in that sequence belongs to the future of this same $z$. Its orbit must escape and the preceding argument applies. This proves (12).

**Why this matters for a proof.** This reduces the unresolved escape obstruction to a compact family with a uniform, explicit tail. The vanishing condition is still equivalent to absence of escape. However a failure of vanishing has a definite size at an early source and cannot diffuse into increasingly remote labels. For any putative escaping source at most $R$, some cluster vector has norm at least $R^{-a/2}e^{-605a/6}$. Counting bad *targets* in density is inadequate: even a single simple orbit has zero natural density by D4. The next test must control the simultaneous first-visit columns for **all sufficiently large targets**, for instance by proving uniform decay of their norm on a nested, source-independent sequence of target annuli covering infinity. A cutoff on inverse depth would need its own uniform tail estimate. The tail above is in source size only.

[Exact tests](diagonal.py) and [receipt](diagonal.json) cover the inverse columns at finite depth, loop amplification, convergence controls and the divergent-height mutation. They supply no escaping integer witness.
