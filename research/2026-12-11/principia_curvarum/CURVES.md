# CU-01–03 — A geometric semiring dictionary

## CU-01. Parabolic chord

For a,b>=0, P_a=(a,a²), P_b=(b,b²). Secant (tangent for equal inputs) y=(a+b)x-ab. Its slope and negative intercept recover both N operations; roots of x²-(a+b)x+ab reconstruct unordered inputs, with discriminant (a-b)². The symmetric map (a,b)->(a+b,ab) is injective modulo exchange over N. Multiplication alone loses this: 1*6=2*3 but their slopes differ. Neither operation by itself retains all causal path marks. More than two inputs cannot in general be recovered from just the first two elementary symmetric invariants: (0,3,3) and (1,1,4) share sum and pair-product sum 9 but differ in product. This is not a computational factoring complexity result.

## CU-02. A common singular cubic family

Over Q or R use projective C_lambda: Y²Z=X³+lambda² X²Z. Parameterize

    P_lambda(s)=[s(1-lambda² s²):1-lambda² s²:s³].

The point s=0 is O=[0:1:0]. For lambda!=0 remove s=+/-1/lambda, the preimages of the node, and include s=infinity when needed (projective normalization). For lambda=0 remove infinity, the preimage of cusp. On finite regular parameters s=X/Y. For a projective line lX X+lY Y+lZ Z=0 its pullback is

    (lZ-lambda² lX)s³-lambda² lY s²+lX s+lY.

For three finite intersection parameters, counted with multiplicity, Vieta gives sum s_i+lambda² product s_i=0. Reflect Y->-Y, s->-s. Thus chord/tangent addition has parameter

    s ⊕_lambda t=(s+t)/(1+lambda² st).

Exceptional denominators use the projective group law. We need only nonnegative s,t in [0,1) for lambda=1, or finite s,t>=0 for lambda=0. At coincident parameters the same polynomial argument counts the tangent intersection twice. At O the formula extends by identity; inverse s->-s. For lambda=0 it is ordinary addition; for lambda!=0 split, u=(1+lambda s)/(1-lambda s) obeys u(s⊕t)=u(s)u(t), including the projective identity and inverse. These are standard smooth-locus group laws of singular cubics, not a smooth elliptic curve or a novel elliptic curve theorem. See Benedict Gross, PCMI lectures appendix A, https://people.math.harvard.edu/~gross/preprints/lectures-pcmi.pdf and Matt Kerr, Algebraic Geometry III/IV, chapter 16, https://www.math.wustl.edu/~matkerr/AGbook.pdf.

For positive integer n put s(n)=(n-1)/(n+1), lambda=1. The exact multiplication operation is

    s(ab)=(s(a)+s(b))/(1+s(a)s(b)).

The ordinary integer sum is a different transported operation in the SAME chart:

    s(a+b)=(1+s(a)+s(b)-3s(a)s(b))/(3-s(a)-s(b)-s(a)s(b)).

Thus successor S(s)=(1+s)/(3-s), and V_d(s)=(s+s(d))/(1+s s(d)). They satisfy V_p S=S^p V_p because their conjugates act as n->n+1 and n->pn; the identity survives every valid increasing marked path. N>=1 lies in the split multiplicative chart; zero is a removed nodal boundary at s=-1 and is not a multiplicative group element. Full semiring N_0 can be represented by adjoining an absorbing zero in the arithmetic coordinate, not as a smooth point of that group. BBP zero seed is NOT address n=0; preserve these types.

Geometric caveat: as n->infinity, s(n)->1, the removed node; this is a compact-coordinate endpoint, not proof of an event horizon. Multiplicative invariant differential ds/(1-s²)=dn/(2n). Its integrated length from n to m is log(m/n)/2, independent of subdivision. Thus merely choosing the nodal chart cannot produce the proposed excess work of different computational histories. Need intermediate marks, kinetic metric and coupling, not coordinate contraction misidentified as physical friction.

## CU-03. Native affine transport survives symmetric-square lift

Write Q(n)=(1,n,n²)^T. For f(n)=a n+c the exact action is

    M(a,c)=[[1,0,0],[c,a,0],[c²,2ac,a²]],
    Q(f(n))=M(a,c)Q(n).

Matrix multiplication gives M(a,c)M(b,d)=M(ab,ad+c), the symmetric square representation of the homogeneous affine action (in a chosen monomial basis). In particular M(p,0)M(1,1)=M(1,p)M(p,0). This also lifts the literal BBP affine interval maps on the unwrapped rational state U (a=16^(m-n), c=actual accumulated forcing), as distinct from the address V_d. No quadratic lift of identical endpoint maps distinguishes their paths. Need genuine history marks, as in MT-03. A representation of the arithmetic is not a model of its empirical normality.

Exact low-moment false friend on the allowed odd rational lattice: clouds X=(0,0,3,3)/49 and Y=(0,1,1,4)/49 have identical total first and second moments, 6/49 and 18/2401. They have different primitive-tent probabilities p_X=351/784 and p_Y=381/784. Compute by all 16 ordered pairs with K(x,y)=(1-16||x-y||)_+-1/16. Therefore the ordinary first and second polynomial moments, and their transported affine moments, cannot certify the full BBP phase-distribution defect. Neither cloud is the actual selected BBP shell; this is a separating countermodel on an odd-denominator grid. The primitive feature-space quadratic form is different from a polynomial quadratic curve and retains a larger family of circle characters.
