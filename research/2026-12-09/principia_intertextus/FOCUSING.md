# IX-01–04. Posterior kinetic energy, Hardy focusing, and the native spherical Einstein exterior

## IX-01. Fix the native statistical source BEFORE choosing an extrusion

Use the literal positive four-pole density of #786, for integer j>=0, r=j+2:
    w_j(X)=Q4(X)(1-exp(-8X))^j,
    Q4(X)=4-2 exp(-3X)-exp(-4X)-exp(-5X),
    Z_j(a)=integral_0^infty exp(-aX) w_j(X) dX, a>0.
    p_(a,j)(X)=exp(-aX) w_j(X)/Z_j(a).
Its rate Fisher coefficient is A_j(a)=(log Z_j)''=Var(X)>0. This coefficient uses the actual finite posterior, not the metric's Einstein tensor.

Use 1-exp(-tX)=X integral_0^t exp(-sX) ds. Consequently
    w_j(X)=X^(r-1) integral exp(-sX) dnu_j(s),
where nu_j is the convolution of the positive measure with density 2*1_[0,3]+1_[0,4]+1_[0,5] and j copies of Lebesgue measure on [0,8]. Its support lies in [0,C_j], C_j=8j+5, and its total mass is positive. Tonelli gives
    Z_j(a)=Gamma(r) integral (a+s)^(-r) dnu_j(s).
The posterior is a positive mixture of Gamma(shape r, rate a+s) laws with mixing weights proportional to (a+s)^(-r)dnu_j(s). The conditional variance is r/(a+s)^2. The second moment is r(r+1)/(a+s)^2. Total variance and second-moment bounds therefore give
    r/(a+C_j)^2 <= A_j(a) <= r(r+1)/a^2.
For fixed j, the conditional first and second moments of aX converge uniformly in s to r and r(r+1). Hence a^2 A_j(a)->r as a->infinity. This is a source-exact result. No uniform-in-j asymptotic is inferred. The finite probe evaluates Z, its first moment and second moment independently by exponential pole expansion and by
    integral exp(-aX)(1-exp(-8X))^j dX
       =8^j j! / product_(l=0)^j (a+8l)
with logarithmic derivatives of the product. Both use the same source and are not independent provenance.

The proposed material scalar is the posterior rate a=a(x)>0, with kinetic law K_j(a)=xi_j A_j(a), xi_j>0 a separately declared normalization. This is an operationally specified constitutive TEST, not a theorem equating the latent sample or the Gamma-limit radial coordinate with the statistical rate. The simple rate path a=y below is a chosen embedding. The need for a fixed map and a normalization is substantive.

## IX-02. A sharp universal radial Hardy test (paper proof)

Inherit the SAME Oily limiting base as CJ-01:
    c=r(r-1), h=r-1/2, D=y^2-c,
    x(y)=integral_h^y sqrt(D(s))/s ds,
    F=2(y-h).
