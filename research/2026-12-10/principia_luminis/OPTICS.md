# One observer, one fixed gain and a reversible return

## L4 · A signed dependence detector — PROVED LOCAL

Use the literal registers of [L1–L3](QUOTIENT.md). On $M=16^k$ labels take the Walsh basis $\chi_r(i)=(-1)^{\mathrm{popcount}(r\ {\rm AND}\ i)}$. These are characters for bitwise XOR. We use them as a complete real basis, never to replace modular carries. For $1\le r,s<M$ let

$$
a_{n,k,r,s}=\mathbb E_n[\chi_r(F_k)\chi_s(W_k)]-
\mathbb E_n[\chi_r(F_k)]\mathbb E_n[\chi_s(W_k)] .
$$

The signed covariance uses the first $n$ clocks. Its magnitude is at most one by Cauchy–Schwarz. For $m\ge n$, any bounded sign mean changes by at most $2(m-n)/m$, so $|a_m-a_n|\le6(m-n)/m$ at any fixed label. Every mean uses the same source. No marginal is replaced by an ideal law.

Define $K(n)=1+\lfloor\log_{256} n\rfloor$, weight $p_{k,r,s}=2^{-k}/(M-1)^2$ and

$$
S_n=\sum_{k\le K(n)}\sum_{r,s=1}^{M-1} p_{k,r,s} a_{n,k,r,s}^2 .
$$

Unused weight is idle. One may recompute new labels from stored history at activation. For cell counts $C$, row and column totals $c,d$, the sum of squared covariances at depth $k$ equals $M^2\|n C-cd^\top\|_F^2/n^4$. Indeed Walsh transformation on both sides annihilates the constant row and column, and multiplies squared Frobenius norm by $M^2$. Thus all fixed covariances vanish exactly when the joint laws asymptotically factor. Positivity of each fixed weight and the summable tail give

$$
\pi\ \text{normal in base 16}\quad\Longleftrightarrow\quad S_n\longrightarrow0.
$$

The right-hand side is still an open arithmetic limit. For the abstract lock $W_k=F_k$, orthogonality gives $S_n\to\sum_{k\ge1}2^{-k}/(16^k-1)>0$. The marginal-only detector misses it. The sign matters if reconstructing the transport. Relabeling by a bit flip can reverse a covariance while preserving its square.

## L5 · Einstein–Hilbert solution with closed internal cycles — PROVED LOCAL in a prescribed model

Work in dimensionless affine units, signature $(-+++)$, positive $\kappa$, zero cosmological constant. The independent action for the metric and a classical complex multiplet is

$$
\mathcal I=\int\sqrt{-g}\left[\frac{\mathcal R}{2\kappa}-
g^{ab}(\partial_a Z)^\dagger\partial_b Z\right]d^4x .
$$

