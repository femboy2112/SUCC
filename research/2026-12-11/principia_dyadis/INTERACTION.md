# DY-03/04 — One reciprocal two-direction Einstein–matter model

## One action, three distinct metrics

On the affine law target use the positive metric
    h=d lambda²+omega_S²+eta²
     =d lambda²+exp(2 lambda) dx²+(d theta+beta exp(lambda) dx)².
It makes the horizontal lifts e_S-beta partial_theta and e_F orthonormal and the vertical phase direction unit length. This is a chosen minimal positive invariant field metric, NOT the Lorentzian g_arith. Its phase term is the squared chiral covariant derivative of DY-02. All three dynamical fields Phi=(x,lambda,theta) live on a separate four-dimensional physical spacetime with unknown Lorentzian g. Use c_light=1, Lambda=0, gravitational coupling kappa>0 and independently varied action
    S=int sqrt(-g)[ R_scalar/(2 kappa) -(1/2) h_AB(Phi) grad Phi^A . grad Phi^B ] d^4x.
No prescribed time-dependent phase forcing, no negative kinetic target directions. The wave map equations are Box_g Phi^A+Gamma^A_BC(h) grad Phi^B . grad Phi^C=0; Einstein trace reversal is Ric_mu,nu=kappa Q_mu,nu with Q_mu,nu=h(Phi_mu,Phi_nu). Thus T_mu,nu=Q_mu,nu-g_mu,nu tr_g Q/2, covariantly conserved by matter equations; T_kk=h(Phi_k,Phi_k)>=0. The phase shift symmetry gives the ordinary conserved current eta^mu (in the selected unit kinetic normalization). It is an internal phase charge, not spatial momentum. The field equations are genuinely reciprocal: phase gradients affect the target equations as well as stress; not just externally assigned waves. They are still a classical wave-map model, not quantized chiral field or physical source-derived matter.

## Reacting double-null solution

Use plane symmetry g=-exp(2 sigma(u,v)) du dv+r(u,v)^2(dy²+dz²) with r>0. The metric components g_uv=-exp(2sigma)/2. Let D_u,D_v be target covariant derivatives. Direct curvature calculation gives Ric_uu=-2(r_uu-2sigma_u r_u)/r, vv analogous, Ric_uv=-2sigma_uv-2r_uv/r, Ric_yy=Ric_zz=4 exp(-2sigma)(r r_uv+r_u r_v). All others zero. Thus the mixed equations and constraints are
    r_uv=-r_u r_v/r,
    sigma_uv=r_u r_v/r²-(kappa/2)Q_uv,
    D_u Phi_v=-(r_u Phi_v+r_v Phi_u)/r,
    E_u=r_uu-2sigma_u r_u+(kappa/2)r Q_uu=0,
    E_v=r_vv-2sigma_v r_v+(kappa/2)r Q_vv=0.
This extends the FULMINIS local plane symmetry proof to the three-field target. Area A=r² obeys A_uv=0, so A=A(u,0)+A(0,v)-A(0,0). Prescribe compatible smooth Phi along axes, sigma=0 on axes, r(0,0)>0 and initial slopes. Solve axis constraints for r as linear ODEs; positive on a small rectangle. This fixes the actual area function from incoming stress, not an unrelated frozen metric. The coordinate wave map mixed system is smooth and locally Lipschitz in Phi,Phi_u,Phi_v as long as r>0 and in a target chart. The rectangular integral equation is boundary sum minus corner plus double integral of its mixed RHS; on a bounded C1 ball its Lipschitz constant is O(U+V+UV) times local derivative bounds. Shrinking rectangle gives a contraction that maps the ball to itself, hence a unique C1 solution and mixed derivatives; differentiating the integral equations gives smoothness for smooth compatible data. Integrate sigma_uv with its axis values. Metric compatibility gives (Q_uu)_v=-2(r_u Q_uv+r_v Q_uu)/r; differentiating E_u with the mixed equations gives (E_u)_v=-(r_v/r) E_u (v counterpart by exchange). Both constraints propagate from the axes. This is a local smooth Einstein–matter solution with nonzero T_uu and T_vv, not a pp-wave with frozen opposite-direction constraint.

## Horizontal input, forced mixed chiral response

At corner Phi=(0,0,0), r=1, r_u=r_v=0, use axis data
    Phi(u,0)=(p u,0,-beta p u);
    Phi(0,v)=(0,t v,0).
