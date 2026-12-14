# What a fixed sphere sees when the hidden energy returns

**UR-13–16 · DISCLOSED on the fixed-background spherical linear response.** The returning half makes a *second constrained gravitational response*. In the positive-loading case there is a long interval on which the material and mass near any fixed exterior sphere settle to the half-charge profile. A second, explicitly forced transition follows, after which they settle to the full-charge profile. Neither the intervening interval nor the full relaxation time is uniform in the regulator.

This is a joint consequence of [the source-conditioned radiation law](NATIVE_RETURN_SPECTRUM.md), [the native constraints and material Hamiltonian](EHHS_RETARDED_RESPONSE.md) and [the moving elliptic profile](EHHS_UNIFORM_BOUND.md). We use the same smooth PH/EP approximants with $o(1)$ momentum error, the HM-01 factorial layout, $N_i=1/(-\log\rho_i)$, $L_i/N_i\to c$ and the same tortoise origin in both wave problems. Use the mean classical source obtained by summing the displacement columns, or equivalently the excess mean stress of the Gaussian preparation at this order. We never propagate a squared quantum distribution through a nonlinear equation. Initial native data are constrained, with $Q_i(0,-\infty)=0$. Assume convergence of the native energy pairs $Y_i(0)=(\psi_i,\partial_t\psi_i)(0)\to Y_0$ as in UR-15 below.

## UR-13 · From the horizon record to the local charge

Put $T_i=2\log N_i$, $d\mu_i(v)=\|g_i(v)\|^2dv$ (Killing energy), and define the measures and their cumulative functions
$$
P=\tfrac14 s_*\mathcal M,\qquad D=\tfrac14\tau_*\mathcal M,\qquad
C_P(x)=P((-\infty,x]),\qquad C_D(x)=D((-\infty,x]).
$$
Here $P,D$ designate the prompt and delayed measures only. Both are atomless with total $e=H_*/\beta_H$. They may both vanish. Write $\mathsf T_T$ for translation of a measure by $+T$. NS-05 says that cutting $\mu_i$ at $T_i/2$ gives two pieces converging narrowly to $P,D$ in their respective frames (translate the second back by $T_i$). Indeed the cross term vanishes in $L^1$, and the two squared profiles are tight in those frames. Consequently
$$
\sup_x|C_i(x)-C_P(x)-C_D(x-T_i)|\longrightarrow0,\qquad C_i(x)=\mu_i((-\infty,x]).
$$
To see the uniform conclusion partition the line into finitely many continuity intervals of arbitrarily small limiting mass and use monotonicity, including both tails.

For every compact exterior tortoise interval $K$,
$$
\boxed{\sup_{t\ge0,\ s\in K}
|Q_i(t,s)-G[C_P(s+t)+C_P(s-t)+C_D(s+t-T_i)]|\longrightarrow0.}
$$
In particular the delayed transition in this metric-material charge is the same distribution that the horizon measures. Its clock offset at a fixed detector is $-s$.

**Proof.** Write $v_i$ for UR-06's massive reduced field and $p_{0i}$ for its initial momentum. Every bounded spectral band of $p_{0i}$ has norm tending to zero by the compact-restriction argument in NS-05. Uniformly for $s\in K$, with vector errors tending to zero in $L^2(\mathbb R_t)$,
$$
(v_i)_t(t,s)=g_i(t+s)+g_i(s-t)+o(1),\quad
(v_i)_s(t,s)=g_i(t+s)-g_i(s-t)+o(1),\quad
v_i(t,s)=o(1).
$$
Indeed insert RP-02's normalized real eigenfunctions into the cosine and sine formulas. At high $k$ the left Jost expansion has uniform error $O_K(1/k)$ for both the eigenfunction and its $s$ derivative divided by $k$, by the Volterra equation up to the right endpoint of $K$. Multiplication by the sine and cosine gives the displayed signs with RP-03 normalization. The undifferentiated field has a factor $1/k$. At bounded frequencies the three multipliers $\phi,\phi_s/k,\phi/k$ stay bounded on $K$ by the zero-energy argument of UR-06. Plancherel, first removing fixed bands and then raising the lower high-frequency cutoff, proves the claim. The full derivative norms are uniformly bounded there.

The flux $Q_{i,t}=G\langle(v_i)_t,(v_i)_s-m_*v_i\rangle$ thus equals $G(\|g_i(s+t)\|^2-\|g_i(s-t)\|^2)$ up to $o(1)$ in $L^1(dt)$ uniformly on $K$. The crossed products cancel algebraically. At zero $Q_i(0,s)=G\int_{-\infty}^s\|p_{0i}\|^2/2$ tends uniformly to $2G C_P(s)$ by NS-04. Time integration gives $G(C_i(s+t)+C_i(s-t))+o(1)$. The term $C_D(s-t-T_i)$ vanishes uniformly on this domain. This proves the formula.

## UR-14 · A time-integrable error for the native radiative response

