# Principia Interferentia — quantitative spectral exclusion

Status: paper deductions from the authenticated BBP source, the fixed-return transport in SQ-08, and the prime-birth mesh in BC-02. The selected-source asymptotic upper bound is OPEN. No RH or normality proof is claimed.

Parent: CURVATURA IV, PR #700, c9e3f988e7661bc90ce43af398dc6fa8acea8ab2. In particular inherit the fixed-stratum normality equivalence from PR #698 SQ-07, the spectral replication mechanism of SQ-06, SQ-08's exact transport, and BC-02/03/07/08/09. The quantitative moving-resolution bound and its mesh-adapted cross-count version are the contributions of this note, not claims of priority in the mathematical literature.

## PI-01 — Objects and transport

Fix return separation d>=1, clock stride p>=1 and residue a mod p. Write b=16^p and let I_B be the chronological progression n in [B,2B) with n=a mod p; N=|I_B|. The canonical target is d=16,p=4,a=0, with p=1 as calibration. Keep the original zero-seeded rational recurrence U_0=0, U_n=16 U_(n-1)+r(n) with the original four-pole forcing. Let x=pi/16. In the notation of SQ-08,

    D_n=U_(n+d)-U_n,   V_n={D_n},
    H_n=T_n-T_(n+d),   R_n={(16^d-1)16^n x}={D_n-H_n},
    0<H_n<=delta_B=16d/[(8B+1)(8B+2)(8B+3)]  (n>=B).

Both phase measures are empirical probability measures on R/Z. Denote their Fourier coefficients by W_V(h), W_R(h), with convention e(t)=exp(2*pi*i*t). All estimates below concern the actual ordered stratum, not independent random observations.

Since R_(n+p)=b R_n mod 1, shifting the N-term chronological average by v terms gives

    |W_R(h b^v)-W_R(h)| <= 2 min(v,N)/N <= 2v/N.

The raw-completed discrepancy is

    |W_V(k)-W_R(k)| <= 2*pi*|k|*delta_B.

These bounds hold for all integer h,k and v>=0. Every weak cluster point of the completed shell measures is b-invariant by the v=1 shift bound. SQ-07 supplies the fixed-return/stratum equivalence between Haar convergence of these shell measures and base-16 normality of pi. Do not replace that equivalence by an unproved independence assertion.

## PI-02 — A finite logarithmic amplification inequality

For an integer H>=2 define

    g_H(t)=(1-H||t||)_+,
    J_B(H)=N^(-2) sum_(i,j in I_B) g_H(V_i-V_j),
    E_B(H)=H J_B(H).

Here ||t|| is distance to the nearest integer. Ordered pairs include the diagonal. Let I be a centered arc of length 1/H. On the circle, g_H=H 1_I * 1_(-I), so its Fourier coefficients are H^(-1) sinc^2(pi h/H), with sinc(t)=sin(t)/t and sinc(0)=1. Absolute convergence gives exactly

    E_B(H)=1+2 sum_(k>=1) sinc^2(pi k/H)|W_V(k)|^2 >=1.

For h>=1 and H>=2h let L_h=1+floor(log_b(H/(2h))). The L_h distinct frequencies h b^v, v=0,...,L_h-1, are <=H/2. On that interval sinc^2(pi k/H)>=4/pi^2. Hence

    sum_(v=0)^(L_h-1) |W_V(h b^v)|^2 <= (pi^2/8)(E_B(H)-1).

At every one of these frequencies, the difference from W_R(h) is bounded by 2(L_h-1)/N+pi H delta_B. Apply the triangle inequality for the normalized Euclidean norm over the L_h frequencies:

    |W_R(h)| <= pi sqrt[(E_B(H)-1)/(8 L_h)]
                    + 2(L_h-1)/N + pi H delta_B.             (PI-2)

This is a finite inequality, not a limiting heuristic. It uses actual frequency ancestry and actual chronological endpoints. A nonzero mode replicates across a logarithmic bank. Nothing in this argument requires independence between the bank entries.

If H_B -> infinity with 2<=H_B<=N, then for each fixed h, L_h/log_b H_B ->1, the chronological error tends to zero, and H_B delta_B=O_d(B^-2). Thus

    E_B(H_B)=o(log_b H_B)  ==>  all fixed W_R(h), h!=0, tend to zero.

Weyl's criterion and inherited SQ-07 then give base-16 normality of pi. This is a sufficient estimate only. If along a subsequence |W_R(h)|>=epsilon>0, then along that subsequence

    liminf [E_B(H_B)/log_b H_B] >= 8 epsilon^2/pi^2.

The same conclusion holds with E_B-1 in the numerator. This is the critical logarithmic obstruction; no power saving is needed for this sufficient criterion.

