# HO-01–04. Oily–Macaroni causal horizons and a two-dimensional gravity completion

Pinned parent #780 CA-09/10 (fdc7f652c4d60dbba12591d37e44595e3620fa6d), #778 RV-09 (5f02a4eb69fbef51e788fdaea178c21b1dc80593), #766 Oily source packet (d32a9c22f8e81d7ada284b404fa03ee9060b0cf0). This is a declared mathematical information geometry, not a metric on the adeles or a physical spacetime. In particular zero is a source boundary, not a separate place of Q. The native density and metric are seed-blind; a same-forcing lock shares all of them.

## HO-01. Separate regular horizon and curvature singularity

Fix a finite list of positive lags a_i, r=m+2>=2, D=(7+8 sum_i a_i)/2. The native normalized-action Hessian metric of CA-09 has limiting form in tau=log N, y=Nv:
    ds^2 = -F(y) d tau^2 + 2 B(y) d tau dy + C(y) dy^2,
    F=2(y-y_H), y_H=r-1/2, B=1-(r-1)/y, C=(r-1)/y^2,
    Delta=B^2+FC=1-r(r-1)/y^2.
On the domain tau in R, y>y_s=sqrt(r(r-1)), this is a smooth Lorentzian metric of signature (-,+). At y_s the metric degenerates and its scalar curvature diverges, as in CA-10. Crucially y_H^2-y_s^2=1/4. At y_H the metric remains nondegenerate (Delta=1/(4 y_H^2)>0), while the induced metric on y=constant is zero. The stationary Killing field K=partial_tau is nonzero, null and normal there: its metric dual at the horizon is B_H dy, B_H=1/(2y_H)>0. This is a genuine Killing horizon in the declared geometry.

Use the Riemann sign of CA-10. Its curvature at the horizon is finite:
    Scal(y)=2r(r-1)y/[y^2-r(r-1)]^2;
    Scal(y_H)=16r(r-1)(2r-1).
Killing's identity nabla_K K=-(1/2) grad(g(K,K)) gives nabla_K K= kappa K at the horizon with
    kappa=1/B_H=2r-1.
The normalization is the native logarithmic clock; changing K's scale changes kappa. No physical temperature inferred.

## HO-02. Causal rather than merely algebraic horizon

Because g^{tau tau}=-C/Delta<0, tau is a time function. Choose future direction d tau>0. Every future causal curve obeys
    v_- <= dy/dtau <= v_+,
    v_±=(-B ± sqrt Delta)/C,
    v_+=F/(B+sqrt Delta).
For y_s<y<y_H both slopes are negative; at y_H the outgoing slope is exactly zero; outside y_H it is positive. ODE comparison (the outgoing field is locally Lipschitz near y_H) forbids crossing from the trapped strip to the exterior along a future causal curve. Fix any timelike observer worldline y=Y>y_H for all tau. All exterior points can reach this worldline at a future time by an outgoing ray if y<Y or an ingoing ray if y>Y; the positive/negative speeds on the relevant compact intervals give finite travel time. No point at or inside the horizon can reach it. Hence the boundary of its causal past in this specified spacetime is y=y_H. This is a relative event horizon, not a claim of an asymptotically flat physical black hole. Outgoing v_+(y)=kappa(y-y_H)+O((y-y_H)^2), so travel time to a fixed outer radius diverges as kappa^-1 log(1/(y-y_H)) for initial y decreasing to y_H. The singularity and regular causal boundary are distinct.

## HO-03. Native nonstationary null separatrix and its drift

Use the authentic Oily density rho(v) from CA-09. Near v=0 its expansion is rho(v)=c v^(r-1)(1-Dv+O(v^2)), with c>0. Gamma scaling and the exponential tail give
    N^2 (log Z(N))'' = r - 2Dr/N + O(N^-2),
    -(log rho(v))'' = (r-1)/v^2 + O(1).
To justify differentiated expansion, apply the same Taylor remainder and exponential dominance separately to each moment integral int v^j e^(-Nv)rho(v)dv for j=0,1,2; ratios give the displayed variance. Analyticity of the positive factor near zero gives the corresponding y derivative remainders uniformly on compact positive y. In tau,y coordinates the native metric coefficients are
    f_tau(y)=r+(r-1)-2y-2Dr exp(-tau)+O(exp(-2tau)),
    B_tau(y)=B(y)+O(exp(-2tau)), C_tau(y)=C(y)+O(exp(-2tau)),