The metric on x>0 is -F dt^2+F^-1 dx^2; regular ingoing form is -F dv^2+2 dv dx at the horizon x=0. y'=y/sqrt(D), F'=2y/sqrt(D), F''=-2cy/D^2. Consider ANY positive stationary spherical extrusion G=g_2+rho(x)^2 dOmega^2, smooth on the entire exterior with rho(0)>0 and smooth horizon extension. With affine radial null vector k=partial_x in ingoing coordinates, Ric(k,k)=-2rho''/rho. For a solution of ordinary Einstein equations with kappa>0, let Q(x)=kappa T_xx/2. Then rho''+Q rho=0. If the actual stress contains the additive Fisher kinetic term above and all other contributions have nonnegative radial-null contraction, Q>=kappa xi_j A_j(a)(a')^2/2>=0. This does not assume decoupled matter equations, only the stated directional lower bound; arbitrary cross-kinetic interference need not obey it.

For every real smooth compactly supported eta in (0,infty), writing u=rho'/rho and integrating the cross term,
    integral [eta'^2-Q eta^2] dx = integral (eta'-u eta)^2 dx >=0.
This ground-state identity is an exact necessary Einstein–matter inequality, independent of the angular flux and Lambda. It gives an integrated calibration bound kappa <=2 integral eta'^2 / integral T_xx eta^2 for every test with positive denominator. It is not by itself sufficient for the full tensor equations. For eta supported on [X,X exp(L)], take eta=sqrt(x) sin(pi log(x/X)/L) on that interval, zero outside. It is admissible by H1 approximation. Substitution z=log(x/X) gives the sharp quotient
    integral eta'^2 / integral eta^2/x^2 = 1/4+pi^2/L^2.
Thus Q>= (1/4+delta)/x^2 eventually, with delta>0, is impossible: choose X in the tail and L>pi/sqrt(delta). No positive complete radial warp can support that flux. This is a finite interval falsifier of a proposed asymptotic source bound, not a numerical claim of observing a singularity.

Suppose a(x)->infinity and x a'(x)/a(x)->p>0. IX-01 implies
    lim x^2 [kappa xi_j A_j(a)(a')^2/2]=kappa xi_j r p^2/2.
Consequently a NEC-additive stationary spherical completion must satisfy
    kappa xi_j r p^2 <= 1/2.
For a=y we have y=x+O(1), x y'/y->1. In particular if the naive unnormalized Fisher coefficient xi_j=xi>0 is used at every grade with a single fixed kappa>0, no such family of complete stationary exteriors exists at all arbitrarily large r. The threshold is sharp as a general Hardy obstruction: a positive rho=(x+x0)^alpha solves Q=alpha(1-alpha)/(x+x0)^2, including the critical alpha=1/2. This does not prove the threshold suffices for every source function or angular law. Other rate paths, normalization, extra negative radial-null contributions, nonstationary/nonspherical geometry are outside the no-go. It is not a contradiction of GR or of the full SUCC hypothesis.

The new finite probe uses the lower coordinate estimate x>=y-h-c/h (integrate 1-sqrt(1-c/y^2)<=c/y^2) and the exact finite-posterior variance to witness x^2 Q>1/4 for kappa xi_j=1 at six tested grades. The universal obstruction follows from the preceding proof, not these isolated points.

## IX-03. Construct the geometry from a source-fixed subcritical kinetic law

Keep a=y, let K_j(y)=xi_j A_j(y) independent of rho and curvature, and set
    q(x)=kappa K_j(y(x)) y'(x)^2/2.
Magnetic angular flux and a potential have zero radial-null contraction. We seek rho''+q rho=0 on x>=0, not a K inferred from a prescribed rho. Since x<=y-h and D>=1/4+2h x+x^2 >= (1+x)^2/4, IX-01 yields
    0<=q(x)<=2 kappa xi_j r(r+1)/(1+x)^2.
Choose alpha in (0,1/2) and prescribe independent normalization xi_j satisfying
    2 kappa xi_j r(r+1)<=alpha(1-alpha)=:gamma.
Example across all grades: xi_j=1/[32r(r+1)], alpha=1/8, and 0<kappa<=7/4 in the declared units. This chooses a normalized statistical kinetic term; neither alpha nor this scale is inferred uniquely. The inequalities hold uniformly on the exterior, not just asymptotically.

**Existence, selection and paid finite approximation.** For L>0 solve the Riccati equation backwards,
    u_L'=-q-u_L^2, u_L(L)=alpha/(1+L).
In backwards time, the zero function is a subsolution and b(x)=alpha/(1+x) is a supersolution (since q+b^2<=gamma/(1+x)^2+b^2=alpha/(1+x)^2). Scalar comparison and boundedness yield a solution on [0,L] with 0<=u_L<=b. If L2>L1 then u_L2(L1)<=u_L1(L1) and backwards comparison gives u_L2<=u_L1 on [0,L1]. The monotone limit u exists on every compact interval, solves u'=-q-u^2 (bounded derivatives, equicontinuity and integral equation), and has the same bounds. Set
    v(x)=exp(integral_0^x u(s) ds), rho=epsilon v, epsilon>0.
Then v(0)=1, v''+q v=0, 1<=v(x)<=(1+x)^alpha, v'>=0 and v''<=0. The solution extends smoothly through the horizon locally because q is smooth there and v(0)>0. The slow-growth boundary is a specified independent selection principle.

Uniqueness in the class of positive normalized solutions v=O((1+x)^alpha): any such global solution is concave and nondecreasing. For two distinct solutions, their nonzero constant Wronskian, after swapping them if necessary, gives v2=v1(1+W integral_0^x v1^-2 ds), W>0. Since v1 is nondecreasing, v2>=W x/v1(x), contradicting alpha<1/2. Thus the normalized slow warp is unique in this class. Scale epsilon remains free.

The terminal approximation has an explicit certificate. The difference w=u_L-u obeys w'=-(u_L+u)w, 0<=w(L)<=alpha/(1+L). Integrating with the bounds gives
    0<=u_L(x)-u(x)<=alpha(1+L)^(2alpha-1)/(1+x)^(2alpha), 0<=x<=L.
For each fixed X<=L, the normalized radius v_L=exp(integral u_L) has
    0<=log(v_L(X)/v(X))<=alpha(1+L)^(2alpha-1)
         *[(1+X)^(1-2alpha)-1]/(1-2alpha).
This pays finite-terminal truncation error. Numerically solving the finite ODE would still need a validated integrator; none is asserted here. No fitted radius or guessed positive warp is used in the radial equation.

## IX-04. Full field closure with independently fixed radial kinetic term

Define the new four-dimensional metric G=g_2+rho^2 dOmega^2 using the solved warp. For u=rho'/rho, q=-rho''/rho, the orthonormal Ricci components outside the horizon are
    Rt=F''/2+F'u,
    Rx=-F''/2-F'u+2Fq,
    Rs=1/rho^2+Fq-F'u-Fu^2
(one Rs for each angular direction). In particular Rt+Rx=2Fq. These formulas, all Einstein components and the covariant stress divergence were independently symbolically contracted for arbitrary smooth F,rho.

Use the independently fixed K_j(y) and the scalar phi=y as above. Complete the matter action by a magnetic two-form Fm=q_m sin(theta) dtheta wedge dvarphi, q_m!=0, with smooth scalar functions
    e=(Rt+Rs)/(2kappa), V=(Rs-Rt-2Lambda)/(2kappa),
    Z=2 e rho^4/q_m^2.
These are functions of phi by invertibility of y(x). The LAST TWO functions Z,V are explicitly inverse-designed and then frozen in the action:
    S_m=integral epsilon_G[-K_j(phi)(grad phi)^2/2-V(phi)-Z(phi) Fm_ab Fm^ab/4].
No redefinition of the radial K as curvature is allowed. For Lambda<=0, e and V can be made positive uniformly by choosing a sufficiently small independent epsilon. Here is an explicit sufficient choice. Since F'<=4h, F<=4h x, y<=h+2hx<=2h(1+x), D>=(1+x)^2/4,
    |F''|<=64 c h/(1+x)^3,
    |Rt|<=(32ch+4h alpha)/(1+x),
    |Rs-1/rho^2|<=4h(gamma+alpha+alpha^2)/(1+x)=8h alpha/(1+x).
Hence Rs+-Rt >= [epsilon^-2-32ch-12h alpha]/(1+x), where rho<=epsilon(1+x)^alpha and 2alpha<1. Choose epsilon^-2>32ch+12h alpha. Then Z,V>0 on the exterior, with smooth positive horizon extension to a neighborhood. This is a sufficient radius-scale choice, not a claim of optimality or unique area calibration.

Trace reversal of the local stress gives Rt=-Lambda+kappa(e-V), Rx=Lambda+kappa(K_j F y'^2+V-e), Rs=Lambda+kappa(V+e); these are exact by the definitions and the source-fixed focusing ODE. All off-diagonal equations vanish. Maxwell is satisfied because dFm=0 and d(Z * Fm)=0 (a base two-form with base-dependent coefficients); the scalar Euler equation follows from Bianchi, Maxwell and dphi!=0 via the Ward identity, and hence every field equation holds. Positive K_j,V,Z imply DEC by the standard scalar and Maxwell stress inequalities as CJ-02. This is a full 3+1-dimensional Einstein solution on the regular exterior with the original fixed-grade limiting base, not merely null matching. It is not a global grade-active/discrete transition theorem or a native closed O/T/R dynamics.

The dual three-form system IN-01 extends with a=1/(2kappa), lambda=Lambda/kappa (these are gravitational calibration variables, distinct from the posterior rate), and in the ingoing chart A=v_clock rho^2 dx wedge omega_2, B=-v_clock R4 rho^2 dx wedge omega_2. Then dA=epsilon_G, dB=-R4 epsilon_G. With R4=-Rt+Rx+2Rs the trace flux law is d(B+4Lambda A)=kappa T epsilon_G. The curvature and kinetic inputs can now be compared without defining K by Ric: if rho, affine x and the normalized Fisher readout are independently observed, the radial calibration is
    kappa=-2rho''/[rho K_j(y) y'^2].
The integral Hardy test is an independent necessary inequality on such observations. However in our constructed solution rho was solved using the chosen kappa, so its recovery is a consistency calculation, not a numerical determination of Newton's constant. CJ-05's scaling degeneracy remains (scale all material coefficients, compensate kappa). Independently measured angular stresses and free curvature/volume data are still required. The design retains the base geometry and real posterior kinetic law; it does not make the posterior's source forcing or seed into a physical stress uniquely.

Status: IX-01 exact classical variance/mixture deductions; IX-02 sharp scoped necessary bound and IX-03 constructive existence/uniqueness/finite-boundary estimate are DISCLOSED by paper proofs. IX-04 full field closure with a partly independent constitutive law is DISCLOSED on the declared family. The rate map, absolute kinetic normalization, inverse-designed angular sector and grade-to-grade coupling remain UNVERIFIED as native laws. No actual physical flux calibration or pi-normality claim.
