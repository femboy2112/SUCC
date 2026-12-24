# PRINCIPIA PHASIUM — a native causal–spectral compatibility space

**Date:** 2026-12-20. **Base:** Main XXXI, `58fc90ef24ef75d0dd070b023979db06a1524b5d`.
**Verdict:** an exact two-dimensional conformal stress/clock compatibility stratum on the existing native PONTIS metric, a stationary chiral Hawking-type flux, a nonstationary clock-regularity test, a curvature/transport discrimination near the formal interior endpoint, and a local nonlinear semiclassical solution in the parent two-dimensional dilaton realization. A physical four-dimensional quantum-gravity phase space, a self-consistent evaporating solution and ER=EPR remain OPEN. No arithmetic convergence or nonrepeating Collatz seed is assumed.

## 0. The object, not an analogy

The author's proposal is that GR and QM need not be interpolated as two competing theories. They may be complementary reports of the joint causal/spectral structure, with changes of accessible state space rather than an assumed interpolation between equations. The motivating observations were horizon formation, Hawking energy accounting, and "causal quantum tidal stress" (geometry deforms quantum correlations and their stress reacts on geometry). The comparison with phases of water is a hypothesis about possible regimes, not evidence for a thermodynamic transition.

Use the mainline [CUCC contract](../../../docs/CUCC.md): one marked carrier, one forward causal report, one declared reciprocal/spectral report, realized joint support rather than a Cartesian product. A faithful report on a spacetime region includes the metric, null orientation, clock normalization, algebra and state, regularity class, measured stress, access domain and the complete history of changes of chart. A quantum state is a functional on a specified algebra; do not posit a density matrix for an unregulated sharp local algebra.

We make the smallest concrete extension of existing EHHS work that yields a non-equilibrium *discriminating* result. The source is the exact native grade family of CJ-02/PONTIS PO-07 and CALORIS QS-01–04, not an independently fitted Schwarzschild lapse. The parent classical Einstein solution has inverse-designed matter and independently specified constants. The added quantum field is the CALORIS two-dimensional real massless conformal scalar; we work with the derivative field (avoid claiming a global massless zero-mode vacuum). This does not identify the arithmetic with physical matter, choose Newton's constant or hbar, or convert a thermal state into a metric. The Main XXX `W_E f(c)>0` vacuity rule in [EHHS_PONTIS_FRONTIER](../../../docs/EHHS_PONTIS_FRONTIER.md) is untouched; our native fixed-background result needs neither `W_E` nor a cofinal arithmetic excitation.

The pre-registered rivals are:

* R1 (two independent models): any pair of chiral temperatures on the given metric is equally valid at its horizon; zero exterior net flux implies the regular vacuum.
* R2 (clock compatibility): horizon regularity selects the outgoing temperature, asymptotic incoming vacuum selects a different incoming temperature, and the two tests fix the permitted stationary mean-stress stratum.
* R3 (transported heat only): changing incoming/outgoing flux changes the leading interior singular stress; a finite infall integrates the entire exterior future.
* R4 (local polarization): leading singular stress is common to different chiral states, differences are subleading/bounded in the specified chart, and the infall clock covers only a finite advanced-time interval.

R1 is split by regularity and separate chiral measurements; R3 is split by same-metric, different-flux controls and the ingoing clock equation. Passing these probes licenses the model, not a physical identification. The unresolved source/physical-calibration path is a pathway-gap; the absent absolute 4D nonlinear backreaction is a separate pathway/probe-gap. The impossibility of determining a full state from its stress alone is a boundary of this probe.

## 1. PHAS-01 — the native causal chart and its finite phase space (PROVED LOCAL)

Use signature (-,+), light speed and Boltzmann constant one, retain hbar > 0. Write the parent integer grade as `d>=2`, and avoid confusing the native integer `c=d(d-1)` with the speed of light. Set

```
c = d(d-1), h = d-1/2, h^2-c=1/4, D=y^2-c,
x(y)= integral_h^y sqrt(D(s))/s ds,
F=2(y-h), g2=-F dt^2+dx^2/F, r_area^2=beta*y (beta>0 in PO-07),
F'=2y/sqrt(D), F''=-2cy/D^2, R=-F''=2cy/D^2.
```

Here primes denote x derivatives. The exterior is `y>h`; the specified future horizon is `y=h`. The intrinsic Killing normalization is that of the parent, not an astrophysical normalization. The two clocks in this normalization are

$$\kappa_H=F'(0)/2=2h,\qquad \kappa_\infty=\lim_{y\to\infty} F'/2=1,$$
$$\kappa_H^2-\kappa_\infty^2=4c.$$