Use the field energy space $\mathcal D$ and Riesz map $\Phi$ from UR-11. Define
$$
K_0(s)=\Phi[\delta_s],\quad
\langle K_0(s),\varphi\rangle_{\mathcal D}=D_Q(s)\varphi(s)
$$
over the real space. This is a continuous, integrable $\mathcal D$-valued function by the point bound there and $|\varphi(s)-\varphi(s')|\le C\sqrt{|s-s'|}\|\varphi\|_{\mathcal D}$. Introduce the two forces
$$
A(t)=G\int [K_0(v-t)-K_0(v+t)]\,dP(v),\qquad
B(t)=G\int K_0(v-t)\,dD(v).
$$
They belong to $L^1(\mathbb R;\mathcal D)$. For $\Psi_i(t)=\Phi[Q_i(t,\cdot)]$ and the scalar mass forcing $J_{m,i}$ of UR-11, we claim
$$
\int_0^\infty
\left(\|\partial_t\Psi_i-A(t)-B(t-T_i)\|_{\mathcal D}
+\|J_{m,i}\|_{2}\right)\,dt\ \longrightarrow 0.
$$

For the first summand use UR-13 on compacts. On the spatial tails the true flux cost is bounded by the UR-10 time integral times
$C\sup_{|s|>R}\|K_0(s)\|_{\mathcal D}/\sigma(s)\to0$
by the endpoint estimates on $D_Q$. The translated model terms cost at most a constant times the $L^1$ tail of $K_0$. Thus one may replace the true profile derivative by the two convolutions with $\mu_i$. Convolution of an $L^1$ vector kernel with narrowly convergent positive finite measures converges in $L^1$ norm. Indeed approximate the kernel in $L^1$ by continuous compact functions of finite-dimensional range, truncate the measures using tightness and apply dominated convergence on a compact output set (or use a finite partition and continuity of translations in $L^1$). Translate the delayed piece back before applying this fact. Its reflected term $K_0(v+t)$ is a translate toward negative times, with vanishing norm on $t\ge0$.

For the second summand recall that $J_{m,i}$ is a constant times $F_{\rm stat} b |v_i|^2$ and $\int I_{{\rm loc},i}\le C$. At $s<-R$, $F_{\rm stat}|b|/\sqrt{\omega\nu}\to0$, so UR-10's supremum estimate makes this tail negligible. At $s\ge R>0$,
$$
\sup_{s\ge R}|v_i|^2
\le 2\left(\int_R^\infty\sigma|(v_i)_s|^2\right)^{1/2}
       \left(\int_R^\infty\sigma^{-1}|v_i|^2\right)^{1/2}
\le C e^{-R/2} I_{{\rm loc},i}.
$$
Here $\sigma^{-1}/\nu=O(e^{-s})$ and $F_{\rm stat}|b|\le C\sqrt\nu$ on that end. The right tail in $L^1_tL^2_s$ therefore costs $O(e^{-R/4})$. On compact intervals use $\int\int_K|v_i|^2\to0$ from UR-13, the UR-10 supremum bound and Cauchy–Schwarz in time. This proves the claim. The spectator mass remains decisive for reflection even though this particular forcing term vanishes in the limit.

## UR-15 · A uniform-in-time response formula

Write $Q_P(t,s)=G[C_P(s+t)+C_P(s-t)]$, $Q_D(x,s)=G C_D(s+x)$. Let $\mathsf U$ be the **native material** free group. For $t\ge0$, $x\in\mathbb R$ define the following energy pairs:
$$
\begin{aligned}
Y_P(t)&=(\Phi[Q_P(t)],0)
+\mathsf U(t)\{Y_0-(\Phi[Q_P(0)],0)\}
-\int_0^t\mathsf U(t-u)(A(u),0)\,du,\\
Y_D(x)&=(\Phi[Q_D(x)],0)
-\int_{-\infty}^x\mathsf U(x-u)(B(u),0)\,du .
\end{aligned}
$$
Then the actual sourced linear response obeys
$$
\boxed{
\sup_{t\ge0}\|Y_i(t)-Y_P(t)-Y_D(t-T_i)\|_{\mathcal E}\to0 .
}
$$
Indeed UR-13 implies the corresponding elliptic-profile approximation uniformly in $\mathcal D$, by the integrable kernel $K_0$ and bounded total charge. The delayed profile at $-T_i$ vanishes by dominated convergence. In the shifted Duhamel formula UR-11, the error from UR-14 is bounded by its time integral because the group is isometric. Completing the delayed integral to $-\infty$ costs at most $\int_{-\infty}^{-T_i}\|B\|_{\mathcal D}$. This proves the energy statement without an interchange of pointwise high-frequency limits and the retarded integral.

Initial convergence holds in particular for the PH-07 anchored linear preparation and UR-12 fixed extension. Proper momentum squares converge weakly as measures on the enlarged collar to PH-05's bounded density, by cell averaging and the $o(1)$ error. The forced initial linear ODE therefore has uniform convergence of $R,R'$ by variation of constants and the same atomless cumulative argument applied to continuous coefficient weights. Multiplication by the fixed cutoff and the near-seam weights in UR-12 give convergence in field energy, with zero initial velocity. A regulator-dependent homogeneous incoming wave could spoil this conclusion.

