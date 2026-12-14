# A curvature detector for the retained quantum charge

**Question.** Could the constraint equations and native material response erase the dangerous fixed local charge of VOLANI from *all metric observations*? In the local spherical Einstein system the answer is no. An algebraic elimination of the material scalar gives an explicit, compact curvature test. The same test family permits [phase tomography](RELATIONAL_ER_EPR.md). A separate classical result below bounds nonlinear rectification in a norm that includes the time integral of the force.

## Model, provenance and meaning of response

Use $c_{\rm light}=\hbar=1$, $\kappa=8\pi G$. Keep the original magnetic flux $q$, couplings, $\Lambda$, mass $\mu>0$ and normalization of Killing time. The metric perturbation is sourced at first order in **added stress**, e.g. second order in a small classical KG amplitude. Use [CJ-02](../../2026-12-09/principia_coniunctionis/GEOMETRY.md), [PO-07/08](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md), [PH](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/PONTIS_HAAR_QUANTUM_SEAM.md), [PC](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/PONTIS_QUANTUM_PHASE_NOISE.md), [PD](https://github.com/femboy2112/SUCC/blob/ae37afec6973b83a1ea911f36b86667e0f7a262e/research/2026-12-13/principia_pontis_dynamica/README.md) and [PV](https://github.com/femboy2112/SUCC/blob/ae37afec6973b83a1ea911f36b86667e0f7a262e/research/2026-12-13/principia_pontis_dynamica/FLYWHEEL_NOISE.md). PH/PC/PV denote fixed-background added-field preparations. The native Einstein system in [the response paper](EHHS_RETARDED_RESPONSE.md) has all its original material variations.

For a smooth conserved spherical source $S$, use the local solution wherever the indicated compact tests fit, with compatible data. Equivalently use the identity below on **every** such solution, including ones carrying homogeneous perturbations. On a quantum stress distribution we define the induced observables in the weak sense on precisely this range of transposed tests. A linear combination whose metric functional vanishes on solutions has zero pairing with all smooth locally realizable sources. Below we give the observables directly as conserved-stress pairings and their covariance on the test labels. There is no assumption of sharp-time absolute stress variance, global stochastic sample metrics, or a self-consistent solution with the HHI mean source included. All covariance comparisons use a common conserved local Wick prescription.

## QI-01 · Algebraic removal of the native scalar — DISCLOSED, spherical linearized equations

On a compact part of either exterior let $r$ be areal radius, $n$ the future unit vector on the two-dimensional quotient orthogonal to $\nabla r$ (unit Kodama direction). It is timelike there. Form the geometric scalars
$$
 A=\tfrac12 \operatorname{tr}_{S^2}{\rm Ric},\qquad
 B={\rm Ric}(n,n)+A .
$$
The angular trace uses the physical inverse metric. Define $D_r I=\delta I-I_0'(r)\delta r$ with prime here denoting derivative along the background as a function of radius. This variation at fixed areal radius is gauge invariant under spherical infinitesimal coordinate changes. In particular vary the frame in $B$. A coordinate component of Ricci alone would give spurious terms.

Write $W(Y)=V_{\rm native}(Y)$, $e(Y,r)=q^2 Z(Y)/(2r^4)$, and $H=W+e$. On native spherical fields the trace-reversed scalar contributes $K\,dY\otimes dY+Wg$ and the magnetic stress is $-e$ times the orbit metric, $+e$ times the sphere metric. Thus without added stress, $A=\Lambda+\kappa H$, $B=\kappa[2e+K(nY)^2]$. The last square has zero first variation at the static solution. For added stress put $\bar S=\frac12\operatorname{tr}_{S^2}S$. Trace reversal gives
$$
 D_r A=\kappa[H_Y D_rY+\bar S-\tfrac12\operatorname{tr}_g S],\qquad
 D_r B=\kappa[2e_Y D_rY+S(n,n)+\bar S].
$$
All susceptibilities use partial derivatives **at fixed $r$**, evaluated only afterwards at $r^2=\beta Y$. Define $b=e_Y/H_Y$ (local notation, distinct from the scalar radial derivative in UR). The metric-only operator and its source are
$$
 \boxed{\mathcal C=D_r B-2 b D_r A
       =\kappa\,\mathcal P S,\quad
 \mathcal P S=S(n,n)+(1-2b)\bar S+b\,\operatorname{tr}_g S.}
$$
This is a local linear differential operator of order at most two on the metric perturbation. Every source-free coupled perturbation drops out. For a radial massive field $\phi$ the right hand side reduces to $\kappa[(n\phi)^2-b\mu^2\phi^2]$ and the polarized identity holds for two solutions. For arbitrary angular modes use the full $\mathcal P$ and spherical averaging. We only simplify for radial pairs or a radial displacement crossed with the angular average of the field. A test $l(t,r)$ integrates $\mathcal C$ against background spacetime volume, including the sphere. The corresponding stress smear is $F_l=l(nn+(1-2b)g_{S^2}^{-1}/2+b g^{-1})$. Every such smooth compact metric test has a smooth compact stress representative, with no support extension. Thus its induced variance is defined by $\kappa^2 N(F_l,F_l)$ even when a full stochastic propagator on all distributions is unavailable. This also avoids a choice of boundary Green function in this observable sector.

**Nondegeneracy on the actual geometry.** Let $c=d(d-1)$, $h=d-1/2$, $D=Y^2-c$. Direct differentiation of CJ-02 gives
$$
 \kappa e_Y=\frac1{2\beta Y^2}+\frac{ch(Y^2+c)}{YD^3},
 \quad \kappa Y D^3 H_Y=Y^5-3cY^3-2c^2Y+ch(3Y^2+c).
$$
The coefficients in ascending powers of $Y-h$ in the latter polynomial are
$h(h^4-c^2),(h^2-c)(5h^2+2c),10h^3-6ch,10h^2-3c,5h,1$.
All are positive since $h^2-c=1/4$. Hence $b>0$ and is bounded on every compact detector. The unit static frame itself is not extended through the horizon. Changing $q$ at first order would add an independent magnetic charge term. This proof does not eliminate arbitrary new matter polarizations.

**Consistency of this weak restriction.** On a sufficiently small double-null rectangle with $g=-E\,dU\,dV+r^2d\Omega^2$, $E=\exp(2a)$, smooth conserved spherical stresses are dense in the conserved spherical distributions in the local distribution topology. Indeed divergence in the $U$ slot is equivalent to
$$
 \partial_V(r^2 S_{UU})=-\partial_U(r^2S_{UV})
              +2a_U r^2 S_{UV}-E r r_U\bar S
$$
and the $V$ slot interchanges $U,V$. The angular equations are automatic. Approximate the independent $S_{UV},\bar S$ by smooth functions and solve these two equations by continuous distributional primitives plus one homogeneous distribution of one variable each, approximated independently. Explicitly the primitive in $V$ acts by pairing the input with
$-\int_{-\infty}^V [\psi(U,v)-\rho(v)\int\psi(U,s)ds]dv$
for a test $\psi$ and a compact smooth $\rho$ of unit integral in the interval. This is again a compact smooth test and differentiating the primitive returns the input. The kernel of $\partial_V$ consists of distributions independent of $V$ by the same zero-integral test decomposition. The construction uses only local data, with no extension through a time boundary. Thus if a linear combination of metric observables vanishes on all local smooth coupled solutions with arbitrary compatible data, its corresponding source test pairs to zero on all conserved distributions by local smooth solvability and this density. This applies also to matrix elements of the conserved Wick stress after rotational averaging. It proves independence of representatives in the induced observable space. It does not construct distributional solutions to the entire boundary problem or define an arbitrary product of two distributions.

## QI-02 · The fixed metric detector inherits the ultraviolet lower bound — DISCLOSED conditional on the PV loading

Take the *same* PV-02/03 interval $J$ strictly inside the right collar, sufficiently short fixed Killing-time window $f$ of integral one and spatial cutoff $\zeta=1$ on the causal tube of the selected components. Choose the tube inside a regular response patch. Use $l=f\zeta$. One may put the time window just to the future of the initial slice. For each selected smooth radial displacement $u$ let $v=\dot u(0)=N\Pi$ with lapse $N$ and $u(0)=0$. Write $(\, ,\,)$ for the static pairing in $\mathscr H=L^2(N^{-1}dV_\Sigma)$, $A_{\rm sp}=\Omega^2$ the PD/PV static KG operator, and $\widehat\phi$ for the HHI field. Its angular average suffices. Denote by $L_F(u)$ the term linear in the quantum field in the displaced stress, and by $F_Q$ the PV-02 detector $l\,nn$.

For confined components the exact identity is
$$
 L_{F_l}(u)= L_{F_Q}(u)+
 \int dt\,\big((f''/2-2 f b\mu^2 N^2)u(t),\widehat\phi(t)\big),
 \qquad L_{F_Q}(u)=(v,\dot{\widehat\phi}(0)).
$$
Indeed $2(\dot u,\dot{\widehat\phi})$ equals the conserved cross energy $(\dot u,\dot{\widehat\phi})+(u,A_{\rm sp}\widehat\phi)$ plus $\frac12\partial_t^2(u,\widehat\phi)$. Integrate by parts twice. The mass term has the displayed $N^2$ from spacetime volume. This proof against smooth solutions extends by the linear field equation. No sharp-time quadratic product was used.

**Uniform bound on the error.** At a fixed time the HHI field covariance on a real spatial test $w$ is $\frac12(w,\Omega^{-1}\coth(\beta_H\Omega/2)w)$, $\beta_H=\pi/h$. This follows from the same thermal oscillators as PV-02, dividing each velocity variance by frequency squared. It is bounded by $C(\|w\|^2+\|\Omega^{-1}w\|^2)$. For $w$ supported on the compact tube, duality and the mass part of the KG form give
$$
 |(w,g)|\le(\mu\inf_{\rm tube}N)^{-1}\|w\|\|\Omega g\|.
$$
This proves the needed inverse bound even though the global spectrum reaches zero. Since $\|u(t)\|\le |t|\,\|v\|$, the triangle inequality in the HHI state norm bounds the error by $C_l\|v\|$. Constants are independent of all regulator ranks. Zero field mass or a tube touching the horizon would invalidate this estimate.

Apply PV-03 to its actual restricted labels, the nonrepeating source cells wholly inside $J$ with the stated diagonal projection and local smoothing. For clarity, take $\rho_i\uparrow1$, $L_i$ cofinal by divisibility, $(-\log\rho_i)L_i\to c_*$, $\eta_i=(1-\rho_i)/(1-\rho_i^{L_i})$. Assume fixed nonzero calibration and $W_E\,2/(1+\exp c_*)>0$. Here $W_E$ is the unknown source mass on nonrepeating histories. PV-03 proves $\sum_a\|v_a\|^2\to M_J>0$ and $\sum_a\|L_{F_Q}(u_a)\|_H^2\ge\gamma M_J/(4\eta_i)$ for all large $i$ with fixed $\gamma>0$. Its inputs are cellwise zero means, the shrinking maximal width, the spectral form bound and $o(1)$ vector approximation. $\|X\|_H^2=\omega_H(X^*X)$. The reverse triangle inequality on the direct sum over these labels and positivity for all omitted labels give
$$
 \Delta\operatorname{Var}\!\left(\int l\mathcal C\right)
 =\kappa^2\Delta N_i(F_l,F_l)
 \ \ge\ \kappa^2\left[\sqrt{\gamma M_J/(4\eta_i)}
                  - C_l\left(\sum_a\|v_a\|^2\right)^{1/2}\right]_+^2.
$$
Here $\Delta$ compares each Gaussian displacement mixture with HHI, centering separately. The induced charge is visible in curvature alone. In particular no extension of these second moments to a convergent metric covariance distribution on *all* compact smooth tests can have these restrictions. Gauge choice, adding homogeneous native perturbations or taking a longer unit-integral average within the tube cannot remove this leading term. A zero-integral window removes the conserved term and leaves bounded error **for the confined subset**. We infer neither divergence at every test nor a uniform bound for all other labels in that control. Positive $W_E$ is not established. Neither the HH stress polarization nor any independent additional stochastic source has been absorbed into this classical response.

## QI-03 · Causal polarization and the missing part of a noise measurement — DISCLOSED in the free field

Use a common locally covariant, conserved Wick stress on the fixed background (same finite curvature subtractions and length scale). For real tests let $W^>(F,G)=\langle\delta T(F)\delta T(G)\rangle$, $W^<(F,G)=W^>(G,F)$, $N=(W^>+W^<)/2$ and $C=W^>-W^<$. Thus $C$ is the expected commutator, imaginary on real tests. For the Gaussian mixtures use $G_F^{ab}=T_{\rm bil}(u_a,u_b)(F)$ as a matrix on **labels**. Expanding the displaced Wick polynomial and using vanishing odd HHI moments gives
$$
 \Delta W^>(F,G)=\sum_a\omega_H(L_F(u_a)L_G(u_a))+2\operatorname{tr}(G_FG_G),
 \qquad
 \Delta C(F,G)=i\sum_a E(j_{Fa},j_{Ga}).
$$
Here $\widehat\phi(j_{Fa})=L_F(u_a)$ by integration by parts and the sign of the causal form is $[\widehat\phi(j),\widehat\phi(k)]=i E(j,k)I$. In particular classical preparation jitter has **no** commutator. $N$ is the real part, recovering PC-07/PV-01. Both $N,C$ are conserved in each slot by operator conservation. There is no time ordering in either identity.

With metric coupling $+\frac12\int h_{ab}T^{ab}$ in the action and retarded initial identification, the off-diagonal polarization for $\delta\langle T_{ab}(x)\rangle$ is $\frac i2\,\theta(x\succ y) C_{ab}{}^{cd}(x,y)$, by first variation of the interaction evolution. Causal order here uses a time function and locality. At coincidence this product requires extension and explicit metric-variation terms. For the **difference** of the smooth displacements there is an unambiguous way to compute the entire retarded increment. Let $P=\Box_g-\mu^2$, $P G_{\rm ret}=I$. For a compact metric perturbation $h_{ab}$ with preparations fixed in the past,
$$
 \begin{split}
 \dot P_h u&=-h^{ab}\nabla_a\nabla_bu-
   (\nabla_a h^{ab}-\tfrac12\nabla^b\operatorname{tr}h)\nabla_bu,\\
 v_a&=-G_{\rm ret}\dot P_h u_a,\\
 \Delta\Pi[h]_{mn}&=\sum_a\left(
 2T_{\rm bil}(u_a,v_a)_{mn}
 -\tfrac12 h_{mn}[(\nabla u_a)^2+\mu^2u_a^2]
 +\tfrac12 g_{mn} h^{pq}\nabla_pu_a\nabla_q u_a\right).
 \end{split}
$$
This follows by differentiating the exact smooth excess mean on the common deformed metric. The last two terms vary the covariant stress at fixed $u_a$. If a density or raised indices are varied their algebraic variations must be included too. State-independent renormalization ambiguities cancel. Direct differentiation of $\nabla^m\Delta\langle T_{mn}\rangle=0$ gives the Ward identity
$\nabla^m\Delta\Pi[h]_{mn}=-(\delta_h\nabla^m)\Delta\langle T_{mn}\rangle$,
including variation of index raising. For $h=\mathcal L_Xg$ compact, $v_a=\mathcal L_Xu_a$ by covariance and uniqueness with zero past, and the response is $\mathcal L_X\Delta\langle T\rangle$. Omitting the local stress variation generally violates this test. This construction does not compute the absolute HHI retarded contacts.

For the matched finite codes below, equality of initial one- and two-point data persists under **any common free propagation** on a smoothly perturbed globally hyperbolic metric with that past. Thus their mean polarization difference is identically zero, including contacts. Equivalently a commutator of two quadratic fields reduces by CCR to terms of degree at most two, giving $\Delta C=0$, while $\Delta N$ can be nonzero. This is a direct refutation of an unconditional inference of dissipation from excess symmetric noise.

## QI-04 · Equilibrium, response domain and influence — DISCLOSED with declared hypotheses

Only in a stationary KMS restriction, take the spectral transform with $e^{+i\omega t}$ in the first argument along future Killing time. For suitable analytic elements or stress tests with the KMS spectral boundary relation, $\widehat W^<=e^{-\beta_H\omega}\widehat W^>$ by the imaginary-time shift. Hence
$$
 \widehat N=\tfrac12\coth(\beta_H\omega/2)\widehat C\quad(\omega\ne0).
$$
For one real autocorrelation the imaginary part of the retarded commutator response above is $\widehat C/4$ with this convention, modulo separately specified local extensions. A symmetric atom at zero frequency is invisible to the commutator. A random conserved variable gives the elementary example. Multiplication by the singular coth at zero cannot recover that atom. The prepared states need not be KMS. Neither the time-ordered contraction nor the retarded polarization equals the symmetric kernel.

For two histories with difference $h_-$ and average $h_+$, the second cumulant has real damping exponent $-N(h_-,h_-)/8$ in the influence factor. Indeed a real Gaussian surrogate with Gram matrix $N$ on finitely many tests obeys $\mathbb E e^{i\xi(h_-)/2}=e^{-N(h_-,h_-)/8}$. The response phase linear in $h_-$ pairs it with the mean varied along $h_+$, with the same half coupling and index/density convention. This is a second-order description. Even a Gaussian KG state has a quadratic stress with higher cumulants.

For a general metric observable the needed condition is that its adjoint stress test belong to the covariance domain (smooth compact suffices, or a limit in the covariance seminorm with a specified approximation). For a common response and a fixed finite family of such smooth tests, PV-01 suppresses the $2\operatorname{tr}G_F^2$ term. Excess stabilization is then exactly vanishing of the summed squared HHI norms of $L_F(u_a)$, with boundedness given by their uniform bound. For a moving response both terms must be controlled on the moving tests. A varying absolute HHI contribution also needs comparison. QI-01 realizes the adjoint on actual metric tests and QI-02 rules out full stabilization in this sector for the positively loaded class. The next test is whether the *absolute* renormalized polarization, fed back into the operator, changes this range or only the propagating part.

## QI-05 · Two-sided nonlinear focusing bound — DISCLOSED for bounded classical ensembles

This is a forward initial-value estimate. The future-normalized comparison in [the flywheel paper](GRAVITATIONAL_FLYWHEEL.md) has a different boundary condition. Keep PV-06's identified affine rays, spherical classical geometries and legitimate interchange of expectation and differentiation. On $[0,L]$ suppose $|\Theta|\le B$ almost surely and $|\theta_d|\le B$ for the comparison with source $\mathbb E S$, initial value $\mathbb E\Theta(0)$, $S=T_{\rm total}(k,k)$. Assume square integrability of $S$ on the product space. Put
$$
 Z(t)=\Theta(0)-\kappa\int_0^t S(s)\,ds,\quad
 J=\int_0^L\operatorname{Var} Z(t)\,dt .
$$
This norm includes initial/source cross covariance. Then
$$
 \frac{e^{-BL}}{2(1+BL)^2}J
 \le \theta_d(L)-\mathbb E\Theta(L)
 \le \frac{e^{3BL}}2 J .
$$
**Proof.** For two independent copies, subtract their integrated Raychaudhuri equations to obtain $x=z-\int_0^\cdot a(s)x(s)ds$ with $x=\Theta_1-\Theta_2$, $z=Z_1-Z_2$, $a=(\Theta_1+\Theta_2)/2$. In time $L^2$, $\|z\|\le(1+BL)\|x\|$, and $\|x\|\le e^{BL}\|z\|$ by the resolvent bound $|x(t)|\le |z(t)|+\int_0^t B e^{B(t-s)}|z(s)|ds$ and Young's inequality. Take half the expected squares. Finally PV-06 gives
$$
 (\mathbb E\Theta)'=-(\mathbb E\Theta)^2/2-\kappa\mathbb E S-\operatorname{Var}(\Theta)/2 .
$$
The integrating factor for the mean gap weights $\operatorname{Var}\Theta/2$ between $e^{-BL}$ and $e^{BL}$. This proves the bounds. With a uniform precaustic bound, mean-gap decay is equivalent to decay in the integrated input norm, even for non-Gaussian correlated sources. The variance hierarchy continues, e.g. $(\operatorname{Var}\Theta)'=-2\mathbb E\Theta\,\operatorname{Var}\Theta-\mathbb E[(\Theta-\mathbb E\Theta)^3]-2\kappa\operatorname{Cov}(\Theta,S)$. It need not close. Two vacuum rays with different bounded initial expansions have positive $J$ over a short interval despite identical subsequent source. No distributional quantum source was squared or restricted to a single ray.

## QI-06 · The marked jumps force superlinear shot noise — DISCLOSED under QI-02 hypotheses

There is a stronger consequence of the actual spatial clock. Put $N_i=1/(-\log\rho_i)$, distinct from the lapse $N$. The spectral intensity of [NS-04](NATIVE_RETURN_SPECTRUM.md) suggests an infinite first absolute frequency moment from the jumps in its unit profiles. A direct translation estimate pays the required unbounded-moment argument, covers **every HM-01 nested interval layout** with the PV regulator contract and gives a rate in the approximation error. Use the right Killing momentum in tortoise coordinates
$$
 p_i(s)=\sqrt{4\pi}\,r(s)v_i(s)
$$
as a vector over the QI-02 selected labels, extended by zero on dropped labels. Write $p_i^0$ for the exact unsmoothed vector on the same selected family before truncation and $\epsilon_i=\|p_i-p_i^0\|_{L^2(ds)}=o(1)$. This is PV's selected vector error by the radial isometry. There exist fixed $C_1,C_2>0$ such that for all sufficiently large $i$,
$$
 \boxed{\quad
 \Delta\operatorname{Var}\!\left(\int l\mathcal C\right)
 \ge C_1 N_i \log^2(C_2/\epsilon_i^2),
 \qquad
 \frac{\Delta\operatorname{Var}(\int l\mathcal C)}{N_i}\longrightarrow\infty .\quad}
$$
Here $c_*<\infty$, $W_E>0$ and calibration is fixed and nonzero. The logarithm compares like units after including the constants. There is no rank-uniform upper bound claimed.

**Proof.** Measure $J$ first in the proper-volume chart of [HM-01/PH-01](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/HAAR_COVARIANT_MATTER.md). Its complete coarse cells have total length tending to $|J|>0$. Choose a fixed $A>1$ with $L_i/N_i\le A$ for all large $i$. Every such cell has length at most $e^A/L_i$, because its mass is $\rho_i^r/\sum_{m=0}^{L_i-1}\rho_i^m$. Thus at least $c_0 L_i$ cells are selected for a constant $c_0>0$. For **every real** $K\ge K_0=2A$, each selected residue class contains at least $\lfloor KN_i/L_i\rfloor\ge KN_i/(2L_i)$ clocks $0\le j<KN_i$. Consequently at least $c_0 K N_i/2$ full terminal intervals in $J$ have length at least $c_1 e^{-K}/N_i$ in $s$, where $c_1>0$ is independent of $K,i$. Indeed their lengths in the original chart are $(1-\rho_i)\rho_i^j$, and the coordinate derivative is bounded below on $J$.

For each such clock $j$, take the unit label direction $W_E^{-1/2}\bigoplus_{n\in E}\sqrt{w_n}|e_{n,j}\rangle$ on the nonrepeating sources. These directions are orthogonal for distinct $j$. In its own interval the projected residual along this direction equals $\sqrt{W_E}(1-\ell_j)$ before multiplying by the smooth momentum factor, with conditional cell fraction
$\ell_j=(1-\rho_i^{L_i})\rho_i^{L_i\lfloor j/L_i\rfloor}$,
by geometric conditioning. In particular $1-\ell_j\ge\rho_i^{L_i}$ stays bounded below at every finite $c_*$. Elsewhere the component is nonpositive, equal to $-\sqrt{W_E}\ell_j$ inside the same coarse cell and zero outside. The smooth multiplier $\sqrt{4\pi}\,r N|\alpha|/\sqrt{V_b}$ is bounded below on $J$ (absorb the common sign of $\alpha$). For $0<y<c_1 e^{-K_0}/N_i$, set $K=K(y)=\log(c_1/(N_i y))$ and use the last $y$ of each interval in the count for this $K$. Translating right by $y$ leaves it, giving a uniformly bounded-below jump in its label component. These test slices are disjoint. Hence with $\tau_y p(s)=p(s+y)$,
$$
 \|\tau_y p_i^0-p_i^0\|^2\ge c_2 N_i y K(y),
 \quad
 \|\tau_y p_i-p_i\|^2\ge c_2 N_i y K(y)/4
 \quad\text{if }16\epsilon_i^2/(c_2 N_i)\le y<c_1 e^{-K_0}/N_i .
$$
The second bound is the triangle inequality with error $2\epsilon_i$, since $K(y)>1$. An exact smooth approximation with $\epsilon_i=0$ is impossible by the first bound.

In the radial isometry, $\Omega=\sqrt{-\partial_s^2+V}$ with $V\ge0$ by RP-01. Thus $\Omega\ge |D_s|$ as forms. Indeed inverses after adding a positive constant reverse form order by the variational formula. Apply
$\sqrt x=\pi^{-1}\int_0^\infty t^{-1/2}x/(x+t)\,dt$.
By Plancherel,
$$
 \int_0^\infty\frac{\|\tau_y p_i-p_i\|^2}{y^2}\,dy
 = C\langle p_i,|D_s|p_i\rangle,\qquad
 C=\int_0^\infty |e^{iu}-1|^2 u^{-2}\,du\in(0,\infty).
$$
Integration over the indicated $y$ range uses
$$
 \int_{16\epsilon_i^2/(c_2 N_i)}^{c_1 e^{-K_0}/N_i}
 \frac{K(y)}{y}\,dy
 =\frac12\left[\log^2\!\left(\frac{c_1 c_2}{16\epsilon_i^2}\right)-K_0^2\right].
$$
One logarithm comes from the jump, the other from the number of geometric clocks resolved at each scale. The PV-02 summed charge variance is at least $\langle p_i,\Omega p_i\rangle/2$ by the thermal multiplier. The bounded correction in QI-02 costs only $O(1)$ in the square root of variance. This proves the result, including the regime $c_*=0$ in which coarse resolution alone can be much smaller than $N_i$.

The discriminating hypothesis is the orthogonal edge record. If a source repeats the same edge at every clock the entire residual is zero, and the sign separation across the interval endpoint is false. Taking $c_*\to\infty$ also forfeits the uniform jump. No assertion that the nonrepeating sector exists is needed to state the conditional obstruction.

## Evidence and boundaries

The [exact probe](probes/verify_quantum_response.py) checks algebraic coefficients, polarization contact signs, kinetic integration identity and the finite phase tests. The [second probe](probes/marked_jump.py) checks 136 vacuum-ray pairs and 60 exact geometric shifts with synthetic distinct labels and a repeated-label null. The continuum conclusions use the arguments above, including inherited PV-03. Background literature checked at the author abstracts includes [Gérard on HHI](https://arxiv.org/abs/1608.06739), [Hollands and Wald on stress conservation and perturbative agreement](https://arxiv.org/abs/gr-qc/0404074), and [Hu and Verdaguer on stochastic gravity](https://arxiv.org/abs/0802.0658). No priority claim for Kubo response, the KMS identity or second cumulant calculus. No absolute renormalized semiclassical equilibrium, global stability or physical gravitational experiment is inferred.
