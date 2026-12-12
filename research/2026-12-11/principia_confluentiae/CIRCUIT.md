# CF-01–03 — The exact vacuum circuit and its reversible analytic mirror

Use b=16, n>=1, s=8n-7, r(n)=4/s-2/(s+3)-1/(s+4)-1/(s+5), U_0=0, U_n=bU_(n-1)+r(n). T_n=sum_(j>=1)b^-j r(n+j). Original BBP evaluation gives alpha=pi/16=sum_(n>=1)b^-n r(n). All random inputs below are explicitly specified mathematical independent fair coins, not assumed physical vacuum degrees of freedom.

## CF-01. Exact positive integer-only coin circuit (PROVED LOCAL; overlap with #893)

The literal positive split is r(n)=6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)]. It follows by partial fractions, or by expanding the numerators after subtracting fractions. Each term positive and decreasing. In one independent fair hexadecimal bank, K is the number of zeros before the first nonzero mark. P(K=k)=15/16^(k+1). Use a separate independent uniform ticket 0..14 to choose j=3,4,5 with multiplicities 6,4,5. Draw integers a in {0,...,s-1}, c in {0,...,s+j-1}, independently, where n=k+1. Accept A iff a=c=0. The branch probability is 1/[s(s+j)], so q_k=P(A|K=k)=r(k+1)/15. Thus

    P(A,K=k)=16^(-k-1) r(k+1),   P(A)=alpha.

No pi-valued comparator or stored digits are inputs. Exact finite uniform integers are implemented by reading ceil(log2 m) bits and rejecting values >=m, with m=1 requiring no bits. Each attempt succeeds with probability >1/2, so expected bits <=2ceil(log2 m). K has finite mean 1/15, and log(8K+6) has finite mean (bounded by an affine function of K); the whole sampler halts almost surely and has finite expected bit consumption. The independent.py implements this version and tests literal scripted branches, including ticket rejection. An efficient variant uses a dyadic comparator for the rational q threshold (expected <=2 bits, since at most one cylinder undecided at every depth) and reuses the first nonzero mark as the ticket, as #893 independently does with five beta channels. The separate-bank variant is retained for CF-04; do not apply its clock-only obstruction to the full stream.

Exact tail and head:

    P(A|K>=n)=T_n,
    16^n P(A,K<n)=U_n,
    16^n P(A)=U_n+T_n.

The first follows by conditional geometric law; the second by finite geometric weighting, and the last is disjoint union. T_n=(15/16)q_n+T_(n+1)/16. This is a source-correct causal probability conservation identity, not a physical energy equation. The clock-only filtration F_n reads n digits of the K bank, and conditional P(A|F_n)=q_k on each cylinder with first nonzero at k+1<=n, T_n on the all-zero cylinder. On the latter the next martingale increment splits q_n vs T_(n+1). Its unconditional squared norm is 16^-n(15/256)(q_n-T_(n+1))^2 by the conditional two-point variance formula. Orthogonal increments give exact conservation of explained plus residual variance. The remaining auxiliary noise is not erased.

In L² of this fair-bit space let |0>=1, P_A multiply by 1_A. Then <0|P_A|0>=||P_A|0>||²=pi/16 and Var_0(P_A)=alpha(1-alpha). "Vacuum observable" here means a bounded orthogonal projector with declared preparation, not physical Hamiltonian energy. The exact pi information is in the arithmetic gate choice; noise supplies measure.

## CF-02. Reversible BBP-to-geometric probability transport (PROVED LOCAL)

Construct a continuous realization of the same clock/acceptance law. Independent t,u uniform on [0,1]. Partition u into I_k=[1-16^-k,1-16^(-k-1)), length w_k=15/16^(k+1). Write
    g(t)=4-2t³-t⁴-t⁵=(1-t)(4+4t+4t²+2t³+t⁴),
    a_k(t)=16^(-k-1) g(t)t^(8k),
    f(t)=sum_k a_k(t)=g(t)/(16-t^8).
On I_k accept iff u is in its initial subinterval of length a_k(t) (a_k/w_k=g t^(8k)/15). This has the same joint (K,A) law as CF-01 because integral t^(8k) g=r(k+1). This is equality of marked laws, not a claim that the underlying integer draws equal the continuous coordinates on each sample.

At each fixed t in (0,1), let l_k=left endpoint of I_k, A_k=sum_(j<k)a_j, R_k=sum_(j<k)(w_j-a_j). Translate accepted segments by
    v=A_k+(u-l_k)
and rejected segments by
    v=f(t)+R_k+(u-l_k-a_k).