## UR-16 · Half, transition and completion at a finite observer

Let $Y_*=(\Phi[Ge],0)$ with **constant** charge $Ge$. The delayed solution tends to zero in global energy at $x\to-\infty$. Both $Y_P(t)$ and $Y_D(t)$ approach $Y_*$ **locally** at $t\to+\infty$. Indeed their elliptic parts converge globally by dominated convergence. Each remaining integral scatters to a free solution since its force is in $L^1$, and UR-05 gives local decay. Accordingly on every compact exterior interval, in $H^1\oplus L^2$ for the native radiation and uniformly for the mass $n$ reconstructed by UR-02, the following hold.

| Clock sequence | Charge limit | Native field pair limit |
|---|---|---|
| $t_i\to\infty$, $t_i-T_i\to-\infty$ | $Ge$ | $Y_*$ |
| $t_i-T_i\to x$ finite | $Ge+Q_D(x,s)$ | $Y_*+Y_D(x)$ |
| $t_i-T_i\to+\infty$ | $2Ge$ | $2Y_*$ |

Use continuity of the translated profiles and one-dimensional Sobolev embedding for the mass. The delayed record is measurable in the mass-material charge and the actual native scalar response. The elliptic profile by itself is not the transient solution. Positive loading gives a nonzero plateau and refutes uniform full relaxation. Vanishing loading gives the corresponding null test. A constant-phase reflector would place the forcing on the wrong clock. The material-action mutation UR-09 destroys the local decay argument even with exactly the same spectator return.

The limit is of **first variations at zero loading**. It is uniform in future Killing time for the displayed energy approximation of those coefficients. No error estimate uniform in time for the nonlinear Taylor remainder, no regular event-horizon continuation and no bound on second-derivative or quantum observables follows. In particular QI-06 and this theorem can both hold. The next test is the quadratic material response with the permanent mass shift subtracted and fixed initial data, including the secular change of the horizon identification.

## UR-17 · Classical preparations concentrate on the same entire response

Replace the deterministic sum of stresses by one classical Gaussian draw from the PH-03 bank at each $i$, with the same preparation rule for its constraint data. Keep the columns deterministic and use independent standard real coefficients within each bank. Then
$$
\mathbb E\sup_{t\ge0}\|Y_i^{\rm draw}(t)-Y_P(t)-Y_D(t-T_i)\|_{\mathcal E}^2\to0.
$$
The UR-13 uniform compact charge statement likewise holds in mean square of the supremum. This concerns the commuting **preparation amplitudes**, not the Wick stress of the displaced quantum field.

**Proof.** In proper momentum norm the column map $P_i^{\rm prop}$ has bounded Hilbert–Schmidt norm and operator norm tending to zero. On the nonrepeating summands, before centering, the disjoint terminal intervals give squared operator norm at most the maximal clock mass times the fixed amplitude squared and $W_E$. The subtraction is an orthogonal projection on the spatial output space. The periodic residual and the bank approximation errors vanish in Hilbert–Schmidt norm by PH-05. The same two bounds pass to the right Killing momentum map by bounded window and lapse factors, then to the horizon derivative map by RP-03.

For any of these maps $L_i$, bounded real self-adjoint multipliers $f_i$ with norm at most one and a standard Gaussian column $Z_i$,
$$
\operatorname{Var}\langle L_i Z_i,f_i L_i Z_i\rangle
=2\|L_i^* f_i L_i\|_{\rm HS}^2
\le 2\|L_i\|_{\rm op}^2\|L_i\|_{\rm HS}^2\to0 .
$$
The expectation is the sum over columns. Apply this to the initial proper and Killing energy measures, and to the two pieces of the horizon measure in their own frames, including the moving split. Narrow convergence in probability follows by using a countable convergence-determining family and total masses. Also the bounded-band spectral mass tends to zero in probability for each integer upper cutoff by Markov applied to the deterministically vanishing column sum.

For precision, in every subsequence extract a further subsequence on which these countably many convergences hold almost surely (use any common probability space carrying the row laws). For each such realization the entire proof of UR-13–16 applies. It only used those measure limits, bounded total masses, spectral escape, and initial convergence. The latter follows again by the anchored ODE with atomless limiting proper measure. This proves convergence in probability for the full sequence. The norms of the solutions and of their charges are bounded by a constant times the initial proper squared norm by UR-11–12 with the fixed linear preparation rule. Its moments of every fixed positive integer order are uniformly bounded by diagonalizing $L_i^* L_i$ and applying Jensen with the normalized eigenvalues. Thus the squared suprema are uniformly integrable, giving the claim.

The hypothesis on rank participation is falsifiable. Replacing a high-rank bank by a single profile with one scalar Gaussian multiplier leaves variance twice the squared mean of its total quadratic charge. It need not concentrate. Conversely the actual classical concentration does not weaken the positive quantum lower bound in [QI-06](QUANTUM_NOISE_INFLUENCE.md). This separates three different tests on the same carrier: a deterministic response, its variation across preparations, and quantum variance within them.
