# GO-06/07 — Growing clock refinement and the observer-independent entropy verdict

Use SW-04–09 and LD-04–08, keeping the original physical source addresses and chronology. GO-04/05 deals with stationary limit laws. Here the observation fields themselves can grow with the shell, subject to an explicit budget. The new source-specific estimates concern the prime-address atoms and the null trial marker, not the original return marginal. All parameters introduced below depend on the fixed rank m and not on an assumption about pi normality.

## GO-06. Real atom mixing survives a growing binary and macro-clock refinement

Use b=16, beta=b^4, fixed d=16, I_B={B<=n<2B:4|n}, N=|I_B|, delay ell_B as in SW-04. Fix a bank of m distinct primes p_i=1 mod4, k=m+1. Use LD-04's parameters
    theta=(2k+1)/(2k(k+1)), delta=1-k theta,
    rho=1-m theta=theta+delta, sigma=delta/2^(k+1).
In particular delta>0 and theta>1/(k+1). Let Delta_B be the original odd-prime fiber step with its fixed factor M divisible by four. Choose nonnegative rational exponents alpha,gamma satisfying
    alpha+gamma <=1/(2k).
For the concrete new instrument take alpha=gamma=1/(4k). Define the refined step and macro interval labels
    a_B=floor(alpha log2 B), Delta'_B=2^a_B Delta_B,
    R_B=max(1,floor(B^gamma)),
    L_B^clock=(n mod Delta'_B, floor(R_B(n-B)/B)).
All floor powers can be calculated by exact integer inequalities for rational exponents. A label fixes the arithmetic clock n/4 modulo at least 2^a_B and the macrotime to width 1/R_B. Via #646's isometric F(n), the corresponding actual arithmetic state residue U_n mod 2^(a_B+2) is known. This is not a symbolic digit reversal.

The prime-power atom from the original B shell at delayed clock n+ell_B is
    X_i=frac(w_i(b^d-1)b^(n+ell_B-t_i)/p_i^K_i),
    K_i=floor(log_(p_i)(8B)), t_i=ceil(p_i^K_i/8).
For sufficiently large B, these are literal active source addresses and t_i<=B. The whole bank remains fixed while traversing one shell. As in LD-04, remove the fixed valuation nu_i=v_(p_i)(b^d-1), giving reduced depth r_i=K_i-nu_i. For each refined clock label, n=n_0+Delta'_B t for a consecutive range of integer t. Its length is uniformly
    L asymp B^(rho-alpha-gamma).
Proof: the macro intervals have integer lengths B/R_B+O(1), all nonempty fibers with the given residue have progression counts equal to interval length/Delta'_B up to O(1), and rho-alpha-gamma>=delta+theta-1/(2k)>0. There is no averaging over hypothetical offsets.

Since each p_i is odd, LTE gives
    v_(p_i)(b^Delta'_B-1)=v_(p_i)(b^Delta_B-1)=s_i.
The shift ell_B merely multiplies the reduced numerator by an odd-prime unit. Thus the exact binomial truncation of LD-04 has the same degree k and leading coefficient denominator Q_h with
    B^(delta/2) << Q_h << B^(m delta)
uniformly for integer frequency vectors 0<||h||inf<=B^(delta/2). This includes selected primes dividing k!: use the rational coefficient and the unique smallest p_i-valuation as in LD-04. It does not require taking an inverse of k! modulo p_i.

Now
    Q_h/L^k << B^(-1+k(alpha+gamma)) <= B^-1/2,
and 1/L << B^-delta. Since 1/Q_h<<B^-delta/2, the classical degree-k Weyl inequality with epsilon=delta/2^(k+1) gives the SAME saving
    |E[e(sum_i h_i X_i)|L_B^clock]| << B^-sigma.      (GO-9)
The bound holds uniformly over actual refined fibers. Arbitrary polynomial modulation of degree <k on each progression is allowed by the leading-coefficient proof. Erdős–Turán–Koksma and q<=B^(sigma/(2m)) yield
    TV(P(A|L_B^clock), Uniform_q^m)
                 =O(B^(-sigma/2)(log B)^m),          (GO-10)
where A_i=floor(q X_i); uniform in fibers. This extends LD-05's conditional theorem to growing macro/adic clock resolution. It does not imply the output is uniform given those labels. In particular, the positive-entropy side information represented by A must not be classified as merely the zero-entropy clock in GO-05. The finite exact giant-clock tests in refined_probe.js check the unchanged prime valuations, delayed polynomial identities, refined cell membership and conductor including factorial primes; they do not estimate the limiting Weyl sum.

## GO-07. One null trial selector with the refined labels, and a corrected objective deficit

For the chosen alpha,gamma write rho'=rho-alpha-gamma>0. Put
    kappa=min(sigma/(2m),rho'/(64(m+1))),
    eta=rho'/8,
    q=beta^floor(kappa log_beta B).
Use the actual delayed original RAW return bin A_0=floor(q S_n), S_n=frac(D^P_(n+ell_B)), and the joint label
    Gamma=(L_B^clock,A,A_0).
Its number of nonempty cells is O(B^(1-63rho'/64)), since there are O(B^(m theta+alpha+gamma)) clock labels and at most q^(m+1) bin labels per clock. The label bank is independent of the null trial index. No original-output mixing has been used.

The improved conditional Fejer bound (GO-11 in GLOBAL_FRAME.md) or the original SW-8 suffices for the following conclusion. For integer 1<=|h|<=B^eta and trial range
    L=max(1,floor(B/(1+floor(log2 B))^2)),
the average conditional second moment of e(h j xi_n) over 1<=j<=L is O_m(B^(-55rho'/64)). Indeed C/N=O(B^(-63rho'/64)) and |h|+B/L=O(B^eta) (the old logarithmic loss also fits). Cauchy–Schwarz and the ordinary one-dimensional Erdős–Turán inequality give average interval discrepancy O_m(B^-eta). Hence, for M_j=floor(q frac(j xi_n)),
    mean_j TV(P_(Gamma,M_j),P_Gamma x Uniform_q)
                   =O_m(B^(kappa-eta)).
Multiplying by log q still gives a vanishing mean for each fixed rank. Choose one nested bank of primes and one j_B for each B by the exact finite weighted-minimum procedure of SW-06, now with the refined labels: minimize the sum over m<=floor(log2 B) of 2^-m min(1, log2(q_m) times the corresponding TV), taking the least index in a tie. If a finite fiber/depth is not available assign rank score one independent of j. For every fixed rank it is eventually available. By bounding the tail of the sum by 2^-m0 and using the estimates on each fixed initial bank, the minimum tends to zero. Thus each fixed rank satisfies the strengthened SW-10 with these new clock labels. This is a computable moving-shell choice, not an efficient algorithm claim, and not necessarily the same j_B as selected for the previous label bank.

For that fixed-in-shell parameter j_B, not the pointwise lock policy of GO-02, take the comparison H and its exact future correction C from SW-04/05. Then H and C have the same conditional mixing and replay identities of SW-07 with L_B^clock replacing Lambda. In particular the two marginal conditional phasors vanish in the reference L2, and the paired product recovers the source. The argument is the same paid bin-edge comparison and conditional expectation on the expanded Gamma, followed by (GO-10). For fixed m and h the resulting global signed full-order covariance reproduces the SAME source witness on any nonnormality subsequence, with the expanded clock labels. This is an extension of the existing localization, not an upper bound on the selected covariance.

Here is the new objective entropy bookkeeping at this growing finite resolution. Let B_1,B_2 denote the q-bin labels of the two delayed/replay ports. The exact four-valued carry supports of SW-08 apply because q times each of the source errors tends to zero. With F=L_B^clock, the selected null marker has entropy log2 q-o(1) given (A_0,F,A). Consequently
    I(B_1;B_2|F,A)=log2 q-H(A_0|F,A)+O(1)+o(1).
The universal Shannon chain rule is
    log2 q-H(A_0|F,A)
      = [log2 q-H(A_0)]+I(A_0;F)+I(A_0;A|F).
It is an exact decomposition even when the clock fields identify much of the finite history. Thus the objective corrected report
    D_obj=I(B_1;B_2|F,A)-I(A_0;F)-I(A_0;A|F)
          =log2 q-H(A_0)+O(1)+o(1).                 (GO-12)
The bounded term is at most the SW-08 eight-bit carry cost plus the o(1) entropy-continuity error. The completed word costs at most another log2 3. D_obj can be slightly negative at finite depth, because of bounded carry error; it is not an unqualified nonnegative truth metric. The two subtractions are actual mutual informations of a joint source sample, not assumed independent charges. If more observation labels are used, their joint field must be retained and the conditional-marker hypothesis rechecked; merely adding marginal costs double-counts shared records. This formula is an objective comparison of the ORIGINAL empirical law, rather than a change of that law by subjective conditioning.

At the prescribed moving q=beta^r, vanishing D_obj/r on all late shells would imply normality by AC-07/OS-06 and SW-08's fixed-word-to-growing-word amplification. Conversely a nonnormality witness forces positive liminf along the witnessing shells. For arbitrary normal sequences a prescribed moving-depth deficit need not be small, so necessity is asserted only in the stationary-order version, not at that finite moving schedule. In the stationary-order version GO-8 removes clock rate and subtracts the actual atom-coupling rate; the exact intrinsic defect is log2 beta-h(mu). Under normality, a large conditioned replay coupling can therefore be a byproduct of the additional positive-entropy observer information. It is not enough to prove that one subjective covariance is large or small.

These are selected-source clock/atom reference estimates and exact accounting. They do NOT prove that D_obj/r tends to zero for pi. The remaining positive-rate defect must still be excluded by a genuine arithmetic estimate. No full root/Lean/CI campaign, merge or canonical source change.

