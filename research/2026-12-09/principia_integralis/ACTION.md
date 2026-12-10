# IN-01–03: dual integral calibration and covariant O/T/R stress

Conventions: four-dimensional oriented connected Lorentzian patch, signature (-+++), volume form epsilon_g, Ricci defined by R_bd=partial_a Gamma^a_db-partial_d Gamma^a_ab+Gamma^a_ae Gamma^e_db-Gamma^a_de Gamma^e_ab. Smooth fields and compactly supported variations; retain boundary terms when varying boundary data. Symbols a and lambda below are not the affine null parameter or surface gravity. Work locally where top forms have primitives; global use requires compatible topology and boundary fluxes.

## IN-01. A single action for the integration constants (classical structure, paper derivation)

Take two scalars a>0, lambda, two independent three-forms A,B, and a covariant material action S_m[g,Phi], independent of a,lambda,A,B. Declare

    I = integral [(a R - lambda) epsilon_g + lambda dA + a dB] + S_m.

This is the linear two-four-form specialization of a known class of covariant actions, with Henneaux–Teitelboim's cosmological variable and the second curvature form familiar from local sequestering. Classical sources: Henneaux–Teitelboim 1989, https://doi.org/10.1016/0370-2693(89)91251-3 ; Kaloper, Padilla, Stefanyszyn, Zahariade 2016, https://doi.org/10.1103/PhysRevLett.116.051302 . We use their mathematical structure, not their quantum radiative-stability claims. Fix units independently if comparing physical measurements.

Independent variations give

    delta_A: d lambda=0,
    delta_B: da=0,
    delta_lambda: dA=epsilon_g,
    delta_a: dB=-R epsilon_g.

Indeed integral lambda d(delta A)=integral_boundary lambda delta A - integral d lambda wedge delta A; same for B. The scalar/metric variations are independent. For metric inverse variations, delta epsilon_g=-g_mn delta g^mn epsilon_g/2, and integration by parts in a delta R gives a G_mn+(g_mn Box-nabla_m nabla_n)a. Therefore, using T_mn=-2 (delta S_m/delta g^mn)/epsilon_g, the metric equation before imposing da=0 is

    2a G_mn+2(g_mn Box-nabla_m nabla_n)a+lambda g_mn = T_mn.

On shell a,lambda are constants; set kappa=1/(2a), Lambda=kappa lambda. Then EXACTLY

    G_mn+Lambda g_mn=kappa T_mn.

This is ordinary Einstein GR on the declared patch. It is not an inference of EH's action density from a cycle count: we supplied aR epsilon_g in the action and derived its equations and integrated calibration. Conversely any Einstein solution with constant kappa>0, Lambda and this matter law extends locally by taking the above a,lambda and solving the two top-form equations (Poincare lemma). Gauge A->A+dalpha, B->B+dbeta preserves all bulk equations. A closed compact oriented spacetime without boundary cannot have a globally defined smooth A with dA=epsilon_g: integral epsilon_g is positive while Stokes gives zero. Global extensions use a boundary, suitable noncompact patch or separately specified patchwise higher-form data; no claim for all topologies.

There is an exact three-to-four-dimensional form interpretation. In a tetrad chart e^a with Levi-Civita spin curvature Omega^ab, epsilon_g=(1/4!) epsilon_abcd e^a wedge e^b wedge e^c wedge e^d and R epsilon_g=(1/2)epsilon_abcd e^a wedge e^b wedge Omega^cd in compatible conventions. This is a four-form action pairing a curvature two-form (infinitesimal holonomy of a comparison loop) with a complementary oriented area. It is not an identification of four edges with four dimensions. A three-form integrated over the three-dimensional boundary of a four-cell is related by Stokes to the interior four-form. This is a genuine degree-3 to degree-4 closure. The extra three-form variables are part of the geometric calibration, not a fourth material sector.

The boundary presymplectic potential from these terms is lambda delta A + a delta B. On a slice Sigma the pairings are lambda with Q_A=integral_Sigma A, and a with Q_B=integral_Sigma B, modulo gauge and boundary flux. For fixed side flux, differences of Q_A between slices give the swept four-volume, differences of Q_B give the negative integrated scalar curvature. These global conjugate data are not a local propagating matter energy. They also do not prove that an arbitrary source has these particular four-volume or curvature fluxes.

## IN-02. The evaluated integral, C and calibration rank (paper proof)

Trace the bulk field equation:

    R+kappa T=4 Lambda.

Combine with dA=epsilon_g and dB=-R epsilon_g:

    d(B+4 Lambda A)=kappa T epsilon_g.

For every compact oriented four-region D with piecewise smooth boundary, define V_D=integral_D epsilon_g=integral_boundary A, F_D=integral_boundary B, Q_D=integral_D T epsilon_g. Then the exact integrated closure is

    4 Lambda V_D = kappa Q_D - F_D.

Equivalently, if V_D>0, Lambda=(kappa Q_D-F_D)/(4V_D). This is the author's evaluated integral plus constant, now with the constant multiplying the geometric volume and with the matter TRACE integrated. It is not the entire tensor equation by itself. The gravitational response tensor still requires the trace-free dynamics or the metric variation. A scalar kappa is not itself a generic nonlocal integral operator; the four-form constraints specify its global calibration and the kernel construction in KERNEL.md supplies actual transport.

