# CAVITATIS II — the 2–3 reference field, Collatz output constraints and the selected BBP clock

This extends #777 MC-01–05, not a claim of a new classical Collatz result. Read the original parity-cylinder theorem. The distinction is INPUT clock precision versus OUTPUT precision after a contracting local branch.

## CB-01. The reference law is not Haar at both places

On Z_2 x Z_3 use the exact shortened Collatz skew map: take epsilon=x mod2, then
    x'=(3^epsilon x+epsilon)/2 in Z_2,
    y'=(3^epsilon y+epsilon)/2 in Z_3.
On the integer diagonal this agrees with ordinary shortened Collatz at both places. Declare x Haar on Z_2. By the parity-cylinder bijection (MC-01), the successive bits are independent fair bits in this REFERENCE ensemble; their future suffix is independent of the elapsed word. For a fixed length m branch with s odd bits, both maps have the affine multiplier 3^s/2^m; two 3-adic input states are sent to states whose difference has valuation increased by exactly s (unless equal). Conditional on the branch and initially independent Haar3, output modulo 3^k is uniform on one residue cylinder of cardinality 3^max(0,k-s). Thus its conditional entropy is max(0,k-s) log3. The exact joint parity/output transcript entropy under the declared product reference is
    m log2+E[(k-S_m)_+] log3, S_m~Bin(m,1/2).
The missing ternary conditional entropy is min(k,s) log3. It is an information constraint, not physical energy.

There is a unique stationary law nu_3 for the random affine update on Z_3 with a fair independent branch. For the finite reduction mod3^k couple any two initial states with the same m bits. They agree after m steps whenever S_m>=k. This yields total variation distance <=Pr(Bin(m,1/2)<k) between the two transition laws, uniformly in the initial inputs. Existence of a stationary measure on each finite grid follows by Cesaro averages; the coupling gives uniqueness, convergence, and consistency under reductions. Their projective limit is nu_3. More precisely for any initial law independent of the reference bits,
    d_TV(law(Y_m mod3^k),nu_k)<=Pr(S_m<k).             (CB-MIX)
The stationary law has an exact recursive formula (renewal from the last odd bit). Set nu_0=delta_0, P_k=2*3^(k-1)=ord_(3^k)(2). On mod3^k,
    nu_k = sum_(g=1)^P_k 2^(P_k-g)/(2^P_k-1)
                    (y -> (3y+1)2^-g mod3^k)_*nu_(k-1).
Proof: the last odd update, followed by g-1 even updates, has geometric length g>=1 of probability 2^-g; stationarity and independence of the bits give the stated sum, grouping g by its exact period. Equivalently solve nu=(E_*nu+O_*nu)/2, iterate the even term and note O modulo3^k uses only the previous (k-1)-level input. The first digit probabilities are exactly (0,1/3,2/3): even maps exchange 1 and 2 and fix 0, and odd maps all states to 2 modulo3. Thus the constrained stationary reference is NOT uniform ternary Haar. The renewal law is the classical 3-adic Syracuse random variable in this time convention, related to Tao's analysis, not a priority claim (Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10:e12, https://doi.org/10.1017/fmp.2022.8).

The product Haar2 x nu_3 is invariant under the skew map, since future parity bits are independent of the first one and nu_3 is stationary. It is the unique invariant joining with Haar2 marginal: start from any joining with that marginal, couple the y initial coordinate to a fixed starting y0 using the same x; after m steps mod3^k agrees except for Pr(S_m<k). The trajectory from fixed y0 depends only on the first m bits, hence is independent of the future x-coordinate under Haar2. By MC-01 conjugacy this independence holds for its full 2-adic state. Take m->infinity at fixed finite levels; CB-MIX gives the product joining, then all finite projections. This is a classical reference dynamical system, not a theorem that one positive integer orbit is distributed as this joining. In particular the diagonal has NOT been replaced by the reference prior in any Collatz proof.

## CB-02. Exact output contraction on the authenticated BBP clock

Use actual t=1,...,B, n=N-t, N=2B+1, R_n and terminal X_t of TC-01/DA-01. Let epsilon be the length m Collatz parity word of the integer n, with s ones. Given the actual binary observation R_n mod2^m (m<=4(B+1)), CV-01 recovers n mod2^m and therefore this exact parity word. The new label retains epsilon and T^m(n) mod3^k. By MC-01, for a branch n=r+2^m z we have T^m(n)=T^m(r)+3^s z. Thus this label is precisely one residue class modulo
    J_epsilon=2^m 3^max(0,k-s).                         (CB-OUTPUT)
For k<=e-1, the extra required input trits u=max(0,k-s) are available from the actual low u+1 digits of the unit ternary charge [c16^-t]_(3^e), by DA-01. If s>=k no additional input trit is needed. This is the opposite dependence from MC-02's purchased input precision u=s: a fixed OUTPUT resolution can cost less as the causal history grows. The branch labels are disjoint and each is a full progression intersected with the actual shell. Distinguish n, t and the actual R_n; the Collatz operation is on the recovered clock index, not the BBP recurrence itself.

The following stronger result applies to actual clocks without requiring the FULL input CRT grid 2^m3^k to be sampled. Put D_bin=d_TV(law(n mod2^m),uniform)=s0(2^m-s0)/(B 2^m), s0=B mod2^m. Then
    d_TV(law(T^m(n) mod3^k),nu_k)
        <= D_bin+Pr(Bin(m,1/2)<k).                    (CB-AUTH)