Use compactly supported variations. This massless plane-wave comparison has its own action. It is distinct from the static CJ-02 bridge and from the massive interacting clocks of [#851](https://github.com/femboy2112/SUCC/blob/2246c084cea2b7b847b681bc7af577d391685f89/research/2026-12-10/principia_transportis/CURVATURE.md). Its advantage is an exact solution through every finite aperture, with no shrinking weak-field interval.

In tick $[n,n+1]$ allocate disjoint subintervals of length $p=p_{k,r,s}$ in lexicographic order for the active labels. For a subinterval starting at $t$ write

$$
f(x)=\tfrac{\sqrt{45045}}2 x^4(1-x)^4\quad(0\le x\le1),\qquad
\theta(u)=\frac{\gamma p}{n}a_{n,k,r,s} f((u-t)/p).
$$

Set both profiles to zero outside their indicated supports, and $\theta=0$ when idle. The profile and first three derivatives join continuously. Direct integration gives $\int_0^1 f'^2=1$ and $\max f'^2=4691115/1882384<5/2$ by maximizing $x^2(1-x^2)^6$ at $x^2=1/7$ after the substitution $x=1-2t$. Every compact time interval uses finitely many labels. This is causal in prefix order. It prescribes ever finer bandwidth, memory and phase control. It makes no finite-speed computing claim.

Choose $a_0>0$, $\kappa a_0^2\gamma^2=G=1/64$. Set

$$
Z=\frac{a_0}{\sqrt2}(e^{-i\theta}|00\rangle+e^{i\theta}|11\rangle),\qquad
ds^2=-2\,du\,dv+dx^2+dy^2-V(u)(x^2+y^2)\,du^2,\qquad
V=\kappa a_0^2\theta'^2 .
$$

The equation $\Box_g Z=0$ holds because $\det g=-1$, $g^{uu}=0$, $g^{vu}=-1$ and $Z$ depends only on $u$. Variation gives $T_{ab}=2\operatorname{Re}(\partial_a Z^\dagger\partial_b Z)-g_{ab}|\nabla Z|^2$. Only $T_{uu}=2a_0^2\theta'^2$ remains. The transverse Christoffel symbols $\Gamma^i_{uu}=V x_i$ give $\operatorname{Ric}_{uu}=2V$ with all other components zero and scalar curvature zero. Thus Einstein's equation holds exactly. The wave travels along $\partial_v$. The marked counterpropagating ray $x=y=0,v=$ constant has $u$ affine for its whole future. Its transverse Jacobi equation is $y''+V y=0$, also obtained directly by varying the transverse geodesic.

Each phase excursion returns to zero. The normalized internal ray evolves by $i z'=\theta'(\sigma_z\otimes I)z$ with vanishing mean generator and constant maximally mixed reductions. Its joint $X\otimes X$ expectation is $\cos(2\theta)$, and $X\otimes Y$ gives $\sin(2\theta)$. The classical kinetic stress sees the variance. A constant internal unitary carrying $|11\rangle$ to $|10\rangle$ and fixing $|00\rangle$ produces a product encoding with identical metric. This distinguishes a marked tensor structure from gravity alone. These amplitudes are classical matter. A true quantum test system enters below.

The derivative of the pulse supplies signed linear readout **before** stress squares it. Exactly

$$
\int_n^{n+1} V(u)\,du=G S_n/n^2,\qquad
0\le Q(u):=u^2 V(u)\le 10G<1/4 .
$$

The internal cycle closes and the integrated affine focusing cost is finite on every input. Neither fact makes the stress vanish. Plane fronts have infinite transverse extent. Per-ray integrability is not finite total energy. No controller stress, autonomous BBP computation, irreversible erasure, or energy source for the controller is derived here.

## L6 · What continuation actually buys — PROVED LOCAL

Fix $y(1)=y'(1)=1$. In logarithmic affine time $\tau=\log u$, let $F=u y'/y$ and $E=1-F$ wherever $y>0$. Then

$$
\dot F=F(1-F)-Q,\qquad \dot E+F E=Q.
$$

Here $F$ without a depth index denotes normalized expansion. At $F=1/2$ the vector field points up and at $1$ it points down or is tangent. Hence $1/2\le F\le1$, $\sqrt u\le y\le u$ for the entire future. This proves absence of caustics even on the lock. The absolute expansion $2y'/y$ tends to zero on **every** history.

Define $P_L=L\int_L^{2L}V\,du=G L\sum_{n=L}^{2L-1}S_n/n^2$ for dyadic integers $L$. The following form one equivalence for this family.

* $S_n\to0$.
* $P_{2^j}\to0$.
* $E(u)\to0$.
* $y(2L)/(2y(L))\to1$ on dyadic $L$.

**Proof.** The first implies the second by the uniform tail bound. Conversely failure of the first yields a fixed label of positive weight $p$ and infinitely many $n$ with $|a_n|\ge\eta>0$, by summability. Throughout $n\le m\le(1+\eta/12)n$ the same covariance has magnitude at least $\eta/2$. The interval lies in at most two consecutive dyadic shells. On it $S_m\ge p\eta^2/4$, so at least one of the two masses stays bounded below by a positive constant depending only on $\eta,p,G$. This rules out the second.

In log time $P_L\le\int_{\log L}^{\log(2L)} Q\,d\tau\le2P_L$. Variation of constants bounds $E(2L)$ above by $2^{-1/2} E(L)+2P_L$ and below by $P_L/2$. The same upper estimate with multiplier one controls intermediate times. Hence the second and third are equivalent. Finally
$\log(2y(L)/y(2L))=\int_{\log L}^{\log(2L)}E\,d\tau$
lies between $E(L)/2$ and $(\log 2)\sup_{[L,2L]} E$, since $\dot E\ge-E$. This proves the last equivalence. No pointwise convergence of the narrow pulse peaks was assumed.

**A stronger optical budget.** The ratio $y/u$ is decreasing, with a positive limit exactly when $\int E\,d\tau<\infty$. Integrating the equation for $E$ and using $1/2\le F\le1$ shows this is equivalent to $\int Q\,d\tau<\infty$, hence to $\sum_n S_n/n<\infty$. It suffices for normality. It requires more than the finite unweighted focusing integral. For example on the lock the latter stays finite and the relative area vanishes. No necessity of the stronger budget for the actual source is claimed.

**Why inverse square matters.** More generally if a positive Jacobi amplitude survives on $[u_0,\infty)$ and $V\ge0$, concavity forces $y'\ge0$. Integrating $(y'/y)'=-V-(y'/y)^2$ gives $\int_u^\infty V\le y'/y\le1/(u-u_0)$. For a profile with integrated ticks $G S_n/n^\beta$ and any fixed $1<\beta<2$, persistent bias would violate this inequality on the same plateaus, even though $\int V<\infty$. At $\beta=2$ our lock survives. For $V=c/u^2$, $y=u^\lambda$ works when $\lambda(1-\lambda)=c\le1/4$ with $c\ge0$. Above $1/4$ every nontrivial real solution oscillates in $\log u$ after factoring out $\sqrt u$. A caustic of the congruence still does not terminate the central geodesic.

