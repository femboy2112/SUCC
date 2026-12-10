# SS-04–05 — Observer-relative causal complexity spectroscopy

## SS-04. Common-state spectrum (DISCLOSED; classical finite Hilbert geometry)

On a fixed finite sample space with normalized empirical inner product <u,v>=E conjugate(u)v, let a_j,f_j be unit-norm primary and complementary columns, j=1..m. Here a_j is conjugate of the actual primary phase so <a_j,f_j> is the *oriented bilinear* echo, not the wrong Hermitian pairing. Let w_j>=0 sum to one; define synthesis operators A e_j=sqrt(w_j)a_j and F e_j=sqrt(w_j)f_j. For rank r projection P define E_A(P)=||PA||_HS², E_F(P)=||PF||_HS², epsilon_F(P)=||(I-P)F||_HS. These are boundary/observer-specific. Singular values of F give an exact best shared linear state aperture: min_{rank P<=r} epsilon_F(P)²=sum_{k>r} s_k(F)² (diagonalize FF* and use 0<=diagonal(P)<=1 with trace<=r). They are not universal nonlinear complexity nor probability of truth.

For every P (even chosen from the entire tape),

    sum_j w_j |<a_j,f_j>|
      <= sqrt(E_A(P) E_F(P)) + sqrt((1-E_A(P))(1-E_F(P)))
      <= sqrt(E_A(P)) + epsilon_F(P).

Proof split both columns by P, cross terms zero, apply Cauchy-Schwarz to each sum. The first bound is more informative if both energies known. Let lambda_i(A*A) be decreasing eigenvalues, L_r=sum_{i<=r}lambda_i. E_A(P)<=L_r by the same diagonal argument, so in particular for top-r F subspace,

    sum_j w_j |<a_j,f_j>| <= sqrt(L_r)+sqrt(sum_{k>r} s_k(F)²).   (SS-GATE)

This is a **shared-state** bound; a separate adaptive predictor for each j is not a single rank-r instrument unless their combined span has rank <=r. It does not require independence of P and the actual tape. The weighted signed sum can be smaller than the absolute upper bound; do not require each channel to vanish when signed cancellation suffices.

Uniform weights and |<a_i,a_j>|<=delta for i≠j imply

    L_r <= min(1, r/m + sqrt(r) delta).

Indeed A*A = I/m + E, ||E||_HS<=delta. For r<=m, sum of r largest deviations <=sqrt(r)||E||_HS; r>=m use one. More generally max w_j<=C/m implies trace of top r diagonal <=Cr/m and offdiagonal Frobenius <=delta. For arbitrary weights exact diagonal top-r sum + sqrt(r)||offdiag||_HS works. A finer measurement uses actual Gram eigenvalues rather than the worst-pair delta; no phase-blind replacement of signed pair sum. If columns of F exactly match a_j, mean echo=1 and any shared rank r with residual <=epsilon must satisfy sqrt(L_r)>=1-epsilon. Orthogonal unit columns achieve the sharp L_r=r/m, so a fixed-dimensional common state cannot represent a fully aligned growing bank. Finite projection can be selected after seeing the sample: this theorem is algebraic, not an out-of-sample generalization theorem. Learning causal policy from future observations still requires paid access and held-out replay.

Spectroscopy report at each aperture: physical clock and source provenance; phase/transport orientation; P rank; singular spectrum or certified tail bounds; primary leakage L_r; complementary residual; exact signed echo/Green interaction; cost of constructing/encoding the basis and any future data. Under unitary basis transport singular values and projection errors invariant; under Gamma mirror rank is invariant by CO-02, but singular values in the bare Hilbert metric need not be invariant under nonunitary similarity. To compare spectra transport the inner product as well (G is unitary between the corresponding weighted spaces), or retain both raw and adjusted spectra. A low static rank says nothing about delayed memory (CO-04). Compressionis's block Hankel rank (exact LTI memory) and this column-spectrum rank (finite common predictor) are distinct instruments.

## SS-05. Native complementary winding: an adaptive common-state sufficient gate (CONDITIONAL, proof)