Proof: couple the actual binary residue word with the uniform reference word, with mismatch probability D_bin. For the reference output take initial y independent with law nu_3. On a matching word with s>=k, BOTH the actual integer and arbitrary reference 3-adic input give exactly the same output mod3^k, because the multiplier carries a factor 3^s. The total mismatch probability is the asserted bound and the reference output is stationary. This works even for an arbitrary correlated actual input in Z_3; it is the branch contraction that removes the unobserved input dependence. This is a selected BBP CLOCK estimate, not a bound on pi digit statistics.

## CB-03. Quantitative conditional ternary cancellation and the opposite aperture transition

Let D_out=sum_lambda p_lambda E(law(X_t|lambda)) for the output label from CB-02, with the full Green energy. For each integer r>=0, the contribution from histories s>=r is at most D_(2^m3^max(0,k-r)) in DA-03, because this common finer period refines each such cell and the restricted set is a union of binary residues; conditional mean-square increases on refinement. The others cost at most their probability times 1/6. Hence
    D_out <= D_(2^m3^max(0,k-r))+(1/6)Pr_actual(s<r).  (CB-BOUND)
In particular take r=k: D_out <= D_(2^m)+(D_bin+Pr(S_m<k))/6. This is a useful source-specific improvement: even if 2^m3^k is much larger than B, the actual conditional chirp energy can be small.

For m->infinity, 2^m/B->0, 0<=k<=e-1, define
    s_*=k-log(B/2^m)/log3,
    z_B=(s_*-m/2)/(sqrt(m)/2).
If z_B tends to z in the extended real line,
    D_out -> Phi(z)/6,                               (CB-TRANSITION)
where Phi is the standard normal CDF. For s<=s_* the period is >=B, every cell singleton, full energy 1/6. For s>=ceil(s_*+m^(1/4)), the finer period in CB-BOUND divided by B is <=max(2^m/B,3^-m^(1/4))->0; if this cutoff is negative, all histories are good and the same bound with r=0 applies. For a cutoff larger than m the good set is empty. The intermediate strip has probability o(1) for finite z by the binomial CLT; actual binary TV tends to zero. At z=+/-infinity the corresponding Chebyshev tail argument with the same cutoff gives the endpoint limits. This is the complementary output-resolution transition to #777 MC-03 and uses the same actual terminal conductor and signed charge, without imposing independence on the complement. At fixed z=0 its limit is again 1/12, entirely due to half the branches reaching the calibrated point capacity.

Explicit growing regime: choose m=floor(a log_2 B), k=floor(d m), 0<a<1, 0<d<1/2 (ensure k<=e-1, which holds eventually since a d log_2 3<1). The binomial Chernoff bound gives Pr(S_m<k)<=exp(-m D_KL(d||1/2)), with D_KL(d||1/2)>0. Then CB-AUTH and CB-BOUND give
    d_TV(output,nu_k)=O(B^(a-1)+exp(-c m)),
    D_out=O(B^(a-1)+log B/sqrt B+exp(-c m)).
For example a=9/10,d=2/5: the naive full input period grows like B^(a(1+d log_2 3)) with exponent >1, yet BOTH the output reference convergence and conditional chirp cancellation are proved. The conditional response to any bounded function of these labels is <=pi |h| sqrt(D_out) at harmonic h. In the sense of bounded label tests and fixed circle harmonics, the actual ternary chirp decouples from the stationary output law at this growing observation precision. This pays the relevant label-predictable contribution to W_B(h), and supplies D for CA-WAVEGUIDE. It does not decouple the unobserved actual complement from the chirp.

## CB-04. The real Collatz prior and its exceptional-path debt

For a positive integer branch with actual iterates n_j>=N for j<m, the exact logarithmic identity is
    log(n_m/n_0)=s log3-m log2
                  +sum_(j<m,epsilon_j=1) log(1+1/(3n_j)).
If also n_m>=n_0, then
    s/m >= p_N=log2/log(3+1/N).
For N>=2, p_N>1/2. In a shell n_0 in [N,2N), the fraction of starts with NO descent below their starting value through m is bounded by
    (1+2^m/N) exp(-m D_KL(p_N||1/2)).
Indeed the no-descent condition forces every n_j>=N and the preceding odd-frequency condition; count the parity classes by MC-01 and use the binomial tail. Each residue class has at most N/2^m+1 visits. This is an elementary quantitative recovery of classical density-one first-descent reasoning (Terras/Everett; Lagarias survey, https://www.cecm.sfu.ca/organics/papers/lagarias/paper/htmlo/node4-an.shtml), not a proof of universal termination. In particular choosing m a fixed fraction of log_2 N yields a power-small exceptional fraction, not zero exceptional integers. A divergent positive trajectory, if one exists, tends to infinity (otherwise some integer repeats and the orbit becomes periodic). Its log forcing contribution is o(m), so liminf s/m>=log_3 2. A nontrivial cycle with minimum N would likewise have the odd-fraction constraint above. These are necessary conditions, not exclusion proofs.

The shared reference field can therefore constrain the REAL exceptional branch by a combinatorial large deviation, yet cannot forbid every branch. Explicit hostile families: n=2^m-1 has m successive odd steps and T^m(n)=3^m-1, so there is no uniform finite history after which every initial integer descends. This does not contradict eventual descent. The 2-adic all-ones point -1 is a fixed point of the extended shortened Collatz map, with zero Haar measure. Reference typicality cannot settle any exceptional selected positive integer. Tao's much stronger almost-all theorem still distinguishes density from all integers. CB-01–03 give a local contraction and actual BBP clock transport, not a proof of the Collatz conjecture. Selected normality and the signed complement remain open.