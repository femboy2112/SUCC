# Birth-block cancellation: selected terms paid, ensemble contraction, unpaid cross flux

## BC-01. Source and the actual signed target (inherited; fixed throughout)
Fix d>=1, p>=1, a=0 for the probes, b=16^p, I_B={B<=n<2B:n=a mod p}, N=|I_B|. The proofs work for any fixed residue a and large B. Keep the literal original source
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16U_(n-1)+r(n),
    D_n=U_(n+d)-U_n, V_n=frac D_n.
The classical BBP identity and exact signed Green bounds are inherited from UD-08 and SQ-08. For fixed b define
    k_b(t)=b(1-2b||t||)_+-(1-2||t||)_+,
    G_B=N^-2 sum_(i,j in I_B) k_b(V_i-V_j).
SQ-05–07 prove G_B>=0 and G_B->0 iff base-16 normality. All pairs including diagonal (b-1)/N. We do NOT replace this statistic or choose a moving refinement.

Its absolutely summable Fourier coefficients are
    a_h=1/2 [sinc^2(pi h/(2b))-sinc^2(pi h/2)] >=0, a_0=0,
    sum_h a_h=b-1, a_h<=2 b^2/(pi^2 h^2) (h!=0).
These are inherited from SQ-06, including the zero-frequency cancellation. Let Phi(t)=(sqrt(a_h) exp(2 pi i h t))_(h!=0) in complex l2. Then ||Phi||^2=b-1, <Phi(x),Phi(y)>=k_b(x-y) real (with a consistent inner-product convention). Hence G_B=||N^-1 sum Phi(V_n)||^2. This is a positive mathematical kernel, not a Weil form or a physical mechanism.

## BC-02. Authentic birth filtration (DISCLOSED)
Use any common denominator D of all r(t) through end=2B-1+d; for the explicit probes D is the odd lcm up to 8(2B+d), a possibly larger but legal multiple. The combined forcing has odd denominator, even though one of the four separate poles has an even denominator. All reduced source denominators divide this D. Eligible primes ell satisfy
    8(B+d)<ell<=8(2B-1+d)-7, ell=1 mod 4, ell does not divide 16^d-1.
In the actual forcing through end there is exactly one denominator involving ell, equal to ell (all source denominators are <2ell). Its time t and numerator c are
    ell=1 mod8: t=(ell+7)/8,c=4;
    ell=5 mod8: t=(ell+3)/8,c=-1.
Thus ell D_n mod ell = alpha_(ell,n), the exact source-primary phase:
    0 if n<t-d,
    c 16^(n+d-t) if t-d<=n<t,
    c(16^d-1)16^(n-t) if n>=t.
The latter two are nonzero. These are congruences in the ell-integral ring after multiplication by ell; not a mod map from real circle coordinates. The denominator D has valuation one at these primes when chosen as the odd lcm. Integer carry subtraction leaves alpha unchanged.

Assign each eligible prime to the first sampled time >=t-d. At each distinct such index choose the smallest eligible prime; other primes are retained in the fixed complement, not dropped from the source. Consecutive indices between these chosen birth times form blocks J_1,...,J_m of lengths L_j>=1; an initial prefix J_0 before the first birth has length L_0 (possibly 0). Let ell_j be the chosen fresh prime. For n in J_j, alpha_(ell_j,n)!=0 and alpha_(ell_k,n)=0 for k>j. This exact triangular support does not require distinct independent physical source clocks. By PNT in the fixed progression 1 mod4, every fixed proportional subinterval of [8B,16B] contains eligible primes for all large B (finitely many excluded divisors of fixed 16^d-1). Thus for fixed p,d,
    max_(j>=0) L_j/N -> 0,    sum_j L_j^2/N^2 <= max L_j/N ->0.
This pays mesh only, not real phase spread.

## BC-03. Actual selected within-block contribution vanishes (DISCLOSED)
For the literal selected phases V_n, define
    U_B=N^-2 sum_j ||sum_(n in J_j) Phi(V_n)||^2.
