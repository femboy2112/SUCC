# EX-05–08 — the grade-active triangle and its Lorentzian ambient metric

Inherit original ET-1..3 and Gamma-rank formula ET-5; #780 CA-09/10 and #783 HO-01–04. Do not confuse the grade extension below with the independent warped fiber construction EX-03. One restores the forgotten history volume as an auxiliary direction; the other allows the posterior's own grade to vary. Both are declared geometric instruments.

## EX-05. Actual triangle family, continuous grade, and a limiting Hessian metric

For a>0 and real r>1 define the interpolated normalized one-word density
    p_(a,r)(x)=e^(-ax) Q(x) g(x)^(r-2)/C_(r-2)(a), x>0,
where g=1-e^(-8x) and C is the positive integral. Integer r=j+2 is precisely the original triangle posterior. Values r between integers are a declared analytic interpolation, not extra discrete observation histories. The old coordinates (n,m,j) alone have a redundant direction; their posterior Hessian with that redundancy kept would be degenerate. Instead use the independent affine parameters (a,r,x), retaining the latent endpoint x. Define the Hessian tensor in this declared chart from S=-log p. It is not the positive Fisher tensor and arbitrary coordinate changes are applied as tensor transports, not by recomputing the Hessian of a transformed density.

The parameter block is Cov((x,-log g(x))) with signs consistent with S. It is positive definite since x and log g(x) are not affinely related on the full support. Its mixed endpoint terms are g_ax=1 and g_rx=-g'/g. The endpoint term g_xx=-(log Q)''-(r-2)(log g)''. On the scale y=a x and tau=log a, the normalized limiting density is Gamma(r,1); on the original x coordinate the model is Gamma(r,rate a). The asymptotic statement includes the metric components: write the density in y as Gamma(r,1) times the normalized correction Q(y/a)/(15 y/a) [g(y/a)/(8 y/a)]^(r-2). On compact r subsets of (1,infinity) it converges to 1 and is dominated by an integrable polynomial times an exponential after including fixed log(y) factors. For example g(z)/(8z) lies between a positive constant/(1+z) and 1; Q(z)/(15z)<=1. For the parameter moments in the Hessian use a x=Y and log g(x)+log(a/8)=log Y+log(g(x)/(8x)); their first and second moments converge uniformly on compact ranks by dominated convergence, including the endpoint logarithm. Gamma covariance identities E Y=r, Var(Y)=r, Cov(Y,log Y)=1, Var(log Y)=psi_1(r) follow by differentiation of Gamma integrals. Endpoint mixed/second derivatives converge uniformly on compact y>0. Thus native metrics in (tau,y,r) converge componentwise uniformly on compact (y,r) as a grows. In particular signature and nondegeneracy transfer locally on such compacts where the limiting determinant stays away from zero. No global finite-clock nondegeneracy claimed.

For the limiting Gamma family
    S=a x-(r-1) log x+log Gamma(r)-r log a,
the Hessian in (a,r,x) is
    [[r/a^2,-1/a,1],[-1/a,P,-1/x],[1,-1/x,(r-1)/x^2]],
where P=psi_1(r). Transform to (tau,y,r) by a=e^tau, x=y/a:
    ds^2=(2r-1-2y)d tau^2 +2(1-(r-1)/y)d tau dy
          +(r-1)/y^2 dy^2 -2 dy dr/y +P dr^2.         (EX-METRIC)
At fixed rank this is EXACTLY the HO-01 limiting metric. The transverse dy dr term, not an arbitrary extra coordinate, comes from the grade variation in the actual Gamma-rank family. Gamma rank r=j+2 is the source-native connection to the old triangle. EX-02 establishes the exact resolvent linking the original triangle and later Oily model.

## EX-06. Ambient regularity theorem

For r>1, trigamma series and integral comparison give 1/r<P<1/(r-1). In the declared (tau,y,r) coordinates,
    y^2 det g = P[r(r-1)-y^2]-(2r-1-2y)
              = -P(y-1/P)^2+(rP-1)((r-1)P-1)/P <0.
