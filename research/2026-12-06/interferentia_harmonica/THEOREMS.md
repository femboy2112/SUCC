# HARMONICA — discrete successor units and chronological entropy

Authorial direction (2026-12-06, corrected in follow-up): the normalized differential units must grow faster than the logarithmic arithmetic concentration. Euler–Mascheroni suggests comparing discrete successor sums with their continuous logarithmic units. Parent #703 at 22eecd1b79272c26d705fbfae5961f65baeec568. Credit #703 AC-06–10 (moving-mesh entropy amplification), #702 PI-03/06–07 (actual birth mesh, signed counts and hostile controls), #700 BC-02/08–09 and #698 SQ-07/08. No historical definition, source contract, or claim status is changed. These are paper deductions using classical information inequalities and the inherited results, not a claim of world priority or a proof of selected-source normality.

## HA-01 — Actual chronology and harmonic successor

Fix d,p>=1 and residue a (canonical d=16,p=4,a=0; p=1 calibration). Keep the original zero-seeded four-pole BBP forcing:

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16 U_(n-1)+r(n),
    V_n={U_(n+d)-U_n}, R_n={(16^d-1)16^n pi/16}.

The inherited SQ-08 signed positive tail H_n gives V_n={R_n+H_n} with 0<H_n<=delta_B=16d/[(8B+1)(8B+2)(8B+3)] on [B,2B). Pair circular distances differ by <=delta_B. On the ordered I_B={n in [B,2B): n=a mod p}, put N=|I_B|, b=16^p, and keep exactly BC-02's source-defined birth partition. Write M=max L_j for its largest block length, H=H_B=largest power of two <=N/M. Hence HM<=N<2HM, H->infinity and H<=N. Do not confuse the scale H with the tail H_n or Shannon entropy.

For each arrival n let c_n be the number of earlier sampled points in DISTINCT earlier birth blocks at raw circular distance strictly <1/H. The initial block has c_n=0. PI-06 splits c_n=c_n^++c_n^- and recovers both counts from actual fresh-prime oriented tent mass residues. The selected scalar of AC-06 is A_B=2H sum_n c_n/N^2. All counts and the chronology are retained, not averaged over alternative seeds.

Let harmonic numbers h_j=sum_(i=1)^j 1/i, h_0=0, and define

    J_B(n)=h_(M+c_n-1)-h_(M-1)=sum_(j=0)^(c_n-1) 1/(M+j),
    S_B=(1/N) sum_n J_B(n),   T_B=S_B/h_H.

If c_n=0 the sum is empty. A single unit successor c->c+1 changes its charge by exactly 1/(M+c). J_B(n)=psi(M+c_n)-psi(M), with psi the digamma function. The denominator h_H=psi(H+1)+gamma=log H+gamma+O(1/H). DLMF 5.4.14, 5.11.2: https://dlmf.nist.gov/5.4.E14 and https://dlmf.nist.gov/5.11.E2. For all positive integer M and c>=0, comparing a decreasing reciprocal function to its integral gives

    log(1+c/M) <= h_(M+c-1)-h_(M-1)
       <= log(1+c/M)+1/M-1/(M+c).                          (HA-1)

The additive gamma correction alone supplies no asymptotic saving. The important change is the ORDER of operations: apply a diminishing discrete charge to EACH incoming point, then average. This is a dimensionless information quantity, not physical energy.

## HA-02 — Exact chronological rank identity and gamma cancellation

Take m=ceil(log_b(2H)), Q=b^m, so 2H<=Q<2bH. Let W_n=floor(Q R_n), with R_n in [0,1), cell loads L_w>=0 and empirical p_w=L_w/N. Write D_m=log Q-H_Shannon(p)=log(Q/N)+(1/N) sum_(w:L_w>0) L_w log L_w. Let rank r_n=1+# earlier i in the SAME completed cell. Within an occupied cell of load L the ranks are exactly 1,...,L, so interchanging the two finite sums proves

    sum_(j=0)^(L-1) h_j = L(h_L-1).
    D_m = log(Q/N)+1-gamma + (1/N) sum_n h_(r_n-1)
                - (1/N) sum_(w:L_w>0) L_w e_(L_w),        (HA-2)
    e_l=h_l-log l-gamma,    0<e_l<1/l.

