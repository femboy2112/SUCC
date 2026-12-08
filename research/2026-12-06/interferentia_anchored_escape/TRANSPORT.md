# AE-07 — Untwisting the full-order interaction before taking the rank limit

Use the SINGLE common limiting law mu of AE-01 or muhat of AE-06. Write G=T or S, fix nontrivial character chi, and use the product-Haar X marginal. Set Z=chi(V), f_i=chi(X_i), F_m=prod_(i<=m) f_i, and

    w_m=E[Z | X_1,...,X_m],
    g_m=E[chi(Y_m)|X_1,...,X_m]=conj(F_m) w_m.

Here there are NO growing clock labels or moving bins. This is the common exact-coordinate limit instrument, not an identity claiming to transport the rank-specific conditional g_(B,m) in LD-06. The latter has different sigma-fields and finite precision and requires a separate limit/transport proof.

In the infinite product Haar Hilbert space H, let E_i average coordinate i. Let P_i^chi project onto the single chi-character in coordinate i (identity on all other coordinates):

    (P_i^chi f)(x)=chi(x_i) int_G conj(chi(t)) f(x with coordinate i=t) dH_G(t).

These are commuting orthogonal projections. Let M_m multiply by F_m; it is unitary on H. For i<=m,

    M_m E_i M_m^-1 = P_i^chi.

Therefore the full-order residual can be untwisted exactly:

    F_m prod_(i<=m)(I-E_i) g_m
       = prod_(i<=m)(I-P_i^chi) w_m.                   (AE-4)

By martingale convergence for increasing finite-coordinate sigma fields, w_m -> w_inf=E[Z|all X] in L2. The commuting projections Pi_m=prod_(i<=m)(I-P_i^chi) decrease, and converge strongly to the projection Pi_inf onto the intersection of their ranges. For completeness, if l>=m then ||Pi_m f-Pi_l f||²=||Pi_m f||²-||Pi_l f||²; the norms decrease, giving a Cauchy sequence, and the limit is the projection onto the intersection. Hence

    lim_(m->infinity) ||prod_(i<=m)(I-E_i) g_m||_2
           = ||Pi_inf w_inf||_2
           >= |E Z|.                                  (AE-5)

The inequality holds because the constant function belongs to every range, and its coefficient is E Z. In the Fourier basis on the product group, Pi_inf retains precisely finite-support multi-character indices that never use chi in any coordinate. It is not generally just the constant projection.

This exposes the moving boundary: raising the residual interaction rank can result simply from multiplication by the new compensating character. The correct fixed-space comparison removes that exact unitary factor. If V independent of X with mean z_*, w_inf=z_* constant and the full-order norm is exactly |z_*| for every m. If V=X_1, w_inf=f_1 and Pi_inf w_inf=0, illustrating that full-order extinction can also occur without the raw residual's L2 norm decreasing. In a lock V=0, Pi_inf w_inf=1. In all cases the raw Z_m is orthonormal by AE-2. Weak escape, rank of the interaction, and the transported fixed-coordinate prediction are genuinely different quantities.

If a future source-sensitive proof shows Pi_inf E[chi(V)|X]=0 for every integer circle mode and EVERY common limiting law of the authentic BBP shells, then AE-5 gives Haar output and normality by LD-06. This is only a sufficient condition; it is not a new solved upper bound or a consequence of rank escape. The signed mean can be recovered from the constant Fourier component of the transported field, so seeking vanishing of that component directly is equally valid. A proof needs actual forcing constraints, not abstract product geometry or an appeal to an ordinal boundary. One possible next discriminating approach is to derive a rank-coherent estimate from the source equation for this untwisted field, allowing fixed finite past/future character observations of AE-06. In particular any claimed fixed-rank-to-limit compactness estimate must be checked against the invariant product-lock law of AE-04, and against the changed-source matched rivals of #716. The literal four poles and zero seed cannot be replaced by those rivals.

Claim ledger: AE-07 exact conditional expectation, unitary conjugation and decreasing projection deductions for the specified common limit. No exchange of rank, growing bin, and physical clock limits asserted. Normality, the actual selected Weyl estimate, TARGET LD, R0 and RH remain OPEN.

