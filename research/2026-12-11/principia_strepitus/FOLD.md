# ST1–ST4 · One disk click, with its BBP address attached

**Domain and verdict.** The following are proved identities on a unit square with Lebesgue probability, up to explicitly disposable null boundaries. All randomness here is an assumption on the source. See [VACUUM](VACUUM.md) for its operational meaning. The prior [four-pole mirror](../../2026-10-26/FOUR_POLE_ATOMIC_SUBSTRATE.md), [random norm](../../2026-11-15/bbp_random_norm_weaving/THEOREMS.md) and [reflection](../../2026-12-06/interferentia_reflected_half_density/REFLECTION.md) already supply geometry, positive sampling and a change of density. We seek a stronger coupling. Can one keep the **very same** disk verdict, produce its individual BBP layer, pay as little displacement as possible, and recover the input?

## ST1 · A minimal involution

For independent uniforms $X,Y$, retain the order bit $\sigma=1_{X>Y}$ and set

$$
 x=1-\min(X,Y)/\max(X,Y),\qquad u=\max(X,Y)^2 .
$$

In each triangle the inverse is $(\sqrt u,(1-x)\sqrt u)$ in the recorded order, with absolute Jacobian $1/2$. Thus the coordinates are independent uniforms and the bit is independent fair. The disk event becomes $u<q(x)$. Put

$$
 q(x)=\frac1{1+(1-x)^2},\quad r(x)=x^8/16,\quad
 a(x)=1-x^3/2-x^4/4-x^5/4,\quad
 p(x)=\frac{a(x)}{1-r(x)}=\frac{4(1-x)}{(2-x^2)(x^2-2x+2)}.
$$

Both $a$ and $1-r-a$ are nonnegative on the interval (use $x^8\le x^3$). With $J(x)=2(1-x)/(2-x)$ and $c(x)=2/(2-x)^2$, direct substitution gives

$$
 J^2=\mathrm{id},\quad -J'=c,\quad q=c\,q\circ J,\quad
 p+c\,p\circ J=2q .
$$

Write $d=p-q$. Move only points strictly between the two graphs. There set

$$
 (t,v)=\big(J(x),\ q(J(x))-(u-q(x))/c(x)\big).
$$

Else use $(t,v)=(x,u)$. The signed displacement from the $q$ graph transforms by $-1/c$, exactly as $d$ does. The strips exchange, the second application undoes the first, and the absolute Jacobian is $c/c=1$. In a surplus strip a disk miss lands above the BBP graph, in a deficit strip a hit lands below it. Hence **pointwise**

$$
 1_{X^2+Y^2<1}=1_{v<p(t)} .
$$

Every map satisfying this identity in folded coordinates has to move the symmetric difference of the two subgraphs. This one attains the lower bound for probability of moving a point. With $s=2-\sqrt2$ the unique interior sign change,

$$
 \int_0^1 |d|=2\int_0^s d
 =\left[\log\frac{2-x^2}{x^2-2x+2}\right]_0^s
 =\log\sqrt2 .
$$

This cost concerns the strip exchange only, before ranking. Equal integrated area alone cannot identify this coupling. Without the exchange, the two clicks disagree on exactly that much mass.

## ST2 · Resolving the four poles

Partition hits bottom up and misses top down into layers $k=0,1,\ldots$ of heights respectively

$$
 h_{+,k}(t)=r(t)^k a(t),\qquad
 h_{-,k}(t)=r(t)^k(1-r(t)-a(t)).
$$

Their sums are $p,1-p$. The hit numerator also splits positively into $(1-t^3)/2,(1-t^4)/4,(1-t^5)/4$. Writing

$$
 R_j=\frac4{8j-7}-\frac2{8j-4}-\frac1{8j-3}-\frac1{8j-2},
 \quad F_{\pm,k}(t)=\int_0^t h_{\pm,k}(y)\,dy,\quad
 m_{\pm,k}=F_{\pm,k}(1),
$$

gives $m_{+,k}=16^{-k}R_{k+1}/4$ by polynomial integration. The unresolved probability after $n$ layers is exactly $\int_0^1 r^n=16^{-n}/(8n+1)$, including both signs. Thus the disk area $\pi/4$ is the sum of the positive masses. This proves the [BBP identity](https://doi.org/10.1090/S0025-5718-97-00856-9) again and partitions each actual disk click into a specific summand. Removing hits of index $k$ changes the click rate by precisely $m_{+,k}$. A layer permutation preserves the total but changes this labeled intervention.

## ST3 · Reversible ranking with rational instructions

Let $W$ be fractional depth within the chosen strip, counted from the same end as its enumeration. Set

$$
 Z=\begin{cases}
 \sum_{i<k}m_{+,i}+F_{+,k}(t)&\text{hit},\\
 1-\sum_{i<k}m_{-,i}-F_{-,k}(t)&\text{miss}.
 \end{cases}
$$

On each strip the absolute Jacobian of $(t,v)\mapsto(Z,W)$ is $h/h=1$. The images tile the square from opposite sides. The strictly increasing polynomials $F$ invert on their ranges by bisection. Recover $v$ from $W$, undo the involution and unfold using $\sigma$. Thus $Z,W,\sigma$ are independent with their original uniform or fair laws, and the disk event is exactly $Z<\pi/4$. An independent uniform two-bit word $G\in\{0,1,2,3\}$ gives

$$
 L=(G+Z)/4,\qquad 1_{L<\alpha}=1_{G=0}1_{\rm disk},\qquad \alpha=\pi/16.
$$

Keep the residual coordinates if reversibility matters. Conditioning on a prescribed rank $L$ is an intervention through this inverse map. It need not reproduce the prior law of the whole vacuum.

**Implementability.** A single iid fair tape can supply the coordinates by disjoint subsequences. On the inverse path enumerate the rational endpoints from both ends until the given rank is covered, without comparing with a stored value of $\pi$. Their missing length tends to zero by ST2. On the forward path compare with successive strip edges. Given any requested finite output precision, refine rational intervals until the decisions and output cylinders are certified. This terminates almost surely. Graphs, ties, zeros of strip heights, endpoint ranks and binary expansion ambiguities have zero measure. On prescribed ranks the same assurance requires avoiding those boundaries or supplying a convention. For the **bit alone**, an exact rational layer endpoint may be assigned to its own side, including the endpoints 0 and 1. The common limit remains the sole unresolved cut. No finite worst-case running time or physical iid source follows.

## ST4 · A finite arithmetic address

For $b=16$ set $U_0=0,\ U_{n+1}=bU_n+R_{n+1}$. Then

$$
 \Pr(G=0,\text{hit},K<n)=\frac14\sum_{k<n}m_{+,k}=b^{-n}U_n,\qquad
 b^n\alpha=U_n+T_n,\quad 0<T_n\le\frac1{4(8n+1)} .
$$

Here $K$ is the layer on either side. The last bound uses all unresolved mass. The sharper summable remainder used in [TRIAD](TRIAD.md) comes from the positive numerator vanishing at one. These are identities of the source law. An empirical frequency cannot be silently multiplied by $16^n$ and treated as a digit.

**Crucible.** [fold.py](fold.py) checks the branch maps with rational inputs, certification of inverse ranks, a missing Jacobian mutation, an omitted exchange and the positive and negative layer sums. The proof above covers the continuum. The tests check implementation. A different choice of conserved marks would need its own inverse and a new support bound.
