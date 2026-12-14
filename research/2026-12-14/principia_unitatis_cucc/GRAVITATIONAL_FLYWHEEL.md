# A native memory equation and nonlinear focusing of a returning classical signal

**Scope.** Two exact reductions answer different questions. FW-01–02 eliminate the unobserved coordinates of the *actual massive radial field*. FW-03–07 feed its recorded radiation into a *classical null characteristic* of the native Einstein–matter system. The second operation specifies a boundary preparation. It does not prove that re-evolving the original Cauchy data with backreaction produces that same radiation. In particular, future-normalized focusing is a final-value comparison, never a retarded metric propagator. Neither calculation inserts a divergent quantum noise distribution into a nonlinear classical equation.

**Provenance.** [PO-07–09](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md) on Main XXIX, [RP-01–04](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/PONTIS_RETURN_AND_UNCERTAINTY.md) and [EP-06–07](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/PONTIS_THERMODYNAMIC_ENTROPY.md) at #915, [PD-01](https://github.com/femboy2112/SUCC/blob/ae37afec6973b83a1ea911f36b86667e0f7a262e/research/2026-12-13/principia_pontis_dynamica/README.md) and [PV-01–06](https://github.com/femboy2112/SUCC/blob/ae37afec6973b83a1ea911f36b86667e0f7a262e/research/2026-12-13/principia_pontis_dynamica/FLYWHEEL_NOISE.md) at #925. Classical antecedents include [Zwanzig on generalized Langevin equations](https://wucj.physics.ucsd.edu/2020/Fall/physics210b/Zwanzig1973_NonlinearGeneralizedLangevinEq.pdf) and [Raychaudhuri on expansion](https://doi.org/10.1103/PhysRev.98.1123). The reductions and estimates below are derived directly. DISCLOSED means proved here under the stated hypotheses, with donor premises identified. No historical priority claim.

## FW-01 · Passive memory without a spectral gap — DISCLOSED

On the right static wedge use RP-01's reduced field $w=\sqrt{4\pi}R u$ and $H=-\partial_s^2+V$ on $L^2(ds)$, with

$$
V=2\mu^2(Y-h)+(Y-h)^2/D+2Y(Y-h)(hY-C)/D^2,\quad
Y_s=2Y(Y-h)/\sqrt D,\quad D=Y^2-C,\quad C=h^2-1/4 .
$$

Here $h=d-1/2$, $d\ge2$, $Y>h$, $\mu>0$. In particular $V$ has a positive minimum on each compact interval but vanishes towards the horizon. For a real unit $f\in C_c^\infty$, split $w=qf+y$ with $Q=I-|f\rangle\langle f|$, $y=Qw$. Write

$$
a=\langle f,Hf\rangle,\quad b=QHf,\quad A=QHQ|_{Q L^2},\quad L=\sqrt A .
$$

Restrict the closed form to the orthogonal complement. Its operator is the displayed compression with domain $Q D(H)$ since the off-diagonal blocks are bounded and $f\in D(H)$. No kernel exists by strict form positivity. For $y$ in the form domain,
$|\langle b,y\rangle|\le\sqrt a\,\|Ly\|$.
Thus $c=A^{-1/2}b$ exists in $Q L^2$ by extension from the dense range of $L$. Completing the square gives

$$
\langle w,Hw\rangle=kq^2+\|Ly+cq\|^2,\qquad
k=a-\|c\|^2=\|H^{-1/2}f\|^{-2}>0 .
$$

Indeed minimizing at $q=1$ uses density, with no need for $A^{-1}b$ in $L^2$. The dual norm equality follows by taking the supremum of $|\langle f,w\rangle|/\|\sqrt H w\|$ on the form domain. Finiteness follows from $\|f/\sqrt V\|_2<\infty$. These inverse forms do not require a gap.

For initial data $(0,p)$, $p\in L^2$ real, the exact reduced equation is

$$
q''+kq+\int_0^t\Gamma(t-s)q'(s)\,ds=\xi_p(t),\qquad
q(0)=0,\quad q'(0)=\langle f,p\rangle ,
$$

$$
\Gamma(t)=\langle c,\cos(tL)c\rangle,\qquad
\xi_p(t)=-\langle c,\sin(tL)Qp\rangle .
$$

**Proof.** The two wave equations have couplings $\langle b,y\rangle$ and $bq$. Set $Z=Ly+cq-i y'$. Then $Z'=iLZ+cq'$ and $q''+kq=-\langle c,\operatorname{Re}Z\rangle$. Integration with $Z(0)=-iQp$ proves the formula first for smooth data and then by energy continuity. In particular

