# Principia Orientationis — oriented zeros, causal rails, and source-calibrated curvature

**Research-only.** Parent #795 pinned ef2b9180a58be6a6b1db81b8366e347e417febb7. Direct inherited donors: [SL-07, original Cayley/Gamma J*0](https://github.com/femboy2112/SUCC/blob/ef2b9180a58be6a6b1db81b8366e347e417febb7/research/2026-12-06/interferentia_sparse_lane_gamma/THEOREMS.md), [J0 observation/disclosure](https://github.com/femboy2112/SUCC/tree/ef2b9180a58be6a6b1db81b8366e347e417febb7/research/2026-12-07/j0_observer_disclosure), #783 HO-01–06, #784 EX-05–07, #790 NU-01/02, #792 OR-02/03 and #795 QU-01–05. Read-only parallel #797 Luminis at 707fb828ef8626b4b4789aa2ff0633adac3ea3d9 (LU-01/03/04, native log transport and null peeling), #794 at 4ea0f71f6f8c7939451d12047fff9a2fd0c5259c, #796 at 2df7178a857336c7b2db37b54d50045b1ad94bcf. These are not silently merged. Original zero seed, four poles and source contracts unchanged.

The author's proposed scene is an observer following its geodesic through a causal boundary, with orientation and accessible degrees of freedom changing relative to an old frame: an arrow reaching a vertex and composing with another arrow. We formalize three distinct levels: smooth Lorentzian transport, an enriched path category, and exact discrete arithmetic activation. Their relations below are scoped maps, not physical identifications or proofs of base-16 pi normality.

## OT-01. J*0 is a retained differential, not an exceptional arithmetic zero

For the original complex structure J^2=-I, x=t-1, C_J(x)=(I+xJ)(I-xJ)^-1. The original SL-07 proves C_J(0)=I, C'_J(0)=2J, and the Gamma shift ratio Gamma(2+ix) Gamma(1-ix)/[Gamma(1+ix) Gamma(2-ix)]=(1+ix)/(1-ix). The zero-valued germ C_J-I at x=0 retains orientation 2J. Replacing J by -J keeps the value and reverses the first derivative. The endpoint t=1 is distinct from the missing-native-jet origin t=0. Do not claim literal J times 0 is nonzero.

For the Lorentzian plane with null-basis metric eta=[[0,-1],[-1,0]], choose L=diag(1,-1). Then L^2=I and L^T eta+eta L=0. For real |z|<1 define
    B_L(z)=(I+zL)(I-zL)^-1
          =diag((1+z)/(1-z),(1-z)/(1+z))
          =exp(2 artanh(z) L).
This is a proper, time-orientation-preserving Lorentz boost. B_L(0)-I=0, B_L'(0)=2L; sign reversal gives the opposite boost. Direct multiplication gives
    B_L(z) B_L(w)=B_L((z+w)/(1+zw)).
Compare C_J(x)C_J(y)=C_J((x+y)/(1-xy)) on its affine chart. Euclidean rotation and Lorentz boost preserve different bilinear forms; no real similarity maps J to L because their squares differ. Analytically continue the scalar Gamma ratio by x=-i z and x=+i z on |z|<1: its two positive real values are precisely the two null eigenweights. This gives an exact hyperbolic counterpart of the retained zero via the original Gamma recurrence, not a physical Wick rotation of an observer's worldline.

## OT-02. Smooth geodesic continuation versus singular frame

On the stationary FIXED-GRADE Oily limiting metric, HO-04 supplies a regular Eddington–Finkelstein chart (V,X):
    g=-F(X)dV^2+2 dV dX,
    X(y)=int_(y_H)^y sqrt(Delta(u)) du,
    Delta=1-r(r-1)/y^2, y_H=r-1/2,
    F(X)=2(y(X)-y_H).
Here r>1 is fixed; the source-native integer ranks are r>=2. Domain y>sqrt(r(r-1)), regular horizon X=0, F(0)=0, F'(0)=2 kappa, kappa=2r-1. Prime places are not by this fact literal spacetime horizons.

Take the future null frame ell=partial_V+(F/2)partial_X, n=-partial_X, normalized g(ell,n)=-1. In this frame any future causal vector U=a ell+b n, a,b>=0, has U(X)=a F/2-b. Outside X=0 an outward direction is allowed; inside F<0 all nonzero future causal vectors have decreasing X. At the horizon ell is tangent, and any future timelike vector has strictly decreasing X. This is the causal-rail restriction of HO-02, not a rule that a crossing massive observer suddenly becomes null.

For a unit future timelike geodesic, conserved E=-g(partial_V,U)>0. Norm and Killing conservation give (dX/dlambda)^2=E^2-F and, on its inward branch near the horizon,
    dX/dlambda=-sqrt(E^2-F),
    dV/dlambda=1/(E+sqrt(E^2-F)).
