# FL-01–02 — Reciprocal birth with two causal directions

## Motivation and scope

NWS descriptions distinguish stepped leader growth, upward streamer attachment, an upward-moving return-stroke wave associated with charge transport toward ground, and repeated dart leaders that preferentially reuse a still-conductive channel. See https://www.weather.gov/safety/lightning-science-negative-charged-flash and https://www.weather.gov/safety/lightning-science-return-stroke and https://www.weather.gov/safety/lightning-science-dart-leaders. The latter is a hostile control: rail memory can reinforce a lock, not scramble it. Do not model a real atmospheric discharge with the scalar action below. It is a minimal conservative reciprocal activation analogue. The transmission line prototype on a fixed line with constant C,L, state-dependent resistance R(a)>=0 has C V_t=-I_x, L I_t=-V_x-R(a)I, and energy density e=(CV²+LI²)/2, flux VI, e_t+(VI)_x=-R(a)I². To conserve total energy add medium balance e_medium,t+J_medium,x=R(a)I²; this is not yet a closed medium equation. Instead the following covariant wave-map model has genuine closed reciprocal equations and no stipulated irreversible loss.

## FL-01. A positive autonomous matter action

In units c=1, kappa>0, with signature (-+++), Lambda=0, take real fields chi,q and target metric dchi²+exp(2 beta chi)dq² (beta real). Set Z(chi)=exp(2 beta chi)>0. Let

    S=int sqrt(-g) [R_scalar/(2 kappa)
                     -(grad chi)^2/2 - Z(chi)(grad q)^2/2] d^4x.

No coordinate-dependent controller or supplied curvature source. Independent variation gives

    Box chi=beta Z(grad q)^2,
    div(Z grad q)=0,
    Ric_mu,nu=kappa Q_mu,nu,
    Q_mu,nu=chi_mu chi_nu+Z q_mu q_nu.

Stress is T=Q-g tr_g(Q)/2; its divergence vanishes by both matter equations. In particular the exchange between the two sectors cancels: div T_chi=beta Z(grad q)^2 dchi, div T_q=-beta Z(grad q)^2 dchi. The target metric is positive definite, so null stress is sum of squares; the sum satisfies the classical dominant energy condition. The shift q->q+c supplies conserved current Z grad q. Z is a local signal stiffness, not electrical conductivity, a proof of a stable channel or a change in characteristic light speed. The principal wave cone for both fields is that of g.

Take plane symmetry, g=-exp(2 sigma(u,v)) du dv+r(u,v)^2(dx²+dy²), r>0, fields independent of x,y. Here g_uv=-exp(2sigma)/2, not -exp(2sigma). Define field vector Phi=(chi,q) and target inner product <.,.>_Z. The full reduced mixed equations are

    r_uv=-r_u r_v/r,
    sigma_uv=r_u r_v/r²-(kappa/2)Q_uv,
    chi_uv=beta Z q_u q_v-(r_u chi_v+r_v chi_u)/r,
    q_uv=-beta(chi_u q_v+chi_v q_u)-(r_u q_v+r_v q_u)/r.

The null constraints are

    E_u=r_uu-2 sigma_u r_u+(kappa/2)r Q_uu=0,
    E_v=r_vv-2 sigma_v r_v+(kappa/2)r Q_vv=0.

Ric_uu=-2(r_uu-2sigma_u r_u)/r, Ric_vv analogous; Ric_uv=-2 sigma_uv-2 r_uv/r, Ric_xx=Ric_yy=4 exp(-2sigma)(r r_uv+r_u r_v). The remaining components vanish. The same formulas are independently computed from Christoffels in symbolic_probe.py. Equations differ from spherical symmetry: the intrinsic curvature of the planar sections is zero. This is a local planar model, not a full finite-energy asymptotically flat spacetime.

The area variable A=r² satisfies A_uv=0 exactly:

    r²(u,v)=r²(u,0)+r²(0,v)-r²(0,0).

