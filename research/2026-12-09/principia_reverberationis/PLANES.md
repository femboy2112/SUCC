# RE-01/02. One source, many reception planes

## Provenance and types

Original b=16, R_0=0, R_n=bR_(n-1)+g(n), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2). No replacement source or resampling. Inherit the exact positive moment representation from [October vacuum/Krylov](../../2026-10-25/VACUUM_PARAMETER_BBP_KRYLOV.md), [November moment seams](../../2026-11-26/principia_intermedia_continuation/BBP_MOMENT_SEAMS.md), and the observer's planes/tower and dual deficits from [December talisman](../../2026-12-07/principia_talisman/GEDANKEN.md), [dual volume](../../2026-12-07/principia_talisman/DUAL_VOLUME.md) and [attained nerve](../../2026-12-07/principia_talisman/YONEDA.md). The earlier positive moment Gram, strict rank, Schur complement and orthogonal polynomial crossing theorem are expressly credited. The November [Laguerre log-phase expansion](../../2026-11-15/gamma_phase_disintegration/LAGUERRE_THEOREMS.md) treats a different observable. Here the new quantitative results concern the moving native source base and the chronological echo.

Write
    Q(t)=4-2t^3-t^4-t^5=(1-t)(t^2+2)(t^2+2t+2),
    nu(dy)=15 Q(y^(1/8))/(8 y^(7/8)) dy, 0<y<1.
Then g(n)=int y^(n-1) nu(dy). The same four signed lanes become a strictly positive full-support measure by elementary integration. A local unwrapped chronological return defect is R_(n+1)-b R_n=g(n+1), exact at the original clock. The phase-only version is a congruence; reading the real lift needs the source passport and a paid precision. Same forcing and any changed initial seed have identical defects.

## RE-01. Reconstructing a causal line in a declared spectral carrier (paper proof)

For n>=1 let mu_n(dy)=y^(n-1)nu(dy)/g(n), H_n=L2(mu_n), and M multiplication by y. Define e_i=M^i 1 (i>=0). The repeated returns use the same source vector, not independent copies of the carrier. Their Gram and cross-plane Gram for 0<=i,j<m are
    G_ij=<e_i,e_j>=g(n+i+j)/g(n),
    Gplus_ij=<e_i,M e_j>=g(n+i+j+1)/g(n).
They are exactly available from the finite moment record of length 2m (ending at n+2m-1). Treat these as calibrated scalar overlap readouts, not a claim that observing one phase at clock n reveals every future moment.

G,Gplus,G-Gplus are positive definite: each quadratic form integrates |p(y)|^2 against respectively mu_n, y mu_n, (1-y)mu_n, for nonzero polynomials p of degree <m. Thus the abstract span and its metric are determined up to isometry by the measured Gram. The compressed transport on that span is uniquely determined by G and Gplus:
    T_m=G^-1 Gplus
in the nonorthonormal polynomial basis. It is self-adjoint in G, with all eigenvalues strictly between zero and one. For i<m-1 it takes the coordinate e_i to e_(i+1); the final image is the orthogonal projection of e_m. This last projection is not generally exact. Its loss is precisely the next innovation in RE-02.

The eigenvalues are the m distinct zeros of the monic degree-m orthogonal polynomial for mu_n. Indeed if p is an eigenvector, (y-lambda)p is orthogonal to all degrees <m and must be a nonzero multiple of that monic polynomial; conversely dividing the polynomial by each of its simple interior roots gives an eigenvector. The earlier BM-02 proves the interior root property. The compressed transport is a concrete line through the attained reception planes; a general causal graph is not identifiable merely from observation order or covariance. In particular finitely many moments do NOT identify a unique unrestricted latent measure. All moments determine this compact moment measure (polynomial approximation of continuous functions), and then multiplication by y on the cyclic closure is a particular self-adjoint realization.

