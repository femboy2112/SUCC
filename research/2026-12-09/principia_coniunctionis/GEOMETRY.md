# CJ-01–03. Preserve the native triangle: full Einstein completions and their limits

Use signature (-+++), curvature convention from #828, and kappa=8 pi G in c=1 units if physically calibrated. No dimensionful identification is asserted. Distinguish the latent sample X of the original finite posterior from the static radial coordinate x of the fixed-rank limiting metric. All geometric and constitutive parameters below are declared model inputs, not inferred from digits.

## CJ-01. A necessary area-growth law for every stationary spherical NEC completion

Inherit the exact fixed-rank Oily Gamma-limit metric (#785 EX-02). For integer r>=2 let
    c=r(r-1), h=r-1/2, D=y^2-c, h^2-c=1/4,
    x(y)=integral_h^y sqrt(s^2-c)/s ds,
    F(x)=2(y(x)-h).
The regular two-dimensional chart is -F dv^2+2 dv dx. On the entire static exterior x>0, the metric is -F dt^2+F^-1 dx^2, with F>0, F~2x+O(1), F'=2y/sqrt(D), F''=-2cy/D^2. Derivatives in this section are with respect to x. The first asymptotic follows by integrating dx/dy=1+O(y^-2). F(0)=0 and the horizon at x=0 is regular in the ingoing chart. We do not make an event-horizon claim in an unspecified global extension.

Consider ANY smooth positive stationary radius rho(x) on this whole exterior, with finite nonzero horizon value and smooth extension there. Set G=g_2+rho^2 dOmega_2^2. The standard warped Ricci identities (also derived in #785) give
    Ric_ab^G=R_2 g_ab/2 - 2 Hess_ab rho/rho,
    Ric_angles^G=[1-rho Box rho-(grad rho)^2] dOmega_2^2,
    R_2=-F''.
For a radial null vector in the ingoing chart k=partial_x, Ric(k,k)=-2 rho''/rho. For the unit-coefficient sum of the static normalized timelike direction and a normalized angular direction in x>0, the contraction is
    N_perp=F''/2+1/rho^2-F rho''/rho-F(rho'/rho)^2
          =F''/2+1/rho^2-F (rho^2)''/(2rho^2).
These follow by contracting the displayed Ricci formulas; the sign of the orientation of the null vector does not affect the contraction. If the lift satisfies Einstein equations with positive kappa and matter satisfying NEC, then both are nonnegative. Thus
    rho''<=0, and (rho^2)'' <= 2/F + (F''/F) rho^2.
The first inequality and positivity on the unbounded interval imply rho'>=0, since any negative derivative forces a zero at finite larger x. Put A=rho^2. As F''<0 and F=2x+O(1), A''<=1/x+O(x^-2) for x large. Integrating twice from a fixed large x0 gives A(x)<=x log x+O(x); in particular limsup A(x)/(x log x)<=1 in this calibrated radial coordinate. The horizon limit of the tangential inequality is 1+F''(0)rho_H^2/2>=0, so
    rho_H^2 <= 1/(16 c h).
This extends the affine-radius NEC obstruction of #785 to a necessary asymptotic area-growth and horizon-area bound for every stationary spherical radius in this class. It is not a bound for arbitrary time-dependent or nonspherical lifts, and its numerical coefficient depends on the fixed radial normalization. In particular affine positive slope cannot work globally. Area-linear growth is a natural permitted alternative, not the unique one.

## CJ-02. A full exterior positive-matter existence theorem

Choose beta>0 with 1/beta>16 c h^2+2, kappa_*>0, q nonzero, Lambda_*<=0. Take rho^2=beta y, and retain exactly the preceding base metric, not a modified lapse. The radius is positive and nonaffine, and the geometry is regular at y=h in ingoing (v,y) coordinates since D>0. Let phi=y be a material scalar and Fmag=q sin(theta) dtheta wedge dvarphi a magnetic curvature on the sphere. Treat it as a closed two-form with patchwise gauge potentials; a global potential need not exist for nonzero flux. If a particular U(1) quantization condition is later imposed, q must obey it; no physical quantization is assumed.

Choose the following *functions of the scalar field*, defined for phi>sqrt(c) with the positive matter inequalities on the declared exterior and a small neighborhood of its horizon. Write Y=phi, d=Y^2-c:
    K(Y)=(Y^2+c)/(2 kappa_* Y^2 d),
    Z(Y)=[beta Y-beta^2 c h Y^2/d^2]/(kappa_* q^2),
    V(Y)=[1/(2 beta Y)-c h/(2d^2)-Y(Y^2-2c)/d^2-Lambda_*]/kappa_*.
The fixed matter action is
    S_m=integral epsilon_G [-K(phi)(grad phi)^2/2 - V(phi) - Z(phi) Fmag_ab Fmag^ab/4].
Its functions were inverse-designed from the given base and chosen area law. Once fixed, this is an ordinary local covariant action, with independent field variations. Do not define stress as Einstein tensor or treat this construction as a native constitutive derivation. On the exact solution the matter fields are the scalar and magnetic flux; independent readout fields may be added as in QUANTUM.md, but no identification with actual physical O/T/R agents is made.

Proof of field equations. With d=D and derivatives in x,
    y'=y/sqrt(D), y''=-cy/D^2,
    rho'/rho=1/(2sqrt(D)), rho''/rho=-(y^2+c)/(4D^2).
In a static orthonormal frame let Ric_tt^orth=R_t, Ric_xx^orth=R_x, and either angular Ricci diagonal=R_s. Direct substitution in CJ-01 yields
    R_t=y(y^2-2c)/D^2,
    R_t+R_x=F(y^2+c)/(2D^2),
    R_t+R_s=1/(beta y)-c h/D^2=:N_perp.
The magnetic energy density is e=Z q^2/(2rho^4); the radial pressure is -e and both tangential pressures +e. The trace-reversed scalar stress is K dphi tensor dphi+V G. Therefore the independent Einstein-matter equations for the three diagonal types read
    R_t=-Lambda_*+kappa_*(e-V),
    R_x=Lambda_*+kappa_*(K F(y')^2+V-e),
    R_s=Lambda_*+kappa_*(V+e).
The definitions of K,Z,V are exactly sufficient for these identities. Off-diagonal equations vanish, and the direct arbitrary-parameter SymPy calculation verifies all 16 equations. Maxwell is satisfied because dFmag=0 and d(Z * Fmag)=0: the latter is a base two-form, independent of angular coordinates. The scalar Euler equation is
    K Box phi+(K'/2)(grad phi)^2-V'-Z' Fmag^2/4=0
where primes now denote scalar derivatives. It follows from Bianchi and the Maxwell equations with dphi nonzero, or directly from the independent symbolic calculation. Its vanishing and all four stress divergence components were checked. Smooth extension through the regular horizon follows in the ingoing chart because the tensor and fields have smooth expressions there and the identities hold on the open exterior; a sufficiently small inside neighborhood also follows by the same algebra. No global interior regularity or completeness is asserted.

Positivity. For y>=h, y/D^2 decreases since its derivative is -(3y^2+c)/D^3. Consequently
    y N_perp=1/beta-c h y/D^2 >=1/beta-16 c h^2>2.
Thus K,Z>0 and N_perp>0. Also
    y R_t=1-c^2/D^2<=1,
    kappa_* y V = y N_perp/2-y R_t-Lambda_* y
                 >= (1/beta-16 c h^2)/2-1-Lambda_* y>0.
All matter functions are positive on the full exterior. Each positive-kinetic scalar with nonnegative potential and positive Maxwell coupling obeys the dominant energy condition: for every normalized timelike frame, scalar energy density is (|dot phi|_K^2+|spatial grad phi|_K^2)/2+V and the norm of its flux is bounded by the geometric mean of the two squared terms, hence by the density. Maxwell with Z>0 has its standard dominant condition. Future causal currents add. Hence the sum obeys DEC (and NEC). This is an exact stationary spherical solution beyond the prior affine no-go. The condition is sufficient, not claimed sharp for all constitutive choices; the tangential NEC threshold alone is 1/beta>=16 c h^2 for this area law. The scalar V depends on Lambda_* through a constant; varying both with the old vacuum shift leaves geometry unchanged. No asymptotic flatness or finite ADM energy claimed.

The earlier circle vacuum and neutral radial scalar no-go (#786/#788) assumed a different fiber and matter class. We do not contradict either. The new magnetic field supplies tangential anisotropy and the area law evades the spherical affine restriction. The base remains the fixed-rank Gamma limit of the original posterior, not the exact finite-clock posterior at every clock.

## CJ-03. Exact finite posterior and grade-active local existence (inverse-design theorem)

(A) On ANY regular Lorentzian patch of the actual finite fixed-grade Hessian metric from #786, use independent coordinates q=(a,X), with
    p=e^-aX Q4(X)(1-e^-8X)^j/Z_j(a),
    g_2=[[A(a),1],[1,C(X)]], A=(log Z_j)'', C=-(log[Q4(1-e^-8X)^j])''.
Here 0<AC<1, Q4=4-2e^-3X-e^-4X-e^-5X. The form is Lorentzian with one negative eigenvalue. The affine chart and choice of time orientation are additional structure, as inherited. The exact curvature is R_2=A'C'/(2(AC-1)^2). Do not confuse this with the rank-two positive Fisher parameter metric.

Pick a point q0 in the regular patch and let rho(q)=epsilon u(q) with u=1-delta sum_i(q^i-q0^i)^2, delta>0. At q0, du=0 and Hess u=-2 delta I as a coordinate bilinear form. Shrink the patch so rho>0 and Hess rho is negative definite as a covariant bilinear form (not as a Lorentzian contraction). Introduce two scalar fields phi^i=q^i and the same spherical magnetic flux q_m!=0. Define functions on the scalar coordinate target using the base chart:
    H_ij=-2 Hess_ij rho/(kappa_* rho),
    R_s=[1-rho Box rho-(grad rho)^2]/rho^2,
    e=(R_s-R_2/2)/(2 kappa_*),
    V=(R_s+R_2/2-2 Lambda_*)/(2 kappa_*),
    Z=2 e rho^4/q_m^2.
Use action -H_ij(phi) grad phi^i . grad phi^j/2 -V(phi)-Z(phi) Fmag^2/4. H is positive definite. As epsilon decreases, the term 1/rho^2 in R_s grows uniformly on a sufficiently small compact neighborhood, whereas the derivative terms divided by rho are unchanged by the scaling. Thus e,V,Z>0 for small epsilon, any fixed Lambda_*, kappa_*>0. Trace reversal of the local matter tensor gives
    Ric_ab^G=kappa_* H_ab + (Lambda_*+kappa_*(V-e))g_ab
            =-2 Hess_ab rho/rho+R_2 g_ab/2,
    Ric_ang^G=(Lambda_*+kappa_*(V+e))G_ang=R_s G_ang.
These are exactly the warped Ricci formulas. Maxwell holds as above. The off-shell identity div T=E_i dphi^i + Maxwell residual implies both scalar equations because the two differentials are independent. Hence a genuine local solution of this specified positive-matter theory, not just matching the pointwise Einstein tensor. Local DEC follows as in CJ-02. One may assign the two scalar multiplets and magnetic degrees to three sector labels, but this bookkeeping does not show that the fields are the original observer/talisman/reality.

At 16 exact native posterior centers (four integer grades and four clocks, X=log 2), the finite rational probe obtains Z derivatives from Laplace partial fractions, and density jets from the exponential polynomial. It computes a separate direct 4D Christoffel/Ricci contraction with the actual base jets and chosen warp jets, not merely substitution in the warped-product identity. The three-pole shadow has a different R_2 at all tested centers, a source sensitivity control in the fixed chart. It is not a universal classification of shadows under coordinate redefinitions or a physical source identification.

(B) The same local strategy reaches the *grade-active* three-dimensional geometry of #784 EX-05/06, without freezing r. More generally let (M3,g_3) be ANY smooth Lorentzian 3-metric, and add a spacelike circle with G=g_3+rho^2 dtheta^2. Set three independent scalar fields phi^i=q^i on a local chart. With A_ab=Hess_ab rho/rho, t_A=tr_g A, define the fixed target coupling and potential
    H_ab=(Ric_ab(g_3)-A_ab+t_A g_ab)/kappa_*,
    V=(-t_A-Lambda_*)/kappa_*.
At a point select ANY positive definite target bilinear H0 with sufficiently negative Lorentzian trace. Such H0 exists by increasing the coefficient of a timelike covector in a positive Euclidean form. Choose t0=(kappa_* tr_g H0-R_3)/2 and A0=Ric_3+t0 g_3-kappa_* H0. Its trace equals t0. Pick a positive warp with gradient zero and Hess/rho=A0 at that point, e.g. a positive constant times 1+(1/2)A0_ij(q-q0)^i(q-q0)^j locally. Then H=H0, and V>0 if t0<-Lambda_*. Continuity gives a neighborhood with positive H,V. The circle Ricci components are Ric_ab^G=Ric_ab(g_3)-A_ab, Ric_theta_theta^G/rho^2=-t_A. The three-scalar action with these H,V gives exactly Ric_ab^G=kappa_*H_ab+(Lambda_*+kappa_*V)g_ab and Ric_theta_theta^G/rho^2=Lambda_*+kappa_* V. Independent scalar gradients and Bianchi again give all scalar equations. Thus local 3+1 Einstein-sigma-model existence with DEC for the grade-active geometry, with all three scalar labels allowed to vary. This is a local construction; global positivity, native transitions between discrete grades, and identification of material sectors are open.

Native anchor check: the Gamma-limit Hessian in affine coordinates (a,r,X) at a=1,r=2,X=3/2 has matrix
    [[2,-1,1],[-1,P,-2/3],[1,-2/3,4/9]], P=psi_1(2).
Its scalar curvature R_3=6(16P^2-23P+T+8)/P^2, T=psi_2(2), as in #784. For kappa_*=1,Lambda_*=0 take H0=diag(1,1,10). Its Lorentzian trace is 95/P-184. The rational polygamma tail oracle certifies -10<R_3<0 and tr H0<-35, so V0=(R_3-tr H0)/2>25/2. The direct 4D Christoffel calculation with the chosen radius jet and symbolic actual P,T,U=psi_3(2) verifies all 16 Einstein components, independently of the Hessian curvature contraction. This is exact at that native anchor and the preceding continuity proof extends to some neighborhood. It is not a global grade-active solution.

## Relation to original corner action

The spherical Einstein–Hilbert reduction of #785 has bulk density rho^2 R_2+2|grad rho|^2+2-2 Lambda rho^2 after paying the divergence -4 div(rho grad rho); use compactly supported variations or the corresponding boundary term. The original exact finite density sqrt(-g_2) R_2=-2 partial_a partial_X alpha is the corner identity of #786. Weighting by rho^2 and integrating by parts leaves a bulk mixed derivative of rho^2, as well as boundary terms. Thus the constructed nonconstant radius supplies a genuine area degree of freedom in the inherited curvature action. The two-form curvature and three-form volume/curvature fluxes of #828 survive in the four-dimensional lifts. The design does not select the unique warp, scalar target metric or coupling; the original posterior and its redundant label direction do not determine them.