Both incoming directions are horizontal: on each appropriate axis eta=0, and target norms of their tangents are |p| and |t|. At corner they are independent if pt!=0, and h(Phi_u,Phi_v)=0. Phase current conservation reduces exactly to
    partial_u(r² eta_v)+partial_v(r² eta_u)=0.
The pulled-back curvature is
    partial_u eta_v-partial_v eta_u
      = beta exp(lambda)(lambda_u x_v-lambda_v x_u).
At the corner eta_u=eta_v=0 and curvature=-beta pt. Hence necessarily
    partial_v eta_u=+beta pt/2, partial_u eta_v=-beta pt/2.
Independent Christoffel calculation gives Phi_uv=(-pt,0,beta pt/2) there. This is an exact mixed response of a locally reacting coupled matter action. Each input alone admits a one-direction solution with eta=0; beta=0 also has eta=0 for the specified data. Changing one incoming sign reverses the mixed response. Positive phase stress is generated just inside the overlap, not an assumed incoming phase current; locally eta_u=beta pt v/2+O(v(u+v)), eta_v=-beta pt u/2+O(u(u+v)) for the given horizontal axes (eta_u=0 along v=0 and eta_v=0 along u=0). The additional null-stress pieces are eta_u²,eta_v², with the same calibrated matter units. Scalar phase stress is not proven escaped radiation; there is no claim that total energy or entropy is fixed by the corner coefficient.

The finite replay takes p=t=.2, beta=1, kappa=1; r²=cos²(p u/sqrt2)+cos²(t v/sqrt2)-1 follows exactly from constraints because axis norms constant. It stays positive on the numerical unit rectangle. Mixed target system integrated by implicit midpoint characteristic cells, sigma by the mixed Einstein equation; both null constraints checked by central differences. Numerical consistency on this rectangle is not a validated existence/error bound on the entire unit rectangle; analytic existence on a sufficiently small rectangle is proved above. Raw grid refinement and absent-wave, zero-beta, opposite-sign controls in receipt.

## DY-04. A rank-two causal sheet cannot remain everywhere horizontal

For any smooth two-dimensional parameter patch of a target map and beta!=0, eta=0 identically would force d eta=0. But if d lambda and dx are independent there, beta exp(lambda) d lambda wedge dx is nonzero, contradiction. Thus an actual full-rank two-direction map cannot have zero phase adjustment everywhere, even if both incident boundaries are individually horizontal. This is differential integrability, independent of a field's equation of motion.

Quantitative local form: on a fixed normalized double-null chart choose a smooth compactly supported real test chi with nonzero gradient. Stokes and Cauchy-Schwarz give
    int (eta_u²+eta_v²) du dv
       >= |int chi beta exp(lambda)(lambda_u x_v-lambda_v x_u) du dv|²
            / int (chi_u²+chi_v²) du dv.
Indeed int chi d eta=-int d chi wedge eta. For a patch where the Jacobian has fixed nonzero sign and beta!=0, choose nonnegative chi supported there to obtain positive lower bound. With the above h this bounds int (T_uu+T_vv) du dv from below, since each term contains a positive eta component. This is a coordinate-calibrated stress bound, NOT an invariant global energy, focusing budget, guaranteed Hawking flux or uniform asymptotic source cost. Shrinking Jacobian, coefficient, chart or amplitude can weaken it. The connection can transport an oriented residual; calling that residual irreversible heat requires additional outgoing dynamics (PP-01), and native calibration is open.

A further alignment obstruction even with beta=0: suppose on a nonempty open patch both characteristic derivatives are everywhere aligned with the pure affine base directions, so lambda_u=0, x_v=0, x_u lambda_v!=0, eta absent. The lambda mixed wave-map equation for h0=d lambda²+exp(2lambda)dx² gives (r_u/r)lambda_v=0, hence r_u=0 on that patch. Then the u-null Einstein constraint forces Q_uu=0, contradicting x_u!=0. Thus two everywhere pure and independently prescribed characteristic rulers do not solve even this base-only positive reacting model. At boundary they can be pure; inside the overlap actual mixing is compulsory. This is restricted to the given plane-symmetric wave-map model, not a no-go theorem for all covariant matter or arithmetic frames. It clarifies the interpretation: SUCC/FUCC can be a basis, but the dynamical observer and talisman need not stay confined to one basis direction.

The two positive target directions are orthogonal in h; the physical Einstein nulls are paired with nonzero cross inner product in g. An identification of physical tangent fields with the affine frame throughout spacetime is not supplied. The target embedding is a local model that can carry both kinds of data and react to their coupling.