Let `u=t-s, v=t+s, ds=dx/F`, and use the native relative orientation (u outgoing, v ingoing in the right exterior). The pair of nonnegative squared clock rates `a,b` parameterizes one stationary derivative-field chiral conformal-vacuum family. In the exterior one may take monotone null reparameterizations `p_a(u)=-exp(-sqrt(a)u)/sqrt(a)`, `q_b(v)=exp(sqrt(b)v)/sqrt(b)` for positive parameters, with the corresponding identity coordinate for zero. The derivative two-point kernel in either chirality is `-hbar p'(u)p'(u')/[4 pi (p(u)-p(u')-i0)^2]`, and analogously in v. These are conformal transformations of the chiral Minkowski derivative-field state on the appropriate open intervals. For positive a the stationary chiral correlation has inverse Killing temperature `2 pi/sqrt(a)` in frequency units; the physical temperature is `hbar sqrt(a)/(2 pi)` (and similarly for b). With unequal rates the product of chiral states is not a single equilibrium KMS state. The construction is local on the 2D derivative algebra and does not assert a global 4D state.

The realized compatibility set on this declared preparation family is the image of the marked data `(d,beta,a,b,orientation,clock,domain)` in its metric report and chiral spectral report. Include the history of nonstationary null maps below, rather than substituting independent samples. A future-horizon-regular subfamily, past-horizon-regular subfamily and no-incoming subfamily will be selected by joint tests. These are strata of a state/preparation space, not an asserted thermodynamic phase transition or full Hamiltonian phase space of GR. Gauge-equivalent clock normalizations must transform all rates and record units together; holding one rate fixed while changing the others changes the preparation.

## 2. PHAS-02 — independent chiral state constants and selection (PROVED LOCAL; classical anomaly formula imported)

For one massless conformal field use `A=hbar/(96 pi)`. The Davies–Fulling–Unruh and Christensen–Fulling anomaly/conservation law, already used in QS-01, in the normalization and sign of the native metric, reads

$$T_{uv}=A FF'',\quad T_{uu}=A(FF''-F'^2/2+2a),\quad T_{vv}=A(FF''-F'^2/2+2b).$$

Derivation: the trace is `-4T_uv/F=hbar R/(24 pi)`. Conservation gives the same geometric primitive `FF''-F'^2/2` in both chiral components (its x derivative is `FF'''`), with independent stationary integration constants. The choice of conformal vacuum above gives `-hbar {p,u}/(24 pi)=hbar a/(48 pi)` by the Schwarzian of the exponential, with analogous b. Relative to the parent QS-01, it is essential **not** to equate the two constants before asking which boundary constraints hold. This is stationary stress, not time-reversal invariant static stress when a!=b.

At the future horizon `U=-exp(-kappa_H u)` and finite v, tensor transformation gives `T_UU=T_uu/(kappa_H^2 U^2)`. At the past horizon `V=exp(kappa_H v)` and finite u, the analogous relation holds. Since `F=O(U)` at fixed v near the future horizon and `(FF''-F'^2/2)'=FF'''`, the geometric numerator equals `-2 kappa_H^2+O(F^2)`. Also `T_uv=O(F)`. Thus finite regular-frame stress at the future horizon is equivalent to `a=kappa_H^2`; past regularity is equivalent to `b=kappa_H^2`. Both horizons in this family give the symmetric rates of QS-02. The chiral derivative state itself extends smoothly as a Hadamard state *locally across the relevant nonbifurcate horizon*: the corresponding exponential becomes a regular null coordinate and the other map is smooth with nonzero derivative at finite coordinate. Nonmatching constant rates fail even the necessary bounded-stress test. No global two-sided Unruh state at the bifurcation sphere is claimed.

The asymptotically inertial null clocks of the Rindler end are `-exp(-u), exp(v)` (QS-03). Consequently the normalized incoming chiral vacuum has `b=1` and the outgoing conformal vacuum `a=1`. Indeed `FF'' -> 0` and `F'^2 -> 4`, so the two asymptotic stress values are `2A(a-1), 2A(b-1)`. Define the no-incoming test this way, *not* at an assumed four-dimensional flat null infinity and not as `b=0`. No temperature has yet been equated to a physical mass.

The joint state selection is now a two-coordinate, exact compatibility problem:

| preparation | (a,b) | future regular? | past regular? | incoming end vacuum? | outgoing Killing flux / (2A) |
|---|---:|---|---|---|---|---:|
| static Killing vacuum | (0,0) | no | no | no | 0 |
| two-sided equilibrium (2D HHI analogue) | (4h^2,4h^2) | yes | yes | no | 0 |
| end vacuum both directions | (1,1) | no | no | yes | 0 |
| outgoing Hawking-type (Unruh analogue) | (4h^2,1) | yes | no | yes | 4c |
| reversed | (1,4h^2) | no | yes | no | -4c |

