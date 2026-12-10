# EX-01–03. The original extruded triangle and the Einstein–Hilbert question

## EX-01. Statistical curvature of the extruded triangle (paper proof)

Use the exact source in [TIME_EXTRUDED_TRIANGLE.md](../../2026-10-30/time_extrusion/TIME_EXTRUDED_TRIANGLE.md). In the original discrete coordinates n,m,j the density is

    exp(-A x) Q(x) (1-exp(-8x))^j dx,
    A=8(n+m-j)-7,  Q(x)=4-2 exp(-3x)-exp(-4x)-exp(-5x).

Extend to A>0 and j>-2, normalize by Z(A,j), and set r=j+2>0. This is a two-dimensional exponential family, not a spacetime. Its pullback to the three extrusion coordinates is positive semidefinite with exact redundant direction (1,-1,0); it cannot itself be a nondegenerate three-dimensional Lorentz metric. The independent sufficient statistics are -x and log(1-exp(-8x)); their covariance is positive definite because no nonzero linear combination is constant on the support x>0. The Fisher metric in natural coordinates is Hess log Z.

The scaled variable y=Ax tends to Gamma(r,1) with density y^(r-1)exp(-y)/Gamma(r). The source is positive for x>0, Q(x)=15x+O(x^2), and the extrusion factor is (8x)^j(1+O_j(x)); polynomial and log moments converge by exponential dominance (locally uniformly in r>0). The limiting Fisher metric in tau=log A, r coordinates is

    ds_F^2 = r d tau^2 - 2 d tau dr + T dr^2,
    T=psi_1(r), P=psi_2(r),
    K_0(r)=(rP+T)/(4(rT-1)^2).

Here K is Gaussian curvature, not the Lorentzian scalar curvature in HO-01. To see the sign, rT=integral_0^infty exp(-u) (u/r)/(1-exp(-u/r)) du >1, and its derivative is negative because z/(1-exp(-z)) is strictly increasing for z>0. Thus K_0<0 for every r>0. Derivation via the Hessian curvature formula: let G be the Hessian at the point in natural affine coordinates, and u,v,w the third-derivative covectors with first two indices 11,12,22. Then K=(v^T G^-1 v-u^T G^-1 w)/(4 det G). Scale the first coordinate linearly by A at the evaluation point. At the Gamma limit G=[[r,-1],[-1,T]], u=(-2r,1), v=(1,0), w=(0,P). This yields the displayed expression.

Native source identifiability requires matching the clock, not merely observing curvature. Put c=59/30, d=1379/1800. Direct expansion gives

    Q(x) exp(c x)/(15x)=1+d x^2+O(x^3).

Compare the authentic model to the controlled fake with Q_fake(x)=15x and clock A+c, retaining the exact extrusion factor in both. The shift is forced by the first jet. The difference of log partitions is

    log Z_auth(A,j)-log Z_fake(A+c,j)
        = d r(r+1)/A^2+O(A^-3).

For clarity the additive constant from 15 is included in the fake. Watson expansion with finite derivatives in A and j is justified by splitting x into a fixed near-zero interval and exponentially small tail. The scaled A derivatives insert powers of y; j derivatives insert log(1-exp(-8x))=log(8/A)+log y+O(y/A). Equivalently expand the log partition after removing the common -r log A term; its coefficients and their j derivatives are locally uniform for r in compact subsets of (0,infty). The same expansion holds after the derivatives of order at most three used in curvature.

With epsilon=d/A^2 the differences of scaled Hessian and third jets relative to the clock-matched fake, to first order in epsilon, are

    delta G/epsilon=[[6r(r+1),-2(2r+1)],[-2(2r+1),2]]
    delta u/epsilon=(-24r(r+1),6(2r+1))
    delta v/epsilon=(6(2r+1),-4)
    delta w/epsilon=(-4,0).

The common O(A^-1) terms affect the difference only at order A^-3. Applying the same Hessian curvature formula proves

    K_auth(A,j)-K_fake(A+c,j)=d K_1(r)/A^2+O(A^-3),
    K_1(r) = [PT r^3+2PT r^2-P r^2-4P r
              +2T^2 r^2-3Tr-2T+1]/[2(Tr-1)^3].

At r=2 this is strictly negative: decreasing-integral tail bounds after 64 terms give 0.644<T<0.646 and -0.405<P<-0.403. The numerator at r=2 is P(16T-12)+8T^2-8T+1, with upper bound -2228/15625. This is an analytic native-source discriminator at the declared matching of the same extrusion rank and first-jet clock; not a classification up to all possible nonlinear reparametrizations. Independent symbolic differentiation and direct quadrature receipts are included.