## L7 · Exact Schrödinger and Heisenberg readout — PROVED LOCAL, probe limit

Use a separate massless test field $\Phi=e^{-imv}\psi(u,x,y)$ with $m>0$. The scalar wave operator is $-2\partial_u\partial_v+\Delta_\perp+V|x_\perp|^2\partial_v^2$, giving exactly

$$
i\partial_u\psi=\left[-\Delta_\perp/(2m)+m V(u)|x_\perp|^2/2\right]\psi .
$$

This is a fixed null-momentum fiber, not a normalized plane wave in $v$. Quantize the transverse oscillator on $L^2(\mathbb R^2)$ with $\hbar=1$. On Schwartz states $X'=P/m$ and $P'=-mVX$ in each transverse direction. The linear canonical flow is implemented by the quadratic propagator. Explicitly for solutions $A,B$ with initial pairs $(1,0),(0,1)$ at any starting time, $AB'-A'B=1$. When $B>0$ on a short forward interval the one-dimensional kernel is

$$
\sqrt{\frac{m}{2\pi i B}}\exp\left(\frac{i m}{2B}(B' x^2-2xx_0+A x_0^2)\right).
$$

Direct differentiation uses $B''=-VB$ and $(A/B)'=-1/B^2$. The map is unitary by chirps, scaling and Fourier transformation. The short-time limit is the identity by factoring out the free propagator at time $B$ with additional quadratic phases proportional to $(A-1)/B,(B'-1)/B\to0$. Compose short intervals to cross focal points. This argument makes the Heisenberg transfer $M_u=\left(\begin{smallmatrix} A&B/m\\mA'&B'\end{smallmatrix}\right)$ well-defined through any zero of $A$ or $B$.

Prepare one transverse mode and an ideal retained idler in $(|0,0\rangle+|1,1\rangle)/\sqrt2$ at $u=1$ in fixed canonical oscillator units. The spectator transverse mode factors out. The cross covariance between $(X,P)$ and idler $(Y,Q_{\rm id})$ is $C_1=\operatorname{diag}(1,-1)/2$ by the oscillator matrix elements. Then $C_u=M_u C_1$ for transfer from 1. The entanglement spectrum is unchanged by this local unitary. The idler alone has no signal. Recovering the following quantity requires repeated preparations, a retained phase reference, and joint comparisons with the idler in a common future.

$$
K_L=-\frac Lm [C_{2L}C_L^{-1}]_{21},\qquad
(1-P_L)P_L\le K_L\le P_L .
$$

Indeed rescale $s=u/L\in[1,2]$. The first transfer column solves $a''=-q a$ with $a(1)=1,a'(1)=0$, $q=L^2V(Ls)$ of integral $P_L\le G$. Until a first zero $a\le1$ and the Volterra equation gives $a\ge1-P_L>0$, ruling out the zero. Thus $K_L=-a'(2)=\int q a$ obeys the bounds. In particular **base-16 normality is equivalent to vanishing of the rescaled kick $K_L$ on dyadic intervals**. The raw entry is bounded by $mG/L$ and tends to zero even on the lock. The factor $L/m$ is essential. There is no need for numerical second derivatives, resetting the past, or varying the source strength. The number of indicated sample times grows logarithmically. Precision and copy costs can grow without bound. Matrix inversion can be ill-conditioned even at fixed determinant.

The dephased mixture with the same two reduced states has zero cross covariance and fails this protocol. Some separable correlated inputs can have invertible cross covariance too. Thus tomography is not an entanglement witness. With the chosen EPR input, constant entanglement is compatible with different optical histories. This quantum probe does not backreact. No quantization of the source metric or equivalence of this plane wave with an Einstein–Rosen throat is assumed.

**What crossing a seam would have to do.** Couple the two branches before propagation to unit records $e_0,e_1$ with real overlap $\lambda\in[0,1]$, then hide the record. In the two-mode basis the populations are unchanged and the $00,11$ coherence becomes $\lambda/2$. Partial transpose has eigenvalues $1/2,1/2,\lambda/2,-\lambda/2$. Thus the reduced negativity is $\lambda/2$ and the cross covariance is $\lambda C_1$. For any fixed positive overlap the factor cancels in the exact relative transfer. The inverse matrix norm at fixed aperture grows as $1/\lambda$, so absolute measurement errors become increasingly costly. At zero overlap the two-mode state is separable and the protocol loses its signal, despite a pure joint state with the record. A location alone specifies no such overlap. This model describes access to records without postulating a fundamental wavefunction collapse.