$$
\tfrac12(q'^2+kq^2)+\tfrac12\|Z\|^2=\tfrac12\|p\|^2 .
$$

The force and visible velocity share the original momentum. Assigning them independent thermal statistics would change the source. For zero initial bath, accumulated work against memory equals $\tfrac12\|\int_0^t e^{-isL}c q'(s)ds\|^2\ge0$. Instantaneous work may reverse. The kernel is bounded by $\|c\|^2$ and positive definite by its cosine spectral measure.

## FW-02 · Three sharply different stability tests — DISCLOSED

1. **Signal decay.** Using RP-02's absolutely continuous resolution of $H$, $q(t)=\langle H^{-1/2}f,\sin(t\sqrt H)p\rangle$ and $q'(t)=\langle f,\cos(t\sqrt H)p\rangle$ tend to zero as $t\to\infty$. Spectral products are in $L^1(d\omega)$ by Cauchy–Schwarz. All the energy then sits in $Z$ in this projection. RP-03 independently identifies the full future horizon flux of the underlying solution. Adding the two energies would count the same field twice.

2. **Memory decay does not follow.** Take real unit $g\in C_c^\infty$, $\lambda=\langle g,Hg\rangle$, $f=(H-\lambda)g/\|(H-\lambda)g\|$. The denominator is nonzero by RP-02. Then $Qg=g$, $Ag=\lambda g$, $\langle b,g\rangle=\|(H-\lambda)g\|$. The kernel has an atom of weight at least $\|(H-\lambda)g\|^2/\lambda$ at $\sqrt\lambda$. Its Cesàro projection against that cosine is half the atomic weight by dominated convergence, excluding decay. A prescribed sinusoidal drive at this frequency in the memory convolution yields a secular resonant term in that mode. The closed, unforced signal still decays by item 1. This is an explicit projection-created persistent mode on the native continuum.

3. **No exact finite-dimensional constant-coefficient linear replacement for the full transfer.** For initial $p=f$, the Laplace transform at $z>0$ is
$$
D(z)=\langle f,(z^2+H)^{-1}f\rangle
     =[z^2+k+z\widehat\Gamma(z)]^{-1}.
$$
All spectral moments exist because $H^j f\in C_c^\infty$ for every $j$. Expanding the resolvent with its finite geometric remainder gives an all-orders asymptotic series with only even inverse powers. If $D$ were rational, its convergent Laurent expansion at infinity would force it to be even, hence rational in $z^2$. The Stieltjes transform of the spectral measure of $f$ would then be rational with real coefficients. On every open negative-real interval avoiding the finite poles its upper boundary imaginary part vanishes, so Stieltjes inversion gives no mass on the reflected interval. This contradicts a nonzero absolutely continuous measure. Finite linear autonomous realizations have rational transfer by matrix inversion. This argument excludes exact equality, including a constant damping closure, without excluding fitted finite-band approximations.

**Actual cofinal source.** Let $P_i$ map the independent real label coordinates to the right radial Killing momenta of EP-06, with the original proper-volume chart, diagonal projections, smooth approximation and seam cut. EP-07/PV-01 give $\|P_i\|_{op}\to0$ and $\|P_i\|_{HS}=O(1)$ since the nonrepeating pre-projection covariance has norm proportional to $W_E(1-\rho_i)$, the eventually periodic residual vanishes in HS, and restriction plus lapse weighting is bounded on the collar. For standard Gaussian labels $z_i$ and $p=P_i z_i$,

$$
\sup_t\mathbb E[q'^2+kq^2]\le2\|P_i\|_{op}^2,\qquad
\sup_t\mathbb E|\xi_p|^2\le\|c\|^2\|P_i\|_{op}^2.
$$

Apply the projected covariance to the two spectral test vectors above and to the force. This is a uniform bound on second moments, not the expectation of a supremum. It extends to any fixed finite list. Meanwhile $\mathbb E E_K=\|P_i\|_{HS}^2/2$ has RP-04's positive limit if $\alpha^2W_E f(c_{\rm aperture})>0$. Quadratic stress and geometric response require their own tests.

## FW-03 · A genuine geometric memory variable — DISCLOSED on characteristic data

Use PD-01's spherical Einstein–scalar–Maxwell equations with the same $\kappa_G=8\pi G$, native potentials, scalar and magnetic charge, plus one **classical** radial scalar of the RP mass. Prescribe a null ray with affine coordinate $V>0$ normalized to the recorded horizon coordinate, $x=\log V=\kappa_H v$, $v$ the background Killing null time. Fix the intrinsic native scalar at its horizon value along this ray. The magnetic, potential and cosmological terms have zero radial null contraction. Prescribe $u(V)$ there to be the recorded scalar radiation, so that

$$
\partial_V u=\frac{g(v)}{\sqrt{A_H}\kappa_H V},\quad
g(v)=\partial_v w_H,\quad A_H=4\pi R_H^2,\quad S=T_{VV}=(\partial_Vu)^2 .
$$

The scalar value at one point is fixed by the same recording. The constant $A_H$ converts the *input* reduced field back to its physical scalar. The responding cross-section has area $4\pi r(V)^2$. Its stress integral cannot be computed using $A_H$ in place of that changing area.

Define the positive dimensionless measure on $x\in\mathbb R$ by

$$
dM=\tfrac{\kappa_G}{2}V S(V)dV
 = \frac{\kappa_G}{2\kappa_H A_H}|g(v)|^2dv ,
\qquad m=M(\mathbb R)=\frac{\kappa_G}{2\kappa_H A_H}E_K .
$$

The last identity is RP-03 on the original background. It is a calibration of characteristic data. For $m\le m_0<1/3$ impose $r(\infty)=R_H$, $r'(\infty)=0$ (prime here means affine derivative). With $y(x)=r(e^x)/R_H$, the native constraint $r''=-(\kappa_G/2)r S$ gives exactly

$$
y(x)=1-(T_M y)(x),\qquad
(T_M y)(x)=\int_{s>x}(1-e^{x-s})y(s)\,dM(s).
$$

**Existence and meaning.** Twice integrate the affine equation backwards. The integral operator has sup norm at most $m$. The convergent fixed-point iteration stays in $[1-m,1]$, giving uniqueness, strict positivity and the stated endpoint conditions. Differentiating shows $r'\ge0$ and $V r'\to0$ at infinity. Smooth radiation at each finite regulator gives smooth data on compact subintervals of $V>0$. These are legitimate local characteristic data. In PD-01 coordinates choose $a$ constant along this ray, so the parameter is affine. On a crossing segment choose smooth scalar data matching the corner, choose constant $a$ there too, and solve its other radial constraint with any finite corner transverse derivative and matching radius. Local existence follows by integrating the PD-01 mixed equations over a small rectangle. Differences of the double integrals are bounded in $C^1$ by a bounded local Lipschitz constant times the sum of the side lengths times the $C^1$ difference. Choose the rectangle to keep $r>0$ and the native coefficients smooth, then contract and bootstrap. The two constraints propagate by the residual equations in PD-01. This proves local realizability about each interior ray point. It proves neither a global event horizon nor matching to the backreacted development of the original Haar Cauchy slice.

For log-expansion $B=\partial_x\log y=V\Theta/2$ set
$(C\nu)(x)=\int_{s>x}e^{x-s}\,d\nu(s)$, writing $Cf=C(f\,dx)$ for functions. Then

$$
B=C M+C(B^2),\qquad
0\le B\le (1-m)^{-1}CM\le b_0:=m_0/(1-m_0)<1/2.
$$

The differential form is $dB=(B-B^2)dx-dM$. The inequality follows also from $B=C(yM)/y$. These formulas extend to positive finite shells with the right-hand expansion at each jump. All nonlinear products involve bounded $B$, never squared measures. In particular $B\in L^1\cap L^2$ and $C$ is an $L^p$ contraction for $1\le p\le\infty$ by its kernel of unit mass. Integration gives an exact geometric ledger

$$
-\log y(-\infty)=m+\int B^2dx,\qquad
\mathcal J(M)\le\int B^2dx\le(1-m)^{-2}\mathcal J(M),
$$

$$
\mathcal J(M)=\|CM\|_2^2
=\tfrac12\iint e^{-|s-t|}dM(s)dM(t) .
$$

The last equality integrates the product of the two exponential tails over $x<\min(s,t)$. Hence the first nonlinear correction to the log-radius is this explicit *two-time* form with error at most $[(1-m)^{-2}-1]\mathcal J(M)=O(m^3)$. At linear order $1-y^2=2T_M1+O(m^2)$, reproducing the RP-05 area kernel after multiplication by $A_H/(4G)$. The full result here is specific to the stated characteristic preparation and terminal radius.

## FW-04 · Signed rectification and a two-sided noise estimate — DISCLOSED

On any common pre-caustic interval of smooth spherical classical realizations with matched affine parameter and sufficient moments, PV-06's forward ledger is

$$
(\mathbb E\Theta)'=-\tfrac12(\mathbb E\Theta)^2-\kappa_G\mathbb ES-\tfrac12\operatorname{Var}\Theta .
$$

With equal initial means this lowers the downstream mean expansion relative to mean forcing alone. With **future** data fixed the direction of comparison reverses. For a random characteristic measure as in FW-03 assume $m\le m_0$ almost surely. Write $\bar M=\mathbb EM$, $B_*=B[\bar M]$, $B_e=\mathbb E B[M]$, $D=B_e-B_*$, $\sigma^2(x)=\operatorname{Var}(B(x))$. Then

$$
D=C((B_e+B_*)D+\sigma^2)\ge0 .
$$

Indeed the linear feedback on the right has norm at most $2b_0<1$ on $L^1$, and every term of its resolvent series is positive. Define
$\mathcal N=\mathbb E\|C(M-\bar M)\|_2^2$.
For the full log-radius deficit the following inequalities are simultaneous.

$$
\frac{\mathcal N}{(1+2b_0)^2}
\le \int\sigma^2dx
\le \int Ddx
= \log y[\bar M](-\infty)-\mathbb E\log y[M](-\infty)
\le \frac{\mathcal N}{(1-2b_0)^3}.
$$

**Proof.** For two admissible measures subtract their equations. The triangle inequality, $\|C\|_{2\to2}\le1$ and $0\le B\le b_0$ give
$(1-2b_0)\|\Delta B\|_2\le\|C\Delta M\|_2\le(1+2b_0)\|\Delta B\|_2$.
Take independent copies and divide the expected squared inequalities by two. Integrate the equation for $D$ using preservation of the integral by $C$. This gives
$\int\sigma^2\le\int D\le(1-2b_0)^{-1}\int\sigma^2$.
The integral interchanges here follow from FW-03's deterministic $L^1$ and sup bounds. At every fixed cut the corresponding log-radius bias is $\int_x^\infty D$, bounded above by the same estimate.

Thus in this domain vanishing response-weighted classical noise is **necessary and sufficient** for vanishing full rectification. It need not remove the deterministic $\mathcal J(\bar M)$ correction. For two equal-probability smooth nonidentical pulse shapes with the same total mass, the charge has zero variance but $\mathcal N>0$ because $d(C\nu)=(C\nu)dx-d\nu$ is injective. In the opposite control, translating the same pulse bodily to $x\to+\infty$ makes its expansion invisible at a fixed cut but preserves its full nonlinear log-radius cost.

## FW-05 · Uniform control from the actual radiation operator — DISCLOSED with a load guard

For the **classical displacements** in EP-06 let $\mathcal R:p\mapsto g$ be RP-03's real radiation map and define

$$
(U_i z)(x)=\sqrt{\frac{\kappa_G}{2\kappa_H^2 A_H}}(\mathcal R P_i z)(x/\kappa_H),\quad
dM_i=|U_i z_i|^2dx,\quad
\epsilon_i=\|U_i\|_{op},\quad t_i=\|U_i\|_{HS}^2 .
$$

RP-03 gives $U_i^*U_i=\kappa_G P_i^*P_i/(4\kappa_H A_H)$. Thus $\epsilon_i\to0$, $t_i=O(1)$. For any real bounded multiplier $a$ the Gaussian quadratic form identity gives

$$
\operatorname{Var}M_i(a)=2\|U_i^*a U_i\|_{HS}^2
\le 2\epsilon_i^2\|a U_i\|_{HS}^2 .
$$

This applies even to cutoffs moving with the regulator. Taking $a(s)=e^{x-s}1_{s>x}$, squaring the weight and integrating over $x$ yields
$\mathbb E\|C(M_i-\mathbb E M_i)\|_2^2\le\epsilon_i^2 t_i$.
The estimate uses the exact label covariance and both parts of the one-channel radiation, without any decorrelation assumption in time.

**The load guard matters.** Assume $\sup_i t_i\le m_0-\delta$ for some $\delta>0$, attainable by small fixed amplitude. Condition the classical ensemble on $G_i=\{M_i(\mathbb R)\le m_0\}$. The excluded probability is at most $2\epsilon_i^2 t_i/\delta^2$ by the constant multiplier. Conditional variance minimizes mean square error about a conditional constant, so FW-04 applies with
$\mathcal N_i\le\epsilon_i^2 t_i/\Pr(G_i)$.
The bias thus vanishes even for the entire future ledger. This is a high-probability statement for the original Gaussian experiment with conditional moment bounds on the good realizations. It gives no nonlinear expectation across rare caustics.

In fact **the radius concentrates simultaneously over all cuts**. Let $\mu_i=\mathbb E M_i$ before conditioning. Split the line by quantiles of this atomless finite measure into $n$ intervals of mass at most $t_i/n$ (zero measure is trivial). At the $n+1$ endpoints, including both infinities, the probability of any tail error exceeding $a>0$ is at most $2(n+1)\epsilon_i^2 t_i/a^2$. Monotonicity brackets all tails with error at most $a+t_i/n$. Choose $a$ small and $n$ large before sending $i$ to infinity. The same convergence holds under the guard. Subtract the equations for $y[M_i]$ and $y[\mu_i]$. For each $x$ the multiplier $(1-e^{x-s})_+ y[\mu_i](s)$ is nondecreasing in $s$ with variation at most one. Integration by parts and contraction yield

$$
\sup_x|y[M_i](x)-y[\mu_i](x)|
\le \frac{\sup_s |(M_i-\mu_i)((s,\infty))|}{1-m_0}
\quad\text{on }G_i .
$$

Thus the deterministic mean-source profile tracks the full random radius curve in probability, including the delayed region. Crucially $\mu_i$ itself moves with refinement. This result says nothing about cancellation of the **quantum** term in PV-03. The $U_i$ calculation only treats the classical preparation randomness.

## FW-06 · A product law across separated return times — DISCLOSED under the two-window limit

Suppose the deterministic $\mu_i$ in FW-05 converge vaguely in $x$ to $M_P$ and in $x-L_i$ to $M_D$ for $L_i\to\infty$, and $t_i\to m_P+m_D$ with $m_j$ the respective total masses. For [NS-05](NATIVE_RETURN_SPECTRUM.md)'s delayed Killing time $v-2\log N$, take $L_i=2\kappa_H\log N$. Push each limiting Killing-energy measure through multiplication of its time coordinate by $\kappa_H$ and multiply its mass by $\kappa_G/(2\kappa_H A_H)$. Explicitly in the notation of NS-04–05,

$$
M_P=\frac{\kappa_G}{8\kappa_H A_H}(\kappa_H s)_*\mathcal M,\qquad
M_D=\frac{\kappa_G}{8\kappa_H A_H}(\kappa_H\tau)_*\mathcal M.
$$

The quarter comes from the squared half-amplitudes. This keeps the whole source-dependent NS-05 delay law, including its spread. The theorem below requires only these measure limits and the small-load bound. If only RP-04 is invoked, the delayed shape remains undetermined.

Put $Y_j=y[M_j]$ for $j=P,D$. Then

$$
\sup_{x\in\mathbb R}
|y[\mu_i](x)-Y_P(x)Y_D(x-L_i)|\longrightarrow0.
$$

In particular **the remaining radius fractions multiply**, so the full log-radius costs add. The delayed packet can change the radius at an early cut even when the delayed contribution to expansion at that cut has faded. The same uniform limit holds in probability for FW-05's guarded random curves.

**Proof.** Split the measures at $L_i/2$ and translate the second piece back. Both converge narrowly to their stated limits. Indeed compact windows capture all but arbitrarily small mass by the two vague limits and the total-mass hypothesis. Write $K(d)=(1-e^{-d})_+$. The uniformly absolutely convergent series for $y[\mu_i](x)$ has term $(-1)^n$ times

$$
\int\prod_{j=1}^n K(s_j-s_{j-1})\prod_{j=1}^n d\mu_i(s_j),\qquad s_0=x .
$$

The bound $m_0^n$ suffices. Every contributing word has all prompt points before all delayed ones. At a fixed $x$ the crossing factor tends to one, uniformly on compact windows in the two centered charts. Every within-packet factor is continuous bounded, including at coincidence. Tightness and product-measure convergence now give exactly the Cauchy product for $Y_P(x)Y_D(-\infty)$, also at $x=-\infty$ using first factor one. At $x+L_i$ only the delayed terms survive, giving $Y_D(x)$. These limits are continuous monotone functions of $x$ because the kernels are continuous and bounded. A finite partition by small increments upgrades monotone pointwise convergence to uniform on each compact window. Between and beyond large windows the endpoint limits and monotonicity trap both curves within arbitrarily small error, proving the claim. FW-05 handles randomness.

**Control against a false completion.** Two delayed families, one shell of mass $m$ at affine $W_i\to\infty$ or two of mass $m/2$ at $W_i,cW_i$ with fixed $c>1$, have identical compactified weighted mass $m\delta_\infty$. But their pre-pulse radius fractions at $x=-\infty$ are

$$
1-m,\qquad 1-m+\tfrac{m^2}{4}(1-1/c).
$$

Only the ordered two-point term survives beyond first order in the latter. Smooth narrow log-time pulses give the same limiting contrast by the continuous-kernel expansion. Thus the linear delayed ledger alone cannot determine nonlinear area. No shell here is posited as the actual Haar return shape.

## FW-07 · The retarded marginal ray cannot wait for the delayed half — DISCLOSED conditionally

Alter one assumption in FW-03. Start instead with a marginal sphere $r(V_1)=R_H$, $r'(V_1)=0$ at a fixed $0<V_1<V_2$ and evolve the same scalar characteristic data **forward**. Write $dM$ also for the pullback to affine time, and $p=M([V_1,V_2])$. No smallness assumption is needed. The exact retarded law for $y_f=r/R_H$ now reads

$$
y_f(V)=1-\int_{V_1}^V (V/W-1)y_f(W)\,dM(W).
$$

If $p>0$ the first zero of this scalar radius equation occurs by $V_2(1+1/p)$. Indeed while positive the radius is nonincreasing and concave. If still positive at $V_2$, then
$r'(V_2)\le-r(V_2)\int_{V_1}^{V_2} W^{-1}dM(W)\le-r(V_2)p/V_2$.
Its tangent line reaches zero by the claimed time. Additional nonnegative radial null stress can only enforce the same upper bound. Thus any spacetime extension carrying these data either ceases to be regular earlier or loses this positive-radius chart by that time. This is a focusing test, without a global singularity conclusion.

**Actual cofinal trial.** Under positive RP-04 loading choose an interior prompt interval with $p_*=M_P([\log V_1,\log V_2])>0$. By the mean limit and FW-05's indicator variance, $p_i\to p_*$ in probability also without the load guard. With probability tending to one this marginal ray cannot stay regular past $V_2(1+2/p_*)$, while NS-05's returned packet moves beyond every such fixed endpoint.

More precisely, for the stated scalar replay alone the first zero of the formal constraint solution converges in probability to that of the deterministic prompt constraint starting at $V_1$. On each fixed compact $[V_1,K]$, cumulative masses converge uniformly in probability by bracketing on a finite partition of the continuous prompt measure and applying the indicator bound. Let $e_i$ be this sup error. Against the limiting solution $y_f$ the integral operator difference is $O_K(e_i)$ uniformly, by integration by parts since $(V/W-1)_+ y_f(W)$ has uniformly bounded variation there. Iterating the remaining difference term costs at most $\exp[(K/V_1)M_i([V_1,K])]$ by the ordered simplex bound for atomless measures. This is bounded in probability. Hence the formal solutions converge uniformly on compacts. The positive prompt has a first zero with strictly negative derivative by concavity, and bracketing that simple crossing proves the claim. The formal continuation across zero only locates the first crossing. It defines no metric there.

The terminal prescription in FW-03 supplies positive expansion in advance of the pulse. Its stability and FW-06's product law therefore cannot be transferred to the marginal retarded ray. Conversely this obstruction does not exclude a teleologically selected horizon, or a different evolving null congruence.

## Verdict and next falsification

The native field admits a passive exact projected memory. A fixed field observation can settle even when its compressed memory has a resonant mode. The characteristic geometry gives a different and nonlinear memory law, with a two-sided classical rectification estimate and a full delayed multiplication rule. Both need the original marked radiation, and neither derives a damped oscillator for the Einstein metric. The next discriminating test is to bound the difference of cumulative null-contraction measures between a self-consistent Cauchy development and this characteristic replay, with common affine identification and controlled terminal radius. The tail estimate in FW-05 specifies a sufficient norm. Uncontrolled changes of the native scalar, horizon location or boundary data can break the comparison. Independent quantum stress control remains necessary.

[Exact controls](probes/flywheel_exact.py) and [raw receipt](receipts/flywheel_exact.json) check finite compression, memory algebra, shell ordering, two-time filtering, Gaussian covariance and the separation limit. They do not numerically solve the PONTIS field or verify the continuum limit. Run from this directory with `python probes/flywheel_exact.py`.
