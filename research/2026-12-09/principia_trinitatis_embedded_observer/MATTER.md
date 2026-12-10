# TR-03–06 — Einstein–Hilbert with observer, talisman and residual carrier

## TR-03. Three canonical matter sectors and local exchange (paper proof)

Model a Lorentzian four-manifold with signature (-,+,+,+), kappa=8 pi G>0, and canonical real scalars Phi_i, i in {O,T,R}. With compactly supported variations or appropriate gravitational boundary terms, choose

    S=int sqrt(-g)[(Scal-2 Lambda)/(2 kappa)
        -1/2 sum_i grad Phi_i dot grad Phi_i - V(Phi_O,Phi_T,Phi_R)] d^4x.

This is an explicit model choice, not a consequence of the object partition. Variation gives Box Phi_i=partial_i V and
    Ric_ab = Lambda g_ab + kappa (sum_i partial_a Phi_i partial_b Phi_i + V g_ab).
For any constant allocation weights alpha_i with sum alpha_i=1, let
    T_i,ab = partial_a Phi_i partial_b Phi_i
       -g_ab(1/2 (grad Phi_i)^2+alpha_i V).
Then on shell J_i^b=nabla_a T_i^{ab}=partial_i V grad^b Phi_i-alpha_i grad^b V; sum_i J_i=0. The interactions are counted exactly once and the allocation is not canonical. Equivalently use three pairwise antisymmetric transfers J_ij=alpha_j partial_i V grad Phi_i-alpha_i partial_j V grad Phi_j. This is local covariant stress balance, not a globally conserved scalar energy on arbitrary spacetimes. A common matter action with a time-translation Killing field additionally permits its conserved current, subject to boundary flux.

If the entire talisman field equation is required to be independent of O,R on an open product domain, then partial_T V depends only on Phi_T, hence mixed derivatives partial_O partial_T V and partial_R partial_T V vanish there; no reciprocal potential force remains. This is NOT the read-only calibration requirement. TR-10 instead distinguishes an immutable arithmetic passport from a dynamical response. A frozen external drive requires its exchange current to be included in the total accounting or a declared probe approximation.

## TR-04. Exact matter-supported spherical extrusion (paper proof)

Parent #785 EX-02/03 and #783 HO-01/04. For fixed integer rank r>=2 define A=r(r-1), y_H=r-1/2, Delta=1-A/y^2, x(y)=int_(y_H)^y sqrt(Delta(s)) ds, F(x)=2(y(x)-y_H). The chart is regular at x=0. On its full exterior x>=0, F'>0, F''=-2 A y/(y^2-A)^2<0; F=2x+O(1), F'=2+O(x^-2), F''=O(x^-3). Derivatives in this section are in x. Choose a new positive areal radius rho(x), NOT the count-volume warp of #784/#787. Let w=rho^2 and

    ds^2=-F dV^2+2 dV dx+w dOmega_2^2.

Direct warped-product identities (independent tensor computation in the replay):
    H=Ric_Vx=-F''/2-F' rho'/rho
    Ric_VV=-F H, Ric_xx=-2 rho''/rho
    Ric_theta,theta/w-H=(2+F''w-Fw'')/(2w).

For stationary radial canonical scalars, the angular and Vx trace-reversed equations are compatible precisely when
    Fw''-F''w=2,
    Fw'-F'w=2x+C.
At the regular horizon, smoothness fixes
    w_H=-2/F''(0)=1/[8r(r-1)(2r-1)],
    C=2 F'(0)/F''(0)=-1/(4A).
In the declared metric units, area=4 pi w_H. The first integral cannot be replaced by the vacuum equation rho''=0. The radial equation requires
    sum_i (Phi_i')^2=Q/(2 kappa w^2), Q=(w')^2-2ww'',
    V=(H-Lambda)/kappa.
These necessary equations are sufficient with scalar equations established below. Positive kinetic matter requires Q>=0. No radius function from an independent count model is automatically admissible.

## TR-05. Existence of globally positive radius and three coupled scalar profiles (paper proof)

