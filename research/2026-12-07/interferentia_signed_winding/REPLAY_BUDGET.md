# SW-09 — The retained replay record has a resolution-dependent cost

Use the exact same-period delayed construction and selected trial j_B from SW-06. Fix rank m and its declared growing word grid q; retain Gamma=(Lambda,A_1,...,A_m,A_0). The quantized marker M has H(M|Gamma)=log_2 q-o(1) by SW-10. The quantized signed replay B_2 obeys B_2=[-M+c_2]_q with c_2 in {-2,-1,0,1}. Given B_2 there are at most four possible M values; hence
    H(B_2|Gamma)>=log_2 q-2-o(1).                     (SW-15)
This is an actual conditional entropy lower bound for a source-derived correction, not an estimate of pi's original digit entropy.

Let an additional retained record W and Gamma determine a list of at most K possible replay bins. Write epsilon for the actual empirical probability that B_2 falls outside the list. Conditioning on the binary failure indicator yields
    H(B_2|Gamma,W)
       <= h_2(epsilon)+(1-epsilon)log_2 K
                             +epsilon log_2 q.
By the chain rule, any such observation contract must therefore pay
    H(W|Gamma) >= (1-epsilon)log_2 q
             -(1-epsilon)log_2 K-2-h_2(epsilon)-o(1). (SW-16)
In particular a bounded-list, vanishing-error decoder at this moving resolution needs log_2 q-o(log q) additional conditional bits. The missing record may be the physical clock or a sufficiently informative function of it. Its information cost is relative to the specified Gamma; no universal running-time or Kolmogorov-complexity lower bound follows. The exact rational source is already available as a program, and a known clock can compute the correction. A fully retained clock would invalidate the small-cell smoothing hypothesis of SW-8.

This is a concrete mechanism of latent disclosure: the comparison observer can suppress the delayed residual while forgetting a correction whose bin still has essentially maximal conditional entropy even given the original output bin and the retained prime strands. It does not prove that the canonical original source is nonnormal or normal. SW-13 still requires an upper bound on the SIGNED selected replay covariance, not merely a statement that the correction has large entropy. A shared compensating signal can retain the entire original defect.

Status: exact finite entropy/list-support deductions from SW-06/08 in their stated asymptotic scope. No new empirical statistical inference or additional executed experiment is claimed for this corollary.

