# OS-01–04 — joint quartic real mixing and causal peeling of the actual BBP convolution

Direct parent #720 at db88eaff02816b8c9b4fe142b1674c4a7d0372c8. Authorial direction: recursive signed convolution, residual information rate, and ordinal separation of causal histories. Preserve the original four poles, literal zero seed, and actual chronological return. Read-only #719 at 74241f4721a7928951326c48e7014590e27f0b75 develops a different conditional large-prime theorem and signed entropy balance; credit it rather than claiming general priority. #718 MV, #720 DC and their original source/denominator certificates are inherited. All distribution theorems here are paper deductions within those hypotheses, not a claim of independent formal verification of the ancestry.

## OS-01. A simultaneous source-native three-strand fiber

Use p in S={5,37,73}, fixed d=16 (the algebra works for fixed d), B<=n<2B and n=0 mod4, N=|I_B|~B/4. Write D_n=U_(n+d)-U_n, V_n=frac D_n, e(x)=exp(2 pi i x). Retain the original exact rational recurrence
    U_0=0, U_n=16U_(n-1)+r(n),
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).
For any fixed integer T, U_T is the exact zero-seeded recurrence retaining only original denominator addresses divisible by T (DC-01). Its other source addresses remain in U-U_T, not deleted from the full calculation.

Choose the different, deliberately larger low precision
    theta=5/24, ell_p=floor(theta log_p B),
    K_p(n)=floor(log_p(8n)), T_p=p^(K_p(B)-ell_p+1).
These shell thresholds are fixed throughout the entire prefix calculation for that shell. Put
    X_p(n)=rho_p(U_(T_p)(n+d)-U_(T_p)(n)),
    Y(n)=frac(D_n-sum_(p in S) X_p(n)).
Here rho_p is the exact rational primary fraction of MV-02; X_p is a genuine full-depth deep carrier at p. We use one common residual Y, not three separate one-prime complements. The source-native identity V_n=frac(sum X_p+Y) is exact.

Cut state clocks [B,2B+d) at every available-depth change or octave containing an address divisible by T_p for any retained prime. There are C=O(B^theta) plateaus. Good starts have n,n+d on the same plateau; at most d C starts are bad. Retain the label Lambda=(plateau,n mod36,all three Z_p), with singleton labels for bad starts. Here
    Z_p=frac(p^(K_p(n+d)-ell_p) X_p)
is exactly the known moving low return readout: all omitted forcing addresses have p-valuation <=K_p(B)-ell_p. On a good plateau p^K is fixed and X_p rotates by 16. As in DC-02 and MV-07, use the literal-source occupied denominator loss bounds 0,60,1 at 5,37,73, respectively. Therefore the reduced denominator of X_p is p^r_p with
    r_p=K_p(n+d)-nu_p,
    0<=nu_p<=C_p(d)=loss_p+v_p(16^d-1)
once ell_p exceeds these constants. The fixed loss bounds are imported from #713 U5 and #717 FIVE_CLOCK (not proved anew by finite samples).

For p in S, v_p(16^9-1)=1, and 36 is prime to p. By LTE and MV-06, on a plateau and address class, the low Z_p repeat with period m_p=p^(ell_p-nu_p-1) in step-36 time, for all sufficiently large B. Conditioning on the three actual labels is thus a single progression with physical step Delta=36 product_p m_p, clipped at the plateau boundaries. The phases on each good fiber, with t=0,...,L-1 and n=n_0+Delta t, are
    X_p(t)=a_p g_p^t / p^r_p mod1, p not dividing a_p,
    g_p=16^Delta mod p^r_p,
    s_p=v_p(g_p-1)=ell_p-nu_p.
All three use the SAME t. No independent sampling of primes. The number of nonempty good fibers is O(C product_p p^ell_p)=O(B^(4theta))=O(B^(5/6)), since the number of mod36 classes is fixed. Bad labels add O_d(B^theta).

## OS-02. Exact quartic expansion and the coprime leading conductor

Since theta=5/24, for all sufficiently large B (with constants depending on the fixed losses), 4s_p<r_p<=5s_p. For each integer t>=0,
    g_p^t = sum_(j=0)^4 binom(t,j)(g_p-1)^j mod p^r_p.