The error bound follows from e_l=sum_(k=l)^infty [log(1+1/k)-1/(k+1)]; its positive terms are strictly smaller than 1/k-1/(k+1). This gives an exact finite discrete-entropy ledger, including the support-dependent residual < (# occupied cells)/N. Neither gamma nor the +1 is a fitted parameter.

For sufficiently large B, H delta_B<1/2. Any two same-cell completed phases have distance <1/Q<=1/(2H), hence raw distance <1/H. There are at most M-1 earlier indices in n's own birth block; all remaining earlier same-cell points occur among the c_n. Thus r_n<=M+c_n. Use monotonicity of h and

    h_(M-1)=log M+gamma+e_M-1/M.

Substitute into HA-2, paying both corrections:

    D_m <= log(QM/N)+1+S_B -(1/M-e_M)
                    -(1/N) sum_(w:L_w>0)L_w e_(L_w)
        <= log(2b)+1+S_B.                                (HA-3)

The gamma terms cancel EXACTLY. This is not a claim that Euler's constant equals zero or that its arithmetic nature resolves normality.

## HA-03 — Converse: the arrival charge is a bounded-distortion entropy instrument

Any raw close pair has completed distance <1/H+delta_B<=3/(2H). In Q-cell coordinates, the circular index distance is <=ceil(3Q/(2H))+1<=3b+1. Let F(w) be the neighborhood of cyclic cell indices at distance <=3b+1 (duplicates removed), with cardinality J<=min(Q,6b+3). Put s_w=sum_(v in F(w)) p_v. By symmetry of this neighborhood sum_w s_w=J. Every n in cell w has c_n<=N s_w. HA-1 gives

    S_B <= 1/M + sum_(w:p_w>0) p_w log(1+(N/M)s_w).

Subtract D_m=sum p_w log(Q p_w). Jensen's inequality for log gives

    S_B-D_m <= 1/M + log[(# occupied cells+(N/M) sum_(w:p_w>0)s_w)/Q]
             <= 1/M + log(1+J)
             <= 1/M + log(6b+4),                         (HA-4)

using N/M<2H<=Q. Thus the two quantities differ by a uniformly bounded additive amount for fixed b, even on nonstationary finite clouds. Constants are intentionally conservative. This does NOT assert that any finite sample has no entropy bias, nor does it identify Shannon entropy with quadratic collision energy.

## HA-04 — Normality transfer at moving depth; weaker selected-source target

Use AC-07's finite chronological entropy subadditivity at the SAME starts. For fixed k<=m, q=floor(m/k), and m/N<=1/2,

    D_k <= [S_B+1+log(2b)]/q
         + h_2(m/N)+(m/N)k log b,                         (HA-5)

where h_2 is binary entropy. The proof is the parent coupling of the disjoint consecutive k-word marginals, each shifted by <=m positions in the N-start shell, followed by subadditivity; no independence of word blocks. Since m~log_b H, H->infinity, m=O(log N), and h_H/log H->1, the new target is

    T_B=S_B/h_H ->0 for ALL integer B->infinity.           (TARGET HA)

Then D_k->0 for every fixed k; Pinsker gives uniform fixed word laws and Haar convergence of the completed return-stratum measures. Inherited SQ-07/UD-08 gives base-16 normality of pi (and pays the fixed signed gate). Conversely HA-3/4 prove TARGET HA iff D_m/log H->0 at this growing depth; this is not generally equivalent to ordinary normality at a prescribed growing scale.

The old sufficient TARGET AC implies TARGET HA: HA-1 and Jensen give

    S_B <= 1/M + log(1+(1/(NM)) sum_n c_n)
         = 1/M + log(1+(N/(2HM)) A_B)
         <= 1/M + log(1+A_B).                            (HA-6)

The strict separation in HOSTILE.md shows the converse fails even on same-forcing changed-seed chronological carriers, not merely isolated clouds. No new source upper bound is asserted. The known selected-source all-B quantifier remains load-bearing.

## HA-05 — Exact harmonic transform of the exceptional arrival profile

Define E_B(j)=#{n in I_B: c_n>=j}. By finite sum exchange,

    S_B=(1/N) sum_(j=1)^(N) E_B(j)/(M+j-1).                (HA-7)

The harmonic successor is the correct unit of this tail-profile transform. For fixed epsilon>0 let

    F_B(epsilon)=N^(-1) #{n: c_n>M H^epsilon}.

Every such arrival has charge >=log(1+H^epsilon)>=epsilon log H. All arrivals satisfy J_B(n)<=log(1+N/M)+1/M<=log(1+2H)+1. All nonexceptional arrivals satisfy J_B(n)<=epsilon log H+log2+1. It follows exactly that

    epsilon F_B(epsilon) log H <= S_B
    S_B <= (1-F_B(epsilon)) (epsilon log H+log2+1)
                      + F_B(epsilon)(log(1+2H)+1).

Consequently TARGET HA iff for EVERY epsilon>0, F_B(epsilon)->0 along ALL B. Proof: first direction divides the lower bound by log H; reverse takes limsup using the upper bound, then epsilon down to 0. There is no required decay rate in B or H for the exceptional fraction. This genuinely relaxes AC-10's sufficient quantitative exception budget O(H^(-1+epsilon/2)).

If D_k>=eta>0 along an infinite shell subsequence, HA-5 implies liminf S_B/log H>=tau=eta/(k log b)>0 along it. For any 0<epsilon<tau<=1, the upper estimate above implies

    liminf F_B(epsilon) >= (tau-epsilon)/(1-epsilon).

The persistent spectral witness in AC-08 yields eta>=epsilon_mode^2/8 for an appropriate fixed k. Thus nonnormality forces a POSITIVE FRACTION of heavy arrivals on some witnessing subsequence, not just a large quadratic aggregate. This is the new arithmetic offensive: exclude prevalence rather than pay the full magnitude of all rare resonances.

## Status

HA-01–05: scoped paper proofs; HA-06/07 in ARITHMETIC.md (source digamma calibration and conditional fresh-prime exceptional lift bound); HA-08 in HOSTILE.md (strictness and locked controls). TARGET HA, TARGET AC, G_B=o(1), R0, pi normality and RH remain OPEN at the selected zero seed. The new instrument does not make the literal seed typical. Source identity and real winding are indispensable.
