# MP-05 — Sharp false cancellation from the authentic zero path

This control uses the genuine Z path of PF-01, not a free unrelated perturbation. Its completed endpoint remains identically zero. The original prime-birth partition is retained as the comparison clock; no claim that the null path's own prime births equal that partition. Write H=2^k, B>=max(2,d). For fixed real 0<=alpha<=1 (rational values suffice) put

    R=2^floor(alpha k),
    lambda_B=(B^2/d) R/H.

These coefficients are rational. At each shell evaluate the zero-seeded path W_B=lambda_B Z with the coefficient fixed throughout that recurrence. It computes zero at every B. This deliberately differs from applying the canonical source P or a fixed algorithm for zero.

By MP-01 the raw unwrapped difference for i<j is bounded above by R(j-i)/(4BH), below by R(j-i)/(512 BH). The entire phase span is <=R/(4H)<=1/4, so all circular pair distances in this cloud equal their unwrapped differences. There is no uncharged seam or wrap.

For any alpha, every close pair has chronological gap <512 B/R. All pairs with gap <=floor(B/R) are strictly close. With fixed stride p and N~B/p, an arrival's earlier distinct-block count is consequently bounded above by O(N/R+1). Outside the first O(N/R+1) arrivals it is bounded below by floor(B/(pR))-O(1)-M.

If 0<alpha<1, then R is comparable to H^alpha, R->infinity, N/R->infinity, and M<=N/H=o(N/R). Thus on all but o(N) arrivals c_n is bounded above and below by positive constant multiples of N/R. Since HM<=N<2HM, these counts give

    X_n=log(1+c_n/M)/log H -> 1-alpha

in empirical probability. At alpha=1 the upper bound alone yields c_n=O(M) for every n, so X_n->0 uniformly. At alpha=0 the entire span is <=1/(4H); every earlier distinct-block pair is close. Outside any fixed initial fraction eta N+M, c_n>=eta N and hence the exponent tends to 1; let eta down to zero. The same argument applies to the fixed zero path 0, which has all raw phases identically zero.

In all cases X_n<=log(1+2H)/log H, a bounded quantity for large H. Therefore empirical expectations converge to 1-alpha, and comparison of reciprocal sums with log, h_H/log H->1, gives

    T(lambda_B Z) -> 1-alpha.                           (MP-8)

In the full #705 critical window, the same Riemann-sum transport gives locally uniform convergence

    F_(lambda_B Z)(u) -> (1-exp(-u(1-alpha)))/u,

with the value 1-alpha at u=0. For alpha=1 this is the identically zero curve. The actual completed endpoint of every member of the family is zero, not normal.

Thus at a power-size micro-scale displacement R comparable to H^alpha, the normalized information charge can lose precisely alpha units. The upper entropy comparison MP-6 has the sharp leading logarithmic coefficient: log(1+H |lambda_B|/B^2)/log H -> alpha, and the observed difference between fixed path 0 and the moving null path tends to alpha. No universal o(1) budget is valid at this power scale in the enlarged rational path class.

This is a critical distinction for the author's computational-path strategy: the completed period is exactly invariant, but a moving observer can manufacture an artificial vanishing raw-window statistic by putting sufficient weight into the null computational clock. Such a statistic is NOT the original selected TARGET HA; it falls outside MP-7. Fixed same-period rewrites or MP-7-admissible moving rewrites do retain the verdict.

## Why this matters for the joint prime-port approach

The original P and complementary Q=P-Z/2 carry different fresh odd-prime ports, but their raw difference is the deterministic clock D_n^Z/2. MP-01 explicitly resolves chronology from the fine-scale relative coordinate. At scales finer than its adjacent spacing (order B^-3 for fixed d), a joint readout can disclose a time label even when the completed orbit is locked. Therefore joint entropy on those fine coordinates must pay the time/header cost of UD-01; it is not evidence for entropy of the completed period. The actual P,Q relation remains valuable as an arithmetic constraint, not as independent mixing trials. To use moving paths for a proof, first check MP-7; then prove a real bound on an admissible chart's selected common exponent law. A power-size gauge that merely spreads the zero-period clock cannot serve as that proof.

MP-05 DISCLOSED paper control. It does not imply that the original selected period is normal or nonnormal. It neither proves all toolkits obstructed nor uses any zeta zero location. The retained authentic arithmetic task is still an all-shell upper bound on HARMONICA's actual heavy-arrival prevalence, with the original zero seed and the full signed cofactor history. 