Terms j>=5 are zero modulo p^r_p by divisibility. Interpret the binomial polynomials using inverses of j! modulo p^r_p; p>=5, so all j! for j<=4 are units. The phase X_p is represented exactly modulo one by an ordinary real rational-coefficient polynomial of degree <=4.

For an integer vector h=(h_5,h_37,h_73) with 0<||h||_infty<=B^(1/48), the sum sum h_p X_p has quartic leading coefficient with exact reduced denominator
    Q_h=product_(p:h_p !=0) p^max(r_p-4s_p-v_p(h_p),0).
Indeed each summand's coefficient at t^4 is h_p a_p (g_p-1)^4 inv(24,p^r_p)/p^r_p. Its nontrivial reduced denominator is a power of p. Distinct prime powers cannot cancel in their sum: multiply by their product and reduce at each prime. Since r_p-4s_p=K_p(n+d)-4ell_p+3nu_p, each active prime factor is bounded below by a fixed positive constant times B^(1/6-1/48)=B^(7/48), and above by a constant times B^(1/6). At least one is active. Hence
    B^(7/48) << Q_h << B^(1/2).
The constants absorb floors, fixed primes, d and inherited loss bounds. This is an actual polynomial on each source-conditioned progression. It is not a real quartic approximation to the full unfiltered orbit. Choosing some frequencies divisible by the relevant prime powers at small finite depths can annihilate quartic terms; do not infer the asymptotic nondegeneracy there.

## OS-03. Joint real mixing, even under arbitrary cubic phase modulation

Import classical Weyl's inequality in the following degree-four form: for a polynomial P of degree four whose leading coefficient equals a/Q, gcd(a,Q)=1,
    |sum_(t=0)^(L-1) e(P(t))|
       <<_epsilon L^(1+epsilon) (1/Q+1/L+Q/L^4)^(1/8).
This is the usual rational-approximation Weyl bound with approximation error zero (e.g. R. C. Vaughan, The Hardy–Littlewood Method, 2nd ed., Lemma 2.4). It applies to arbitrary real lower coefficients and also to translated intervals. Adding a real polynomial R_lambda(t) of degree <=3, chosen separately and even after seeing each good fiber, leaves Q_h unchanged. On a fiber of length L>=B^(7/48), the parenthesis is O(B^(-1/12)), using Q_h<=C B^(1/2). Take epsilon=1/384 and L<=B, giving O(B^(-1/128)) for the normalized sum. Short good fibers have total mass at most O(B^(5/6+7/48)/N)=O(B^(-1/48)). Bad starts cost O(B^(theta-1)). Therefore uniformly in the specified nonzero growing frequencies and all cubic modulations,
    sum_lambda Pr(Lambda=lambda)
       | E[e(sum_p h_p X_p+R_lambda(t))|Lambda=lambda] |
          = O(B^(-1/128)).                              (OS-1)
On bad singleton fibers the test phase may be arbitrary. In particular set R=0 for joint conditional real mixing. The sum is over actual nonaligned shell indices; no complete-period assumption or independent prime ensemble. The larger theta is used here specifically for quartic joint completion, not in the older DC-04 square-root estimate whose parameter restriction is different.

Use a standard dimension-three Erdős–Turán–Koksma inequality (e.g. Kuipers–Niederreiter, Uniform Distribution of Sequences, Ch. 2; apply star boxes and inclusion-exclusion for arbitrary boxes). For the conditional laws on [0,1)^3 and H=floor(B^(1/48)),
    E disc_box(mu_Lambda)
      << H^(-1)+sum_(0<||h||inf<=H) E|mu_hat_Lambda(h)|/
                                          product_p max(1,|h_p|)
      =O(B^(-1/128) log^3 B).
All actual conditional boxes are half-open. Take b=16^4, m=floor(log_b B/1024), q=b^m. For sufficiently large B, m>=1. If A_p=floor(q X_p), the average TV distance of the joint conditional q^3-bin law to uniform is at most q^3 E disc/2=O(B^(-5/1024) log^3 B). The finite entropy-continuity bound from coupling to uniform (binary disagreement indicator plus alphabet cost), averaged by concavity, gives
    H(A_5,A_37,A_73 | Lambda) >= 3 log q-o(1),            (OS-2)
and for each i,
    H(A_i | Lambda,A_(-i)) >= log q-o(1).