The parameter principal block in the affine chart is positive definite because rP>1. Hence g has exactly one negative and two positive eigenvalues everywhere on r>1,y>0. It is smooth and nondegenerate in that open domain. In particular the previous fixed-rank seam y_s=sqrt(r(r-1)) is not an intrinsic singularity of this 3D metric. The rank-fixed slice changes signature there, which does not imply ambient curvature blowup. All curvature components of the full metric are smooth near each interior point because its inverse is smooth. This is an observer/embedding effect within a declared model, not proof that physical singularities are coordinate artifacts.

A useful time orientation exists: the affine parameter block is positive definite, and g^{xx}<0 by its positive principal minor and negative determinant. Thus x is a time function up to sign; choose future x decreasing. At fixed rank outside the horizon K=partial_tau has dx/dtau=-x<0, agreeing with the prior future orientation. Unlike the restricted metric, tau need not be a time function in the full geometry.

## EX-07. The fixed-rank Killing horizon becomes a timelike static-limit surface

K=partial_tau remains Killing in EX-METRIC and becomes null on y_H(r)=r-1/2. But the normal covector to this ambient surface is n=dy-dr, while K_flat at that surface is B_H dy, B_H=1/(2y_H). The two are not proportional. Direct matrix inversion gives
    det g|_H = -P/(2r-1)^2,
    g^-1(n,n)|_H = 1/P >0.
The surface is timelike, NOT a Killing horizon of the full metric. A causal crossing is explicit at an interior r>2: choose tangent with d tau=1, dy=-epsilon, dr=-2epsilon. Its squared norm at y_H is -2B_H epsilon+O(epsilon^2)<0, dx<0 and d(y-r+1/2)=epsilon>0. By smoothness a future timelike curve crosses from inside to outside locally. This proves a local bypass in the continuous grade model; it does not define an allowed discrete grade transition or prove a global event-horizon classification. The old fixed-rank HO-02 theorem remains true when curves are restricted to that slice.

A curvature check illustrates why the enlarged model is not simply flat. Use the same Riemann convention as CA-10. At rank r=2, y=3/2, let P=psi_1(2)=zeta(2)-1 and T=psi_2(2)=-2(zeta(3)-1). Direct Ricci contraction, independently checked by the Hessian cubic tensor identity, gives
    Scal_3=6(16P^2-23P+T+8)/P^2.
It is strictly negative (about -8.40349). To certify the sign, use integral-test rational bounds for the two convergent tails after k=128: P_lower=sum_(k=2)^128 k^-2+1/129, P_upper=same+1/128, T_upper=-2(sum_(k=2)^128 k^-3+1/(2*129^2)); 16P_upper^2-23P_lower+T_upper+8<0 exactly. Contrast with the fixed-rank scalar +96 at that same point in HO-01. No contradiction: intrinsic scalar curvature of a slice need not equal the ambient scalar. The full model has a genuine nonzero Einstein–Hilbert density, while no field equations selecting it have been supplied.

## EX-08. What this means for the source-selected proof

The old triangle has two typed layers: a positive posterior/extrusion model and the signed deterministic original BBP source. The same-forcing completed lock keeps all positive posterior metrics, counts and resolvent identities unchanged. This is a decisive counterexample to deriving normality from either the warp action or ambient regularity alone.

A source-derived gravitational/matter analogue must couple to the signed integer seam (ET-13), not just the one-word mass or Gamma rank. The actual coupling target from parent #783 is HO-BIRTHFREE: persistent selected Weyl bias would force a positive per-digit conditional mutual information rate between the authenticated extracted primary bank and grouped complementary winding, even on windows without new odd conductor births. This is an inverse constraint, not an upper bound. The new mathematical question is whether actual grade/history refinements induce a lawful observation or interaction map that bounds that information rate while paying its transcript and carry costs. A continuous grade-crossing geometry does not itself supply such a discrete map. Test proposed maps against same-forcing/denominator locks and the inherited exact retarded path action. No new selected upper estimate, physical stress-energy derivation, RH or pi-normality claim.
