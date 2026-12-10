# RV-10. Maximal conditional frame aperture, with a signed dictionary obstruction

This is a new upper bound on actual primary-phase pairings with arbitrary adaptive slowly varying weights. It combines DA-03/04 and RV-06 with an averaged maximal-prefix argument. It is NOT a claim that the actual complement admits a low-variation approximation.

For the authentic single ternary character A_h(t) with reduced Q=Q_h=Theta_h(B), or the genuine two-port character A_35,h3,h5 in RV-06, let 1<=J<=B and
    M_r=max_(0<=m<=B) |sum_(1<=t<=m,t=r mod J) A(t)|,
    M=(1/B) sum_r M_r.
For single-port put u=v_3(J). Partition 1..B into K consecutive intervals of lengths <=ceil(B/K) (1<=K<=B). Let S_(r,l) be each class/interval sum, N_(r,l) its count. For each r any prefix is a union of complete intervals and at most one partial interval. Thus
    M <= B^-1 sum_(r,l) |S_(r,l)| + 1/K + 2J/B
      <= sqrt(D_(J,K)) + 1/K + 2J/B,
    D_(J,K)=sum_(r,l nonempty) |S_(r,l)|^2/(B N_(r,l)).
The last inequality uses sum N=B. The partial term uses max_l N_(r,l)<=B/(KJ)+2. This is uniform over endpoints chosen separately for every residue after seeing the data, not just a common preselected partition.

DA-H applied on each interval, with trivial bound one on lengths <2J, gives in the single-port case
    D_(J,K) <= 2JK/B+4K sqrt(Q/3^u)(1+log Q)/B+36*3^u/Q.
With delta=J/B+sqrt(Q/3^u)(1+log Q)/B, optimize K~delta^(-1/3) (when delta small, within 1..B); hence
    M << delta^(1/3)+sqrt(3^u/Q).                        (RV-MAX3)
For the two-port character with both fixed harmonics nonzero, RV-06 gives
    D_(J,K) <= 2JK/B+O_h(K B^(-1/6)log(2B)).
Taking delta=J/B+B^(-1/6)log(2B) yields M <<_h delta^(1/3). (RV-MAX35)
These bounds vanish for all J=o(B), including high primary valuations. They concern the average of cellwise maximal partial sums, not a uniform bound in every cell. No averaging over phases or clock labels not actually present.

Let g(t) be any complex weight with |g|<=1 whose total discrete variation along each residue class in chronological order is <=V. Abel summation within the class gives
    |B^-1 sum_t A(t)g(t)| <= (1+V) M.                    (RV-ADAPT)
No independence or nonadaptive restriction on the choice of g is needed; the deterministic estimate is uniform over the bounded-variation class. In particular each residue can choose a different prefix, phase orientation, or bounded-rapidity frame. For fixed Oily lag list with native mass Z_(8n), leading C_a=(m+1)! prod_i a_i/64, use normalized slow clock s_B(t)=B^r Z_(8(N-t))/C_a, N=2B+1. By positivity and the donor beta-integral bound, 0<s_B<=1, and it is monotone as t increases. The rational surrogate (B/(N-t))^r has the same bounds. Weights of the form z_r exp(2pi i lambda_r s_B(t)), |z_r|<=1, |lambda_r|<=Lambda, have variation <=2pi Lambda on every class, even if chosen after observing its actual complement. They are calibrated slow-clock phase weights, not necessarily actual Lorentz transformations on the source word.

For the actual no-floor word F from TC-01 or MP-01, W_B=mean A F+O_h(log B/B). Hence
    |W_B(h)| <= inf_g [B^-1 sum_t |F(t)-g(t)| + (1+V)M] + O_h(log B/B),
where the infimum is over the specified class. If a fixed persistent selected bias eta>0 survives on shells and the allowed V satisfies (1+V)M=o(1), every such adaptive frame dictionary must incur mean absolute approximation error >=eta-o(1). This is a quantitative inverse restriction on low-variation predictors and a new paid removal, not the desired upper bound on the residual. In particular the class cannot be expanded to arbitrary per-clock functions: the hostile F=conj(A) has unit overlap. A proof must exploit the distinguished zero-seed word.

Diagnostic: fit each residue's actual one-port complement on the rational cubic slow-clock dictionary lambda in {-1,0,1,3}, with optimal complex coefficient per lambda, using the same shell (not blind validation). At J=1,h=1, B=64,127,256,511,1024 the L1 residuals are approximately .95459,.99631,.99349,.99800,.99972; the fitted pairing contributions are .01619,.00818,.00132,.00251,.00042. The fit is a poor approximation of the full complementary word in this crude dictionary; it illustrates WHY the paid frame contribution does not resolve selected cancellation. The actual signed pairing is much smaller than the L1 residual in these finite cases. Do not extrapolate either observation, and do not promote the macro analytic constants (often vacuous at these sizes) into certified numerical bounds. Better inverse probes should preserve the signed residual rather than force the whole complement norm to vanish. Next test mixed-prime and binary-winding-derived dictionaries with held-out cells, or derive cancellation directly on the remaining signed residual rather than fitting the entire word.