Here lambda is proper time in this declared metric. At X=0 these equal -E and 1/(2E); they and the metric are regular. The trajectory has a smooth local continuation, not a physical discontinuous deflection. The exterior stationary unit vector S=partial_V/sqrt(F) has relative Lorentz factor -g(S,U)=E/sqrt(F) -> infinity. Relative rapidity arcosh(E/sqrt(F)) diverges, while S ceases to exist as a stationary timelike unit vector at the horizon. This is a singular comparison frame, not a local singularity of the geodesic; a distant observer's optical redshift would require its own light propagation calculation. Standard physical counterpart: David Tong, General Relativity, section 6, https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S6.html .

The outgoing scalar rail velocity f=F/2 has (f(0),f'(0))=(0,kappa). The first derivative retains the separating orientation. A flat control F=2 kappa X has the same oriented zero and same null peeling but zero scalar curvature. Thus neither the J*0 jet nor kappa alone determines curvature. The signature seam y=sqrt(r(r-1)) is a different surface, and EX-07 proves the fixed-rank horizon is not a horizon of the continuous grade-active ambient metric. Do not generalize the fixed-rank one-way reachability to all permitted grade dynamics.

## OT-03. Exact radix conjugacy of the local outgoing rail

For the above smooth simple zero, define near X=0
    xi(X)=X exp(int_0^X [2 kappa/F(u)-1/u] du).
Since F(u)=2 kappa u times a smooth nonvanishing factor equal to 1 at 0, the integrand extends smoothly across zero. xi'(0)=1, so this is a local diffeomorphism, preserving the sign of X. Differentiation gives xi'(X) F(X)/2=kappa xi(X), including X=0 by continuity. Thus the outgoing null flow phi_t satisfies
    xi(phi_t(X))=exp(kappa t) xi(X)
whenever its segment stays in the local chart. This is an exact local conjugacy, stronger than the first-order peeling approximation; it is the regularized tortoise coordinate construction underlying LU-03, not a claim to new general GR priority.

Calibrate one model tick by Delta V=log(16)/kappa. Then in xi the rail advances by 16. Its transverse derivative at zero is 16. This equals the original homogeneous relative-seed transport
    R_n(s)-R_n(0)=16^n s
on the local unwrapped displacement, not an equivalence of global causal structures or clocks. In particular for a fixed integer h the source-relative Cayley phase e(h(R_n(s)-R_n(0))) has value 1 at s=0 and derivative 2 pi i h 16^n. In the real scalar Cayley chart it equals C(tan(pi h 16^n s)) locally, giving the original retained-zero response. This derivative is shared by every forcing, including a lock. No smallness of the selected real Weyl mean follows.

The actual adelic homogeneous shift gives another exact representation of the same boost. For nonzero rational delta,
    (|16 delta|_infty,|16 delta|_2)=(16 |delta|_infty,16^-1 |delta|_2),
while |16 delta|_p=|delta|_p at odd p. The two positive real norm readings transform by exp(log(16)L), preserving their product. In a declared null-coordinate plane this is precisely B_L(15/17), since tanh(log(16)/2)=15/17. These are real-valued norm coordinates, not a smooth map identifying R with Q_2. LU-01's exact adelic log transport is prior work; the new composition identifies its boost with the calibrated Oily null-flow germ and Cayley generator. At delta=0 both norms vanish; normalized directional information is additional data. Do not substitute a literal physical propagation speed or normalize a zero denominator.

For the exact late nonstationary geometry of HO-03, use its null separatrix y_sep(tau). Linearize the outgoing field around it. With A(tau)=partial_y G(tau,y_sep)=kappa+O(exp(-tau)), the derivative of the scalar flow along that separatrix is exp(int A(tau)d tau). A fixed model tick log(16)/kappa therefore has derivative 16(1+O(exp(-tau))) at late clock tau. The accumulated correction over equally spaced late ticks is bounded and converges, because the error is summable. This is linearized transport, not a global exact finite-clock conjugacy or a native identification of the clocks. With an adaptive calibration int A=log16 one obtains exact derivative 16. The stationary conjugacy above is exact only in the declared limiting geometry.

## OT-04. A path-category functor retaining orientation at a vertex

Take the category of piecewise smooth future causal paths in a regular chart (use concatenation modulo orientation-preserving reparameterization; include constant identities). To a vertex p assign its tangent plane with metric. To a path gamma:p->q assign Levi-Civita parallel transport P_gamma:T_p->T_q. The ODE uniqueness theorem proves P_(gamma2 o gamma1)=P_gamma2 P_gamma1 and P_id=I; all are isometries preserving time orientation. One can retain the incoming and outgoing tangent or other probe germs along each path. For a geodesic its tangent is parallel transported. For arbitrary paths the tangent need not be parallel transported. A bare path-category vertex or coincidence of projected scalar values does NOT determine the outgoing tangent. Chart changes have composition by the ordinary differential chain rule, and the allowed future cone must also be transported. Parallel transport is a representation of the path category, not an assertion that all graph paths are geodesics or that arbitrary successive arrows have physically permissible tangents.

In the above null frame, a direct Christoffel calculation gives
    nabla ell = omega tensor ell,
    nabla n = -omega tensor n,
    omega=(F'(X)/2) dV.
Thus tangent component transport along a path has rapidity
    eta_gamma=-int_gamma omega,
    P_gamma=exp(eta_gamma L)=B_L(tanh(eta_gamma/2)).
The choice of null frame fixes the component convention. On the horizon generator ell=partial_V, transport in components over Delta V has exp(-kappa Delta V L); in the calibrated tick its inverse eigenweights are 1/16 and 16. This is consistent with the transverse flow amplification 16, not an identification of parallel transport and the differential of an arbitrary spacetime flow. All finite regular path transports are nonsingular. A stationary comparison at F=0 is not an invertible frame transition there.

The curvature two-form is d omega=F''(X)/2 dX wedge dV=Scal_g/2 dV wedge dX, where Scal_g=-F'' using CA-10/HO-01 convention. For two paths gamma1,gamma2 with the same endpoints, forming a positively oriented contractible simple loop gamma1-gamma2 bounding Sigma,
    eta_1-eta_2=-int_(gamma1-gamma2) omega
               =-1/2 int_Sigma Scal_g dV dX.
For general piecewise paths this holds with the oriented chain integral whenever Stokes applies. The reverse path in the comparison is formal holonomy bookkeeping, not a physically allowed past-directed signal. Since this is SO^+(1,1), the boosts commute and no path-order approximation is needed. Relative transport is invariant under smooth changes of oriented null frame with the same endpoint gauges. A local oriented zero by itself is not proof of nonzero holonomy (flat Rindler control). At the Oily horizon Scal_g=16r(r-1)(2r-1), finite and positive. A sufficiently small genuine causal diamond encloses positive curvature. No assertion of a closed future-directed causal loop.

## OT-05. The original four-pole Gamma germ measures the relative causal rail

This is a declared, source-calibrated coupling of the original SL-07 signed source germ to OT-04 transport. Put
    K_P(u)=(4 exp(-u)-2 exp(-4u)-exp(-5u)-exp(-6u))/(1-exp(-8u)), u>0,
    R_P(s)=Gamma(s)^-1 int_0^infty u^(s-1) K_P(u) du, Re s>0.
The combined kernel has small-u limit 15/8: its numerator is 15u+O(u^2), denominator 8u+O(u^2). Splitting at u=1 shows the unnormalized Mellin integral has simple term (15/8)/s plus a holomorphic remainder near zero. Since 1/Gamma(s)=s+O(s^2), R_P extends there with R_P(0)=15/8. This independently recovers the old SL-07 calibration without using any pi digits.

In the null basis let Pi_+,Pi_- be the diagonal rank-one projections. For any finite eta define
    K_eta(u)=Pi_+ K_P(exp(-eta)u)+Pi_- K_P(exp(+eta)u).
Positive real changes of variable separately in the two integrals give the normalized transform
    M(s,eta)=R_P(s) exp(s eta L).
There is no complex contour or branch issue here; for Re s>0 the integrals converge, and the local continuation follows from that of R_P. The normalized multiplier exp(s eta_gamma L) composes along paths; R_P is a single source readout, not multiplied repeatedly as though it were itself a functor.

For eta=2 artanh z, M(s,eta)=R_P(s) B_L(z)^s on the positive eigenvalues. At neutral axes M(s,0)=R_P(s)I and M(0,eta)=15I/8. Thus the difference M(s,2 artanh z)-R_P(s)I vanishes on both axes and its mixed derivative at (s,z)=(0,0) is 15 L/4, the hyperbolic counterpart of SL-07's 15i/4. This is an explicit two-null-channel source scaling, not a stress tensor or an assertion that the original scalar BBP kernel uniquely selects a Lorentzian coupling.

Now compare two causal routes with common endpoints, using the same transported frame:
    D(s)=M(s,eta_1)-M(s,eta_2).
Then D(0)=0, but
    D'(0)=(15/8)(eta_1-eta_2)L
          =-(15/16) L int_Sigma Scal_g dV dX.             (OT-JET)
This is a precise source-calibrated retained-zero curvature response. In a small oriented region about a regular horizon point, the ratio of D'(0) to its coordinate area tends to -(15/16) Scal_g(0) L in the EF chart (det g=-1). Reversing the orientation reverses the sign. Same endpoints do not imply same parallel transport. In flat Rindler with the same kappa the closed-loop jet is zero. The difference is detected by an explicitly declared relative path experiment, not inferred from the value at a single vertex. The same common calibration is used on both routes; not an arbitrary phase attribution.

The required coupling of source scales to the null transport is a modeling choice. Its mathematical prediction is falsifiable by incompatible relative boost or source derivative. It supplies a rigorous orientation/curvature instrument, not a derived physical gravity equation. In particular R_P and the metric depend on the forcing, not its selected seed. OT-JET cannot distinguish the irrational same-forcing lock; it does not bound the original signed carry statistic.
