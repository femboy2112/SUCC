# ML-01–04 — Actual carrier quadratic forms, with the remaining choices exposed

## ML-01. Native stiffness and innovation blocks

Use EX-02's marked address multigraph on 1..N, successor n->n+1 and one derived divisor channel n->dn for each d>=2, dn<=N, with actual prime composition provenance. Parallel 1->2 channels remain distinct. The incidence B has column e_m-e_n and L=B B^T is exactly the unfolded scalar fidelity stiffness (not the factorial-weighted unexpanded AC-03 form). The root star 1->m is present for every m>1. Its Laplacian has quadratic form sum_(m>1)|f_m-f_1|² >= sum_m|f_m-fbar|²; hence L>=I-P_const. This raw dimensionless gap is not a fixed physical energy gap after normalization: the root diagonal grows at least N-1.

For any directed marked path alpha from s to t the incidence of its unit edge count j_alpha is B j_alpha=e_t-e_s. Endpoint-equivalent differences are in ker B; an endpoint-charge-mediated energy -<B j_alpha,A^-1 B j_alpha>/2 cannot distinguish them. Actual nested Gamma isometries T_nm satisfy T_mk T_nm=T_nk. A node phase dressing z_m T_nm conj(z_n) telescopes along every route; even an actual BBP endpoint phase gives no holonomy this way. The prime braid V_p S=S^p V_p is flat on endpoints. Ordered intermediate contacts, not just endpoint charge, are needed.

Let H_n have dimension D_n=(n!)², and T_nm the actual uniform suffix embedding from EX-01, TP-01. Write K_1=H_1 and K_j=H_j orthogonal to T_(j-1,j)H_(j-1) for j>=2. In the usual Hilbert direct sum with one norm per macro address, consider the specified vector form

    E(psi)=sum_(n->m) ||psi_m-T_nm psi_n||².

At each address expand psi_n=sum_(j<=n) T_jn x_(j,n). For each edge, orthogonality gives sum_j ||x_(j,m)-x_(j,n)||², with x_(j,n)=0 for n<j. Therefore the associated finite self-adjoint operator is unitarily equivalent to

    direct_sum_(j=1)^N [ L[j:N,j:N] tensor I_(K_j) ].

The j=1 block is the ordinary address Laplacian. Each j>=2 principal block is grounded at earlier addresses, and the root-star edges alone give >=I on its suffix. The unique zero direction is the uniform macro uniform-fiber vector. Raw gap >=1 on its orthogonal complement; actual physical scale not derived. Bare transport and this Hamiltonian preserve the innovation blocks exactly; scalar address-dependent potentials preserve them too. Enlarging the carrier is not activating its hidden sectors. No assertion that this is the unique Hamiltonian forced by arithmetic. Finite exact cylinder-coordinate test uses D_4=576.

## ML-02. Marked arrival-time suffix rotation distinguishes all prime braids

In TP-02's declared instrument, for R=D_m/D_n let l_t(R)=CRT(F_+(t) mod 2^a,t mod R_odd), where R=2^a R_odd and F_+(t)=15 U_t is the inherited binary isometry, F_+(0)=0. Its reductions to divisors are consistent, and it permutes labels modulo R over a full R-clock cycle. Choose an arrival-marked isometry for every edge n->m:

    |a> -> |a> tensor |chi_(l_m(R))>,
    |chi_l>=R^-1/2 sum_(b=0)^(R-1) exp(2pi i l b/R)|b>.

This is an extra chosen phase action using actual clock, not derived from an interaction. Positive sign convention is fixed. In the mixed radix expansion b=sum_(j=n+1)^m (D_(j-1)/D_n)b_j, b_j in 0..j²-1, the mark factorizes into slot j with phase l_m(R)/(D_m/D_(j-1)) per unit b_j. Retain these records coherently. Two paths with common endpoints have overlap (independent of input a)

    prod_j [ j^-2 sum_(b=0)^(j²-1) exp(2pi i b delta_j) ],

delta_j the difference of their slot phases in a common prefix basis. Modulo 1 each factor has magnitude <=1, equality iff delta_j integral (j>=2). Vanishing when j² delta_j integral but delta_j nonintegral is an exact root sum; near orthogonality in finite examples is not a uniform bound.

For prime braid from n>=1 to m=p(n+1), short path n,n+1,m and long n,pn,pn+1,...,m (p>=2). Both have same final-slot phase since clock reductions to m² agree. Penultimate slot j=m-1 is created at m on short path, at m-1 on long path; because m-1>n+1, their phase difference modulo 1 is

    l_m(R_short)/[(m-1)² m²] - l_(m-1)((m-1)²)/(m-1)².

