# Constrained response of the two-sided PONTIS bridge

**Main result (UR-01–09, DISCLOSED within the specified linear classical model).** Spherical gravity has a constraint charge and a propagating material field. The charge integrates the *actual* returning horizon flux. The material field sees a different potential from the massive returning field. Its potential can be negative, yet an exact square completion gives a positive energy. For each fixed smooth seam-cut momentum preparation the forced linear exterior settles locally to a static charge profile, with a free dispersive remainder in energy. The estimates depend on a logarithmic spectral moment of the preparation. A compact metric probe still inherits the fixed quantum variance obstruction at the level of linear constrained smears.

[Native action CJ-02](../../2026-12-09/principia_coniunctionis/GEOMETRY.md), [PO-07/08](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md) at main 4f36fefefd779962d8dd1f76a36e103bd8972408. Donors [PH-02/07, EP-03/06, RP-01–04](https://github.com/femboy2112/SUCC/tree/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae) and [PD-01–04, PV-01–04](https://github.com/femboy2112/SUCC/tree/ae37afec6973b83a1ea911f36b86667e0f7a262e). We use their **fixed** smooth native background and vary the full native matter. The result is a derivative at zero loading. It does not identify the classical solution with a semiclassical spacetime. The HHI state enters only through fixed-background relative sources and noise.

Classical context includes [Kimura and Tanaka on S-deformation](https://arxiv.org/abs/1805.08625), [D'Ancona and Selberg, §3 on step potentials](https://arxiv.org/pdf/1010.3433) and the half-line Weyl/Stone methods cited in RP-02. We give the model-specific factor, constraints, scattering and estimates below. No originality claim for those general techniques, and no Schrödinger time-decay estimate is assumed for the wave group.

## UR-01. Domain and regular causal construction

Use signature $(-+++)$, $\kappa=8\pi G>0$, $d\ge2$ integer, $h=d-1/2$, $c=d(d-1)$, $\beta^{-1}>16ch^2+2$, $\Lambda\le0$ and fixed magnetic charge $q\ne0$. Put $D=Y^2-c$. The Lagrangian per invariant volume is

$$
\frac{\mathcal R-2\Lambda}{2\kappa}
-\frac{(\nabla\chi)^2}{2}-W(\chi)-\frac{Z(\chi)}4{\cal F}^2
-\frac12\big(|\nabla u|^2+\mu^2 |u|^2\big)
$$

with $d\chi/dY=\sqrt{K}$, $K=(Y^2+c)/(2\kappa Y^2D)$, $\kappa q^2 Z=\beta Y-\beta^2 chY^2/D^2$,
$\kappa W=1/(2\beta Y)-ch/(2D^2)-Y(Y^2-2c)/D^2-\Lambda$. Hold these functions fixed. Write
$\mathcal U(r,\chi)=W+Z q^2/(2r^4)$, with $r$ and $\chi$ **independent** when differentiating. Spherical source-free Maxwell has just the magnetic integral and the electric displacement integral by $d{\cal F}=d(Z*{\cal F})=0$. Fix both at $(q,0)$. Then $\mathcal F=q\sin\theta\,d\theta\wedge d\varphi$ and the electric field remains zero. Changing magnetic flux changes the problem. An infinitesimal electric charge at zero electric background would be a further constant with zero first-order stress. No nonspherical modes are included.

Let $S$ be a smooth spherical symmetric tensor conserved in the background, with $P_\perp=S^\theta{}_\theta$. Compute

$$
L=\delta(G_{\rm Ein}+\Lambda g-\kappa T_{\rm native})=\kappa S .
$$

Here $T_{\rm native}$ includes Maxwell and $\chi$. In particular take $u=\sqrt{\epsilon}\,u_1+O(\epsilon^{3/2})$ with fixed $\mu>0$, zero background $u$, $u_1$ a finite real free KG multiplet on the background. Then $S=\sum T[u_{1,j}]$ at order $\epsilon$. Its free equation is the full additional matter evolution needed at this order. Its change due to $\delta g$ first enters the stress at order $\epsilon^2$. The ordinary first variation in *field amplitude* gives zero added stress. These statements are local Taylor statements for smooth data, or equivalently the coefficient equations. A nonzero background multiplet requires a different linearization.

In PO's regular coordinates $g=-E\,dU\,dV+r^2d\Omega^2$, $E=e^{2a}$, $g_{UV}=-E/2$, $w=-UV$, the native background has $r^2=\beta y$, $Y=y$, $E=F/(k_H^2w)$, $F=2(y-h)$, $dx/dy=\sqrt{y^2-c}/y$, $ds/dx=1/F$, $w=e^{2k_Hs}$ in each exterior, $k_H=2h$. Use the smooth extension through $w=0$ within PO's domain. Local independent reparametrizations of $U,V$ may be used. Set $M=\kappa Z q^2/(2r^4)$ and define the three native mixed right sides for $X=(r,a,\chi)$ by

$$
\begin{aligned}
H_1&=-r_Ur_V/r-E/(4r)+Er(\Lambda+\kappa\mathcal U)/4,\\
H_2&=r_Ur_V/r^2+E/(4r^2)-EM/2-\kappa\chi_U\chi_V/2,\\
H_3&=-(r_U\chi_V+r_V\chi_U)/r-E\mathcal U_\chi/4 .
\end{aligned}
$$

For $z=(R,A_1,C)=\delta X$, $D H[z]$ denotes the explicit linear operation of taking the coefficient of $\tau$ after replacing $(X,X_U,X_V)$ by $(X,X_U,X_V)+\tau(z,z_U,z_V)$ in these three formulas. Thus $\delta E=2EA_1$, $\delta M=M(Z_\chi C/Z-4R/r)$, $\delta\mathcal U=\mathcal U_\chi C-4MR/(\kappa r)$ and $\delta\mathcal U_\chi=\mathcal U_{\chi\chi} C-2 q^2 Z_\chi R/r^5$. The reduced propagator solves

$$
z_{UV}=D H[z]+\kappa (r S_{UV}/2,\ -S_{UV}/2-E P_\perp/4,\ 0),
$$

$$
R_{ii}-2a_i R_i-2(A_1)_i r_i
=-\frac{\kappa}{2}(R\chi_i^2+2r\chi_i C_i+r S_{ii}),\qquad i=U,V .
$$

Indeed $\mathrm{Ric}_{\theta\theta}=1+4(r_Ur_V+r r_{UV})/E$, $\mathrm{Ric}_{UV}=-2a_{UV}-2r_{UV}/r$. Trace reversal gives additional angular and mixed sources $2r^2 S_{UV}/E$ and $E P_\perp/2$. The $ii$ equations use $\mathrm{Ric}_{ii}=-2(r_{ii}-2a_i r_i)/r$. The last native equation is $\Box\chi=\mathcal U_\chi$. It supplies the material exchange with Maxwell. Writing $D_{ab}=L_{ab}-\kappa S_{ab}$, the linearized contracted Bianchi identity and on-shell matter leave $\partial_V(r^2 D_{UU})=\partial_U(r^2 D_{VV})=0$ because mixed and angular residuals vanish. The background residual is zero. Thus the two constraints propagate exactly. Nonconserved inserted noise would violate this calculation.

On a closed future null rectangle inside a smooth chart, prescribe $A_1,C$ on the two past legs matching at the corner and $R,R_U,R_V$ there. Obtain $R$ along each leg by its displayed linear ODE. The two lapse traces fix null reparametrizations once the corner, coordinate origins and relative boost have been marked. Scalar traces and corner data are physical or preparation data. For the zero-incoming retarded problem set all free traces and corner variations to zero. For an interior point $(U,V)$ take the sum of the two leg values minus the corner value and add the double integral of the mixed right hand side from the corner. Iterate this affine map. On a rectangle of side lengths at most $\ell$, the homogeneous integral operator has $C^1$ norm at most $C(\ell^2+2\ell)$ since a first derivative removes one integral. Choose this below $1/2$ and tile any fixed regular rectangle. Leg ODE bounds and the resulting convergent Neumann series give

$$
\|z\|_{C^1}\le C_{\rm rect}
(\|\text{free traces}\|_{C^1}+|\text{corner data}|+\kappa\|S\|_{C^0}).
$$

For smooth input, differentiation of the mixed equations gives successive transport equations for pure derivatives on the same compact domain, hence smooth solutions. The integral support lies in the causal past, including the legs. This is one explicit $R_{\rm ret}$ including $\kappa$. The constants require $r>0$, regular coefficients and finite rectangles. There is no division by a vanishing expansion.

For an already prepared source one must also solve initial constraints. In PD coordinates $T=(U+V)/2$, $X_{\rm sp}=(V-U)/2=\ell$ on $T=0$, impose $a=a_T=0$, $r_T=\chi_T=0$ for the background. For fixed initial native scalar and scalar momentum and zero lapse variations on this slice, the linear initial equations are

$$
R''=\partial_r H_0 R+\partial_{r'}H_0 R'-\kappa r S_{TT}/2,\quad
\partial_\ell R_T=-\kappa r S_{T\ell}/2,\quad
H_0=\frac{1-r'^2}{2r}-\frac r2(\Lambda+\kappa(\chi'^2/2+\mathcal U)).
$$

Primes here are proper distance derivatives. These follow from the time-symmetric background Hamiltonian constraint (extrinsic quadratic terms have zero derivative) and $\mathrm{Ric}_{T\ell}$. Fix $R,R',R_T$ to zero at the marked throat for PH data. Evolve with the wave Duhamel integral of $4z_{UV}$ on compact Cauchy diamonds, with the same short-time estimate. The initial ODE is a spatial preparation, distinct from causal evolution of those data. A nonzero initial positive source cannot be combined with arbitrarily vanishing perturbations on that entire slice. All retarded statements below keep this distinction.


## UR-02. The invariant constraint charge

Work first inside a static exterior in polar areal gauge,

$$
g=-A^2 f dt^2+f^{-1}dr^2+r^2d\Omega^2,\quad
m=r(1-f)/2,\quad f=|\nabla r|^2,\quad B=Af.
$$

Here $A=2\sqrt{D}/r$, $f=F r^2/(4D)$, $B=dr/ds$, $A^2 f=F$ on the background. This $A$ is distinct from PO's Kruskal coefficient. Prime henceforth means $d/dr$ unless a variable is specified. Let $b=\chi'_0=\sqrt{2(y^2+c)/(\kappa D)}/r$, $n=\delta m|_r$, $p=\delta\chi|_r$, $\lambda=\delta\log A$ in this gauge. For any background scalar $J_0(r)$, $\delta J|_r=\delta J-J'_0R$ is gauge invariant, even at a stationary point of $r$ if $J_0(r)$ is smooth. In particular $n,p$ extend by this formula. The lapse gradient is invariant too, since $\Box_2 r=f'+f(\log A)'$ using the orbit metric in polar gauge. Thus
$f\lambda'=\delta(\Box_2 r)|_r-(\delta f|_r)'-(\log A)' \delta f|_r$. Only the time normalization remains.

Write $\rho=S(N,N)$ and $P=S(e_r,e_r)$ with $N=\partial_t/\sqrt F$, $e_r=\sqrt f\,\partial_r$. For a general spherical metric, the orbit Einstein tensor is
$-2\nabla_a\nabla_b r/r + g_{ab}[2\Box_2 r/r-(1-f)/r^2]$.
Taking $t,t$, $r,t$ and the radial minus temporal mixed diagonal components gives
$m'=\tfrac{r^2}2(\Lambda+\kappa\rho_{\rm tot})$,
$m_t=\kappa r^2 T^r{}_t/2$ and
$(\log A)'=\kappa r(\rho_{\rm tot}+P_{\rm tot})/(2f)$.
The angular equation follows by radial Bianchi once these and the material equation hold, since the remaining angular residual enters that divergence with coefficient $-2/r$. On the static background

$$
(\log A)'=\kappa r b^2/2,\qquad (B r^2 b)'=A r^2\mathcal U_\chi .
$$

The linear constraints are therefore

$$
n'+(\log A)' n=\kappa r^2(f b p'+\mathcal U_\chi p+\rho)/2,\quad
n_t=\kappa r^2 f(b p_t+S_{rt})/2,\quad
\lambda'=\kappa r b p'+\kappa r(\rho+P)/(2f).
$$

Define the material-corrected mass variation

$$
Q=A n-\frac{\kappa}2 B r^2 b p .
$$

The background scalar identity turns the first two equations into

$$
Q'=\frac{\kappa}2 A r^2\rho,\qquad
Q_t=\frac{\kappa}2 B r^2 S_{rt}.
$$

Integrability is precisely the Killing current conservation law $\partial_t(Ar^2\rho)=\partial_r(B r^2 S_{rt})$. A chosen corner fixes the integration constant. For zero past data the time integral at fixed radius is causal. For prepared data the spatial integral on the initial slice is mandatory. The charge jump between spheres is $G$ times intervening Killing energy, since the sphere integral gives $4\pi$. This construction needs no ADM normalization. In vacuum with respect to $S$, $Q$ is constant while $n$ need not be. A signed smooth spacetime-compact conserved source with trivial initial charge must have zero integrated Killing energy on each complete slice without boundary flux. An instantaneous switch-on of strictly positive isolated energy fails that test.

## UR-03. Horizon value, affine memory and noncommuting limits

The formula for $Q$ extends directly to the future right horizon, using the **regular** chart. Let $r_H=\sqrt{\beta h}$. Since $r_U=-V r_w$, $r_V=0$ and $f=-4r_Ur_V/E$, there $\delta f=4 V r_w R_V/E$, $f'_H=4r_w/E$ and $A_H f'_H/2=k_H$ (here $A_H$ denotes the polar lapse factor at the horizon). Consequently

$$
Q_H(V)=k_H r_H(R-V R_V),\quad
R_{VV}=-\kappa r_H S_{VV}/2,\quad
\partial_V Q_H=G\,4\pi r_H^2 k_H V S_{VV}.
$$

The middle identity uses $a_V=r_V=\chi_V=0$ there. Thus the retarded solution on the marked generator with zero variations at the bifurcation sphere is
$R(V)=-\kappa r_H\int_0^V(V-v)S_{vv}\,dv/2$.
A homogeneous term proportional to $V$ changes the radius rate and cancels from $Q_H$. The source-weighted flux is precisely the response of a gauge-invariant mass variable. The linearly decreasing radius coefficient on this *anchored* ray for nonzero positive compact pulses warns against a uniform-in-affine-time perturbation expansion or its identification with a teleologically chosen event horizon.

Take PH/EP's right seam-cut smooth momentum sequence with zero initial field, fixed amplitude and cofinal divisibility, as the coefficient $u_1$. Anchor $Q_H(0)=0$. For each regulator $i$ the RP-03/04 horizon theorem gives

$$
Q_{H,i}(V)= G H_i(V)/\beta_H,\qquad Q_{H,i}(\infty)=G E_{K,R,i},
\quad \beta_H=2\pi/k_H .
$$

For every fixed cut beyond the initial collar the first quantity tends to $G E_{K,R,*}/2$, while taking the full flux first gives $G E_{K,R,*}$. Here $E_{K,R,*}=\alpha^2 W_E f_{\rm clock}(c_{\rm ap})\int_{\rm right\ collar}\sqrt F\,d{\rm vol}_\Sigma/(2V_b)$ with $f_{\rm clock}(c_{\rm ap})=2/(1+\exp c_{\rm ap})$ and $c_{\rm ap}=\lim(-\log\rho_i)L_i$. The unknown nonrepeating weight $W_E$ may vanish. These are limits of **linear coefficients** on the original reference. The same calculation holds on the left using its own future generator. No arbitrary thermal or stochastic operator has been restricted to a null line.

## UR-04. Eliminate the constraints and compute the material Green operator

The native scalar equation before linearization reads
$-\partial_t(r^2\chi_t/B)+\partial_r(B r^2\chi')=A r^2\mathcal U_\chi$.
The extra terms on the linearized left after moving the right side over are $B r^2 b\lambda'-(2A r n b)'$.
Substitute UR-02. The $p'$ terms cancel and the remainder is
$-(\kappa B r^3 b^2)'p-(2rbQ)'+\kappa A r^3 b(\rho+P)/2$.
Using $\partial_s=B\partial_r$, $\psi=r p$ gives

$$
\begin{aligned}
(\partial_t^2+H_\chi)\psi&=J,\qquad H_\chi=-\partial_s^2+V_\chi,\\
V_\chi&=B B'/r+AB\mathcal U_{\chi\chi}+
          \frac{\kappa B}{r^2}(B r^3 b^2)',\\
J&=-\frac{2B}{r}(rb)' Q+\frac{\kappa F r^2 b}{2}(P-\rho).
\end{aligned}
$$

In particular $P-\rho=-\mu^2|u_1|^2$ for radial massive data. The term proportional to $Q$ would be missed by keeping only the scalar's direct stress. For a source integrable in time with values in $L^2(ds)$ on bounded intervals the solution is

$$
|\psi(t)\rangle=\cos(t\Omega)|\psi_0\rangle+
\frac{\sin(t\Omega)}{\Omega}|\pi_0\rangle+
\int_0^t\frac{\sin((t-\tau)\Omega)}{\Omega}|J(\tau)\rangle\,d\tau,\quad
\Omega=H_\chi^{1/2}.
$$

The sine quotient uses its continuous value at zero. UR-05 gives positivity. Recover $n,\lambda'$ from UR-02 and choose a time normalization for $\lambda$. Finite propagation follows by local wave energy or UR-01. The lapse value defined by spatial integration is a coordinate choice. No signal between static wedges follows. Both $s$ ends are infinite and no reflecting condition is imposed at finite $s$.


## UR-05. Exact positivity, empty bound spectrum and local decay

Put $u_*=c/y^2$, $z=h/y$, $w_*=r^2 b>0$, $D_*=\partial_s-(\log w_*)_s$. The following identity is the stability mechanism:

$$
H_\chi=D_*^\dagger D_*+\mathcal P,\qquad
\mathcal P=4(1-z)\frac{(1-u_*)^2/\beta-u_* z}{(1-u_*)(1+u_*)}>0.
$$

To reproduce it, use $\mathcal U_{\chi\chi}=(\mathcal U_{YY}-K_Y\mathcal U_Y/(2K))/K$ at fixed $r$ before setting $r^2=\beta y$. Writing $u=u_*$ only in this calculation, direct expansion gives
$V_\chi=(1-z)[4(1-u)/(\beta(1+u))+P_4/((1-u)^3(1+u)^2)]$ with

$$
P_4=1+6u+20u^2+34u^3+3u^4+z(1-18u-20u^2-22u^3-5u^4).
$$

Apply $\partial_s=2(1-z)y\partial_y/\sqrt{1-u}$ to $w_*=\sqrt{2\beta y(1+u)/(\kappa(1-u))}$ and subtract $w_{*,ss}/w_*$ from $V_\chi$ to obtain $\mathcal P$. Indeed $(1-u)^2/\beta\ge 1/(16 h^4\beta)>c/h^2\ge u z$. The bare potential is **negative** at $h=3/2,\ \beta=1/100,\ y=38/25$. The bare value there is $-341314825493461/251706239999064$, while $\mathcal P=991175/4965042$.

The smooth real bounded potential tends exponentially to $0$ at the left and $1+4/\beta$ at the right, from the native asymptotics in RP-01. On $L^2(\mathbb R,ds)$ use the self-adjoint operator with domain $H^2$, form domain $H^1$. Integration by parts on compact support and closure prove nonnegativity. There is no spectral gap, by wide normalized test bumps far to the left. A bounded zero solution would have zero derivative limit on the left by integrability and boundedness, and decay exponentially on the right by the positive limiting potential (or use the decaying and growing fundamental solutions there). Integrating the square identity on expanding intervals leaves boundary terms $\bar\psi D_*\psi$ tending to zero. Hence there is neither a zero eigenfunction nor a bounded threshold state at zero.

For completeness, away from energies $0,1+4/\beta$ take the left Jost wave outgoing toward $-\infty$ and the right solution outgoing or decaying toward $+\infty$. The half-line tail Volterra equations use the sine kernel for each limiting constant with its complex outgoing wavenumber, after factoring out the outgoing exponential. On compact bands avoiding thresholds the factored kernels are bounded uniformly up to the real axis because the imaginary part of each wavenumber is nonnegative. Iteration is bounded by the exponential series in the integrable tail difference. This gives continuous boundary data and first derivatives on finite intervals by ODE continuation. Their Wronskian cannot vanish for positive energy since the left current is strictly negative and the right current nonnegative. The Green kernel from their ordered product divided by minus the Wronskian has continuous boundary values between compact tests. Stone inversion and density give absolute continuity there. Neither positive threshold nor any other positive energy admits an $L^2$ eigenfunction since every nontrivial solution has oscillatory left asymptotics with nonzero coefficients. A singular measure supported on the two thresholds could only consist of atoms. This proves pure absolute continuity. In particular this material channel opens at the outer end above frequency $\sqrt{1+4/\beta}$, unlike the confining massive spectator.

Use the completion of compact smooth pairs in the energy norm

$$
\|(\psi,\pi)\|_{\cal E}^2=\|\pi\|_2^2+\|D_*\psi\|_2^2+
\|\sqrt{\mathcal P}\psi\|_2^2 .
$$

The norm controls $H^1$ of the field on every compact interval. The wave group is isometric in the **global** energy norm, and the norm growth under forcing is at most $\int\|J\|_2\,dt$. Indeed $(H_\chi^{1/2}\psi,\pi)$ identifies this completion with $L^2\oplus L^2$ by density of the range, and the group becomes a rotation at spectral frequency $\sqrt E$. Absolute continuity and Riemann–Lebesgue give weak decay of free energy data. For smooth compact initial data the same energy bound for the time derivative controls $\pi$ locally in $H^1$ and $\psi$ locally in $H^2$ by the wave equation. Compact embedding on any bounded interval upgrades weak decay to strong $H^1_{\rm loc}\oplus L^2_{\rm loc}$ decay. Approximate arbitrary finite-energy data by these smooth pairs and use the uniform energy bound. This argument needs no uniform decay rate.

## UR-06. The permanent charge and the finite-regulator source estimate

Let the additional source be exactly the spherical momentum-only data of RP-01, with a finite smooth component bank, each initially compact in $s$ (the EP-06 seam cut). Choose zero initial charge between the horizon and the inner edge of the support and finite-energy native radiative data. This admits a source-matched realization. On a collar set the PH-07 initial data as in UR-01. Near the seam they are unperturbed. Outside the support extend $p$ smoothly to zero at large radius and take $p_t=0$ initially. Solve UR-02 with the inherited $Q$, so the chosen extension retains the constraint mass. On overlap $p=-bR$ for the fixed initial proper-coordinate scalar. The exterior extension is additional free data and the late local result below is independent of it within the energy class.

Write $v=\sqrt{4\pi}\,r u_1$ and $p_0=v_t(0)$, $v(0)=0$. Its Hamiltonian $H_m=-\partial_s^2+V_m$ is precisely RP-01 with $V_m=\mu^2 F+r_{ss}/r$, $\mu>0$. Then

$$
Q_\infty-Q(t,s)=G\int_s^\infty e(t,\sigma)\,d\sigma,\quad
e=\tfrac12(|v_t|^2+|v_s-Bv/r|^2+\mu^2 F|v|^2),\quad
Q_\infty=G\|p_0\|_2^2/2 .
$$

This follows by changing variables in UR-02 and using finite speed on each finite time slab. Norms sum all finite components. Define $D_Q=-2B(rb)'/r$. The stationary forcing $J_\infty=D_Q Q_\infty$ decays exponentially at both ends, with $D_Q=O(e^{4hs})$ on the left and $O(y^{-2})$ or faster on the right. Since $\int |D_Q|^2/\mathcal P<\infty$, the linear functional $\phi\mapsto\int J_\infty\phi$ is continuous on the field energy space. Riesz representation gives the unique static solution $\psi_\infty$ there of $H_\chi\psi_\infty=J_\infty$. This allows a nonzero horizon limit, without inverting the gapless operator on arbitrary $L^2$ data. For $Q_\infty\ne0$ it is nontrivial because $c>0$ and $rb$ is not constant.

**Weighted dwell estimate.** For $\omega(s)=\min(1,e^{h s})$, there is a finite constant depending on geometry, origin of $s$ and mass such that

$$
\int_{\mathbb R} I(t)\,dt\le C\|[\log(2+\sqrt{H_m})]^{1/2}p_0\|_2^2,\qquad
I(t)=\int \omega (|v_t|^2+|v_s|^2+(1+V_m)|v|^2)\,ds.
$$

Here is a proof paying both spectral endpoints. Use RP-02's real $\phi(k,s)$ normalized to left travelling-wave amplitudes of modulus $1/\sqrt{2\pi}$. By temporal Plancherel on compact positive bands for $\sin(kt)/k$ and $\cos(kt)$ it suffices to prove

$$
\int \omega\,[k^2\phi^2+\phi_s^2+(1+V_m)\phi^2]\,ds
\le C k^2\log(2+k).
$$

Choose $s_0>0$ large enough that $V_m'\ge a V_m>0$ to the right (here prime is $s$ derivative), by the explicit RP-01 potential. For $k$ bounded below by a positive constant the left Jost iteration up to $s_0$ gives $|\phi|\le C$ and $|\phi_s|\le C(1+k)$ there. On the right the virial identity
$\mathcal B_s=-V_m'\phi^2$, $\mathcal B=\phi_s^2+(k^2-V_m)\phi^2$
gives $\int_{s_0}^\infty V_m\phi^2\le C(1+k^2)$. The bracket at infinity vanishes along a sequence because the right recessive solution has finite tail form norm. For large $k$ let $s_1$ be the unique right-tail point with $V_m(s_1)=k^2/2$. Beyond $s_1$, $\int\phi^2\le C$, and integrating the eigen-equation against $\phi$ controls the integral of $\phi_s^2$ there by $Ck^2$ including the boundary term since $\mathcal B(s_1)\le C k^2$. On $[s_0,s_1]$, $\mathcal B\le Ck^2$ gives $\phi^2\le C$. The length is $\log k+O(1)$ by RP-01. Bounded positive bands away from zero use $\inf_{s\ge s_0}V_m>0$ and the same integration directly at $s_0$.

The logarithmic cost is sharp. At $s_0$ the left asymptotic amplitudes and integrated virial give $\mathcal B(s_0)=2k^2/\pi+O(1)$ since $\int_{-\infty}^{s_0}|V_m'|<\infty$. On $[s_0,s_1]$, $|\mathcal B-2k^2/\pi|\le C(1+V_m)$, and $\int_{s_0}^{s_1}V_m\le Ck^2$. Thus the full weighted stationary integral displayed above is $(2/\pi)k^2\log k+O(k^2)$.

Near zero normalize the right recessive solution $l_k$ by $l_k(s_0)=1$. It is continuous in the right form norm and in boundary derivative for small $k$. Subtract a fixed smooth compact lift of the boundary value and use the Dirichlet resolvent, bounded since $\inf_{s\ge s_0}V_m>0$. On the left the zero-energy Jost solution $f_-(0)$ tends to one with derivative tending to zero, and the small-$k$ boundary data at $s_0$ are continuous by the Volterra kernel bound $|\sin(kx)/k|\le |x|$ and exponential tail moments. The Wronskian $W(f_-(0),l_0)$ is nonzero. Otherwise the bounded left and recessive right solution, integrated against its own equation, gives zero integral of $\phi_s^2+V_m\phi^2$, impossible. The normalization of RP-02 therefore gives $\phi=O(k)l_k$ since the unnormalized left amplitude has modulus $|W(f_-,l_k)|/(2k)$. Propagating $l_k$ to the left from $s_0$ gives $|l_k(s)|\le C(1+|s-s_0|)$ and $|(l_k)_s|\le C$ uniformly there. Indeed divide the integral equation by $1+|s-s_0|$ and apply Gronwall with the integrable weight $(1+|s-s_0|)V_m(s)$, then differentiate. This proves the bound near zero. Band exhaustion by the resulting estimate and local energy convergence proves the asserted time integral for the actual data.

**Physical dwell clock.** For the actual positive density $e$ above, temporal Plancherel and time reflection of momentum-only data give a spectral dwell function

$$
\int_0^\infty\!dt\int\omega e\,ds=\frac12\int_0^\infty T_\omega(k)|\widehat p_0(k)|^2\,dk,\qquad
T_\omega(k)=\frac{\pi}{2k^2}\int\omega[k^2\phi^2+(\phi_s-B\phi/r)^2+\mu^2 F\phi^2]ds .
$$

The transform here is the RP-02 real spectral one. The preceding estimates give $T_\omega=\log k+O(1)$ at high frequency. Indeed writing $m_*=B/r$, the difference of the spatial part of the integrand from $k^2\phi^2$ is exactly $[\phi(\phi_s-m_*\phi)]_s$ by the eigen-equation. Integrating against $\omega$ costs $O(1)$ at large $k$ after one further integration by parts on the left, since $\omega'$ vanishes on the right and the left amplitudes are bounded. The same leading asymptotic as for the stationary integral then follows, with the extra unit-weight $\phi^2$ term there costing $O(1+\log k)$. Using the more precise [NS-03 Wronskian](NATIVE_RETURN_SPECTRUM.md) also fixes the constant. Its cosine normalization is $\sqrt{2\pi}\,\phi$ up to sign, so $\int_0^\infty\phi^2=\delta'(k)/(2\pi)+O(1/k)$. On the left the weighted cosine squared contributes $1/(\pi h)+O(1/k)$ by direct integration and the Volterra estimate. Therefore

$$
T_\omega(k)=\tfrac12\delta'(k)+1/h+o(1)
=\log(2k/B_{\rm wall})+1/h+o(1),\qquad
B_{\rm wall}=\mu\sqrt{2a_+}
$$

in NS's fixed origin. This weighted time counts the whole momentum preparation, including its prompt half. In the PV-03 regime the selected orthogonal components carry at least $M_J/2$ squared velocity norm above $\gamma/\eta_i$. The radial unitary from the static configuration space into $L^2(ds)$ is $f\mapsto\sqrt{4\pi}r f$. Hence total weighted dwell is at least $(M_J/4)(\log(1/\eta_i)-C)$ for large $i$. No upper asymptotic for an arbitrary regularization follows from $L^2$ accuracy alone. Small spectral tails can have large logarithmic moments.

**Consequent integrability of the forcing.** Since $B/r$ is bounded, $e$ is controlled by the unweighted integrand. Minkowski and $\|D_Q\,1_{(-\infty,\sigma]}\|_2\le C\omega(\sigma)$ give
$\|D_Q(Q_\infty-Q)\|_2\le C I(t)$.
Also $\|\sqrt\omega\,v\|_\infty^2\le C I(t)$ by the one-dimensional Sobolev inequality and bounded logarithmic derivative of $\omega$ almost everywhere. Since $F b\le C\omega\sqrt{1+V_m}$ on both ends and the intervening compact set,

$$
\|J-J_\infty\|_2\le C I(t),\qquad
\int_0^\infty\|J-J_\infty\|_2\,dt\le C\|[\log(2+\sqrt{H_m})]^{1/2}p_0\|_2^2 .
$$

Indeed the remaining term is $-\kappa\mu^2 F b |v|^2/(8\pi)$, so one weighted factor goes in $L^\infty$ and the other in $L^2$. This is where the native mass and the constraint cancellation in UR-04 matter.


## UR-07. Local stabilization with a surviving geometric record

Let $\mathsf U(t)$ be the free material wave group on $\mathcal E$. The late radiation datum is the convergent integral

$$
X_+=(\psi_0-\psi_\infty,\pi_0)+
 \int_0^\infty\mathsf U(-\tau)(0,J(\tau)-J_\infty)\,d\tau .
$$

By Duhamel the distance in energy between $(\psi(t)-\psi_\infty,\psi_t(t))$ and $\mathsf U(t)X_+$ is bounded by the remaining $L^1_tL^2_s$ tail. Thus UR-05 gives strong local convergence to $(\psi_\infty,0)$ in $H^1\oplus L^2$. To see that the source terms themselves settle locally, apply the dwell estimate to time derivatives. The differentiated field has cosine data $p_0$ and zero initial velocity, so its Plancherel estimate uses one extra factor $k^2$ under the spectral integral, finite by smooth compact data. The weighted vector defining $I(t)$ is therefore in $H^1_t(L^2_s)$ and tends to zero at late times by the fundamental theorem of calculus and Cauchy–Schwarz. In particular $Q\to Q_\infty$ uniformly on compact exterior intervals and $\rho,P\to0$ there in $L^1$. Recover

$$
p\longrightarrow\psi_\infty/r,\qquad
n\longrightarrow Q_\infty/A+\kappa r^2 f b\,\psi_\infty/(2r),\qquad
\lambda'\longrightarrow\kappa r b(\psi_\infty/r)' .
$$

Convergence of $p,n$ is locally uniform and that of $\lambda'$ is locally $L^1(dr)$, sufficient for relative lapse on each compact interval. Thus a finite observer can lose the radiative signal while retaining a permanent mass and material response. The free remainder can still carry nonzero energy. In particular adding arbitrary free incoming native data changes $X_+$ without changing $Q_\infty$. No friction or negative energy has been inserted.

This is **fixed-regulator, first-order exterior** stabilization. The energy bound involves $\|[\log(2+\sqrt{H_m})]^{1/2}p_0\|$ and supplies no common relaxation time for the refining Haar data. UR-03 already detects failure of uniform full-flux return when the limiting load is positive. Global nonlinear stability, convergence at arbitrary horizon cuts of the perturbed metric and stability of a state-dependent quantum polarization operator all require separate arguments.

## UR-08. A compact pure-metric detector of the surviving noise

The naive claim that a constraint projects out every dangerous charge fluctuation is **REFUTED** in the common linear constrained response. Here is a detector supported in two spatial transition regions for a source between them. It uses no direct measurement of the material perturbation. The proof also specifies a weak observable for which the quantum covariance is well-defined without postulating a random metric field.

Fix the interior support and time window of PV-02, with room on each side for compact ramps inside the exterior. Write $D_b=\kappa B r^2 b/2$. Choose a smooth compact spatial cutoff $\zeta=1$ on the causal plateau, zero beyond the ramps, so that $\int_{\rm ramp}\zeta' D_b\,dr=0$ **separately on each ramp**. Such signed cutoffs exist. $D_b$ is analytic nonconstant (zero at the horizon, positive inside). In each ramp choose two smooth unit-integral bumps with different $D_b$ averages. Take their unique linear combination with total integral $+1$ or $-1$ and weighted integral zero, and integrate to obtain $\zeta$. A monotone cutoff fails because $D_b>0$. Let $H_b(r)=\int_{r_H}^r \zeta' D_b\,dr$. It vanishes outside the ramps and throughout the plateau.

For fixed smooth compact time window $g(t)$ of integral one, form

$$
\mathcal O=\frac{8\pi}{\kappa}\int g(t)\,dt\int
 \left[-\zeta' A n-\frac{H_b}{\kappa r b}\lambda'\right]\,dr .
$$

Both metric variables are local invariant variations by UR-02. Integration by parts and the two constraints give exactly

$$
\mathcal O=4\pi\int g(t)\,dt\int
\left[\zeta A r^2\rho-\frac{H_b}{\kappa b f}(\rho+P)\right]\,dr .
$$

Indeed $\int\zeta Q'=-\int\zeta'A n+\int\zeta'D_b p$ and the last term is $-\int H_b p'$. The right side is $S(F_{\rm comp})$ for the **smooth compact spacetime** tensor
$F_{\rm comp}=g[\zeta N\otimes N-H_b(N\otimes N+e_r\otimes e_r)/(\kappa b f A r^2)]$.
Thus the adjoint response on this observable is explicit, including all constraints. A homogeneous solution drops out exactly. The coefficient $1/\kappa$ in the detector simply fixes units. Multiplying $\mathcal O$ by $\kappa$ restores the usual response variance factor $\kappa^2$.

For every confined component in PV-03's selected cells, its free solution stays on the plateau during the time window, and the extra ramp terms vanish in the bilinear cross stress with **any** KG solution. Hence the quantum linear term for $F_{\rm comp}$ equals the PV-02 conserved cross charge on those components. Rotationally invariant smears use the spherical average of the stress, a conserved source by rotational symmetry. PV-01 positivity and PV-03's low-band estimate now give the same bound for the total Gaussian preparation,

$$
\Delta\operatorname{Var}(\mathcal O)
=\Delta N_i(F_{\rm comp},F_{\rm comp})
\ge \gamma M_J/(4\eta_i)\quad\text{for large }i
$$

under the same fixed calibration, HHI, smoothing, cofinality and positive selected loading assumptions. Here $\eta_i$ is the largest cell width, $M_J>0$ twice the limiting selected interior Killing energy and $\gamma>0$ the PV-03 low-band constant. With a zero-integral window the confined contribution vanishes, a null control. This construction measures through the constrained field already present on the initial slice. It sends no superluminal signal from the plateau to the ramps.

The quantum equality is defined on the **weak constraint observable** by its stress representative, or holds for any weak response satisfying those linear equations. It asserts no pointwise quantum metric, general distributional product, or solution of the renormalized semiclassical equation with feedback. Pressure is required on the two ramps. A lapse-only or uncorrected mass-only substitution would leave the material term unpaid.

### Crucible and next test

The exact [symbolic probe](probes/ehhs_response.py) and [output](probes/ehhs_response.json) check the material factor, constraint elimination, horizon normalization and compensated detector algebra. They cannot certify the limiting estimates.

**UR-09. The claim that geometry alone fixes stability is REFUTED by a matched-background mutation.** Add to the *potential* the covariant term

$$
\eta\left(\frac{\mathcal F_{ab}\mathcal F^{ab}}{2q^2}-\frac{1}{(\beta Y)^2}\right)^2 .
$$

Its value and first variations vanish on CJ-02. Maxwell still solves the fixed spherical magnetic equations, since the constitutive factor multiplies a dual orbit two-form. In the areal calculation this adds $\eta (r^{-4}-(\beta Y)^{-2})^2$ to $\mathcal U$, leaving UR-02 unchanged at linear order. The scalar Hessian changes $V_\chi$ by

$$
\eta\,\frac{32\kappa (y^2-c)(y-h)}{\beta^4 y^4(y^2+c)} .
$$

The multiplier is positive inside the exterior and decays at both ends. Test on any fixed nonzero smooth compact field. For sufficiently negative $\eta$ the Rayleigh quotient is negative. The multiplier is relatively compact with respect to the resolvent by local Rellich and its vanishing tails. Hence a negative discrete eigenvalue exists below the unchanged essential spectrum, producing exponentially growing free linear evolution at $Q=0$. This is a changed matter theory without a claim of off-background global energy positivity. It shows why retaining the original action is necessary even when the entire static metric, material profile and massive spectator scattering agree. A separate hard test is to control polarization and the forced solution uniformly in a specified joint weak-gravity and aperture limit while tracking the invariant charge.
