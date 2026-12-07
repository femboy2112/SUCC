# GO-04–06 — Shared delayed mask, genuine structural resonance and global reference law

Keep GO-01 and #736 SW-06–08. Credit parallel #732 PAIRED_NORMAL_STREAMS/TWO_CORRECTIONS and #735 LAG_INFORMATION: they use a fixed successful scalar-twin tape whose correction undergoes radix multiplication and derive paired entropy and timing decoders. Here the actual #736 moving same-period null gauge has a marker which changes slowly at adjacent clocks, rather than an independently selected or radix-advancing mask. The resulting multi-time reference has a different resonance module.

## GO-04. Actual source-selected off-resonance cancellation on growing lag banks

Use the single deterministic selection j_B from SW-06, with

    1<=j_B<=L_B=max(1,floor(B/(1+floor(log_2 B))^2)).
    M_n=frac(j_B xi_n),
    H_(n,t)=frac(Q D^P_(n+4t)+j_B xi_(n+4t)), t>=0.

Every H here uses the SAME B, Q, ell and chosen chart coefficient through its entire actual source computation. Do not reselect the gauge or shell at the next tick. From GO-1/3 and the actual return tail,

    H_(n,t) = beta^t S_n^*+M_n+epsilon_(n,t) mod1,
    |epsilon_(n,t)| <= d Q/B^3+j_B t/B.               (GO-5)

The small error is a specified real lift: the positive BBP return tail times Q, plus the signed change of j_B xi. This uses the authentic completed return; no guess about real digit carries or local statistical independence.

Fix a finite strand rank m and use exactly the #736 SW-06 conditioning label Gamma=(Lambda, A_1,...,A_m,A_0), including the delayed original raw return bin A_0=floor(q frac(D^P_(n+ell))) at its moving q=beta^floor(kappa_m log_beta B). Let M_q=floor(q M_n), and t_B=TV(P_(Gamma,M_q),P_Gamma x Uniform_q). Inherit SW-10:

    t_B log q ->0

for each fixed m on the actual selected clocks (no re-proving the parent Weyl bounds here). In particular the marker is asymptotically uniform even conditional on the retained raw output bin and atom labels.

For any signed integer vector (k_0,...,k_R) define the two exact integer totals

    L=sum_t k_t,  K=sum_t k_t beta^t,  H=sum_t |k_t|.

Let A be ANY complex Gamma-measurable function with |A|<=1, even varying with B. GO-5 and |e(x)-e(y)|<=2 pi |x-y| give

    |E_B A e(sum_t k_t H_(n,t))
       - E_B A e(K S_n^*+L M_n)|
          <=2 pi H(dQ/B^3+j_B R/B).                  (GO-6)

If L=0 this is already the desired signed transport identity, with the exact selected original phase still on the right. If L is not divisible by q, approximate S_n^* by A_0/q (circle error <=1/q+d/B^3) and M_n by M_q/q (error <=1/q). The reference conditional mean of e(L M_q/q) is zero. The actual-vs-reference expectation costs at most 2 t_B. Consequently

    |E_B A e(sum_t k_t H_(n,t))|
       <=2 t_B + 2 pi [ H(dQ/B^3+j_B R/B)
                       +|K|(1/q+d/B^3)+|L|/q ].      (GO-7)

For each fixed m, bounded H and R<=floor((1/2)log_beta q), this bound goes to zero uniformly for all vectors with L!=0 and all such A. Indeed |K|<=H sqrt(q), q is a fixed positive small power of B up to its floors, Q<=B^2, and j_B R/B=O(1/log B). The bound needs neither output normality nor residual independence. This is a new ACTUAL selected-source cancellation result for the stated off-resonant multi-time modes. It applies to a slowly changing comparison gauge with exact source support; not to the entire genuine unmasked output.

## GO-05. Complete fixed-time normal reference and the structural third-order resonance

