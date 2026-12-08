# LC-05–08 — selected signed innovation localization and the common-history CRT test

Keep parent TA-05/06 and the actual source. We now reindex the every-tick sample as x_n=frac U_n^P for n in [B,2B), so its completed phase is frac(16^n pi/16); this differs from TA's U_(n+1) by a one-clock shift, harmless for fixed-mode shell normality. No same-bin assertion based solely on small displacement.

## LC-05. Uniform-origin-safe transport from P to its chronological cofactor

Put b=16, H=H_n of LC-04, v_n=k_n/H_n, x_n=v_n+a_n. For an arbitrary common origin u on the circle use translated states {x_n+u} or {v_n+u}. At future-bin q=b^J the full joint cell is the half-open bin at resolution bq. The shift can change that label only when a boundary lies in the positively oriented arc from v_n+u to x_n+u. With uniform origin u this event has measure <=bq a_n<=bq/H_n (trivial upper bound when >1). The union over all actual clocks and all coarser nested bins has measure at most bq B/H_B, since agreement of the finest label implies agreement of the others. For q<=B and large B this is exponentially small by LC-04. A good origin exists and can be chosen rational with odd denominator (finite union of intervals, positive complementary length); then the exact binary word decoder is also available for the shifted rational state. The union bound is not an assertion about the fixed unshifted origin.

This proves exact agreement of ALL the b-adic bin statistics at all depths through J for any good origin, including TA-3's signed pair increments. Averages over origins of their total energy differ by at most O_b(B q²/H_B), using the pointwise bound E_J<=(b-1)q on each cloud. The same argument works for the old G-cofactor; H is the new, smaller chronological one. Exact original denominators remain in the receipt.

More importantly no good-origin choice is required for the **lower bound under a genuine nonnormality witness**. HB-06/07 of #743, which imports #741's same-primitive-residue sparse-bank theorem, gives for any q_B->infinity, q_B<=B, on a fixed primitive Fourier witness subsequence
    E_J(x+u) >= q_B^(13 epsilon²/(48 log b)-o(1)).
Uniformity in u follows because translation only rotates the Fourier coefficients and does not change their magnitude. This derivation applies with the present one-clock reindexing as well (use completed phase pi/16, whose normality is equivalent). For the H-cofactor, each Fourier coefficient differs by at most 2 pi |h|/H_B, uniformly in u; the entire sparse-bank vector error is exponentially small since the bank lies within O(sqrt q_B) and has polynomial cardinality. Thus the same lower bound holds for E_J(v+u) for EVERY possibly B-dependent origin. The bound uses the named inherited theorem, not a new proof of sparse amplification. We retain exact source arithmetic and avoid extrapolating from the observed unshifted bin agreements. A proof of a subpolynomial E_J for the actual v+u at any chosen origins would suffice.

## LC-06. Common-birth partition with a genuine selected-source upper bound