Thus future regularity and incoming end vacuum intersect at one chiral preparation. Zero flux alone cannot select it (the first three rows alias); flux alone even aliases `(a,b)` and `(a+delta,b+delta)` for any permitted delta. The two observed costs/residues `T_uu(h)/(2A)=a-4h^2` and `lim T_vv/(2A)=b-1`, on the same metric and clock with recorded errors, recover the two rates by addition, not by guessing a pairing. If tolerances are epsilon_+ and epsilon_-, the recovered rates have those same absolute tolerances. This is exactly a CUCC common-refinement test. It separates the declared two-parameter family, not all states of the derivative algebra or all geometries; higher moments, correlations and state-map calibration are independent tests. The flat boundary `c=0,d=1` is an algebraic control, not part of the d>=2 parent; the two selections then coincide.

## 3. PHAS-03 — the native Hawking ledger (PROVED LOCAL, fixed 2D background)

For the selected pair `(a,b)=(4h^2,1)` the explicit QS-02 polynomial factor gives

$$\begin{aligned}
T_{uu}&=2Ac\,F^2\frac{y^2+2hy+c}{D^2},\\
T_{vv}&=T_{uu}-J,\\
T_{uv}&=-2Ac\frac{yF}{D^2},\\
J&=\frac{\hbar}{48\pi}(\kappa_H^2-\kappa_\infty^2)=\frac{\hbar c}{12\pi}>0.
\end{aligned}$$

Check: `T_uu-T_vv=J`, and the Killing energy current `j^x=-T^x_t=T_uu-T_vv` is conserved. At the inner boundary of the exterior (future horizon), `T_uu=0,T_vv=-J`; at the outer end, `T_uu->J,T_vv->0`. These are null-coordinate components with regular horizon meaning as in PHAS-02, not energies of two particles being created at a material boundary. The same conserved, signed Killing flux threads the whole exterior. No signal emerges from inside the event horizon. Both the actual outgoing flux and its inward negative counterpart have been retained without requiring an absolute Schwarzschild vacuum or an exterior lifetime to be compressed into an infall.

**A continuous native geometric control, not just a fixed metric.** CALORIS QS-09 already establishes the vacuum dilaton mass family `f=F-m`, Phi=x, with the same potential V; its metric is not the original 4D CJ-02 solution for arbitrary m. Let `y_H=h+m/2>sqrt(c)` and `D_H=y_H^2-c>0`. The earlier regularity derivation applies with f, not F, and gives

$$\kappa_H^2=y_H^2/D_H,\quad (a,b)=(y_H^2/D_H,1),\quad J(d,m)=\frac{\hbar c}{48\pi D_H},\quad \partial_m J=-\frac{\hbar c y_H}{48\pi D_H^2}<0.$$

Thus this declared family has an explicitly calculable flux surface over a continuous metric parameter and the two chiral state parameters, rather than only one special point. The mixed compatibility seam is `a D_H=y_H^2,b=1`; measuring J alone cannot recover the grade or mass, e.g. selecting the same ratio c/D_H at different grades. On the seam `D_H` decreases toward zero at the formal singular member and the stationary flux grows; the asymptotic Rindler limit as m->infinity gives J->0. This is a family of *fixed* vacuum geometries with different compatible probe preparations, not a solved evaporation trajectory m(t), not a phase-transition theorem, and not evidence of an actual astrophysical black-hole mass spectrum. A real dynamical path along or away from that seam requires solving the coupled equations, not silently inserting a mass-loss ordinary differential equation.

This takes QS-03's two-temperature obstruction from equilibrium into the asymmetric, stationary chiral family. It is a Hawking-*type* non-equilibrium state on a fixed native 2D Rindler-ended background; no time-varying mass parameter has been solved here. Flux is per normalized Killing time, not an invariant luminosity measured by a specified distant inertial observer. A nonzero flux/tensor cannot simply be added to the original stationary Einstein solution and declared a self-consistent evaporating solution. Changing the metric requires a new solution and an absolute renormalized stress computation; the original 4D massive HHI field is different. The chiral law also recovers the conventional 2D asymptotically flat expression `hbar kappa_H^2/(48 pi)` when the asymptotic vacuum clock has rate zero (a different geometry).

## 4. PHAS-04 — a nonstationary clock seam, and why limits alone fail (PROVED LOCAL)

Use general monotone C^3 null preparations `p(u),q(v)` on their domains. Define `a(u)=-2{p,u}`, `b(v)=-2{q,v}` (Schwarzian). These rates need not be nonnegative or temperatures; stationary exponential rates are the special positive case. The anomaly solution is PHAS-02 with the two chiral functions in place of constants. One must retain maps or the state: a Schwarzian is invariant under projective reparameterizations, and a mean stress is not the full quantum state. Local solutions for a prescribed smooth `a` can be made as ratios of independent solutions of `z''-a(u)z/4=0` on intervals where the denominator is nonzero; global admissibility is another test.

On a fixed metric with simple horizon, at finite v,

