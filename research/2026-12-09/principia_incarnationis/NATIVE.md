# IC-02–03 — Constraint-compatible local Einstein development on CJ-02

## Native data and exact initial constraint

Use the explicit CJ-02 solution, not a Vaidya substitution. Fix integer grade d>=2, c=d(d-1), h=d-1/2, beta>0 with 1/beta>16 c h^2+2, kappa>0, q_m nonzero, Lambda<=0. In the native exterior Y=y>h and areal radius R^2=beta y, put D_y=y^2-c. The original time-symmetric spatial metric is dR^2/f_0+R^2 dOmega^2, with

    f_0(R)=beta y(y-h)/(2 D_y), y=R^2/beta.
    K(Y)=(Y^2+c)/(2 kappa Y^2 (Y^2-c)).
    Z_m(Y)=[beta Y-beta^2 c h Y^2/(Y^2-c)^2]/(kappa q_m^2).
    V(Y)=[1/(2 beta Y)-c h/(2(Y^2-c)^2)
                 -Y(Y^2-2c)/(Y^2-c)^2-Lambda]/kappa.

These are the inherited fixed matter functions, positive on the declared exterior. Their inverse-designed origin is inherited and not repaired here. e_mag=Z_m q_m^2/(2R^4). The magnetic two-form q_m sin(vartheta) d vartheta wedge d varphi is closed; d(Z_m *F)=0 on any spherical solution, because the dual is a base two-form. There is no additional chosen Maxwell stress.

On a compact annulus R_a<R<R_b away from r=0, take a smooth real profile a(R), emitter scale epsilon, and initially
    Y=R^2/beta, n.Y=0,
    z=epsilon a(R) e_0, n.z=-i Omega e_0 epsilon a(R),
    chi=0, n.chi=0.
Here e_0=|0_clk,0_L> in the transported selected block and Omega=m+H_clk. Set spatial extrinsic curvature zero. The initial emitter spatial gradient is proportional to e_0, and Re[(-i Omega e_0)^* e_0]=0 since Omega is Hermitian. Thus emitter momentum density vanishes, as do all other radial momentum densities. The momentum constraint holds. Zero extrinsic curvature is a choice of initial metric momenta; the complex field itself is not time-reflection symmetric.