The diagonal block j includes all of its internal ordered pairs, even when individual kernel terms are negative. The norm identity gives
    0<=U_B<=(b-1) sum_j L_j^2/N^2=o(1).
This is an unconditional estimate on an actual component of the signed target, using the genuine birth mesh, not a new equivalence criterion or an averaging step. Therefore only the signed cross-block part can survive:
    G_B=U_B+2 N^-2 sum_(i<j) Re<sum_(n in J_i)Phi(V_n),sum_(n in J_j)Phi(V_n)>.
The contribution of any fixed number of adjacent blocks is also bounded in absolute value by (b-1)(2K+1)max L_j/N for |i-j|<=K, using |k_b|<=b-1 from positive definiteness. It vanishes even for K=o(N/max L_j). This is the exact short-block/long-block separation. No sign claim for individual off-block increments.

## BC-04. Fresh-prime conjugate drift contraction (DISCLOSED; ensemble only)
For each chosen ell_j independently take A_j uniform on the nonzero residues mod ell_j, and define
    V_n(A)=V_n+sum_j (A_j-1)alpha_(ell_j,n)/ell_j mod1.
A=1 is the literal source. This is precisely the relative cyclotomic family on the phase roots: CRT chooses a unit mod D with prescribed A_j mod ell_j and 1 mod D/product ell_j. The phase automorphisms are actual algebraic automorphisms of the finite roots of unity; evaluating the real kernel afterwards is an analysis operation, not a field automorphism of the rational scalar G_B. Other embeddings are not the original zero-seeded forcing trajectory. Independence here is the expressly chosen finite counting measure on these units, not an assertion about the selected primes or pi.

For a fresh prime ell with alpha!=0, the conditional vector mean m(t,ell)=E_A Phi(t+(A-1)alpha/ell) has norm squared
    sum_(h!=0) a_h |E_A exp(2 pi i h(A-1)alpha/ell)|^2
    <= (b-1)/(ell-1)^2 + 2 b^2/(3 ell^2)
    <= 4 b^2/(ell-1)^2.
Proof: the geometric character sum over nonzero residues has magnitude 1/(ell-1) if ell does not divide h and 1 otherwise. For the latter frequencies sum the explicit h^-2 Fourier majorant using sum_(k>=1)k^-2=pi^2/6. This is a bound for the FULL Hilbert vector, not just each fixed frequency. It is uniform in the entire complementary phase and all previous multipliers.

Let X_j(A)=sum_(n in J_j)Phi(V_n(A)), F_j=sigma(A_1,...,A_j), m_j=E[X_j|F_(j-1)], M_j=X_j-m_j. Future primes are absent before their birth; hence X_j is F_j measurable, and
    ||m_j||<=2b L_j/(ell_j-1),
    E[M_j|F_(j-1)]=0,
    E||M_j||^2=E||X_j||^2-E||m_j||^2<=(b-1)L_j^2.
Conditional expectation is a finite weighted sum, so no infinite Hilbert integration subtlety. For i<j, E Re<M_i,M_j>=0 by the tower rule. With ell_min=min chosen primes,
    (E G_B(A))^(1/2)
       <= sqrt(b-1) L_0/N
          + sqrt((b-1) sum_(j>=1)L_j^2)/N
          + 2b/(ell_min-1).
Thus E G_B(A)=o(1), and the explicit squared upper bound used in the receipt is three times the sum of the squares. This is stronger than the earlier one-prime average in SCE-05 for the present fixed-scale statistic: it follows the actual sequence of births, keeps the whole complement, pays the entire spectral drift, and identifies exact cross-block mean zero. No external random seed or independence of actual time samples is needed. It still does NOT select A=1.