Why this matters: the original triangle was not a disposable metaphor. Its normalized measure supplies a curved statistical base with a measurable source jet. However the Fisher curvature is seed-blind; it cannot by itself distinguish the same-forcing lock in HO-12, much less select the signed normality estimate.

## EX-02. Einstein–Hilbert reduction of the regular Oily chart (paper proof)

Use HO-01/04 in the pinned parent. The coordinate x(y)=integral_(y_H)^y sqrt(1-r(r-1)/s^2) ds yields the regular two-dimensional chart

    ds_2^2=-F(x)dV^2+2 dV dx,
    F(x)=2(y(x)-y_H), F'=2/sqrt(Delta), R_2=-F''.

Here r>=2, Delta=1-r(r-1)/y^2, x=0 at the horizon, and the exterior x>0 is unbounded. F'(x)->2 and F''(x)<0 with F''->0. Now introduce an explicitly NEW positive areal-radius function rho(x) and a round unit sphere:

    ds_4^2=ds_2^2+rho(x)^2 dOmega_2^2.

This is a declared lift, not an identification of the triangle with physical spacetime. The standard warped-product Ricci identities, also checked by direct symbolic four-dimensional Christoffels in the replay, give

    R_4=R_2+2/rho^2-4 Box rho/rho-2(grad rho)^2/rho^2,
    Ric_xx=-2 rho''/rho,
    Ric_theta_theta=1-rho (F rho')'-F (rho')^2.

The Einstein–Hilbert action with cosmological constant, after integrating over the unit sphere and dropping the explicit divergence only for compactly supported variations or with boundary term supplied, is exactly

    S_4 = (1/(4G)) integral sqrt(-g_2)
          [rho^2 R_2+2(grad rho)^2+2-2 Lambda rho^2] d^2x.

In terms of Phi=rho^2 the kinetic term is (grad Phi)^2/(2 Phi). This is the precise reduced Einstein–Hilbert action for this extrusion; no need to hand-insert a curvature term. The earlier HO-04 inverse-designed action Phi R+V(Phi) is a DIFFERENT two-dimensional model. Equality of those actions would require a separate field redefinition and matching of potentials and boundary terms. The Einstein tensor in two dimensions alone is identically zero.

## EX-03. Global exterior stationary spherical vacuum obstruction (paper proof)

Suppose the lift in EX-02 is smooth with rho>0 on all x>0 and satisfies Ric_4=Lambda g_4 for one constant Lambda. The xx equation gives rho''=0, so rho=ax+c. If a=0 then angular Ricci fixes Lambda=1/rho^2 while the base equation would require -F''/2 to be that constant, impossible. Otherwise positivity on the unbounded exterior forces a>0. The angular Einstein equation integrates to

    F(x)=1/a^2-Lambda rho(x)^2/(3 a^2)+C/rho(x).

But F(x)=2x+O(1) at infinity, incompatible with any expression on the right, whether Lambda vanishes or not. Therefore this specific full-exterior stationary spherical vacuum Einstein lift does not exist.

For the affine positive-radius class, the null contraction in a tangential direction outside the horizon, using the normalized stationary timelike vector and normalized angular vector, is

    Ric(k,k)=F''/2+1/rho^2-F rho''/rho-F(rho'/rho)^2.

For a>0 it is eventually negative (F~2x and F''<0), hence the stress tensor required by the Einstein equations violates the null energy condition there. This does not rule out general nonaffine matter lifts, nonstationary lifts, other fibers, or a different geometry; it forbids treating the simplest vacuum/affine extrusion as a physically sourced GR solution.

Separation of notions: HO-01's regular Killing horizon and singular signature seam are different; a prime-place conductor threshold in EX-04 below is yet another notion. Neither zero nor a rational integer is a distinct place of Q; finite primes and the Archimedean place are completions. No deduction of physical entropy, Hawking temperature, or mass from conductor entropy. The mathematical action and curvature are disclosed within their own definitions; the arithmetic-source stress-energy identification is OPEN.

Classical background: T. Regge, General relativity without coordinates, Nuovo Cimento 19 (1961), 558–571, DOI 10.1007/BF02733251; Grumiller, Kummer and Vassilevich, Dilaton Gravity in Two Dimensions, https://arxiv.org/abs/hep-th/0204253. The Fisher-quotient and source-jet calculation above use the original triangle directly, not a Regge discretization. A true Regge discretization would require an edge metric, hinge deficits, and a convergence theorem, which we do not assert.