## PI-03 — Prime-birth mesh pays its own local energy

Use exactly the BC-02 prime-birth partition for the stratum. Let L_j be block lengths including the prefix, and Lmax=max_j L_j. Inherit Lmax/N ->0 from BC-02 (PNT in the specified arithmetic progression, with its excluded finite set). Set

    H_B = 2^floor(log_2(N/Lmax)).

For sufficiently large B this is at least 2, tends to infinity and is <=N. The definition is deterministic and does not inspect the real phase distribution. It is not a fitted scale.

Let C_cross(B,H) count ordered pairs in distinct birth blocks with ||V_i-V_j||<1/H. Put A_B=H_B C_cross(B,H_B)/N^2. Split J_B into within-block and cross-block pairs. Since 0<=g_H<=1 and g_H vanishes outside that strict radius,

    E_B(H_B) <= (H_B/N^2)sum_j L_j^2 + A_B <= 1+A_B.

The final inequality is exact: sum L_j^2 <= Lmax N and H_B Lmax<=N. All local blocks, even if maximally locked, cost at most one normalized unit at this moving resolution.

Combining with PI-2 yields

    |W_R(h)| <= pi sqrt[A_B/(8 L_h)]
                    + 2(L_h-1)/N + pi H_B delta_B.            (PI-3)

For any persistent fixed-mode bias epsilon, A_B/log_b H_B has liminf at least 8 epsilon^2/pi^2 along its witnessing subsequence.

The source-selected sufficient attack is therefore

    C_cross(B,H_B) = o(N^2 log_b(H_B)/H_B), for ALL B -> infinity.
                                                               (TARGET PI)
Equivalently A_B=o(log_b H_B). A uniform bound A_B=O(1) would more than suffice. The finite counts in receipt.json do not prove either assertion.

## PI-04 — Direct delivery into the existing fixed signed gate

Write G_B for the nonnegative fixed signed gate in BC-01, with Fourier weights a_h = (1/2)[sinc^2(pi h/(2b))-sinc^2(pi h/2)] for h!=0. The inherited weights are nonnegative, sum to b-1, and a_h<=2b^2/(pi^2 h^2). Thus sum_(|h|>M) a_h<=4b^2/(pi^2 M).

For H=H_B>=2M, let L_*=1+floor(log_b(H/(2M))). Applying PI-3 for each 1<=h<=M, then transporting R back to V, gives the uniform bound

    Q = pi sqrt[A_B/(8 L_*)] + 2 log_b(H)/N + 2*pi*H*delta_B,
    |W_V(h)| <= min(1,Q) (1<=|h|<=M).

Consequently

    0<=G_B<= (b-1) min(1,Q^2)+4b^2/(pi^2 M).                 (PI-4)

For H>=4 choose M=floor(sqrt(H)); L_* grows like half log_b H, so TARGET PI pays the original fixed signed gate. At moderate finite H and large b the bound can be vacuous; it is an asymptotic theorem, not a claim that the canonical p=4 fixtures already contain many resolved ray generations.

## PI-05 — The RH-shaped analytic object: exclusion of poles on the neutral line

For any invariant probability cluster law mu and any positive primitive frequency k (b does not divide k), the ray Dirichlet series

    Z_(mu,k)(s)=sum_(v>=0)|mu_hat(k b^v)|^2 b^(-v s)
              =|mu_hat(k)|^2/(1-b^(-s)),       Re s>0,

has the indicated meromorphic continuation. If mu_hat(k)!=0, it has simple poles at s=2*pi*i*m/log b for every integer m, with residue |mu_hat(k)|^2/log b. If the coefficient vanishes, the function is identically zero (all the putative poles are removable). Every positive frequency has a unique primitive ancestor after removing powers of b. Thus:

    mu is Haar <=> every primitive-ray pole at s=0 is removable.

All shell cluster laws must pass this exclusion test; a single Haar subsequence is not enough. For finite completed shells define the same ray series with W_R(k b^v). On Re s>0,

    |Z_(B,k)(s)-|W_R(k)|^2/(1-b^(-s))|
       <= (4/N) b^(-Re s)/(1-b^(-Re s))^2.

This follows by bounding the difference of squared amplitudes by twice the shift error and summing the geometric derivative. Therefore on any fixed compact subset of Re s>0, a cluster law gives the claimed analytic ray limit.

This is a concrete spectral-exclusion analogue, not an identification with the Riemann zeta function, not an assertion about zeta zero locations, and not a new RH criterion. The line Re s=0 here is the natural geometric-series convergence boundary (changing normalization shifts it). The obstruction consists of poles of nonnegative ray energy, not zeta zeros. PI-2/3 quantify the finite energy that a nonremovable pole would require. They do not prove it cannot occur in the authentic source.
