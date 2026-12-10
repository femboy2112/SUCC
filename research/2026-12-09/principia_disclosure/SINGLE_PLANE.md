# DS-08/09 — one signed echo plane is sufficient asymptotically, with a paid lag estimate

Pin #801 RE-07/08, #783 HO-08 and #781 TA-05/06, as inherited. The earlier #781 TA-02 already supplies positive guide domination plus invariant-law reasoning. The new application below shows that the lowest signed Laguerre plane alone (across harmonics) suffices, and supplies a finite weighted-lag bound that uses only that plane at explicit difference frequencies. Do not claim a single complex number or a single harmonic certifies normality.

## DS-08. Explicit finite weighted-lag certificate (proved paper)

Let b=16, beta=15 pi/16, raw R_n original recurrence, completed x_n={b^n beta}. The inherited positive completion tail has real lift
    |b^n beta-R_n| <= 15/(8n+1)^2,
since g(n+j)<=225/[(8(n+j)-7)(8(n+j)-6)] and sum_(j>=1) b^-j=1/15. The bound follows from Q(t)<=15(1-t) in the original positive moment formula. Let e(x)=exp(2pi i x), W_B(h)=B^-1 sum_(i=0)^(B-1) e(h R_(B+1+i)), and c0_B(q) its signed first echo plane with weights
    p_i=B^-1 (1+i/B)^(-a), a=k+2 fixed.
Then p_i in [2^-a/B,1/B], sum p_i<=1; extending by zero, total variation sum_i |p_(i+1)-p_i|=2/B (nonnegative decreasing). Put
    e_B(q)=30 pi |q|/(8(B+1)+1)^2.
This bounds the absolute difference of both raw and completed normalized shell harmonic means and the first weighted coefficients, with the same comparison for arbitrary integer q. All errors stated here are finite, not assumed iid.

Let m>=2 be any integer; for an informative estimate take m=o(B). The completed phase obeys x_(n+r)=b^r x_n mod1. Define F_m(x)=m^-1 sum_(r=0)^(m-1) e(h b^r x) and mu_B the unweighted completed shell law, nu_B the unnormalized completed weighted law with weights p_i. The difference between W_B(h;completed) and int F_m dmu_B is at most (m-1)/B by endpoint replacement for the r-shifted sum (valid with a trivial cap if r>B). Also mu_B<=2^a nu_B as positive measures, so Jensen gives
    |int F_m dmu_B|^2 <= 2^a int |F_m|^2 dnu_B.
Expand the square. At a pair of exponents r,r+d, d>=1, its harmonic is b^r q_d with q_d=h(b^d-1). By exact completed chronology this is a shift by r of the q_d harmonic. Reindexing the weighted finite shell, with weights held fixed at their original positions, costs <=2r/B by their total variation and bounded phases. Thus
    |nu_B(e(b^r q_d x))| <= |c0_B(q_d)|+e_B(q_d)+2r/B.
The diagonal is nu_B(1)/m<=1/m. Sum all pairs and use sum_(d=1)^(m-1) sum_(r=0)^(m-1-d) r=binom(m,3). We obtain the finite bound

    |W_B(h)| <= e_B(h)+(m-1)/B
       + 2^(a/2) sqrt[
          1/m + (2/m^2) sum_(d=1)^(m-1) (m-d)(|c0_B(q_d)|+e_B(q_d))
              + 2(m-1)(m-2)/(3m B)
         ].                                                    (DS-LAG)

Cap by one. This is an actual chronological phase identity/inequality with a paid real completion, not the assumption that echoes are independent. It uses just one plane (l=0) at difference harmonics q_d. If m grows, the q_d tail errors and uniformity of any analytic coefficient bound must be paid (e_B(q_d) grows exponentially with d). The JS finite diagnostics at B<=1024 and m=4 produce a trivial bound after capping; retain that fact. The independent Fraction oracle tests exact weighted variance and shifts, not a nontrivial observed Weyl estimate. The inequality itself is a paper proof.

## DS-09. First-plane equivalence and the remaining signed interaction (proved paper)

If c0_B(q)->0 on dyadic B for all fixed q!=0, then for each fixed h apply DS-LAG with m fixed, B->infinity, and only THEN m->infinity. This proves W_B(h)->0 for all fixed h; use RE-GATE's dyadic-shell to normality proof and multiplication-by-15 transfer. In fact it suffices to require c0_B(15q)->0 for every fixed q!=0 because every q_d is a multiple of 15. Conversely if pi is normal, ordinary prefix Weyl means are o(1) at every fixed nonzero harmonic and raw completion costs vanish. Uniform prefix sums within a dyadic shell are o(B), and summation by parts with positive decreasing weights bounded by 1/B gives c0_B(q)->0. Thus, for any ONE fixed k>=1,
    pi base-16 normal iff c0_B(15q)->0 for all fixed q!=0 on dyadic shells. (DS-ONE)
No other Laguerre grade is required for the asymptotic gate. One fixed harmonic is NOT sufficient; e.g. a reference invariant measure uniformly supported on the three cube-root phases for b=16 has zero first harmonic but nonzero third harmonic. The proof pays source-specific radix chronology and all difference frequencies. It is compatible with DS-07's finite exact ambiguity because the quantifiers and target class differ.

The inherited RE-CURRENT gives c_l=I_l+O_h(2^-l B^-1/12 log(2B)), where I_l is the actual weighted signed complementary current, not a randomized source. It follows that only I_0(15q)=o(1) for every fixed nonzero q is needed to pass DS-ONE. This simplifies the required *plane* family, not the central signed cancellation debt. Do not insert the desired limit as a carrier axiom.

There is also a direct linear (not energy) transfer of DS-DECODE to currents. Since sum b_l 2^-l=2^a, uniformly in r,
    |W_B(h)-sum_(l<r)b_l I_l(h)|
          <= tau_(a,r)+O_h(2^a B^-1/12 log(2B)).
The infinite sum converges by the inherited |I_l|<=2*2^-l. Hence
    W_B(h)=sum_(l>=0)b_l I_l(h)+O_h(2^a B^-1/12 log(2B)).
All current weights are fixed before measuring the relative shifts and the sum keeps their signed phase. This is a paid linear reconstruction; summing the weights simply recovers the unweighted current, so it is not an independent proof of cancellation. The improved DS-WEYL can also be applied with the exact reference mode l2 norm and its paid l2 current transfer rather than first weakening to a scalar positive energy error.

The actual three old-charge zero-word aliases in the receipt retain the source-only kernels, coarse sector partition at j>=B and original forcing. Their selected finite first-plane magnitudes are not small at full phase reference, calibrating why forcing-only echo structure cannot imply DS-ONE. The true first-plane values are finite small diagnostics, not evidence of a proved rate. Next discriminating theorem must bound the literal I_0 on these difference harmonics using the pre-onset zero-state and chronological carry coupling, or develop a lawful transport probe that forces that estimate. Neither positivity, additional echoes, contextual indistinguishability, nor source authentication alone supplies it.