## BC-05. Concentration of the declared conjugate family (DISCLOSED)
For fixed 0<epsilon<=b-1, take integer H>=8b^2/(pi^2 epsilon), so sum_(|h|>H)a_h<=epsilon/2. For sufficiently large B, ell_min>H and delta=L_0/N+1/(ell_min-1)<= t/2 where t=sqrt(epsilon/[2(b-1)]). If G_B(A)>=epsilon then some 1<=h<=H has |W_B(h;A)|>=t, W=N^-1 sum exp(2 pi i h V_n(A)). In that scalar frequency the fresh-prime drift is <=L_j/(ell_j-1), and real and imaginary centered block increments have conditional mean zero and absolute value <=2L_j. Conditional exponential bound: for mean-zero X in [-c,c], convexity bounds E exp(uX)<=cosh(uc)<=exp(u^2 c^2/2). Iterating and optimizing u proves P(|sum X|>=v)<=2 exp(-v^2/(2 sum c_j^2)). Apply to the real/imag parts and union bound across h:
    P(G_B(A)>=epsilon) <= min(1,4 H exp(-epsilon N^2/[128(b-1) sum_(j>=1)L_j^2])).
This gives quantitative sparsity of bad embeddings as the birth mesh shrinks. It does not make the distinguished vector of all ones typical. No inference about actual-source probabilities, source normality or complexity from a small fraction of bad embeddings.

## BC-06. Exact localization of the selected-source debt (DISCLOSED identity, OPEN estimate)
Evaluate every conditional mean at A=1 along the previously selected prime values, with the original complement. Let delta_B=sqrt(b-1)L_0/N+2b/(ell_min-1). The selected vector N^-1 sum Phi(V_n) differs from N^-1 sum_(j>=1) M_j(1) by norm <=delta_B. Its squared-norm difference is <=2 sqrt(b-1)delta_B+delta_B^2. For each j, ||M_j(1)||<=(sqrt(b-1)+2b/(ell_min-1))L_j, so the sum of its normalized squared block norms is o(1) by BC-02. Therefore the actual signed bound remains exactly the cumulative cross interaction:
    G_B = 2/N^2 sum_(1<=i<j<=m) Re<M_i(1),M_j(1)> + O_b(delta_B+sum L_j^2/N^2).
An upper bound o(1) on this signed sum suffices (negative contributions may compensate positive ones); the known nonnegativity of G_B supplies the other direction. The remainder is now paid unconditionally. Define S_(j-1)=sum_(i<j)M_i(1), the actual prefix. The next proof attempt must bound sum_j Re<S_(j-1),M_j(1)> from above using the original zero anchor and the signed carry flux in CARRIES.md, not by invoking E[M_j|F_(j-1)]=0 at A=1. The empirical cross-block statistic in the receipt is the **uncentered** BC-03 cross term, not a numerical evaluation of all the Hilbert conditional means. Those differ by the explicitly bounded drift and prefix; no extra run is claimed.

BC-03 and BC-04–05 are actual partial estimates with different quantifiers. They pay all within-birth-block contribution and the complete averaged cross interaction respectively. The hard selected cross interaction remains OPEN. A universal deterministic inequality that simply replaces the conditional mean by the actual increment is refuted by SHADOWS.md and by the earlier SCE p-free aligned counterfeit. Finite selected cross-block sign is positive at B=256,1024 with p=1, and at B=16384,p=4; a proposed nonpositive sign at every shell is false (certified receipt). Neither that nor a negative observed value refutes asymptotic signed cancellation.

## Provenance
Parent #698 SQ-05–10, exact pinned head above; #697 UD-06–09; main research/2026-10-24/PI_SOURCE_COLLISION_ENTROPY.md SCE-05–09 (single-prime ensemble/selection firewall); PI_LAG_CARRY_RIGIDITY.md (carry and finite-shadow controls); research/2026-11-06/critical_collision/SLACK_RECURSION.md (signed moving-window recurrence). Standard finite character orthogonality, CRT, Hilbert variance and elementary conditional exponential inequality proved above; classical PNT-AP for fixed modulus 4 inherited as in SQ-09. No claim of literature priority.