Partition the actual shell at all new prime births p=2t-1 in H for B<t<2B, with a prefix block starting at B. Denote the ordered blocks J_i and sizes L_i, M=max L_i, including prefix and final block. By the PNT every fixed-proportion interval contains a prime for all large B, so M=o(B). We can do quantitatively better using Baker–Harman–Pintz (2001), The Difference Between Consecutive Primes, II, Theorem 1, DOI 10.1112/plms/83.3.532: [x-x^0.525,x] contains a prime for all sufficiently large x. This yields M=O(B^(21/40)) uniformly including boundary blocks. The same bound applies to the older G partition at prime addresses 4t-3 or 4t-1, choosing one prime if both appear at a clock. The all-prime common births (rather than only residue-one primes used in #700) permit this direct use of the classical theorem. No claim about independent prime gaps or a new prime-gap theorem.

For the actual translated cofactor cloud, write A,V_j,C_j for the predecessor, middle j-digit word, and next digit as in TA-05. In a real Hilbert space define the finite vector
    Phi_j(x)= b sqrt(q_j) (e_A - 1/b * 1) tensor e_V
                                        tensor (e_C - 1/b * 1),
where e_a is a coordinate vector and q_j=b^j. Its inner product is exactly the TA-3 kernel with factor q_j, and its squared norm is q_j(b-1)^2. Define X_(i,j)=sum_(n in J_i) Phi_j({v_n+u}). Then the actual refinement increment equals
    I_j=E_(j+1)-E_j=B^-2 ||sum_i X_(i,j)||².
Consequently the total contribution of ordered pairs with |block(n)-block(m)|<=K (including same block) has absolute value at most
    (b-1)^2 (sum_(j<J) q_j) (2K+1) M/B
      <= (b-1) q_J (2K+1) M/B.                       (LC-5)
This uses only the exact selected phases, signed kernel bound and at most (2K+1)M possible neighbor clocks per clock. The same-block sum is nonnegative by its norm form. This pays all such pairs UNCONDITIONALLY, not just in an ensemble. It extends #700's fixed-scale block bound to the TA double-centered innovations at growing resolution in the common-history filtration.

PNT-only choice: q_J=b^floor(0.5 log_b(B/M)), K=floor((B/M)^0.25), so q_J->infinity and the right side is O_b((M/B)^0.25). In that version a subpolynomial bound in q_J (not merely B) is required. A stronger explicit polynomial choice using the cited prime-gap theorem is
    J=floor((1/5) log_b B), q_J=b^J, K=floor(B^1/5).
Then (LC-5)=O_b(B^(-3/40)), for the entire growing bank of grades. The same-block bound alone is O_b(B^(-11/40)). This is a selected-source partial saving for the actual innovation sum. It does not bound the distant-block interactions.

## LC-07. An explicit signed remaining target with its quantitative obstruction

For the polynomial choice, put
    F_B(u)=B^-2 sum_(j<J) q_j sum_(n,m in shell, |block(n)-block(m)|>K)
             1_[V_j(n)=V_j(m)]
             (b 1_[A(n)=A(m)]-1)(b 1_[C_j(n)=C_j(m)]-1).
Each report is from the ACTUAL chronological cofactor v_n reconstructed using LC-4. With the good-origin rule it is also literally the original signed pair statistic. In any case LC-05's Fourier transport pays its normality verdict. The exact ledger and LC-5 give
    E_J(v+u)=E_0(v+u)+F_B(u)+O_b(B^(-3/40)),
    0<=E_0<=b-1.                                      (LC-6)
By LC-05 and q_J asymptotic in order to B^1/5, if pi is nonnormal with a persistent primitive witness of amplitude epsilon, then on its witnessing shells, uniformly in origins,
    F_B(u) >= B^(13 epsilon²/(240 log b)-o(1)).         (LC-7)
Bounded terms can be absorbed into the o(1) exponent since the exponent is positive. Thus it is enough to prove a one-sided bound F_B(u_B)<=B^o(1) for all shells at any declared origin schedule, or more explicitly log(1+max(F_B,0))/log B->0. The selected signed cross-block term is the remaining obstruction. No proof of this upper bound is claimed.

In this formulation the selected old-state dependence lives in the actual integer recurrence LC-4, while the fresh source is exactly pinned by LC-3. Replacing the carry by a uniform residue or by an arbitrary true-but-inaccessible counterfactual would change the source. The next proof must use correlations among the literal c_n and k_n, not just their nonzero residues or local determinacy. See LC-08 and SELECTION.md for a precise comparison showing the difference.

## LC-08. The two fresh-prime ports are not interchangeable

At an old G birth of a prime p>5, t=ceil((p+1)/4) with p equal to 4t-3 or 4t-1, the p-primary state of the earlier chart has only its original tap at address p, and the other chart gets its first p at address 2p. This is because 8t<3p for p>5, and the p and 2p lane supports are complementary:
- p=1 mod4: P's old coefficient at p is 4 (p=1 mod8) or -1 (p=5 mod8); Q's new coefficient at 2p gives p rQ=2 modp.
- p=3 mod4: Q's old coefficient is 2 (p=3 mod8) or -1/2 (p=7 mod8); P's new coefficient gives p rP=-1/2 modp.
The old state coefficient at t is the original coefficient times 16^(t-ceil(p/8)) modp, a unit. These are exact original source residues; p=5 is excluded from this simple formula because 3p may already enter the octave.

The local common g_t has no factor p at this birth, so a nonzero shared p correction violates at least one instantaneous lane support. In the entire shell of p>4B old births, LC-04 strengthens this to no admissible null-preserving shared p correction from any prior injection through that shell. In contrast at the H birth t=(p+1)/2, p divides h_t=2t-1 and both instantaneous supports. A shared force offset u/p is then legal in the envelope class, but its nonzero representative cannot satisfy the genuine tiny P force interval. These are actual source facts, not randomization of the carrier. The previous two-state CRT anchor is not enough to distinguish the two kinds of freedom; the chronological local-conductor chart does.

Status: LC-05–08 paper proofs under the explicit inherited HB/TA lower-bound theorem and classical prime-gap/PNT inputs. Exact finite experiments calibrate the maps, not the asymptotic selected signed cross-block estimate.