**Two-region calibration theorem.** Let D_1,D_2 have positive volumes. Suppose the fluxes, stress integrals and volumes are supplied independently of the two unknown constants, and the declared constitutive law is fixed. Put t_i=Q_i/V_i, b_i=F_i/V_i. The two equations are b_i=kappa t_i-4 Lambda. If t_1!=t_2, there is exactly one pair:

    kappa=(b_1-b_2)/(t_1-t_2),
    Lambda=(kappa t_1-b_1)/4.

It is admissible in this model only if kappa>0. Every further region must lie on the same affine line; two regions alone do not prove the full field equation. If t_1=t_2, unequal b_i refute consistency; equal b_i leave a one-parameter ambiguity. In particular pure null radiation has T=0 and trace-flux calibration cannot determine kappa, even if null stress is nonzero. A separate calibrated directional test can fix kappa: for any independently measured nonzero T_kk, ratio Ric_kk/T_kk must be the same for all available null probes; nine-direction closure is in IN-06. This is a rank theorem and a possible source-map test, not an empirical determination of Newton's constant.

A constant matter shift S_m -> S_m - rho integral epsilon_g gives T_mn->T_mn-rho g_mn. Simultaneously lambda->lambda-rho gives Lambda->Lambda-kappa rho and changes I only by -rho integral dA, a boundary term. This preserves the equations and the above integrated flux ratio, with adjusted trace. It does NOT by itself solve radiative vacuum energy or predict Lambda: a boundary choice must still be made and quantum renormalization is outside scope.

## IN-03. Actual independent matter action and three-sector exchange (classical specialized)

Let phi^I denote three labelled scalar multiplets O,T,R; for clarity use constant symmetric positive definite H_IJ, and a scalar mediator chi belonging to a specified existing sector (e.g. R). Choose Z>0, m^2>=0, smooth U(phi) and J(phi)=J_O(phi)+J_T(phi)+J_R(phi), with local dependence, no prescribed external spacetime source. Use

    S_m = integral epsilon_g [
        -1/2 H_IJ grad phi^I . grad phi^J - U(phi)
        -Z/2 ((grad chi)^2 + m^2 chi^2) + chi J(phi)].

The equations are
    E_I = H_IJ Box phi^J - U_,I + chi J_,I = 0,
    E_chi = Z(Box-m^2)chi + J = 0.

Its independently defined Hilbert stress is
    T_mn=H_IJ partial_m phi^I partial_n phi^J+Z partial_m chi partial_n chi
         -g_mn [1/2 H_IJ grad phi^I . grad phi^J + U
                 +Z/2 ((grad chi)^2+m^2 chi^2)-chi J].

Product differentiation and symmetry of Hessians give the exact off-shell Ward identity

    nabla^m T_mn = sum_I E_I partial_n phi^I + E_chi partial_n chi.

Thus all matter and mediator equations imply conservation, consistent with Bianchi. If a prescribed talisman coordinate is artificially frozen while retaining its force, its omitted E_I partial_n phi^I is a generally nonzero residual; it must be compensated by the enforcing/reaction degrees of freedom, as in #788. Splitting interaction terms into sector energy is not unique, total stress is. A positive kinetic matrix implies the null energy inequality T_kk=H_IJ (k phi^I)(k phi^J)+Z(k chi)^2>=0 for real null k, regardless of the potential; this does not automatically imply the dominant energy condition for arbitrary U,J. The fields and H are independent inputs, not obtained by solving for T from a given curvature. For example H=I+c L_triangle, L_triangle has diagonal 2 and off-diagonal -1, c>=0. Then gradient stress includes all three signed pair differences, with positive eigenvalues 1 and 1+3c twice. This uses exactly the three material labels and a response of every metric component; the existence of three scalar proxies does not span all possible physical stress tensors (multiplets and other fields can be necessary).

**Static Green bridge.** P=Z(m^2-Box), so the causal mediator obeys P chi=J. On a static product with a unit spatial circle, m=0, Z=1/2 and mean-zero fixed source sigma on the circle, the static reduced P=-Delta/2 is exactly the SUCC H in the inverse-rotor Green functional. Solve chi=H^-1 sigma, removing constants; the eliminated static functional per unit time and spectator volume is (1/2)<sigma,H^-1 sigma>. The factor 1/2 is explicit (the previous J is twice this action). The fixed-source metric variation produces a scalar response tensor, but promoting sources to actual dynamical fields also adds their stresses and coupling terms. In the nonstationary problem choose initial data, retain chi or use the appropriate causal doubled response (IN-04); do not substitute a nonsymmetric Green operator into a single-copy quadratic action. This is a faithful mathematical connection, not a derivation of the full local source law from the original signed empirical measure.

## Status

IN-01 classical action with explicit variation, IN-02 new scoped calibration/rank application, IN-03 classical Ward specialization. DISCLOSED within declared smooth model; independent source mapping, dimension/calibration, native O/T/R matter and physical backreaction OPEN. No cosmological constant prediction.