If integral, m² divides l_m(R_short). But gcd(l_m(m²),m²)=m: binary isometry gives v2(F_+(m))=v2(m), and odd component equals m modulo the odd part of m². Consistency gives contradiction. Thus distinct normalized rays, overlap strictly less than 1, for every such braid. No universal lower separation or uniform mixing asserted. Bare composition, endpoint gauges and omission of slot phase all restore blindness. The proof distinguishes instrument-marked routes, not a source-derived physical gauge curvature. In particular a small overlap can mean a record went into the virtual field; it need not be a dissipative selection.

## ML-03. A concrete winding-mediated path Green matrix

Let v_n be the literal zero-seeded cofactor of the canonical proof spine, b=16, j_n(u)=floor(b{v_n+u}) for one common translated origin, D_digit=I-|+><+|. For chosen path interior-occupation weights w_(alpha,n)>=0 normalized to sum 1 (omit paths with empty interior or choose a declared different normalization), introduce carrier coordinate chi in R^N tensor R^b and path forcing

    b_alpha(u)=sum_n w_(alpha,n) |n> tensor D_digit |j_n(u)>.
    A=(L+mu I) tensor I_b, mu>0.

L is native; mass mu, real field, uniform origin and occupation rule are explicitly supplied. Coupling observables on path label Hilbert space are diagonal with entries of b_alpha(u). For normalized c, b(c,u)=sum p_alpha b_alpha(u), p_alpha=|c_alpha|². Independent potential chi^T A chi/2-chi^T b gives chi*=A^-1 b. If each origin is a separate retained sector allowed to relax before averaging, the effective energy is -p^T K p/2, where

    K_alpha,beta=sum_(n,m) w_alpha,n w_beta,m G_mu(n,m) C_nm,
    G_mu=(L+mu I)^-1,
    C_nm=(1-b||v_n-v_m||)_+-1/b.

Proof: C is the integral over u of <D_digit j_n,D_digit j_m>; exact translated-interval overlap on circle. K is a Gram matrix of A^-1/2 b_alpha in L²(du), hence positive. Rational v,L,mu,w give rational entries. G_mu entrywise nonnegative by the discrete minimum principle and row sum 1/mu from L1=0. Average force FIRST rather than after elimination is zero (each digit has uniform origin distribution); the distinction is load-bearing. This is a statistical virtual-field coupling, not a new independent arithmetic observation, and no instantaneous physical causality is implied by static elimination.

For two paths and m=p_L-p_R, write p_L=(1+m)/2. Then induced energy equals a constant minus h m minus A0 m²/2, where

    h=(K_LL-K_RR)/4, A0=(K_LL+K_RR-2K_LR)/4>=0.

This explicitly instantiates FORMARUM's feedback and bias with native data plus the above choices; H0=-J sigma_x remains a supplied mixing term. Symmetry breaking theorem FM-03 needs h=0 (or a justified compensation), otherwise the bias privileges a path. On the actual braid [2,3,6] versus [2,4,5,6], normalized interior contacts, N=6, mu=1, exact replay gives A0≈0.1160108274, h≈0.03576478668. Further apertures and moving-seed/constant-phase controls in receipt. They are not independent evidence of source-specific asymptotic selection; even constant phase can distinguish different occupations through graph geometry. If a physical mixer is projected onto these marked paths its off-diagonal matrix element can be proportional to the record overlap only under a specified code-preserving rewrite interaction; not derived here. Do not replace H0 by an overlap without paying the map and its leakage.

## ML-04. Native Green resolvent sees the selected clock without suppressing the reference by optimization

Take N=2B-1 and shell n=B..2B-1. At shared u put phi_n=D_digit |j_n(u)>/sqrt(B) on shell and zero elsewhere. Then ||phi||²=1-1/b. On constant address projection P, ||P phi||²=(B/N)p_B(u), with p_B(u)=||B^-1 sum D_digit j_n||². Let R_mu=mu(L+mu I)^-1; on constants R_mu=1, on complement spectrum <=mu/(1+mu) by ML-01. Thus

    p_B(u) <= (N/B)<phi,R_mu phi> <= p_B(u)+(N/B)(1-1/b)mu/(1+mu).

Integrate same u to obtain exact resolvent bracket, valid uniformly on every cloud including locks. Choose mu=1/B (calibration, not native physical mass). The error is O(1/B); the new positive normalized Green readout tends to zero iff the canonical full primitive tent does, hence iff pi is base-16 normal for actual source by the proof spine. This is an equivalent criterion, not an estimate. For exact evaluation R_mu=(B L+I)^-1 and averaged readout equals N/B² sum_(n,m on shell) R_mu(n,m) C_nm. Exact rational probe checks B=2,4,8,16. Selecting a different clock vector or changing the kernel to a comparison family invalidates the inference. LC-10's actual long-range signed cross products and TARGET PS remain open. No black hole formation or scrambling is inferred from the positive gap: it projects the declared uniform address mode without proving that the actual source has small overlap with it.