Both maps are translations on their respective pieces, whose images partition [0,f(t)) and [f(t),1) in K order. They form a measurable bijection a.e. preserving dt du, with inverse recovered from segment indices; the entire original t,u (and K) can be recovered. Endpoints and t=0,1 exceptions are null. The exact remaining accepted length is
    sum_(k>=n)a_k(t)=16^-n t^(8n) f(t).
It is not a single clock cylinder after rearrangement.

Flatten the subgraph {v<f(t)} by a second a.e. invertible map:
    accepted: x=integral_0^t f(s) ds, y=v/f(t);
    rejected: x=alpha+integral_0^t (1-f(s)) ds, y=(v-f(t))/(1-f(t)).
Since 0<f(t)<1 for t in (0,1), both horizontal integrals strictly increase. Jacobian determinant is 1 on the interiors, or measure preservation follows directly by integrating the rescaled conditional vertical interval. Inverses are the corresponding cumulative-function inverses and affine vertical reconstruction. This maps the event exactly to {x<alpha}, retaining the entire noise coordinates under its inverse. Thus the BBP event is measure-isomorphic to a one-threshold event. A corresponding flattening for c(t)=sqrt(1-t²)/4 maps the quarter-circle-under-graph event, of area pi/16, to the same threshold. Compose the BBP map with the inverse geometric map for an exact reversible coupling of the two pi observables. BBP evaluation and elementary circle area establish their equal total mass; the transport does not purport to independently prove BBP from geometry.

Important: the first map rearranges conditional accepted/rejected slices across K intervals, and the second mixes the integration coordinate into x. Neither is asserted to preserve the K prefix filtration or to conjugate a radix shift. CF-04 gives the precise obstruction for the separate-bank clock. The causal arithmetic identity remains marked; probability transport is not chronological transport. The map is an exact analytic mathematical correspondence, not a physical preparation procedure or free reversible implementation with bounded finite cost.

## CF-03. Quantitative late-clock vacuum law (PROVED LOCAL)

In CF-02 condition on A and K>=n; put a=8n+1 and L=K-n. The t density is t^(8n) f(t)/T_n. Factor f=(1-t)h(t) with
    h(t)=(4+4t+4t²+2t³+t⁴)/(16-t^8).
The numerator increases from 4 to 15, denominator decreases from 16 to 15. Thus h increasing, h(1)=1; derivative on [0,1] is nonnegative and <=22/15+120/225=2. Therefore 0<=1-h(t)<=2(1-t). Integrating against t^(a-1)(1-t) gives
    B(a,2)-2B(a,3) <= T_n <= B(a,2),
    B(a,2)=1/[a(a+1)], B(a,3)=2/[a(a+1)(a+2)].
The exact T_n asymptotic is 1/(64n²). This beta bracket is compatible with existing source-tail instruments.

Let beta_a be Beta(a,2) probability law. The actual t law is density h/E_beta h relative to beta_a. Since E_beta(1-h)<=4/(a+2), TV (half L1) of this tilt from beta_a is <=[1-E h]/E h<=4/(a-2) for n>=1: use |h-E h|<=|1-h|+|1-E h|. Also E_t(1-t)<=E_beta(1-t)=2/(a+2) by the opposite monotonicities of h and 1-t (covariance <=0, from the independent-pair covariance identity).

Given t,A,K>=n, the L law on nonnegative integers is (1-p)p^l, p=t^8/16, by exact summation of a_(n+l). Compare to Geom(15/16), with continuation q=1/16. Couple continuation decisions with shared uniforms: discrepancy probability <=sum_(j>=0)q^j(q-p)=(q-p)/(1-q)=(1-t^8)/15<=8(1-t)/15. Combining conditional and marginal TV, the joint actual law differs from beta_a × Geom(15/16) by at most
    min(1,4/(a-2)+16/[15(a+2)]).
Under beta_a, the density of V=a(1-t) is (a+1)/a * v (1-v/a)^(a-1) on 0<=v<=a. It converges pointwise to v exp(-v), and dominated convergence applies for a>=2 via 2v exp(-v/2). Hence (a(1-t),L)|A,K>=n converges in distribution (in fact TV under the rescaling) to independent Gamma(shape 2, rate 1) × Geom(15/16). The limit concerns conditioned *vacuum variables*; the original deterministic BBP clock orbit has not been randomized. It is not a normality theorem. Positive smooth endpoint shadows, including the stronger #893 V-05 construction, can share this asymptotic behavior while having nonnormal total. Next: seek a source-bound relation between these actual conditional gate distributions and selected phase alignment; no such relation is assumed.
