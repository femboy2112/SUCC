# NU-07–08 — a scalar-clock no-go for the fixed-rank Einstein lift

Parent #784 EX-03/04 and #787 HG-03. These statements concern the declared 2+1-dimensional warped realization of the LIMITING fixed-rank Oily Hessian, not arbitrary metrics, the grade-active ambient model, or a physical measurement. The user's deeper vacuum could supply new independent fields or nonlocal/boundary effects. We test the restricted claim that a single deeper clock and arbitrary scalar-tensor coupling suffice.

## NU-07. Two horizontal null directions force a compensator

For rank r>1, on a>0,x>0, y=ax>sqrt(r(r-1)), take base
    g=[[r/a^2,1],[1,(r-1)/x^2]], Delta=1-r(r-1)/y^2>0,
    shat g=g+Phi(a)^2 dtheta^2,
where Phi>0 is any twice differentiable function of clock a. Write C=(r-1)/x^2. In the original affine chart the only Gamma^a terms needed are
    Gamma^a_aa=r(r-1)/(a^3 x^2 Delta),
    Gamma^a_ax=0,
    Gamma^a_xx=-(r-1)/(x^3 Delta).
Consider a local scalar-tensor bulk action, with compactly supported variations,
    S=int sqrt(|shat g|) [F(a) R_hat - Z(a)(grad a)^2 - 2 V(a)],
F>0; Z,V arbitrary real functions. This includes any collection of ordinary two-derivative scalar fields all restricted to depend only on the SAME clock a, with their curvature coefficient, kinetic contraction, and potential combined into F,Z,V. No extra field gradients or anisotropic sources are included. Treat a as a scalar field; the proposed configuration is the clock coordinate a. Necessary metric equation:
    F G_hat_ab=Hess F_ab-g_hat_ab Box F
                 + Z(partial_a a partial_b a - (1/2)g_hat_ab (grad a)^2)
                 -V g_hat_ab.
For horizontal base-null L=(1,v,0), warped Ricci gives
    G_hat(L,L)=-Phi^-1 (Phi''-Gamma^a_LL Phi').
Null contraction of the matter equation reads
    -F/Phi (Phi''-Gamma^a_LL Phi') = F''-Gamma^a_LL F'+Z.
The two roots v=(-1±sqrt Delta)/C are distinct, both negative, with unequal squares; Gamma^a_xx is nonzero, so their Gamma^a_LL differ. Subtraction forces F'=-F Phi'/Phi. Hence on every connected clock interval admitting an open solution region,
    F Phi=constant, Z=-2 F (Phi'/Phi)^2.
The Z identity follows by substituting F=constant/Phi. This is stronger than merely the positive-kinetic obstruction: even permitting arbitrary signed Z does not leave an independently chosen clock kinetic term.

The standard 3D Einstein-frame change g_E=F^2 g_hat, using the conformal curvature formula and integrating a total divergence, gives
    S=int sqrt(|g_E|) [R_E - (Z/F+2(F'/F)^2)(grad_E a)^2 -2V/F^3].
The kinetic coefficient is identically ZERO for the forced compensator. This is not a demonstration of a propagating negative-energy ghost. The transformed metric is the direct product (F^2 g)+(F Phi)^2 dtheta^2 with constant circle length. The Einstein-frame metric equations with only its scalar potential require V/F^3=0 from the base components (2D Einstein tensor is zero), and then scalar curvature R[F^2 g]=0 from the circle component.

## NU-08. No positive clock-only warp can complete this solution

Put f=log Phi. In 2D, R[F^2g]=F^-2(R[g]+2 Box_g f), since log F=constant-f. The parent HO-01 curvature with the same convention is R[g]=2r(r-1)y/[y^2-r(r-1)]^2. Divergence form of the Laplacian gives
    Box_g f=-C f''/Delta + (C Delta_a-Delta_x) f'/(2 Delta^2).
Multiplying the required zero-curvature equation by x^4 Delta^2/[2(r-1)] yields the polynomial identity
    -x^2 f''+(r/a^3-r f'/a^2)x+r(r-1)f''/a^2+r(r-1)f'/a^3=0.
At any clock a in an open solution patch, this must hold on an open interval of x. Its quadratic coefficient forces f''=0, its linear coefficient forces f'=1/a, and its constant coefficient then equals r(r-1)/a^4>0. Contradiction. Thus no action of this single-clock form with arbitrary F>0,Z,V and arbitrary positive clock-only Phi can support the fixed-rank Oily lift on a nonempty open Lorentzian patch.

For the original count polynomials, a second local discriminator at the regular horizon y_H=r-1/2 is
    R+2 Box f=16r(r-1)(2r-1)-8(r-1)a^2 f''-16r(r-1)a f'>0.
Indeed f''<=0 and a f'<r-1 for the word-count polynomial (and <=r-1 for the address count). The independent oracle checks both this expression and the general polynomial.

Boundary: the result does NOT exclude a field with independent x or rank dependence, an ambient higher-dimensional metric, nonminimal tensor/derivative couplings outside this scalar ansatz, or nonlocal/influence and boundary terms. No physical NEC violation asserted. Simply adding a canonical false-vacuum potential would also not repair HG-NULL, since a potential drops out of null stress. The prepared-background hypothesis must therefore add an actual new coupling, not just an extra name for time. The exact influence functional in INFLUENCE.md is a justified finite arithmetic example, not yet a covariant gravitational matter completion.

Classical conformal-transform background: Fujii and Maeda, The Scalar-Tensor Theory of Gravitation, chapter 3, DOI 10.1017/CBO9780511535093.005. The obstruction is the explicit arithmetic-model tensor calculation above; no claim of physical novelty or Einstein equations derived from SUCC axioms.