Use exact Communionis CM-05 source: b=16, R=15U, N=2B+1, R_N=A/q reduced odd; Q=complete 3,5-primary divisor of q, E=q/Q; c=[A E^-1]_Q, u=[A Q^-1]_E, z=(A-cE-uQ)/q, w=[z+c Q^-1]_(b^B). For t=1..B, P(t)=[c b^-t]_Q/Q and F(t)=[w]_(b^t)/b^t. Actual selected echo at fixed h≠0 and d>=1 uses ell=h(b^d-1), a_d(t)=conjugate(e(ell P(t))), f_d(t)=e(ell F(t)). Their pairing differs from actual completed orbit echo by O((d+|h|)/B) with both endpoints paid, as in CM-05. Never substitute independent marginals or delete z.

Fix H=floor(B^kappa) with 0<kappa<1, and any normalized lag weights max w_d<=C/H on 1<=d<=H (e.g. rectangular triangular weights for the van der Corput/CM-STEADY band, shift H by one as needed). For d>d', primary product a_d conjugate(a_d') is the primary echo at gap d-d' evaluated at t-d' (possibly conjugated); this follows exactly from b^d' P(t)=P(t-d') mod1 on the extended modular clock. CM-TILT applies to any consecutive interval of length <=B and |h|(d-d')<=B^(1-epsilon) eventually (fixed h, kappa<1); hence delta_B=O_h(B^-1/6 log(2B)). This recovers the uniform Gram hypothesis on the whole sublinear lag bank without selecting the complement. It uses inherited depth and incomplete-sum bounds, not a fresh proof of those arithmetic inputs. Compare J1's common-record projection argument; here the space is any shared linear subspace and the error is its approximation to the actual complement, not only a finite-record conditional expectation.

For any r_B and rank-r_B common P_B,h, possibly adaptively selected using the complete source,

    sum_d w_d |E_t e(ell(P(t)+F(t)))|
      <= sqrt(min(1,C r_B/H + sqrt(r_B) delta_B))
         + epsilon_{B,h},                                         (SS-NATIVE)

where epsilon_{B,h}²=sum w_d ||(I-P_B,h) f_d||². In particular if r_B=o(min(H,B^(1/3)/log² B)) and epsilon_{B,h}→0 for every fixed nonzero h along all dyadic B, then pi is base16 normal. Proof: apply SS-GATE, pay O((H+|h|)/B) uniformly over the lag bank, and use the inherited rectangular CM-STEADY scalar/van der Corput bound on the completed orbit: |W_B(h)|² <= O(1/H+H/B)+ weighted real echo. Hence W_B(h)→0 for fixed h. Summing dyadic shells gives global Weyl, and multiplication by 15 in the scaled beta=15pi/16 orbit is equivalent to normality by the inherited fixed-point displacement/van der Corput argument (or prove: if all Fourier means of 15x vanish, for arbitrary k the correlations e(k(16^d-1)x) vanish since 15 divides 16^d-1; apply van der Corput with fixed lag and then lag horizon→infinity). Conversely normality implies neither low common rank nor approximate predictability; the inequality is sufficient, not an equivalence.

Necessary complexity in a biased shell: if the weighted signed echo has real part >=eta>0 (persistent Weyl bias supplies such witnesses after paying errors, CM-06), then for every rank-r common predictor with epsilon<=eta/2, Cr/H+sqrt(r)delta_B >= eta²/4. Thus r=Omega_eta(min(H,B^(1/3)/log² B)) when the inherited delta_B estimate holds. This is a genuine cost lower bound for collective prediction, including adaptive basis selection, not an arithmetic proof that the selected tape has low rank. Distinct per-lag narrow bandwidth bound CM-07 is neither assumed equivalent nor replaced. Finite lock control has high echo and must incur this cost or residual. Even high common complexity is compatible with small signed correlation; never equate rank with normality.

Status: mathematical conditional route proved; the essential source-specific premise (small common complementary tail at growing apertures, or alternative cancellation of the high-rank residual) is OPEN. SS-NATIVE is a next discriminator: test a growing shared basis chosen from past legitimate records, then measure residual on a disjoint clock holdout with the original winding. To prove asymptotics need a uniform analytic bound, not finite extrapolation.