$$T_{UU}=\frac{A(FF''-F'^2/2+2\kappa_H^2)}{\kappa_H^2 U^2}+\frac{2A[a(u)-\kappa_H^2]}{\kappa_H^2 U^2}.$$

The first term is bounded locally (the geometric part of R2). Bounded stress is equivalent to `a(u)-kappa_H^2=O(exp(-2 kappa_H u))` as u->infinity, not merely convergence. Smooth stress requires the transported quotient to extend smoothly in U, which is strictly stronger. If `p(u)=P(U(u))` and P is a smooth local diffeomorphism through U=0, the Schwarzian chain rule gives

$$a(u)-\kappa_H^2=-2\kappa_H^2 U^2\{P,U\},$$

so the transported residual in the regular frame is simply `-4A {P,U}`. This is a native clock-seam identity. It retains the orientation and required Jacobian of the clock change (not the full state); an untransported residual tending to zero is not sufficient. A slow-tail countermodel `a-kappa_H^2=|U|` tends to zero but yields divergent `T_UU`; it is locally realizable via the Schwarzian ODE on U<0, not assumed a smooth extension. A smooth control `P=U+gamma U^3, gamma>=0` has a finite nonconstant Schwarzian and satisfies the exact quadratic order. Mutation: setting the Jacobian to 1 or dropping the relative term would accept the slow tail. Coordinate P itself is a state preparation relative to the fixed geometry, not an arbitrary reconstruction chosen to fake regularity.

## 5. PHAS-05 — local causal quantum tidal stress and its exact conformal variation (PROVED LOCAL)

The author phrase is provisionally a description, not a new fundamental force. In any regular 2D null chart where `g2=-exp(2sigma) du dv`, the same anomaly law can be written with `B=hbar/(12 pi)=8A`:

$$T_{uu}=B(\partial_u^2\sigma-(\partial_u\sigma)^2)+t_u(u),\quad T_{uv}=-B\partial_u\partial_v\sigma,$$

and similarly for v. The independently prepared chiral state contributes `t_u=A*2a`. For fixed coordinate patch, smooth conformal perturbation `sigma+epsilon eta` and independently specified chiral perturbation `t_u+epsilon delta t_u`, the *absolute renormalized* stress variation in this 2D model is exactly

$$\Delta T_{uu}=\epsilon[B(\eta_{uu}-2\sigma_u\eta_u)+\delta t_u]-\epsilon^2 B(\eta_u)^2,$$
$$\Delta T_{uv}=-\epsilon B\eta_{uv}.$$

This gives a local polarization response, with an explicit quadratic remainder (not a weakly controlled 4D semiclassical expansion). The mixed second derivative along eta,zeta is `-2B eta_u zeta_u`. It has no definite sign in a mixed direction; the equal-direction remainder is nonpositive in this fixed chart. The full tensor, ray normalization and state are transported together. A coordinate change that changes t_u by a Schwarzian is not the same as a physical perturbation of the metric; omitting the state term or fitting it after the fact can hide the response. Diffeomorphism-invariant closure and the actual state induced by changed causal preparation must still be determined. A constant eta has zero derivative response in these coordinate components; it can still change physical normalization. The formula does not give the absolute 4D HHI stress on a varied metric.

To attach this to tidal response rather than relabeling a stress tensor: use the parent round-sphere model and ONLY its QS-04 *s-wave anomaly approximation*. Extend a conserved base T to a four-dimensional effective tensor `S_ab=T_ab/(4 pi r_area^2)`, angular stress zero. Its divergence vanishes: the derivative of the inverse area cancels the warp-volume term in the base divergence (angular pressure zero). It is not a four-dimensional renormalized scalar stress calculation. For a future-directed affinely parametrized radial null congruence with tangent k and expansion theta, spherical Raychaudhuri is `theta'=-theta^2/2-8 pi G T_total(k,k)` for the Einstein stress (G>0, light speed one), since shear/twist vanish in spherical symmetry. The quantum contribution is the signed optical tidal source

$$\mathcal Q_k=8\pi G S(k,k)=2G T^{(2)}(k,k)/r_{\rm area}^2.$$

At the same future-horizon point, using the same normalized k along v and the same fixed background radius, the Unruh-like minus equilibrium stress gives

$$\Delta\mathcal Q_k=-\frac{2G J(k^v)^2}{\beta h}<0.$$

For equal initial expansion and unaffected other stress, the *local source contribution* to the difference of expansion derivatives is positive. If a true gravitational response is considered, the other stress, area, k, and geometry can also change and must be solved; no global area decrease, new tunnel or event-horizon motion follows from this first comparison. Future equilibrium boundary conditions for an event horizon are not equivalent to identical initial expansion. An angular or Weyl tidal tensor cannot be reconstructed from this scalar null contraction. In 2D the Einstein tensor itself is identically zero, so no self-contained 2D Einstein equation has been used. The signs of a coordinate component or an arithmetic normalization debt cannot be substituted for an affine null stress.

A genuine quantum fluctuation diagnostic must additionally retain the smeared stress covariance (noise kernel), not assign a fluctuation amplitude to the mean. With a calibrated response R and stress covariance N, its output covariance is `R N R*`, as in UNITATIS QI and the stochastic-gravity literature. The state change can affect this independently of its mean. This is the next discriminator, not a computed 4D metric noise result.

## 6. PHAS-06 — formal native interior, endpoint tidal scaling and the heat-only refuter (PROVED LOCAL, fixed 2D field model)

Do not substitute Schwarzschild r=0 for the native PONTIS base. The formula for the metric extends as a Lorentzian 2D metric for `sqrt(c)<y<h`, where F<0, and the formal endpoint `y_s=sqrt(c)>0` has finite x-coordinate x_s and `F_s=2(sqrt(c)-h)<0`. PO-07 proves the original full Einstein–scalar–Maxwell solution only on its specified near-horizon extension; we use this *formal metric continuation* farther in, not a new claim of full physical matter regularity there. The 2D scalar curvature diverges `R=2cy/D^2`. The round two-sphere radius approaches a nonzero value, not Schwarzschild zero area.

Continue the horizon-regular stress through the future horizon in a regular null chart, or work on an interior patch away from F=0 with the continued tensor formula. For all fixed finite stationary a,b, algebraically

```
T_tt/A = 4 F F'' - F'^2 + 2(a+b),
T_tx/A = 2(b-a)/F,
T_xx/A = [-F'^2 + 2(a+b)]/F^2.
```

The exact trace remains `-4A F''`. For two preparations the difference is a finite tensor at the endpoint in these t,x components because F_s != 0; the leading curvature term is independent of a,b. Compare in the same coordinate patch (even a state singular on a horizon can be used as a *local* interior stress countermodel, not as a global regular state). Two future-regular controls a=4h^2,b=1 vs b=4h^2 already have different outward flux and the same leading interior stress. This separates R3 and R4. No "all exterior lifetime heat appears inside" term is present in the local leading tensor.

For any radial unit timelike geodesic of the formal metric with fixed Killing energy E, `E=F dt/dtau`, `dx/dtau=-sqrt(E^2-F)` in the future interior. Let `v_s=sqrt(E^2-F_s)>0`, `Delta tau=tau_s-tau`. Since

$$\frac{dx}{dD}=\frac{\sqrt D}{2(c+D)},\quad x-x_s=\frac{D^{3/2}}{3c}+O(D^{5/2}),$$

we get `D ~ (3c v_s Delta tau)^(2/3)`. In this native base, `R ~ const*(Delta tau)^(-4/3)`. Contracting the above stress with the normalized geodesic gives the following *distinct local observer results*:

* If E != 0, `D^2 rho_obs/A -> -8 c sqrt(c) E^2/F_s > 0`. Thus the measured stress-energy density scales as `(Delta tau)^(-4/3)` with a fixed positive leading coefficient.
* If E=0 (valid as an interior initial-value geodesic, not an entering exterior trajectory), `rho_obs/A=(F'^2-2(a+b))/F`, so `D rho_obs/A -> 4c/F_s < 0`. Its leading stress is negative and scales as `(Delta tau)^(-2/3)`. This refutes an unconditional positive infinite *temperature* claim. Anisotropic/nonthermal vacuum stress is not an equilibrium thermometer. The full trace and orthogonal pressure still exhibit the curvature divergence.

These limits follow directly by substituting `F'^2=4y^2/D, F''=-2cy/D^2`, and geodesic velocities finite as x->x_s. The state-dependent difference remains bounded along either such fixed geodesic. The statement is about a fixed model all the way to a formal singular boundary, precisely where semiclassical backreaction becomes unreliable. It does not determine a true quantum-gravity endpoint. The distinct Schwarzschild 4D `r^-6` results in Jiang & Jiang's 2026 preprint are an external motivation, not a proof or numerical input here; its claim concerns a different geometry, dimension and field, and its full nonlinear backreaction remains open. Saini–Stojkovic's collapsing shell effective spectrum likewise does not turn this local signed tensor into a temperature.

## 7. PHAS-07 — no automatic whole-lifetime clock compression (PROVED LOCAL)

For an entering geodesic E>0 in this stationary geometry, ingoing v=t+s satisfies

$$\dot v=\frac{E-\sqrt{E^2-F}}F=\frac1{E+\sqrt{E^2-F}}.$$

This cancels the apparent static-time pole exactly. Throughout the future interior it obeys `0<dv/dtau<=1/(2E)`. The remaining proper time is finite (`int_xs^0 dx/sqrt(E^2-F)`); hence the remaining advanced-time interval is finite and bounded by that proper-time interval divided by `2E`. A stationary exterior can last arbitrarily long beyond this finite causal clock window. Translating the infall in Killing time translates the window but does not turn it into the whole future. No arbitrary compressed external history is available to the entering observer. This is an exact counterexample to inferring total lifetime fluence from finite interior proper time alone; it is not a claim about the unknown global causal structure of a self-consistent evaporating geometry. Any stronger holographic clock correspondence must derive a lawful state/observable map and preserve measured stress, not identify unequal causal endpoints by convention.

## 8. PHAS-08 — closed compatibility/response is the next theorem (PROVED CONDITIONAL, abstract; physical identification OPEN)

The right general candidate is a constrained causal–spectral state space, not a product of standalone GR and QM solutions. For a domain with specified data, metric g, state omega on its field algebra, clock/sewing map and renormalization prescription, require Hadamard compatibility, causal evolution, stress conservation and Einstein constraints, then solve the response rather than assert it. Under a differentiable family of states/algebras on varying g, the native exact 2D variation in PHAS-05 gives one block of a coupled tangent system. The corresponding 4D retarded polarization, independent matter response, constraints and calibrated units are not known. A linearized system schematically has `h = h_free + kappa R[delta T_prepared + Pi h]` where R is a gauge-fixed retarded gravitational response and Pi the *total causal* stress response including changes of state. The displayed conformal partial derivative is not Pi in 4D.

A useful exact closure criterion: on a finite time interval, if `K=kappa R Pi` is a causal integral operator with strongly measurable bounded kernel operator norm <=C (all spatial domains/norms fixed), the nth Volterra iterate has operator norm <= `(CT)^n/n!` in time supremum norm by ordered-simplex integration. The inverse `sum_{n>=0}K^n` converges, is causal, and gives unique `h=(I-K)^-1 h_source`; its norm is <= exp(CT)||h_source||. This is a standard Volterra theorem with a directly checkable hypothesis, not a proof that the native singular kernel or the Einstein constraints satisfy it. Noise must be propagated through this same closed response and with the same domains, rather than a free R chosen from another model. Mutation: freezing Pi changes the response unless K h_source and its iterates vanish. A finite triangular discretization closes exactly, not evidence for a continuum bound. This supplies a constructive target for an intrinsic phase-space evolution without assuming the desired rigid coupling.

The next lamp is to independently compute the causal polarization kernel and constraint propagation on regular finite PONTIS cuts, with the actual state transport, and seek a bounded-kernel or appropriate distributional-energy estimate. Compare equal-flux/different-seam states (PHAS-02/04), smooth metric variations with the same chiral state versus changed preparation (PHAS-05), reference Schwarzschild 2D geometry, and the formal interior negative-energy E=0 control (PHAS-06). A true phase transition would additionally require a model-specific order parameter, competing states and a nonanalytic invariant in a controlled limit. The above strata give a calculable regime map rather than such a theorem. The Hawking–Page transition in AdS/CFT (Witten 1998) is precedent for geometry/state thermodynamics, not an identification of our Rindler-ended system with AdS/CFT.

## 9. PHAS-09 — actual local nonlinear closure in CALORIS's native dilaton realization (PROVED LOCAL, 2D model)

This is the dependency-cut result: instead of importing an unproved four-dimensional absolute polarization kernel, use the *already chosen* HO-04/QS-05 action, whose static equations have a native potential. Keep its 2D gravitational coupling `G_2>0` independent of physical 4D Newton coupling. Write `V(Phi)=F'(x)|_{x=Phi}` on `Phi>x_s`, smooth in a neighborhood of the original horizon at Phi=0. The dilaton normalization/zero and matter coupling are inherited model choices, not selected by arithmetic. For a single conformal field use `B=hbar/(12 pi)`, `gamma=G_2 B`. The metric and dilaton equations of QS-05 are

$$\nabla_a\nabla_b\Phi-g_{ab}\Box\Phi+\tfrac12 g_{ab}V(\Phi)=-G_2 T_{ab},\qquad R+V'(\Phi)=0.$$

In a regular double-null chart with `g=-exp(2sigma)du dv`, use the conformal-state stress of PHAS-05 with genuine local monotone chiral preparations. The scalar curvature is `R=8 exp(-2sigma) sigma_uv`, the wave operator is `Box Phi=-4 exp(-2sigma) Phi_uv`, and the only nonzero relevant connection terms are `Gamma^u_uu=2sigma_u`, `Gamma^v_vv=2sigma_v`. Introduce the **mixed causal–spectral variable** `Psi=Phi+gamma sigma`. Direct substitution yields the complete mixed equations

$$\boxed{\begin{aligned}
\sigma_{uv}&=-\tfrac18 e^{2\sigma} V'(\Psi-\gamma\sigma),\\
\Psi_{uv}&=-\tfrac14 e^{2\sigma} V(\Psi-\gamma\sigma),
\end{aligned}}$$

and two constraints

$$\boxed{C_u=\Psi_{uu}-2\sigma_u\Psi_u+\gamma\sigma_u^2+G_2t_u(u)=0,\quad C_v=\Psi_{vv}-2\sigma_v\Psi_v+\gamma\sigma_v^2+G_2t_v(v)=0.}$$

These are genuine coupled equations: the spectral stress modifies the dilaton variable/constraints, while the metric fixes the trace/polarization and both mixed equations evaluate the same Phi. In particular `partial_v C_u=0` and `partial_u C_v=0` on the mixed solution. To verify the first, differentiate the constraint and replace Psi_uv and sigma_uv: all terms in sigma_u V cancel, and the remaining terms are `exp(2sigma)V'(Phi)(-Phi_u+Psi_u-gamma sigma_u)/4=0`; the other follows by interchange. Conservation of the conformal stress makes this closure consistent. In the static equal-temperature subsector the original QS-05 system is recovered: `f''=V'(Phi)`, `(f Phi')'=V(Phi)-G_2 B f''/2`, and `Phi''=-(G_2 B/2)(ff''-f'^2/2+2a)/f^2`. This is a local nonlinear extension of that action, not a new four-dimensional Einstein–scalar–Maxwell solution.

**Characteristic existence theorem.** Choose intersecting regular null segments `u=0, v=0` in a small coordinate rectangle, smooth sigma traces on them agreeing at the corner, one corner value for Psi and one initial tangential derivative on each segment. Choose smooth chiral t values coming from the given local derivative-field conformal preparations. Solve the two linear first-order inhomogeneous ODEs for the tangential derivative of Psi along the segments from the constraints (e.g. `p'=2sigma_u p-gamma sigma_u^2-G_2 t_u`). Integrate once for Psi, so the traces agree at the corner. Assume the corner Phi lies in the smooth native potential domain. On a small rectangle keeping Phi in that domain, the mixed system is semilinear with smooth locally Lipschitz right hand side in (sigma,Psi). Integrating twice yields a Volterra integral map `Y(u,v)=Y(u,0)+Y(0,v)-Y(0,0)+int_0^u int_0^v f(Y)`, with Y=(sigma,Psi). Choose compact ball about the corner, segments and rectangle small so the free data stay in the inner half-ball, area times the bound on f is smaller than the remaining radius, and area times its Lipschitz constant <1. Banach contraction gives a unique continuous solution on that ball with the chosen data. Differentiation of the integral equation gives C^1 and continuous mixed second derivatives; smooth data and smooth f bootstrap to smoothness by successive differentiation on the same local rectangle. Constraint propagation proves both constraint equations. The reconstructed Phi and metric solve the original 2D dilaton semiclassical equations with the conformal derivative-field state's renormalized stress on *that very metric* (not just a fixed-background source). A gauge change requires transforming the chiral preparation and stress including the Schwarzian; the asserted uniqueness is in the specified coordinate/gauge and data, not an unrestricted quantum-gravity uniqueness statement. This is local existence in a declared 2D model; no evaporation end state, global event horizon, asymptotic matching after backreaction, global HHI thermality, or 4D quantum Einstein evolution is proved.

**Nonzero exact stress-to-geometry probe.** Choose a finite-v cut of the native right future horizon, use `U=-exp(-kappa_H u)` as the regular outgoing coordinate and retain the smooth native conformal-factor traces on the two intersecting local null segments. Shift v-origin to the corner; along `U=0`, `sigma_v=kappa_H/2`, `sigma_vv=0`, since the native conformal factor is proportional to `exp(kappa_H v)` there. The corner dilaton and its tangential derivative are fixed to the native values `Phi=0,Phi_v=0` (set Psi traces accordingly via `Psi=Phi+gamma sigma`); choose the transverse derivative to match the native value too. Hold the future-regular outgoing preparation in U (t_U=0), and compare ingoing chirality `t_v=2A b` with b=1 or b=kappa_H^2. Both are smooth local states; their incoming tensors on this chosen ray are `T_vv=2A(b-kappa_H^2)` exactly. The null constraint becomes

$$\Phi_{vv}-\kappa_H\Phi_v=G_2 J\quad (b=1),\qquad \Phi_{vv}-\kappa_H\Phi_v=0\quad (b=\kappa_H^2).$$

With the same initial dilaton mark and derivative, the equilibrium-input trace remains zero, whereas the outgoing-Hawking preparation has the **exact causal dilaton response**

$$\boxed{\Phi(0,v)=\frac{G_2 J}{\kappa_H^2}\left(e^{\kappa_H v}-1-\kappa_H v\right)}$$

for v in the local characteristic interval. In particular `Phi_vv(0,0)=G_2 J>0` for every d>=2, even if all positive Collatz histories terminate. A frozen-dilaton response is refuted by the constraint on this prescribed data; the flat d=1 control has J=0. In affine parameter lambda along that ray, `d lambda/dv` is proportional to `exp(2sigma)`, and `Phi_{lambda lambda}=G_2 J(dv/dlambda)^2>0`. This distinguishes the two preparations by a transported geometric response, not merely by a quantum-report label. The metric and the dilaton across the rectangle satisfy the nonlinear mixed equations, with both constraints propagated. The ray is a specified characteristic, not guaranteed to remain a horizon of a new global solution. Phi here is the QS-05 dilaton, not a calibrated four-dimensional area. Its response is a local non-equilibrium model result, not claim of globally evolving black-hole mass or an observer seeing all Hawking radiation.

**Phase-space meaning.** A chart on the admissible local solutions is now given by the initial characteristic metric traces, chiral state maps, compatible corner dilaton and slopes and null-constraint ODE. The two reports are not freely interpolated: Psi and sigma have a shared mixed vector field and the constraints sew the chiral data to the geometric data. The canonical symplectic reduction, global domain of that solution component, and independence from the chosen dilaton action remain separate tasks. A first separate numerical characteristic integration with interior constraint residuals is recorded in `dilaton_numerical_receipt.json` (not a certified error bound). The next decisive probe is perturbed nonstationary state maps and the asymptotic/regular-horizon matching problem for this *same* potential rather than a new inverse-designed metric. The physical 4D polarization/noise program of PHAS-08 remains independent and open.

### Sources and provenance (pinned main base, external imports)

* [Main XXXI frontier](../../../docs/integration/main_xxxi/FRONTIER.md), [CUCC](../../../docs/CUCC.md), [EHHS/PONTIS](../../../docs/EHHS_PONTIS_FRONTIER.md), [operative Main XXX audit](../../../docs/integration/main_xxx/CLAIM_AUDIT.md).
* [CALORIS QS-01–04](../../2026-12-11/principia_caloris/THEOREMS.md), [PONTIS PO-07–09](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md), [UNITATIS QI/retarded response](../../2026-12-14/principia_unitatis_cucc/QUANTUM_NOISE_INFLUENCE.md), [REDITUS](../../2026-12-14/principia_reditus/pontis/MANUSCRIPT.md). Frozen donor files are not edited. Interpret the provenance exactly as the linked canonical audits do; no donor status promotion.
* Davies, Fulling and Unruh, *Energy-momentum tensor near an evaporating black hole*, PRD 13, 2720 (1976), [DOI](https://doi.org/10.1103/PhysRevD.13.2720); Christensen and Fulling, *Trace anomalies and the Hawking effect*, PRD 15, 2088 (1977), [DOI](https://doi.org/10.1103/PhysRevD.15.2088): the standard 2D anomaly/conservation input. We reapply it, not claim priority.
* Hu and Verdaguer, *Stochastic Gravity: Theory and Applications*, Living Reviews (2004), [DOI](https://doi.org/10.12942/lrr-2004-3): noise-kernel/Einstein–Langevin framework. Bousso, Fisher, Leichenauer, Wall, *Quantum focusing conjecture*, PRD 93, 064044 (2016), [DOI](https://doi.org/10.1103/PhysRevD.93.064044): generalized entropy focusing, not assumed proven here.
* Saini and Stojkovic, *Hawking-like radiation and the density matrix for an infalling observer during gravitational collapse*, PRD 94, 064028 (2016), [DOI](https://doi.org/10.1103/PhysRevD.94.064028); Hamilton, *Hawking radiation inside a Schwarzschild black hole*, [arXiv:1611.05524](https://arxiv.org/abs/1611.05524); Jiang and Jiang, *Universal Leading Quantum Stress Near the Schwarzschild Singularity*, [arXiv:2607.04386](https://arxiv.org/abs/2607.04386) (preprint, abstract-level comparative motivation only; no external full-text verification claimed). Distinct models; no unitarity, temperature or stress result imported to PHAS-06.
* Almheiri, Marolf, Polchinski, Sully, [Black Holes: Complementarity or Firewalls?](https://arxiv.org/abs/1207.3123): information/entanglement argument separate from the stress and clock criterion. Maldacena and Susskind, [Cool horizons for entangled black holes](https://arxiv.org/abs/1306.0533): conjectural relation, not a traversable channel. Witten, [Anti-de Sitter Space, Thermal Phase Transition, And Confinement In Gauge Theories](https://arxiv.org/abs/hep-th/9803131).

### Scoped verdict

The declared native 2D model has a genuine, nontrivial causal–spectral joint selection: the same actual metric supports distinct mean stresses, but only one stationary chiral pair is selected by future regularity and incoming-end vacuum. It carries positive outward Killing power and negative ingoing horizon stress, along with a distinct absolute local polarization law. It survives without a Collatz counterexample. The nonstationary seam, interior counterexample, and local fluctuation/feedback obligation prevent replacing the history by temperature or net flux. PHAS-09 additionally closes a local nonlinear semiclassical characteristic problem in the original QS-05 dilaton model, with a strict signed response on a shared marked ray; this does not close the global evaporating or 4D problem. The native geometry has not been selected by arithmetic from first principles; the actual 4D state, geometry, physical units, nonlinear feedback and holographic information equivalence remain OPEN.
