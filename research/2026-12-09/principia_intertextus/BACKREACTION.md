# IX-06–07. Exact nonlinear Einstein constraint response and the relative quantum-stress bridge

## Scope

Keep the full nonaffine Einstein–scalar–magnetic exterior CJ-02 at its fixed designed constitutive law K(phi)>0,Z(phi)>0,V(phi)>0. Use the same dual-three-form gravitational action IN-01 with fixed kappa=kappa_*>0, Lambda=Lambda_*. Introduce a new massless or massive scalar multiplet chi^I (assigned within the three material sector labels) with constant positive definite kinetic H_IJ and action
    S_chi=-1/2 integral epsilon_G H_IJ(grad chi^I . grad chi^J+mu^2 chi^I chi^J), mu>=0.
This is a real local dynamical matter action, not T inferred from a chosen curvature. Its independent variations give Box chi^I-mu^2 chi^I=0 and its Hilbert stress. It has no direct potential coupling to the original scalar or Maxwell field, but it gravitates in the same Einstein system. All added fields obey DEC. The background chi=0 remains the parent solution. We will exhibit exact initial constraint data at nonzero amplitude, not freeze the original fields' subsequent evolution. No assertion that this multiplet implements the nonlocal spectral code of IX-02.

## IX-06. Nonlinear constraint response on the actual exterior (paper proof)

Use areal coordinate R=rho=sqrt(beta y), R_H=sqrt(beta h), not the old static x. In this section R denotes radius only, not scalar curvature or the BBP state R_n. The parent time-symmetric static slice has metric
    gamma_0=dR^2/f_0(R)+R^2 dOmega^2,
    f_0=F (d rho/dx)^2=beta y(y-h)/(2D).
Write y=R^2/beta, D=y^2-c. On R>R_H, f_0>0 and tends to beta/2. In fact
    df_0/dy=(beta/2)(h y^2-2cy+hc)/D^2>0
because h y^2-2cy+hc=h(y-c/h)^2+c(h^2-c)/h>0. This is crucial for the massless large-amplitude theorem below. It is NOT an asymptotically flat background.

Seek time-symmetric initial data with spatial metric
    gamma_alpha=dR^2/f_alpha(R)+R^2 dOmega^2,
    f_alpha=1-2m_alpha(R)/R-Lambda R^2/3.
All extrinsic-curvature components vanish; all material normal derivatives initially vanish; the magnetic flux remains q sin(theta) dtheta wedge dvarphi with electric field zero. Keep phi=R^2/beta and its originally fixed matter action, and choose chi^I=alpha w^I(R), smooth compactly supported in a finite interval [R_a,R_b] of the regular exterior. alpha is an amplitude, not the curvature constant a of IN-01. Put
    C_0=K(phi)(d phi/dR)^2,
    C_w=H_IJ (d w^I/dR)(d w^J/dR)>=0,
    W=H_IJ w^I w^J>=0,
    e_mag=Z(phi)q^2/(2R^4).
The total independent stress energy density at this slice is
    epsilon_alpha=f_alpha(C_0+alpha^2 C_w)/2+V(phi)+e_mag+alpha^2 mu^2 W/2.