Here and below natural logarithms are used. This proves joint high real-mantissa mixing despite retention of all three low labels. It says nothing yet about independence from the actual common residual. The extremely small exponent and huge inherited loss constants mean no finite small-shell experiment demonstrates this limiting rate.

## OS-04. Causal peeling: old shallow histories are cubic, fresh injections remain

For each p let U_sh^p(n)=U_n-U_(T_p)(n) and r_sh^p=r-r_(T_p). At the beginning L_0 of a good plateau write its exact return contribution as
    U_sh^p(n+d)-U_sh^p(n)
      =(16^d-1)16^(n-L_0)U_sh^p(L_0)
       +(16^d-1)sum_(j=L_0+1)^n 16^(n-j)r_sh^p(j)
       +sum_(j=1)^d16^(d-j)r_sh^p(n+j).                   (OS-3)
This is simply the true causal Green convolution, split at the retained boundary. Take the p-primary projection modulo one of the first term as O_p(n), and of the remaining two as F_p(n). Their sum is the exact shallow return at p. The denominator depth of O_p is at most K_p(B)-ell_p. On the conditioned step Delta, s_p=ell_p-nu_p; since 5theta>1, eventually 4s_p>=K_p(B)-ell_p. Thus its homogeneous multiplier 16^(Delta t) truncates modulo the shallow denominator at degree <=3. This holds for arbitrary old shallow numerator values; they need not be small, uniform, independent, or computed anew. The local readouts of X_p are not changed by adding O_p, because its normalized lower ell_p digits are zero.

Set
    X'_p=frac(X_p+O_p),
    Y'=frac(sum_(p in S) F_p + sum_(p notin S) rho_p(D_n)).
Then V=frac(sum X'_p+Y') on good starts, using the full finite primary decomposition of MV-02; on bad starts set X'=X and Y'=Y. All the old shallow histories at the three observed primes have been absorbed into the carrier. The remaining prime places' complete histories have NOT been absorbed. Since O_p is cubic on each good fiber, OS-1/2 apply unchanged to X'_p, even with additional arbitrary cubic modulation. This is an exact, source-native reduction of the residual to actual fresh injections within the current plateau plus all outside-prime sectors. The cubic assertion is a polynomial modulo a prime power, not a real smallness claim. The fresh term is generally nonzero; the finite replay specifically checks this.

A new sufficient signed attack on the selected residual: for fixed h!=0, let g_n=e(h Y'_n). Suppose g_n is approximated by e(P(t)), P of degree <=3 on each of J_B contiguous segments of the good fibers, with mean absolute error epsilon_B over good starts normalized by N. This does not assert that the actual residual has that form. Apply the same long-segment Weyl bound with leading denominator unchanged, and count all short segments:
    |E e(h V_n)| << B^(-1/128)+J_B B^(-41/48)+epsilon_B. (OS-4)
Bad starts absorbed. Thus J_B=o(B^(41/48)) and epsilon_B=o(1), for each fixed h and all sufficiently large shells, would prove normality via completed-tail transport and the standard criterion. A persistent fixed-mode witness forces either appreciable residual approximation error or at least order B^(41/48) segments in this class. Synthetic g=e(-h sum X') locks the output and has quartic compensation; it does not satisfy the low-cost cubic condition. No actual bound on the selected J_B or epsilon_B is claimed.

Separately, with f_t=e(h sum X'_p) on the entire ordered stride-four list, linear modulation by the finite DFT frequency is cubic-compatible on every fiber. Thus the normalized temporal DFT satisfies ||fhat||_infty=O(B^(-1/128)). For the same residual phasor g, z=f g, zhat(0)=sum_j fhat(j) ghat(-j). By Parseval and Cauchy–Schwarz, for a set of K temporal frequencies,
    |zhat(0)| <= O(B^(-1/128) sqrt K)+||ghat_tail||_2.
This sufficient sparsity scale o(B^(1/64)) is for the NEW combined/adjusted carrier, not an improvement over DC-05's larger single-carrier sparsity scale. Both are valid different instruments. Neither bounds the actual residual complexity.

Status: OS-01–04 DISCLOSED paper deductions within the stated imported depth certificates. The exact finite probes calibrate algebra and selected source inputs, not the large-shell Weyl asymptotic. The source-selected residual saving remains OPEN.