where f_tau is g_tau tau, not F. Uniform C^1 in y on a fixed small strip around y_H. The strip remains Lorentzian for tau sufficiently large. The outgoing null equation is
    y'= G(tau,y)=-f_tau/(B_tau+sqrt(B_tau^2-f_tau C_tau)).
At y_H its value is kappa Dr exp(-tau)+O(exp(-2tau)), and its limiting derivative in y is kappa>0.

Put u=y-y_H. Then u'=kappa u+R(tau,u), with
    R(tau,u)=kappa Dr exp(-tau)+O(u^2+exp(-tau)|u|+exp(-2tau)),
and Lipschitz constant for R in u bounded by O(|u|+exp(-tau)) locally (using the analytic coefficients). On a ball sup_(tau>=tau0) exp(tau)|u(tau)|<=C0, the integral operator
    u(tau)=-int_tau^infty exp(kappa(tau-s)) R(s,u(s)) ds
maps the ball into itself for sufficiently large fixed C0 and tau0, and is a contraction in that weighted sup norm for sufficiently large tau0. This proves existence and uniqueness in the ball, and hence a native outgoing null separatrix with
    y_sep(N)=y_H - kappa Dr/((kappa+1)N)+O(N^-2)
            =y_H - (2r-1)D/(2N)+O(N^-2).
In fact any outgoing solution remaining in the small strip for all sufficiently large future tau must coincide with it: the derivative of G in y is bounded below by kappa/2 there, so any nonzero separation between two solutions grows at least exponentially until leaving the strip. No future causal curve can cross this null boundary upward within the strip, by comparison, and outgoing rays on its outer side reach the outer edge. This is a late-time relative causal barrier for the declared chart. No global extension through the signature seam is asserted.

The instantaneous contour f_tau=0 is
    y_inst(N)=y_H-Dr/N+O(N^-2).
It is not automatically null as a moving contour. The true separatrix lies above it by D/(2N)+O(N^-2). This is a concrete distinction between local clock geometry and future boundary information. Native quadratures and local residual tests are diagnostics only; the contraction argument is the existence proof.

## HO-04. Regular chart and an explicitly constructed gravity action

On y>y_s, set x(y)=int_(y_H)^y sqrt(Delta(s)) ds and
    dV=d tau + C/(sqrt Delta+B) dy.
Both changes are regular at the horizon. Direct substitution, using Delta=B^2+FC, gives the Eddington–Finkelstein form
    ds^2=-F(x) dV^2+2 dV dx,
with F(x)=2(y(x)-y_H). The Killing generator remains partial_V. Then F'(x)=2/sqrt Delta(y), and independent Christoffel/Ricci calculation yields Scal=-F''(x). The two-dimensional Einstein tensor vanishes identically, so bare Einstein–Hilbert dynamics cannot select this metric. Instead define a model dilaton Phi=x and potential
    V_dil(Phi)=2/sqrt(1-r(r-1)/y(Phi)^2)=F'(Phi).
For the explicitly chosen bulk action int sqrt(-g)(Phi Scal + V_dil(Phi)) d^2x, with compactly supported variations (or appropriate boundary terms), the equations are
    Scal+V_dil'=0,
    g_(mu nu) Box Phi - nabla_mu nabla_nu Phi -(1/2)g_(mu nu) V_dil=0.
For the regular chart, Box x=F', Hess x=(F'/2)g; both equations hold exactly. This is a reverse-engineered dilaton-gravity realization of the limiting Oily metric, not a unique fundamental action, not an arithmetic derivation of matter stress-energy, and not a claim of full 3+1 GR. The dilaton zero and overall normalization are arbitrary. No physical entropy or Hawking radiation result follows. The independent geometry_probe.py checks these tensor identities symbolically.

Classical context: Reall, Black Holes lecture notes, Killing horizons and normalization https://www.damtp.cam.ac.uk/user/hsr1000/black_holes_lectures_2016.pdf ; Grumiller, Kummer, Vassilevich, Dilaton Gravity in Two Dimensions https://arxiv.org/abs/hep-th/0204253 . Both are background, not sources of the new Oily calculations.

Next: derive a non-seed-blind joint phase action on this chart. Do not infer normality from the horizon or engineered action; the prior same-forcing lock passes every geometry identity.
