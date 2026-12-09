# CAUSALIS III — curved Oily clock geometry, a signature seam, and limits of the GR analogy

Read-only #766 AFFINE_SEAM/RANK_AND_ACTION and #778 OILY_BOOST. A mathematical Lorentzian metric is explicitly constructed below; this is not general relativity as a physical theory. No metric dynamics, Einstein stress-energy relation, canonical curved metric on the adeles, physical spacetime singularity or proof of pi normality. See Einstein Online on the distinction between a black-hole horizon and singularity https://www.einstein-online.info/en/spotlight/changing_places/ .

## CA-09. From native positive action to a Hessian metric

Fix m positive integer lag labels a_i (empty allowed), r=m+2, k_i=8a_i. Use the literal Oily kernel R(t)=(1-t)G(t) with G(t)=1/[4(1-t+t^2/2)(1-t^2/2)]. In the common endpoint coordinate v=-log t>0, define
    rho(v)=e^-v R(e^-v) prod_i(1-e^-k_i v),
    Z(N)=int_0^infty e^-Nv rho(v) dv, N>0,
    p_N(v)=e^-Nv rho(v)/Z(N).
N=8n at the actual clocks; real N is a declared interpolation. This density and its moments are unchanged by the homogeneous BBP seed. The normalized log action is S(N,v)=-log p_N(v)=Nv-log rho(v)+log Z(N).

Declare the flat affine connection in coordinates (N,v) and the Hessian metric g_ij=partial_i partial_j S on its nondegenerate regions:
    g=[[A(N),1],[1,C(v)]],
    A=(log Z)''=Var_N(v)>0, C=-(log rho)''.
This is a chosen information-geometric instrument tied to the displayed affine coordinates, NOT the ordinary positive Fisher metric and not a claim that the Hessian of a log density is coordinate-invariant under arbitrary changes of variables. Once defined, g transports as a tensor. A(N)>0 follows by differentiating under the integral (exponential tails); A'=-E_N[(v-Ev)^3]. det g=AC-1. For AC<1 it is Lorentzian, for AC>1 it is positive definite, and at AC=1 degenerate. Since rho(v)~constant*v^(r-1) at zero and rho(v)~constant*e^-v at infinity, C(v)~(r-1)/v^2 at zero and C(v)->0 at infinity. Hence for every N there is at least one signature-change seam; global uniqueness is not claimed.

The UNnormalized action Nv-log rho(v) has A=0, det=-1 everywhere, and metric 2 dN dv+C(v) dv^2. It is flat by N'=N+(1/2) int C(v)dv. Normalization contributes the clock variance A and can generate genuine curvature of the declared metric. This is an actual change of the metric, not an arbitrary frame-dependent curvature assertion.

## CA-10. Scalar curvature and asymptotic singularity

Using R^i_(jkl)=partial_k Gamma^i_(lj)-partial_l Gamma^i_(kj)+Gamma^i_(ka)Gamma^a_(lj)-Gamma^i_(la)Gamma^a_(kj), the only nonzero Christoffels of first kind are Gamma_111=A'/2 and Gamma_222=C'/2. Since g^12=-1/(AC-1), R_1212=-A'C'g^12/4. In dimension two scalar curvature is 2 R_1212/det g. Thus exactly
    Scal_g = A'(N) C'(v)/(2(AC-1)^2).                         (CA-CURV)
An independent symbolic Riemann/Ricci calculation checks the sign and formula, including the flat unnormalized metric.

For fixed lags write y=Nv. Native Gamma asymptotics (#766/#778) give A(N)=r/N^2+O(N^-3), A'(N)=-2r/N^3+O(N^-4) by centered moment convergence with the O(1/N) integrable density correction. More explicitly rho(v)=const*v^(r-1) times a positive analytic factor near zero, and the Gamma representation with bounded source correction |1-A_source(y/N)|<=D y/N gives this error for every fixed moment. Also C(v)=(r-1)/v^2+O(1), C'(v)=-2(r-1)/v^3+O(1). Uniformly on compact positive y sets away from y0=sqrt(r(r-1)):
    det g -> r(r-1)/y^2-1,
    Scal_g -> 2 r(r-1)y/[r(r-1)-y^2]^2.                      (CA-GAMMA-CURV)
In the tensor coordinates tau=log N,y=Nv the limiting metric is
    r d tau^2 + 2 d tau(dy-y d tau)+(r-1)y^-2(dy-y d tau)^2.
Independent symbolic curvature in these coordinates gives the same scalar. This is a nonflat 1+1 Lorentzian geometry for y>y0. The real-source signature seam for large N has a unique local branch v_*(N) with Nv_*=y0+O(1/N); uniform C' asymptotics make the determinant strictly decreasing there. At the branch A'C' is nonzero for large N; the scalar diverges as the nondegenerate metric approaches its degenerate seam. The native probability density is smooth there. This is a singularity of the declared metric, not an intrinsic singularity of arithmetic or of the probability law.

In the Lorentzian region the local null slopes, when C!=0, satisfy dv/dN=(-1 +/- sqrt(1-AC))/C. They coalesce at AC=1. The branch slope near the seam is -y0/N^2+O(N^-3) by differentiating AC=1, whereas the degenerate null slope is -r/N^2+O(N^-3). In particular the signature seam is not even tangent to that degenerate null direction for large N. It cannot be silently identified with a physical event horizon; no global causal completion or field equations have been supplied. The separate finite observation horizons in CA-07 are exact information-theoretic statements, not GR event horizons.

## Crucible and connection to the selected arithmetic

A changed seed changes the completed real orbit but leaves the Oily positive tail and every A,C, curvature and signature seam above identical. The same-forcing lock therefore defeats any inference of real normality solely from this curvature. The useful next instrument is a SIGNED joint path correlation transported into an Oily frame, with actual source winding (not the positive endpoint alone) and an independently derived intertwiner. The normalization term's curvature is a mathematical demonstration of global preparation influencing the declared local metric, not a derived physical gravitational coupling. We have not established an analogue of Einstein's field equations or a canonical metric joining all prime places.

The independent oracle calculates the general scalar and the Gamma limit symbolically, and quadratures for the native kernel at three lag orders and B=32,128,512,2048 give numerical checks of the predicted seam and curvature. Trigonometric/matrix and quadrature measurements are diagnostics, not interval-certified bounds. The derivation, not the numerical convergence, proves the formula.