Knowledge ledger: append each echo with source passport, chronological index, calibrated seam, common coordinate transport and actual-vs-derived status. An inferred next echo is a prediction of the model, not independent new evidence. Learning a fresh Gram constraint is possible without an independent source. If the full source and instrument are already known, the prediction may contain no new Shannon information. The innovation below measures a new linear direction at the declared observation resolution, not entropy creation.

## RE-02. The higher-order resolution cost and scaled causal generator (paper proof)

For r>=0 define the next orthogonal echo innovation
    a_r(n)=inf_(deg p<r) int |y^r-p(y)|^2 mu_n(dy)
(with a_0=1). By strict positivity every a_r>0, and inherited BM-03 gives a_r=det G_(r+1)/det G_r. It is the squared residual, not an information-theoretic independence score.

Let x=n(1-y). The transformed mu_n has moments converging, at every fixed order, to the probability law x exp(-x) dx (Gamma shape 2). Proof: near y=1 the nu density is (225/64)(1-y)+O((1-y)^2) by Q'(1)=-15, and g(n)~225/(64 n^2). Substitute v=-(n-1)log y for n>=2. The exact density and domination by a constant times v exp(-v) are derived with finite error in MODES.md. x=n(1-exp(-v/(n-1))) tends to v and is bounded by 2v for n>=2. Dominated convergence for every polynomial moment follows. The normalized Gram of (1,x,...,x^(m-1)) converges to ((i+j+1)!)_(i,j). This limit is strictly positive definite.

The substitution maps the monic minimization for y^r to the monic minimization for x^r with a factor n^(-2r). By continuity of inversion in each fixed positive Gram, and the classical monic Laguerre norm for x exp(-x), the exact leading innovation is
    lim_(n->infty) n^(2r) a_r(n) = r! (r+1)!.
Equivalently, for fixed m,
    det G_m(n) ~ n^(-m(m-1)) prod_(r=0)^(m-1) r! (r+1)!.
This is a late-clock moving-source result; not the old unshifted Hankel determinant. The raw m-plane Gram condition number is Theta_m(n^(2(m-1))). Its largest eigenvalue tends to m (all entries tend to one). Its least eigenvalue is at most a_(m-1), by the Rayleigh quotient of the monic residual coefficient vector with last coordinate one. For the lower bound, H=T G T^* is the rescaled x-Gram with T_(ij)=n^i(-1)^j binom(i,j) for j<=i and zero otherwise. ||T||=O_m(n^(m-1)) and H has uniformly positive minimum eigenvalue. The lower bound follows from G=T^-1 H T^-*. Hence merely seeing almost identical echoes does not justify declaring their higher-order structure absent. Resolving the r-th innovation requires sensitivity on a scale of order n^-r in norm (or n^-2r in the squared residual).

The compressed generator n(I-M) in the same polynomial span is the compression of multiplication by x. Its generalized eigenvalues converge to the zeros of L_m^1(x), by convergence of both Gram matrices (moments through degree 2m-1) and the eigenvalue characterization of RE-01. Thus if lambda_(n,m,j) are the eigenvalues of the compressed M, in decreasing order, then
    n(1-lambda_(n,m,j)) -> zeta_(m,j),
where zeta are the increasing zeros of L_m^1. This is a precise spectral resolution of the echo transport at large n; no physical propagation speed or entropy normalization is implied.

Classical Laguerre facts: NIST DLMF Table 18.3.1 and 18.12.13, https://dlmf.nist.gov/18.3 and https://dlmf.nist.gov/18.12.E13. Earlier SUCC Gamma(2) endpoint models are inherited; the new use is the exact scaling of the Gram innovations and compressed transfer.

Hostile controls: positive moment/Krylov geometry has infinite rank but is independent of the original seed. The same-forcing lock and actual old-charge aliases of APX-04 have exactly these same moments, innovations and compressed generator. It is impermissible to infer selected normality from their positivity, infinite rank or order. The signed phase and original history must enter separately.