Momentum constraint vanishes because all momenta and electric field vanish. Magnetic Gauss constraint holds by closedness of the sphere two-form and electric Gauss by zero electric field. The Hamiltonian constraint is
    Scal_3=2Lambda+2kappa epsilon_alpha,
    Scal_3=2(1-f_alpha-R f_alpha')/R^2,
which is equivalent to
    m_alpha'=kappa R^2 epsilon_alpha/2.
The 3D curvature identity was independently derived by direct metric inverse/Christoffel/Ricci computation in constraint_oracle.py, not assumed from the mass formula. At alpha=0, m_0=R(1-f_0-Lambda R^2/3)/2 solves the constraint exactly with the fixed parent action; the symbolic oracle checks this identity at arbitrary parameters.

Impose the same inner data as the parent, m_alpha=m_0 below R_a. Subtract the equations, with delta m=m_alpha-m_0 and f_alpha=f_0-2delta m/R:
    delta m'+A_alpha delta m=B_alpha,
    A_alpha=kappa R(C_0+alpha^2 C_w)/2,
    B_alpha=kappa alpha^2 R^2(f_0 C_w+mu^2 W)/4.
Therefore the exact NONLINEAR constraint response, including the metric dependence of kinetic energy, is
    delta m(R)=integral_(R_a)^R B_alpha(t) exp[-integral_t^R A_alpha(v) dv] dt.
It is nonnegative for R>=R_a, and positive beyond any nonzero added energy support. This is an evaluated causal-in-radius initial-constraint integral, not a retarded time signal; constraints on a spatial slice are not superluminal physical evolution. m is a geometric mass aspect in the displayed ansatz, not an ADM mass or calibrated physical energy on this nonflat background.

The background part A_0 is explicitly
    A_0=(y^2+c)/(R D),
    exp(integral A_0 dR) proportional to sqrt(D/y).
Indeed dR/R=dy/(2y), and the logarithmic derivative follows by partial fractions. Thus the exact outside-support memory law is
    sqrt(D/y) delta m = constant for R>R_b.
As y grows, sqrt(D/y)~sqrt(y)~R/sqrt(beta), so delta m=O(1/R) and f_alpha-f_0=O(1/R^2) at infinity. This is a source-response law in the preserved Oily geometry, not a claim of lost total energy (there is no independently defined asymptotic flat mass here).

**All finite amplitudes, massless theorem.** For mu=0 the lapse constraint can alternatively be written
    f_alpha'+(1/R+A_alpha) f_alpha
      = f_0'+(1/R+A_0) f_0.
The right is strictly positive on the whole exterior, by the proven monotonicity of f_0. With the positive initial f_0(R_a), the integrating-factor formula gives f_alpha>0 for EVERY finite real alpha and all R>=R_a. And delta m>=0 implies f_alpha<=f_0. Below R_a the geometry equals the old exterior. This proves the complete exterior initial slice remains regular with positive lapse coefficient in this radial chart, despite arbitrary finite massless spatial gradient pulses with compact support. It does not prove future absence of trapped surfaces, global nonlinear stability, or a static solution for alpha!=0. In time-symmetric data the round spheres here have opposite null expansions proportional to plus/minus sqrt(f_alpha)/R; no additional spherical marginal surface occurs in the open exterior at this slice. This is not a global event-horizon theorem or absence of arbitrary nonspherical trapped surfaces.

For mu>0, B_alpha is still nonnegative and bounded by an alpha^2 times integrable compact-support profile, while A_alpha>=0. Thus delta m<=C alpha^2 for all R. Since f_0 is bounded below by f_0(R_a)>0 on R>=R_a, for sufficiently small |alpha| the same regular initial exterior follows. No arbitrary-amplitude massive theorem is asserted.

**Local dynamics, not frozen matter.** These exact initial data solve all constraints of the declared Einstein–scalar–Maxwell system with the added multiplet. On any smooth exterior Cauchy neighborhood with f_alpha>0 and K,Z positive, the usual harmonic-gauge local Cauchy theory for smooth Einstein-matter hyperbolic systems applies (e.g. Rendall, Hyperbolic Methods for Einstein's Equations, Living Rev Relativ 1998, https://pmc.ncbi.nlm.nih.gov/articles/PMC5253804/ ; classical constraint context Choquet-Bruhat, Isenberg, Pollack, https://doi.org/10.1007/s11401-005-0280-z ). In local coordinate/gauge charts, Einstein in wave gauge has wave principal part, the scalar field can be reparametrized by integrating sqrt(K), the Maxwell equation in Lorenz gauge has positive Z times wave principal part, and the new positive scalar multiplet has wave principal part. Remaining couplings are lower-order smooth functions of fields and first derivatives; constraints propagate by the matter equations and Bianchi. In spherical symmetry the closed magnetic curvature can also be retained directly, with d(Z * Fmag)=0 for a base two-form, and its stress remains in the equations. This gives local dynamical development subject to standard smooth Cauchy hypotheses; no uniform lifetime for the whole unbounded exterior or global evolution is asserted. The original phi and metric DO change dynamically in response; one cannot simply insert f_alpha into the old static metric and claim a static solution. The three-form constraints extend locally by primitives as in IN-01.

### Signed original arithmetic initial data, with hostile controls

Choose three readout fields and H=I+c_T L_triangle with c_T>=0, independently fixed. For a finite bank n=1,...,N define
    R_n=16 R_(n-1)+g(n), R_0=0,
    A_n=15[4/(8n-7)-2/(8n-4)],
    B_n=15[-1/(8n-3)-1/(8n-2)],
    r_n=(R_n/16^n,A_n,B_n), g(n)=A_n+B_n.
A_n,B_n here are lane groups, not three-form potentials or B_alpha. Let w(R)=sum_n r_n w_n(R), with prescribed disjoint smooth compactly supported radial bump functions of unit height at named centers. The fields and their localized signed measurements (including orientations) retain every r_n. A seed shift s changes the first entry of each vector by exactly s. The metric constraint uses the actual quadratic kinetic/potential terms with the three-sector graph coupling. It is a source-labelled preparation, not a derivation of BBP computation from the ensuing field evolution. The finite bank is prepared from already computed data; no future source data enter that preparation.

For nonzero alpha, the geometry depends on these pulses through C_w and W. Simultaneous reversal of all pulse signs gives IDENTICAL constraint geometry, because the kinetic/potential response is quadratic. The signed field readouts distinguish them. This is a hard control against reconstructing the authenticated history solely from curvature. Changing the BBP seed changes the chosen field preparation and generally changes the quadratic response; the diagnostic reports such a case, not a universal proof every seed has distinct stress. The field data are not identified with the pointwise solenoid code or the earlier characteristic wave profiles; the present map is a different, local radial preparation.

constraint_diagnostic.py evaluates six exact Fraction source coefficients then runs two independent-form numerical ODE evaluations for f_alpha and delta m in the same designed model (rank 2, beta=1/148, kappa=3/7, Lambda=-.4, H=I+L_triangle/3, disjoint smooth bumps). It checks positivity, their algebraic relation, and the outside-support invariant; changed seed 1/17 and simultaneous sign reversal controls. All floating results are explicitly diagnostics; the exact symbolic algebra and displayed proof establish the mathematical inequalities, not the numerical tolerances.

## IX-07. Relative quantum stress and the first nonzero coupled response (paper proof, scoped)

This is the bridge that can be earned without pretending to have quantized the Einstein metric. On the fixed parent spacetime take any zero-one-point Hadamard state omega of the free added multiplet (or an admissible restriction on a globally hyperbolic exterior patch), and a smooth real classical KG solution w with the above compact Cauchy data. Under the classical displacement automorphism Phi(f)->Phi(f)+alpha integral w f epsilon_G, the coherent displaced state omega_alpha is Hadamard: its two-point difference is the smooth product alpha^2 w(x)w(x'), with H contraction for the multiplet. The CCR are unchanged. Any common locally covariant stress renormalization by point splitting therefore satisfies exactly
    <T_mn>_(omega_alpha,ren)-<T_mn>_(omega,ren)=alpha^2 T_mn[w].
Indeed subtraction removes the state-independent parametrix and curvature ambiguities on the SAME metric; applying the classical bilinear differential stress operator to the smooth product and taking coincidence gives the displayed classical tensor. The zero one-point hypothesis removes cross terms. Its divergence vanishes by KG. This is a state-difference identity, not an assumption that the absolute vacuum stress is zero, and no claim of global existence of a horizon-regular state. Standard stress/Hadamard context: Juarez-Aubry, Kay, Miramontes, Sudarsky, https://arxiv.org/abs/2406.01498 ; a smooth difference of two-point functions leaves the Hadamard singular part unchanged.

Thus the source-labelled classical coherent displacement has an explicitly known vacuum-subtracted stress, and IX-06 is an exact classical constraint response to its associated initial data. This does NOT solve the absolute semiclassical Einstein equation on the deformed metric. The reference state, renormalization terms and its metric dependence must be paid; the stress difference formula only cancels them on a common background.

For a differentiable family of local classical developments in alpha, with the other data even in alpha and the new multiplet odd, the first nonzero response of g,phi and the original Maxwell field is at second order (local uniqueness and chi->-chi symmetry). Write g=g0+alpha^2 h+o(alpha^2), phi=phi0+alpha^2 xi+o(alpha^2), Fmag=F0+alpha^2 delta F+o(alpha^2), chi=alpha w+o(alpha). Taylor expanding the actual coupled equations gives
    delta(G+Lambda g-kappa T_original)[h,xi,delta F] = kappa T_chi[w].
The linearized original matter equations also hold, with their metric variation, so the complete linearized Bianchi/Ward identity is respected. Freezing xi and metric-dependent stress while using only delta G generally loses that compatibility. The differentiability statement is an explicit hypothesis for this perturbative formulation; the exact nonlinear initial-data construction does not rely on a perturbation expansion. On the slice, differentiating the exact mass integral yields the corresponding O(alpha^2) initial response with A_0 in the exponential. This supplies a concrete first nonzero classical backreaction and a fixed-background relative quantum source. The actual spectral code's kicks have not been expressed by this coherent local multiplet. A source-derived covariant driver whose stress accounts for IX-05, renormalized quantum stress on dynamical metrics, Einstein constraints at quantum level, and physical calibration remain open.