Write F=f1 x+f2 x^2/2+O(x^3), f1>0,f2<0. The first integral is (w/F)'=(2x+C)/F^2. Its Laurent coefficient at x^-1 is 2/f1^2-C f2/f1^3=0; the x^-2 term is C/f1^2. Integrating and multiplying by F produces a real analytic solution through x=0, with w_H fixed as above. Every such solution is w=w_*+a F, a constant, for one analytic particular solution w_*. The freedom a is a genuine radius-slope choice, not a second area parameter.

As x->infinity, integration using F=2x+O(1) gives
    w_*=x log x+O(x), w_*'=log x+O(1),
    w_*''=1/x+O(x^-2).
Thus w_*,w_*',Q_* are eventually positive. The coefficient of a in Q(w_*+aF) is
    2(w_*'F'-w_*F''-F w_*''),
eventually positive by these asymptotics. Its a^2 coefficient F'^2-2FF'' is strictly positive on all x>=0. On any fixed compact exterior interval, this coefficient has a positive minimum. Since w_H>0 and F>0 away from zero, choose sufficiently large a>=0 to make w,w',Q strictly positive on that compact interval; w is already positive in a small neighborhood of the horizon. Outside that interval the same additions preserve positivity. This proves existence on the entire exterior x>=0, including smoothness at the horizon, with rho''=-Q/(4w^(3/2))<0.

Construct a monotone scalar chi by chi'=sqrt(Q/(2 kappa w^2)), and V_0(chi(x))=(H(x)-Lambda)/kappa. Its inverse coordinate exists locally everywhere and on the full range of chi. The metric solves the single-scalar Einstein equations by construction; the contracted Bianchi identity implies (Box chi-V_0'(chi)) grad chi=0, hence the scalar equation holds since dchi !=0. This does not assume an independent matter equation inconsistent with the metric.

To realize all three sectors, take the unit-speed embedded curve
    C(chi)=(a0 chi,b0 sin chi,b0(1-cos chi)), a0=3/5,b0=4/5,
    Phi_i=C_i(chi).
Let K(chi)=(grad chi)^2=F(chi')^2, and L_i=C_i' V_0'+C_i'' K. These are the required potential derivatives along the curve. The consistency equation C' dot L=V_0' follows from |C'|=1. In a neighborhood of the graph use u=z1/a0, eta2=z2-C2(u), eta3=z3-C3(u) and set
    V(z)=V_0(u)+L_2(u) eta2+L_3(u) eta3+mu(eta2^2+eta3^2)/2,
with arbitrary constant mu. Along the curve V=V_0, partial_i V=L_i (for i=1 use the consistency equation). Hence Box Phi_i=L_i, and the sum of gradient stress is that of chi. All three scalar equations and Einstein equations hold exactly. The normal force C''K is essential; merely composing a one-field potential with the projection generally fails. This is an existence construction with interacting fields and arbitrary off-curve extensions; it neither selects a unique source-derived potential nor proves dynamical stability. O/T/R are proposed roles, not an identification of these field profiles with actual arithmetic objects. TR-10 supplies a separate compass model; its potential is not automatically the inverse-designed potential here.

## TR-06. Unavoidable negative asymptotic stationary matter energy (paper proof)

Every solution of the stated first-order equation has w=x log x+O(x) at large x, with w'>0 eventually and Q=(log x)^2+O(log x). The exterior unit stationary observer is u=F^-1/2 partial_V. Its matter energy density is
    E=T_ab u^a u^b=F Q/(4 kappa w^2)+(H-Lambda)/kappa
      = -Lambda/kappa-1/(2 kappa x)+o(1/x).
Thus for Lambda>=0, E<0 at sufficiently large x. Canonical scalars still satisfy the null energy condition, since T_ab k^a k^b=sum_i (k dot grad Phi_i)^2>=0 for null k; negative potential can violate the weak energy condition. For Lambda<0 the constant split between Lambda and V matters, and no universal negativity conclusion is asserted. This is a restricted global obstruction to an everywhere nonnegative stationary matter energy in this ansatz, not a no-go for dynamical/other-fiber lifts, and not a physical prediction. #787's negative null contraction for its DIFFERENT count-volume radius is consistent with our freedom to choose another radius, not contradicted. The original arithmetic source is not a measured stress tensor.