For any fixed R>=1 and any sequence of shells on which the completed S^*_n law tends weakly to mu, GO-6/7 with A=1 prove that the multi-time record (H_(n,0),...,H_(n,R)) converges in law to

    s~mu, u~Haar(T), independently,
    (s+u, beta s+u, ..., beta^R s+u) mod1.             (GO-8)

Indeed its character with integer vector k has mean 0 if L!=0, otherwise E_mu e(Ks). These characters determine the law on the finite torus. The word "independent" refers to this proved limiting comparison model, not to randomized physical clock samples. The actual mu remains source-selected and unknown. It is beta-invariant by endpoint shifts.

Under the hypothesis of normality, mu=Haar, and the GLOBAL reference of R+1 comparison readings is the pushforward of Haar(T^2) by the integer map with rows (beta^t,1). For R>=1 its image has two-dimensional torus support (the first two rows have nonzero determinant beta-1, and later rows are integer combinations of them). Its exact Fourier response is

    reference coefficient = 1 if L=K=0, else 0.

Any two readings at distinct times i,j are jointly Haar under this reference: the matrix with rows (beta^i,1), (beta^j,1) has nonzero determinant and is a surjective torus endomorphism. The finite grid analog can fail because that determinant may not be a unit modulo the grid denominator; the q=17 control explicitly demonstrates this. Classical background: character uniqueness and integer torus maps, e.g. https://personalpages.manchester.ac.uk/staff/charles.walkden/ergodic-theory/lecture14.pdf ; the above elementary Fourier argument proves the particular reference law.

For three consecutive sampled clocks the exact reference resonance is

    beta H_0-(beta+1)H_1+H_2 = 0 mod1.                (GO-9)

The corresponding signed character has empirical mean ->1 on the actual original moving charts by GO-5/6, WITHOUT assuming normality. It is nontrivial and genuinely uses three readings. Under normality their pair marginals are all Haar. Thus a perfect third-order interaction here is not an output-normality witness at all: it is an unavoidable consequence of the observer's common mask and radix history. Treating the readings as three independently Haar states is an incorrect null model even if pi is normal.

More generally the actual difference from the correct normal reference is confined to

    L=0, K!=0; coefficient E_mu e(Ks).

This is the frequency-level separation of structural versus arithmetic defect. The same-word signed test must be transported through the shared history, not judged against unrelated marginals. Coherent-lock mu=delta_0 and normal mu=Haar have identical single-port Haar marginals and agree on every structural resonance. They differ on the balanced, nonzero K modes.

## GO-06. Two unpaid delayed reads give a global normality verdict without reading the replay correction separately

For the first two coordinates of GO-8, take the unimodular reparameterization

    (H_0,H_1) -> (H_0,H_1-H_0) = (s+u,(beta-1)s).

The first coordinate is Haar and independent of s, so the pair law in these coordinates is exactly Haar x [beta-1]_*mu. Therefore the pair is jointly Haar iff [beta-1]_*mu is Haar. In the latter case the finite covering sends any Haar-null set to a Haar-null set; mu is absolutely continuous, and beta-invariance forces Haar as in GO-03. The converse is immediate.

Thus pi normality is equivalent to joint Haar convergence of the two consecutive sampled delayed comparison readings on all shells. Equivalently their actual signed difference H_(n,1)-H_(n,0) must be equidistributed. GO-5 also gives this directly as a uniform o(1) perturbation of (beta-1)S_n^*. It holds for any j in the permitted range, even without selecting j_B, for the signed difference; the individual/multi-time off-resonance law uses the actual SW-06 selection.

This two-tick global observer reconstructs the required finite-cover quotient of the true output without separately observing the correction at full resolution. It does NOT estimate that quotient's law. The remaining balanced-frequency test is exactly the selected arithmetic question. Credits: related but distinct integer replay timing decoders in #732 and #735. No priority or general physical observer-disturbance claim.

Status: GO-04 actual off-resonance saving is a paper consequence of SW-06's named conditional TV certificate and exact original/null tail bounds. GO-05/06 are fixed-time measure/character deductions. No all-mode resonant saving or proof of normality.
