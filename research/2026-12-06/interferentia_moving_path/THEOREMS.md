# Moving computational paths — a sharp resolution budget

Parent #707 at d8b3f9bd036325ec9e2edf96a689ebe3a798ff14. Authorial direction: use lawful computational paths of pi, not arbitrary carrier lookalikes. This continuation of PF-03/04 quantifies a scale-dependent rewrite and gives an exact sharpness control using the *actual* BBP null relation. It is not a selected-source normality estimate. No change to the original source or literal seed. The complete path quotient PF-02 uses classical Baker independence; the cited theorem was rechecked against Baker's memorial exposition, Section 4, https://doi.org/10.1112/blms.12553. Historical angular/radial and high-frequency radial work: #504 at f3327bdce023fe3f68d4c5431b5a7c2b53dac2ed. This note concerns moving path coefficients, fixed comparison partition, and the inherited critical window.

## MP-01 — A genuine zero-period path is a quantitative clock

Use original P(t)=4-2t^3-t^4-t^5, and Z(t)=8-8t-4t^2-8t^3-2t^4-2t^5+t^6, D(t)=16-t^8. Write f_1=2-t^2, f_3=t^2-2t+2. PF-01 gives I(Z)=int_0^1 Z/D=0 and

    g(t)=Z(t)/D(t)=(1/2)(f'_1/f_1-f'_3/f_3)
         =-t/(2-t^2)+(1-t)/(t^2-2t+2).

In particular, on [0,1],

    |g(t)|<=1,
    0<=g(t)+1=(1-t)[(t+2)/(2-t^2)+1/(t^2-2t+2)]<=4(1-t).

For any polynomial path W use the same literal zero seed and BBP successor. Let D_n^W=U^W_(n+d)-U^W_n for fixed d>=1. Because Z has completed endpoint zero,

    D_n^Z=int_0^1 t^(8n)(1-t^(8d)) g(t) dt,
    |D_n^Z|<=8d/[(8n+1)(8n+8d+1)]<=d/(8n^2)  (n>=1).

For n>=2, put I_n=int t^(8n)(1-t^(8d))(1-t^8)dt. The signed adjacent increment of the null return satisfies

    (2/5) I_n <= D_(n+1)^Z-D_n^Z <= I_n.

Proof: the increment is the integral against -g. With the positive weight t^(8n)(1-t)^2, the extra factor (1+...+t^(8d-1))(1+...+t^7) is nondecreasing in t. Reweighting by an increasing positive function cannot increase the expectation of the decreasing function 1-t (expand the covariance as a two-point integral). The base beta expectation is 3/(8n+4). Hence the weighted average of -g is >=1-12/(8n+4)>=2/5, and <=1. Bounds on the geometric polynomials by 8d and 8, and from below by 8d t^(8d-1) and 8 t^7, give

    128d/[(8n+8d+7)(8n+8d+8)(8n+8d+9)] <= I_n
        <=128d/[(8n+1)(8n+2)(8n+3)].

In particular for B>=max(2,d), B<=i<j<2B,

    d(j-i)/(512 B^3) <= D_j^Z-D_i^Z <= d(j-i)/(4 B^3).    (MP-1)

The lower constant is conservative: the denominator of the lower beta bound is at most (25B)^3 on this range, and (2/5)128/25^3>1/512. This is a strictly oriented, source-derived chronological port. It is not information about the completed endpoint: that endpoint is exactly zero.

## MP-02 — A general finite arrival-charge comparison under moving charts

Use the actual comparison clock from #704/707: fixed d,p,a, b=16^p, N actual sampled indices in [B,2B), original prime-birth blocks, M largest block and H largest dyadic integer <=N/M. Inherited BC-02 gives H->infinity, HM<=N<2HM. Let h_H denote the harmonic number, ell=log H. For an arbitrary finite circular cloud A on the same chronological indices, define c_n(A) as the earlier distinct-block close-pair count at strict radius 1/H,

    S(A)=N^-1 sum_n sum_(j=0)^(c_n(A)-1) 1/(M+j),
    T(A)=S(A)/h_H,
    X_n(A)=log(1+c_n(A)/M)/ell.

Do not conflate T(A) with the BBP future tail. Take q=b^ceil(log_b(2H)), so 2H<=q<2bH, and use half-open equal q-cells. Let p(A) be the histogram and D(A)=log q-H_Shannon(p(A)). No stationarity or original-source hypothesis is needed for the following finite comparisons.

Every earlier observation of the same cell is close, and at most M-1 earlier ones are in the same block. Hence chronological within-cell rank r_n satisfies r_n<=M+c_n. In each occupied cell of load L, ranks are 1,...,L and log(L!)>=L log L-L. Summing gives

    D(A)<=S(A)+1+log(2b).

For the converse, let s_w be the total histogram mass within cyclic cell-index distance <=3b+1 of cell w (duplicates removed). All raw close points lie in this neighborhood, so c_n<=N s_w; each such neighborhood has cardinality J_0<=6b+3, with sum_w s_w=J_0. Comparing a decreasing harmonic sum to its integral,

    log(1+c/M)<=J_M(c)<=log(1+c/M)+1/M.