This is not an externally frozen metric: the null constraints determine the initial area functions from incoming physical stress. Fix affine coordinates on both axes by sigma=0 there; prescribe smooth compatible chi,q along axes, r(0,0)=r0>0 and initial slopes. Solve each ordinary differential constraint r_uu=-kappa r Q_uu/2 on v=0 and r_vv=-kappa r Q_vv/2 on u=0. They admit local smooth positive solutions, hence A>0 on a sufficiently small rectangle. Solve the two matter mixed equations on this actual r. Write them Phi_uv=F(u,v,Phi,Phi_u,Phi_v) on the positive chart. The rectangular integral equation is boundary sum minus corner plus int_0^u int_0^v F. On a bounded C1 ball around the compatible boundary sum, F is smooth and locally Lipschitz. The operator is bounded in C1 by O(UV+U+V) times the uniform bound, likewise its Lipschitz factor. For small positive U,V it maps the ball into itself and contracts. Differentiating the integral equation and solving the resulting linear integral equations for higher derivatives gives the smooth solution for smooth data; the same contraction gives smooth parameter dependence near the trivial data, by differentiating the fixed-point equation (I-DT invertible by Neumann series). Integrate sigma_uv with its axis values. Thus one smooth local Einstein–matter solution exists for all smooth compatible characteristic data in this construction on a sufficiently small positive rectangle.

For clarity, the constraints are not only initial tests. Metric-compatible target connection obeys D_v Phi_u=D_u Phi_v=-(r_u Phi_v+r_v Phi_u)/r. Hence

    (Q_uu)_v=-2(r_u Q_uv+r_v Q_uu)/r.

Differentiate E_u, insert the mixed r and sigma equations, and obtain exactly

    (E_u)_v=-(r_v/r)E_u,  (E_v)_u=-(r_u/r)E_v.

Therefore r E_u is constant in v and r E_v constant in u; the axis constraints propagate. This is the characteristic consistency missing from a fixed pp-wave with nonzero T_vv (CH-06). It does not solve the full cofinal two-way observer problem or an infinite aperture. Local plane symmetry cannot exhibit a thin spatial tube. No quantum metric is implied.

## FL-02. Collision-induced activation and memory

Choose axis chi=0, q(u,0)=epsilon f(u), q(0,v)=epsilon g(v), f(0)=g(0)=0; r(0,0)=r0, r_u=r_v=0 at the corner, sigma=0 on axes. For epsilon=0 the solution is constant r0, all fields zero. Smooth dependence on epsilon on a common sufficiently small rectangle, and invariance under q->-q, imply q odd, chi,r,sigma even in epsilon. At order epsilon, q=f(u)+g(v); at order epsilon² the activation solves (chi_2)_uv=beta f'(u)g'(v) with zero axes. Thus in C1 on that rectangle,

    q=epsilon(f+g)+O(epsilon³),
    chi=beta epsilon² f(u)g(v)+O(epsilon⁴),
    Z=1+2 beta² epsilon² f(u)g(v)+O(epsilon⁴),
    r=r0+O(epsilon²), sigma=O(epsilon²).

For signed incoming amplitudes, the mixed product can increase or decrease Z. At the corner chi_uv=beta epsilon² f'(0)g'(0) exactly, and sigma_uv=-kappa epsilon² f'(0)g'(0)/2. The zero-activation axes are an initial-state choice. If g=0, the exact solution is chi=0, q=epsilon f(u), r=r(u) determined by its constraint, sigma=0, with no v dependence. Likewise f=0. beta=0 makes chi=0 for these data even with both waves. With two nonzero pulses the leading overlap is nonzero. If f,g become nonzero constants after compact derivative support, the leading activation remains on the overlap rectangle after both pulses, rather than being proportional only to their instantaneous derivatives. This is finite, perturbative history memory; no permanent stable rail, hysteresis, or global late-time limit is established. With opposite signs, the leading activation reverses. Reversibility is not the statistical irreversibility of a plasma.

For explicit numerical data take r0=kappa=beta=1, q(u,0)=epsilon_A u, q(0,v)=epsilon_B v. Then axis r=cos(epsilon_A u/sqrt(2)) and cos(epsilon_B v/sqrt(2)), so r²=cos²(epsilon_A u/sqrt(2))+cos²(epsilon_B v/sqrt(2))-1 where positive. This exact r is derived from the characteristic constraints; a midpoint implicit cell scheme solves q,chi, then integrates sigma. No finite-difference r evolution was used. Central-difference checks of both null constraints converge in the supplied finite example; no validated PDE global error estimate. See receipt.

## Interface to EHHS

The action is local and closed, with stress in both directions. COHAERENTIAE's fixed-frequency quantum Schr reduction requires a null translation symmetry; this generic metric has v-dependent coefficients, so one may not retain exp(-i omega v) as an exact separated solution. Need a wave-packet or characteristic quantization and a common constraint-compatible stress prescription. A physically localized guide must also control transverse modes, impedances and radiation. A finite positive-tension graph scattering and quantum-information specification for those targets is in RAIL.md, but the graph is not silently embedded in this solution. The true next construction must match the wave-map activation to an independently derived local guide and its junction reactions, then pay the geometry/clock/source calibration.