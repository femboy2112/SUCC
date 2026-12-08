# HA-08 — strict weakening, not just a reparameterization

The aim is to distinguish ordinary widespread predictability from a small exceptional population with enormous quadratic cost.

## Finite exact clouds

Choose H=2^(4j), j>=1, M=4, N=MH, chronological blocks of size M. Take the points i mod H on a grid of spacing 1/H. Cross-block strict radius <1/H counts only equal points, including duplicate positions in different blocks. For the mixed cloud replace the first R=N H^(-1/4) points by zero (R is an integer multiple of M), leaving all others alone. At least R^2-RM ordered distinct-block pairs coincide, giving A>=H^(1/2)-H^(-1/4). Conversely all new cross collisions concern the zero cell of load <=R+4, while all other cells retain load <=4, so A=O(1+sqrt H). Thus log(1+A)/log H->1/2. But at most R+4 arrivals occupy the zero cell, their charge <=log(1+H)+1, and all other arrivals have c<=4. Hence S/h_H=O(H^-1/4+1/log H)->0. The synthetic grid is not a BBP trajectory and its blocks are not genuine prime births. It is a clean strict separation of the two observation budgets. The exact finite uniform-grid, sparse-cluster and locked-grid controls in probe.js use this family.

## Strict separation on the same-forcing, real-seed chronological carrier

For fixed d,p,a and the forcing-defined H_B from BC-02, choose a real endpoint y for the COMPLETED RETURN, so the homogeneous seed s=y/(16^d-1)-pi/16 generates R_n={16^n y}, V_n={R_n+H_n}. The seed is NOT authenticated zero; this is a logical strength test in the admitted counterfactual real carrier class. The forcing mesh and signed tail are unchanged. We show existence of one y with TARGET HA on ALL B but failure of TARGET AC.

Step 1: a regular baseline for all shells. Take y_0 uniform on the circle as an existence device. Its base-b superdigits after a fixed clock offset are iid uniform. For the actual empirical law of the N consecutive m-word starts, m=ceil(log_b(2H)), put Q=b^m. For two distinct start positions the probability the words agree is 1/Q: for overlapping starts at gap t<m, the equality constraints give period t in the combined m+t positions (b^t allowed assignments); for nonoverlapping starts this follows by independence. Therefore E[Q sum p_w^2]=Q/N+1-1/N<=2b+1. Jensen and Shannon >= Renyi-2 imply E D_m<=log(2b+1).

The N+m-1 independent superdigits determine this histogram. Changing one digit alters <=m start words, TV<=m/N. The coupling entropy continuity bound gives bounded differences c<=h_2(m/N)+(m/N)log Q=O_b(log^2 N/N). For sufficiently large N this holds uniformly in the changed digit. McDiarmid's bounded differences theorem yields

    Pr(D_m>log(2b+1)+1)<=exp(-2/[(N+m-1)c^2])
                              <= exp(-c_b N/log^4 N).

This is summable over ALL integer B because N~B/p and m=O(log B). By first Borel-Cantelli there exists a fixed y_0 with D_m uniformly bounded for all sufficiently large B. Reference: C. McDiarmid, On the method of bounded differences (1989), DOI 10.1017/CBO9781107359949.008. Only the synthetic existence baseline uses this probability law, not pi or the selected arithmetic. The mesh is deterministic and independent of y_0.

Step 2: sparse edits with growing-window accounting. Choose B_j multiples of p, B_(j+1)>=4 B_j, with earlier total edited length o(B_j), and H_j=H_(B_j)->infinity. Set eta_j=H_j^(-1/4). Replace base-16 digits starting at position B_j+1 by zero for length floor(eta_j B_j)+ceil(log_16(16H_j))+4. The intervals are disjoint, and their union has asymptotic density zero: at a point in an edited interval the ratio is bounded by preceding edited length/B_j plus eta_j+O(log B_j/B_j); between intervals it only decreases. The number of intervals encountered by position 3B is O(log B). An m-superdigit window spans pm=O(log B) original digits. Expanding each edited interval backward by pm changes the count of edited starts up to 3B by at most O(log^2 B), so the fraction of affected sampled m-word starts in ANY large shell tends to zero (not just a subsequence). Coupling the old and edited word laws gives TV=xi_B=o(1). Therefore

    D_m(y)<= D_m(y_0)+h_2(xi_B)+xi_B log Q=o(log H_B).

Here log Q~log H_B and H_B->infinity. HA-04's converse entropy comparison then gives TARGET HA for all B. In particular the edited endpoint is normal, also independently following from zero-density edits of the normal baseline.

Step 3: the old bound fails. In shell B_j, for the first floor(eta_j B_j) original clocks, all completed R_n lie within 1/(16H_j) of zero because of the appended zero digits. This includes K_j~eta_j N sampled points; eta_j B_j->infinity since H_j<=N. Raw V_n differ by the inherited delta_B=o(1/H). All ordered pairs of these points are strictly close. Remove at most sum L_j^2<=N M<=N^2/H same-block pairs. Thus

    A_(B_j) >= H_j (K_j/N)^2 -1
              = (1+o(1)) H_j^(1/2)-1.

So TARGET AC fails along this infinite subsequence, while TARGET HA holds for all B. This is a rigorous strict weakening of the sufficient arithmetic requirement on a genuine chronological same-forcing real-seed family, not a counterexample at U_0=0. It also rules out any proof that treats quadratic collision concentration as an unavoidable obstruction to ordinary normality. All finite experiments in this branch concern the real selected zero seed, except explicitly labeled synthetic controls.

## Locked control and remaining necessity boundary

For s=-pi/16, the completed returns are all zero; V_n=H_n. For large B every distinct-block pair is close. The earlier count for n is its block's starting index (within the N-start list). Since M/N->0, for all arrivals outside the first alpha N+M with any fixed alpha>0, c_n>=alpha N. Then J_B(n)/h_H>=log(1+alpha N/M)/h_H->1, while every charge is <=log(1+2H)+1. Let alpha down to zero to get T_B->1. This rejects seed-blind forcing arguments.

TARGET HA is a sufficient, not claimed necessary, condition for normality at a prescribed growing H_B. It is equivalent to maximal Shannon block-entropy rate at that growing resolution, which is stronger than convergence of each fixed block law; no inverse diagonal selection of a favorable scale is allowed. The next step is the actual prevalence estimate for the authenticated zero seed, not another rebranding of ordinary normality.