Subtract D(A)=sum p_w log(q p_w) from the average of the upper bound and apply Jensen to the log ratio. Since N/M<2H<=q, this gives

    S(A)<=D(A)+1/M+log(6b+4).                            (MP-2)

These reproduce the parent HA-02/03 comparisons directly on arbitrary raw clouds, without requiring either cloud to be close to a completed trajectory. Define C_b=2+log(2b)+log(6b+4).

Now take two clouds A,C whose corresponding points are at circular distance <=delta. Each cell in either cloud can be paired to at most

    J=min(q,2 ceil(q delta)+3)

cells of the other. The paired-index empirical law has both conditional cell entropies <=log J. The entropy chain rule therefore gives |D(A)-D(C)|<=log J. Using MP-2 in both directions,

    |S(A)-S(C)|<=log J+C_b,
    |T(A)-T(C)|<=(log J+C_b)/h_H.                       (MP-3)

This is an exact finite information-cost upper bound, not a statement that moving the phase cloud creates or destroys the completed carrier.

## MP-03 — Full critical-window transport, with the same chronological coupling

For either cloud A let L_n be the occupied-cell load at n and define
    Y_n=max(0,log(r_n/M))/ell,
    E_n=max(0,log(L_n/M))/ell.

Then Y_n<=X_n(A), Y_n<=E_n. The log-rank lower estimate in MP-02 gives mean Y_n >=[D(A)-1-log(2b)]/ell. The same neighborhood Jensen bound gives mean X_n(A)<=[D(A)+log(6b+4)]/ell. Also mean(E_n-Y_n)<=1/ell by log(L!)>=L log L-L and the 1-Lipschitz positive-part map. Consequently

    mean |X_n(A)-E_n| <= (C_b+1)/ell.

For the joint cell labels (A,C) on the actual common index, the difference in their log marginal probabilities is the difference of the two conditional log probabilities. Its mean absolute value is <=H(A|C)+H(C|A)<=2 log J. This transports E at cost <=2 log J/ell, because cell loads equal N times marginal probabilities and positive part is 1-Lipschitz. Thus

    mean |X_n(A)-X_n(C)| <= [2(C_b+1)+2 log J]/ell.       (MP-4)

It follows also that the Wasserstein-1 distance between exponent laws satisfies this bound, with an explicit chronological coupling, rather than assuming independent point clouds.

The #705 ZS-06 primitive is defined by the same finite sums on either cloud:

    F_A(u)= M^(s-1)/(N ell) sum_n sum_(j=0)^(c_n(A)-1)(M+j)^(-s),
    s=1+u/ell.

By the parent Riemann-sum error, uniformly on any fixed compact complex u-set K and sufficiently large H,
    F_A(u)=N^-1 sum_n int_0^(X_n(A)) exp(-u v)dv
                    + O_K(1/(M ell)).

The error bound is uniform in the counts c_n<=N. The primitive is Lipschitz in its real upper endpoint, uniformly on K and [0,log(1+2H)/ell]. Combine with MP-4 to obtain

    sup_(u in K) |F_A(u)-F_C(u)|=O_(K,b)((1+log J)/log H). (MP-5)

## MP-04 — Lawful moving BBP rewrites, and their admissible range

For each shell let lambda_B be a rational number, and W_B=P+lambda_B Z. For that shell calculate the *entire* zero-seeded recurrence with the single coefficient lambda_B. This is a family of computational paths, NOT a recurrence whose coefficient is changed each clock. All W_B compute exactly pi/16. Their raw returns satisfy D_n^(W_B)=D_n^P+lambda_B D_n^Z. MP-01 bounds their corresponding circular displacement by

    delta_B <= d |lambda_B|/(8 B^2).

Use MP-02/03 on the same actual partition, NOT a newly chosen mutant mesh. Since q<2bH, the conditional degree bound satisfies log J <= log(1+C_(b,d) H |lambda_B|/B^2)+O_b(1). In particular

    |T(W_B)-T(P)|
      <= [log(1+C_(b,d) H |lambda_B|/B^2)+O_b(1)]/h_H.   (MP-6)

The same numerator controls the locally uniform window-function difference after division by log H, with the constants as in MP-5. Therefore the full limit-field and HA verdict transport for scale-dependent paths if

    log(1+H |lambda_B|/B^2)=o(log H).                   (MP-7)

This extends PF-04 beyond fixed coefficients. One may allow a micro-scale displacement by a subpower number of bins. It does not allow arbitrary growing coefficients, even though the exact period remains unchanged. In particular, the theorem does NOT show that a convenient gauge with small raw charge exists. It gives the admissibility budget for a proposed source-native transformation. The next test in SHARPNESS.md proves why this logarithmic cost is sharp.

Status MP-01–04: DISCLOSED scoped paper deductions (classical entropy identities and beta-integral bounds); source-specific selected TARGET HA remains OPEN. No claim that the signed source comparison supplies independence, normality, or actual RH.