Put f=1-2m_geo(R)/R-Lambda R^2/3, m_geo=m_geo,0+delta m, and define C_0=K(Y)(dY/dR)^2, omega_00^2=||Omega e_0||^2=(m+NJ)^2+N J^2 for N>=1 (also valid at N=0).
The Hamiltonian constraint is
    2(1-f-R f')/R^2=2Lambda+2kappa E,
    E=f C_0/2+V+e_mag+epsilon^2[f(a')^2+2a^2 omega_00^2].
The emitter normal kinetic energy and mass potential are equal initially. The reduced equation is m_geo'=kappa R^2 E/2. Subtract the native constraint and use f-f_0=-2 delta m/R:
    delta m'+A_e delta m=B_e,
    A_e=kappa R[C_0+2epsilon^2(a')^2]/2,
    B_e=kappa R^2 epsilon^2[f_0(a')^2+2a^2 omega_00^2]/2.
Thus with delta m(R_a)=0
    delta m(R)=integral_(R_a)^R B_e(s) exp[-integral_s^R A_e(t)dt] ds.
The exact nonlinear constraint data are positive and bounded, 0<=delta m<=integral B_e. For fixed finite aperture N,J and profile, sufficiently small epsilon guarantees f>0 on the entire compact annulus. A sufficient condition is 2 integral B_e < min_(annulus) R f_0(R). If the profile vanishes in a neighborhood of R_a, the data join the exact native data there. For compact emitter support, the inherited exterior factor of #831 IX-06 gives sqrt(D_y/y) delta m constant beyond support. All selected and reference data are identical in the transported frame, including the full metric determined by this ODE. Initial data and f do not depend on eta or theta because chi=0 and dressing preserves the masses/norms. The unperturbed exterior is recovered at epsilon=0. This is an initial-value construction, not an instantaneous energy signal across spacetime.

## Exact coupled evolution in a regular spherical patch

Use metric
    g=-2 exp(2sigma) du dv + r^2 dOmega^2
and canonicalize Y locally via dpsi/dY=sqrt(K(Y)), or keep Y with positive K. Let P=V(Y)+V_add(z,chi), e=Z_m(Y) q_m^2/(2r^4).
Define the real bilinear derivative array
    L_ab=K Y_a Y_b+chi_a chi_b+2 Re(z_a^* z_b).
Use partial derivatives P_Y=V'(Y) and e_Y at fixed r; partial P_z^*=partial V_add; no derivative of emitter potential with respect to Y. Exact trace-reversed Einstein components as in CJ-01/TR-09 give

    r_uv=-r_u r_v/r+exp(2sigma)/(2r)[r^2(Lambda+kappa(P+e))-1],
    sigma_uv=-r_uv/r-kappa L_uv/2+exp(2sigma)/2[Lambda+kappa(P-e)].

Radial null constraints:
    r_uu-2sigma_u r_u=-kappa r L_uu/2,
    r_vv-2sigma_v r_v=-kappa r L_vv/2.

Matter equations:
    Y_uv=-(r_u Y_v+r_v Y_u)/r - (K'/2K) Y_u Y_v
                       - exp(2sigma)(V'+e_Y)/(2K),
    chi_uv=-(r_u chi_v+r_v chi_u)/r-exp(2sigma)V_add,chi/2,
    z_uv=-(r_u z_v+r_v z_u)/r-exp(2sigma)partial_(z^*) V_add/2.

The sigma equation follows from Ric_uv=-2sigma_uv-2r_uv/r; the angular one uses Ric_AB=[1+2e^(-2sigma)(r r_uv+r_u r_v)] omega_AB. In particular the cross interaction contributes both to angular Einstein evolution and to the scalar source/reaction. It is not a null-dust stress. The separate magnetic and potential terms vanish in radial null contractions but not in evolution. All functions and local field equations are specified before solving geometry.

For clarity use t=(u+v)/sqrt(2), x=(v-u)/sqrt(2); g=e^(2sigma)(-dt^2+dx^2)+r^2 dOmega^2. Initial x is proper radial length obtained from dx=dR/sqrt(f(R)), anchored at R_a. Set sigma=r_t=sigma_t=0 initially (sigma itself zero over the slice). This realizes the above spatial metric and extrinsic curvature; initial t derivatives of matter equal normal derivatives. The initial null coordinates u=-x/sqrt(2),v=x/sqrt(2) fix the residual conformal coordinate freedom, with the orientation and origin common across comparisons. This is a relational initial-data calibration, not a claim that future coordinate t equals proper time of each material element.

### Local existence and constraint propagation (paper proof)

Substitute r_uv into sigma_uv. The full finite real-component vector X=(r,sigma,Y,chi,Re z,Im z) solves a semilinear 1+1 wave system X_tt-X_xx=F(X,X_t,X_x) with smooth F on the open set r>0,K>0,Z_m>0. On a compact causal diamond based on the initial interval, use the d'Alembert free data and integral map
    X_new(t,x)=X_free(t,x)+1/2 integral_0^t integral_(x-(t-s))^(x+(t-s))
                                     F(X,X_t,X_x)(s,y) dy ds.
Bounds on a C^1 ball of sufficiently small time length give a Lipschitz constant O(T+T^2) for the map in C^1: the function integral has area O(T^2), and its first derivatives are integrals along the two characteristics of length O(T). Thus it maps the ball to itself and contracts for small T. Positive r and the open matter range persist by the same smallness. Unique C^1 fixed point; smooth initial data give smooth solution by differentiating the equations/integral map and solving the corresponding linear Volterra equations on smaller strips. This is local Cauchy theory with finite dimensional internal bank, no need to assume a quantum or dust PDE theorem. It also gives smooth dependence on finitely many smooth parameters and initial data on smaller compact common domains: differentiated fixed-point maps have invertible I-Dmap by the contraction, followed by finite continuation strips. At any fixed regular baseline solution on a compact finite slab, sufficiently small parameter changes persist on its common interior by this continuation and C^1 bounds. No uniform time for unbounded N asserted.

All matter Euler equations hold. Hence E_ab=G_ab+Lambda g_ab-kappa T_ab has zero divergence. By the mixed/angle evolution the only potentially nonzero components are E_uu,E_vv (the trace residual vanishes). The initial Hamiltonian and momentum constraints set both to zero on the spacelike initial curve. Direct contraction of div E in this spherical chart gives partial_v(r^2 E_uu)=0 and partial_u(r^2 E_vv)=0 as in TR-09. Every interior characteristic meets the initial curve; both residuals therefore vanish throughout its local domain of dependence. This proves all Einstein equations, not only the evolutionary subset. The original scalar and geometry evolve; neither is prescribed after t=0. Dual-three-form calibration extends locally as in IN-01 if desired, with the same fixed kappa,Lambda and top-form boundary contract.

This local solution theorem holds for the selected computational state and the separate calibration program, with identical initial stress data. For epsilon->0 with fixed finite clock, all emitter data vanish and continuous dependence recovers CJ-02 on each compact regular patch. For the clock estimate one uses z=epsilon w as the evolution variable; the equations remain smooth at epsilon=0, including the metric because emitter stress is quadratic. See CLOCK.md.

There is no assertion of global exterior stability, approach to singularity, horizon crossing, physical quantum stress, or a nonlinear classical metric for individual quantum measurement outcomes. The new emitter is a smooth classical complex field with compact-aperture internal gate structure. Its propagation is causal in the metric. The Cauchy numerical stencil in VALIDATION.md evolves exactly these reduced equations in the central window; that numerical check does not replace the continuum proof.
