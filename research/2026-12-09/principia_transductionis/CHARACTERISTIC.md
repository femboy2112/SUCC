# TR-08–10. Construct a dynamical Einstein response on the native geometry

This is the constructive repair of TR-07. Use the ACTUAL fixed positive scalar kinetic coefficient, potential, magnetic coupling and flux of CJ-02 (#829) or IX-04 (#830), with their chosen kappa>0 and Lambda. Their original rate/normalization choices and inverse-designed angular coefficients remain explicit assumptions. Do not modify these functions to fit the new radiation. Locally canonically reparametrize the scalar via d psi/d phi=sqrt(K(phi)); write the fixed potential U(psi), magnetic coupling Z(psi)>0 and magnetic charge q_m. Add just the independent covariant null-dust action of TR-06 to the same bulk Einstein-Hilbert/dual-three-form action IN-01. The added field is attributed to the emitted/remaining carrier sector; the emitter apparatus is outside the local propagation patch. No complete emitter junction or quantum stress renormalization is assumed.

## TR-08. Nonperturbative outgoing constraint comparison

Take a smooth outgoing radial null segment of the original untrapped exterior. Use double-null coordinates with
    ds^2=-2 exp(2 sigma) du dv+r^2 dOmega^2,
where u=0 is the outgoing initial ray, and the calibrated v parameter on it is affine, so sigma(0,v)=0 (the base scale is a choice). Let [a,b] be a compact interval there away from r=0. Retain original scalar data psi_0(v) on this initial ray, and write r_0(v)>0 for its original radius. The original null equation is
    r_0''+q(v) r_0=0, q(v)=kappa psi_0'(v)^2/2.
Choose any prescribed smooth nonnegative radiation L(v) supported in (a,b). The new dust V=v, lambda=L(v)/r^2 satisfies the dust equations throughout the double-null patch independently of r,sigma. Its stress adds L/r^2 to T_vv, not to T_uu. The outgoing constraint, with the same scalar data, is
    r''+q r=-kappa L(v)/(2 r),
    r(a)=r_0(a), r'(a)=r_0'(a).
This is a genuinely nonlinear change of the radius from a prescribed radiation input. It does not keep the original radius fixed or redefine its scalar kinetic coefficient. Standard ODE existence holds while r>0.

Put w=r/r_0. Direct product differentiation gives the exact integral equation
    (r_0^2 w')'=-kappa L/(2w),
    w(a)=1, w'(a)=0.
Consequently w'<=0, w<=1 as long as positive, and w is strictly smaller than one after a nonzero interval of radiation has arrived. Define the nonnegative, explicitly computable background integral
    I(v)=integral_a^v L(t) [integral_t^v r_0(s)^(-2) ds] dt.
Integrating twice yields
    w(v)=1-(kappa/2) integral_a^v [L(t)/w(t)] integral_t^v r_0(s)^(-2) ds dt.
Thus w<=1-kappa I/2. If kappa I(b)<1/2, a bootstrap (first putative crossing of w=1/2) gives
    1-kappa I(v) <= w(v) <= 1-kappa I(v)/2
on all [a,b]; on w>=1/2, the same integral formula yields the lower bound, which strictly excludes the first crossing. ODE continuation follows because the radius is bounded away from zero and r,r' are bounded on the compact interval. This proves a finite-amplitude, positive-radius solution of the null constraint with quantitative bounds. It is not just a first-order perturbation. Conversely if kappa I(b)/2>=1 no positive continuation over the whole interval is possible, by the upper bound. A zero radius/caustic or failure of this data patch does not by itself prove black-hole formation or a global event horizon. No universal stability conclusion.

The proof uses the independent original scalar readout along one initial ray. The scalar is NOT frozen in the ensuing bulk evolution. The other initial ray v=a can be taken from the unperturbed native solution, with matching corner data and appropriate gauge rescaling; L vanishes near a. This preserves the old incoming null constraint there. The magnetic flux is the same closed sphere two-form. The next section shows these initial constraints extend into the full coupled equations.

## TR-09. Exact reduced equations and local characteristic existence (paper proof)

Let h=-2 e^(2 sigma) du dv be the base, e_mag=Z(psi) q_m^2/(2 r^4), V=v for dust, lambda=L(v)/r^2. All fields smooth on a patch r>0, Z>0. The stress comes from the independently fixed covariant action, not from the Einstein tensor. Magnetic Maxwell holds identically because dF_m=0 and d(Z * F_m)=0 (the latter is a base two-form). The dust constraint (grad v)^2=0 and current conservation hold because partial_u(r^2 lambda)=0. The scalar equation is Box psi-U_psi-(e_mag)_psi=0, with the e derivative at fixed r.

Use trace-reversed Einstein equations. Direct Ricci contraction yields
    Ric_uu=-2(r_uu-2 sigma_u r_u)/r,
    Ric_vv=-2(r_vv-2 sigma_v r_v)/r,
    Ric_uv=-2 sigma_uv-2 r_uv/r,
    Ric_AB=[1+2 e^(-2 sigma)(r r_uv+r_u r_v)] omega_AB
(omega_AB denotes the unit sphere metric here). The two null constraints are
    r_uu-2 sigma_u r_u=-(kappa/2) r psi_u^2,
    r_vv-2 sigma_v r_v=-(kappa/2) r [psi_v^2+L(v)/r^2].
The remaining evolution equations, together with the scalar equation, are exactly
    r_uv= -r_u r_v/r + e^(2 sigma)/(2r) [r^2(Lambda+kappa(U+e_mag))-1],
    sigma_uv= -r_uv/r-kappa psi_u psi_v/2
                + e^(2 sigma)/2 [Lambda+kappa(U-e_mag)],
    psi_uv= -(r_u psi_v+r_v psi_u)/r
                - e^(2 sigma)/2 [U_psi+(e_mag)_psi].
Substitute the first right side into the second. This is a smooth semilinear mixed-derivative system in X=(r,sigma,psi), with right-hand sides f(X,X_u,X_v), locally Lipschitz on bounded sets with r bounded away from zero and smooth matter functions. No unspecified field equation or pressure is adjusted to curvature.

For completeness, local characteristic existence follows from a rectangular Volterra contraction: on a sufficiently small rectangle with intersecting smooth data X(u,a),X(0,v) agreeing at the corner, define the map
    X_new(u,v)=X(u,a)+X(0,v)-X(0,a)+integral_0^u integral_a^v f(X,X_u,X_v)(s,t) dt ds.
On a closed C^1 ball about the free sum with bounded variables and positive r, the mixed integral and its first derivatives are bounded by C times respectively the area and the side lengths. The corresponding Lipschitz bounds make the map a contraction in the C^1 norm for small sides, and preserve the ball. Its fixed point solves the mixed equations. Smooth data/coefficients give smoothness by differentiating the integral equations (or linear Volterra equations for higher derivatives) on a sufficiently small rectangle. Repeating at finitely many subintervals along a compact regular initial ray gives local neighborhoods along the ray; the claimed region is local, and no uniform global future existence is asserted. For a finite pulse segment with TR-08's positive-radius bound, the data are smooth there, so this supplies a local characteristic development, with transverse width possibly reduced. On the second ray choose the original data and gauge, paying compatible corner values.

**Constraint propagation.** Define E_mn=G_mn+Lambda g_mn-kappa T_mn. After the mixed and angular trace-reversed equations, the only possibly nonzero components are E_uu,E_vv (trace zero, so trace reversal changes nothing). All matter equations hold, hence div E=0 by Bianchi. Direct contraction in the double-null metric gives
    partial_v(r^2 E_uu)=0, partial_u(r^2 E_vv)=0.
The first residual vanishes on v=a by the original incoming constraint, and the second on u=0 by TR-08. Both vanish everywhere in the local development. Thus ALL Einstein equations and all bulk matter equations hold. A separate symbolic oracle verifies every Ricci entry, the mixed/angular equations, scalar equation, four off-shell Ward components and residual propagation. The actual null dust is locally conserved, and the original scalar and metric evolve rather than being held fixed. Positivity of the old kinetic, potential, magnetic coupling and L gives DEC within a sufficiently small domain where those positive functions stay in their defining range. As in IN-01, the dual-three-form calibration equations extend locally by top-form primitives with a=1/(2 kappa), lambda_cal=Lambda/kappa; they are not new propagating material sectors.

This proof is local classical GR with specified characteristic data. Standard classical background for spherical double-characteristic Einstein-matter systems includes Dafermos, https://annals.math.princeton.edu/2003/158-3/p03 and Madler/Gannouj/Gallo, https://arxiv.org/abs/2503.24162; the displayed reduced equations and contraction explicitly specialize to the inherited variable K/Z/U law and additional single-stream dust. We do not claim their global results for this model. No full PDE numerical evolution is needed for the local paper theorem, and none has been run. No single pure quantum state is being assigned a nonlinear classical metric by this proof.

## TR-10. The signed curvature port and its calibration

Choose smooth nonnegative pulses w_n of integral one on the affine outgoing coordinate v, with disjoint supports in the regular segment (or several separately prepared segments), and let theta_n be the authenticated finite phase of TR-01. In four comparison preparations use
    L_alpha(v)=sum_n E_n p_alpha(theta_n) w_n(v)/(4 pi),
    alpha=0,pi,pi/2,3pi/2.
E_n>0 are calibrated NULL-FLUX weights in this v coordinate. They are independent inputs from a reference emission/transport contract, not automatically equal to local photon energy. This is a deterministic classical fractional-input model of the TR-03 port means. It is NOT a theorem that mean quantum stress generates the average of outcome-dependent metrics. Alternatively for a specified binary record one can choose smooth pulses with individual weight 0 or E_n; then the same classical local existence theorem applies to that data, when the smallness condition holds. The measurement-to-classical-data map is an extra model assumption.

For each preparation use the same native scalar data and common affine clock normalization. Solve TR-08 with the corresponding L_alpha, so the radius r_alpha itself changes. The null curvature response obeys the exact paid residual identity
    D_alpha(v) = r_alpha^2 [Ric_vv - kappa psi_v^2]
               = -2 r_alpha(r_alpha,vv-2 sigma_v r_alpha,v)
                   -kappa r_alpha^2 psi_v^2
               = kappa L_alpha(v).
The original scalar contribution MUST be measured/subtracted (or supplied as the independently authenticated initial scalar readout). Potential, magnetic pressure and Lambda drop out of this null contraction. Thus the integrated curvature contrasts satisfy
    (4 pi/kappa) integral (D_0-D_pi)dv = sum_n E_n cos(theta_n),
    (4 pi/kappa) integral (D_pi/2-D_3pi/2)dv = sum_n E_n sin(theta_n).
This is an exact nonlinear classical gravitational readout of the signed phase in the declared four-reference experiment. It does not linearize away the changed radius, and it is not an arbitrary definition of T by Ric. The pulse was specified before solving the geometry; the focusing equations predict the curvature residual. At any nonzero known flux, the ratio D_alpha/L_alpha is kappa if scalar subtraction is paid with its correct normalization. If kappa unknown, equivalently measure r^2 Ric_vv and independent total null flux r^2 psi_v^2+L; their ratio fixes kappa, while trace/volume data fix Lambda as IN-02. The constructed solution uses a chosen kappa; recovery is a consistency/calibration instrument, not independent empirical calibration.

The quasi-local mass law TR-06 also yields on the dynamic patch
    m_v=4 pi r^2 [(U+e_mag) r_v
                       -exp(-2 sigma) r_u (psi_v^2+L/r^2)].
The radiation contribution is -4 pi exp(-2 sigma) r_u L, positive where r_u<0 and L>0. In the untrapped neighborhood this holds by continuity from the background. Total mass need not change only by that term: original scalar/geometry and potential/magnetic contributions change too, and the dynamical normalization factor is essential. Subtract the calibrated original contribution and divide by the geometric factor to recover L where it is nonzero. Vaidya is the special case in which mass-flux normalization has the simple m'=4 pi L form. This explicitly addresses hidden gravitational memory on the actual native exterior without pretending a frozen Vaidya deformation solves its equations.

Together TR-03 and TR-10 turn phase into a directional gravitational response while preserving the source and energy labels. The true signed Weyl cancellation remains open; a source-specific bound on these authenticated contrasts, rather than geometry alone, would be needed. Reversing phase sign keeps the alpha=0 flux but reverses the sine contrast; the labelled quadrature is essential. Equal unlabeled stress and initial geometry cannot encode the distinction by Einstein equations alone.

TR-08/09: PROVED LOCAL analytic comparison and local smooth characteristic construction under stated regularity/positivity and initial-data hypotheses. TR-10: PROVED LOCAL conditional calibrated readout and mass law. No global event-horizon theorem, actual emitting observer's spatial four-momentum dynamics, quantum stress of the infinite code, renormalized semiclassical metric, or intrinsic physical units are proved. Next gate: a LOCAL covariant emitter/receiver field interaction whose emitted null flux and reaction satisfy the same energy/current ledger, with a justified finite angular/wavepacket approximation to the spherical stream. Test phase-blind and changed-seed controls at that junction before identifying it with the full native intertwiner.
