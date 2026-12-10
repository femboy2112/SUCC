# MACHINAE II — reversible plate returns, adaptive signed cubes and growing primary excision

This is an extension of read-only #775 VA-05–07 (73d33fc6791a02431100fbd28e3c38bedbdc6e09) and parent #776 RP/AP. The fixed-order common-stride excision was already proved in VA-07. New contributions: explicit minimal label-preserving stride, heterogeneous and history-adaptive plates, exact return records, a growing-prime-bank theorem with paid iterated Cauchy–Schwarz cost, and a universal selected conductor obstruction on the full original odd phase. The actual real signed cube upper bound remains OPEN.

## MP-01. Uniform terminal transport even for data-dependent banks

b=16, N=2B+1, R_N=15U_N=a/q reduced odd denominator q. For each Q_p=p^e_p||q retain actual CRT charge c_p=[a(q/Q_p)^-1]_(Q_p), which is a p-unit. S=b^B and v=[a q^-1 - sum_p c_p Q_p^-1]_S, the no-floor word of TC-01/VT-05 (last inverses modulo S). The omitted floor is ell=floor(sum_p c_p/Q_p), 0<=ell<omega(q); w=[floor R_N]_S=[v+ell]_S. For ANY bank P of actual odd-primary ports put
    w^(P)=[v+sum_(p in P)c_p Q_p^-1]_S,
    Z_(P,h)(t)=exp(2 pi i h [w^(P)/b^t + sum_(p in P)[c_p b^-t]_(Q_p)/Q_p]).
The actual completed 15-times phase y_(N-t)=(R_N+15T_N)/b^t modulo 1. By inverse reciprocity its difference from the phase inside brackets before h is, modulo 1,
    (ell+{R_N}+15T_N-sum_(p in P)c_p/Q_p)/b^t.
Every Q_p<=8N (the original common envelope divides the lcm of active addresses). Thus omega(q)=O(B), and the displayed numerator is O(B) uniformly over banks, including a different P chosen on each clock or history cell. Sum min(2,const_h B b^-t) over t=1,...,B to obtain
    W_B(h)=B^-1 sum_t Z_(P(t),h)(t)+O_h(log B/B).
This is a uniform error with NO multiplier equal to the number of chosen banks. For later cubes keep P constant on the particular cell throughout all its vertices. No CRT carry is silently discarded. The moment chart adds the inherited O_h(B^-1/4), not used here.

## MP-02. Exact arithmetic excision and minimal stride

Let a_p=max(0,e_p-v_p(h)) for fixed nonzero integer h, where v_p(h)=v_p(|h|). A multiplicative difference delta_d Z(t)=Z(t+d) conjugate(Z(t)) multiplies the suffix exponent at the latest clock by (1-b^d). For k positive gaps d_i, define D=sum_i d_i, C=prod_i(1-b^d_i). The exact k-cube exponent on an extracted odd port is h c_p b^-(t+D) C/Q_p modulo one; on the actual complementary word it is h w^(P) C/b^(t+D). This follows by multiplying the finite difference operators, no probabilistic approximation.

The odd port is erased iff sum_i v_p(b^d_i-1)>=a_p (units c_p are important). The binary denominator of the complementary term is unchanged compared with h w^(P)/b^(t+D), because C is odd. For a label cell that is one residue class mod J inside an interval, choose different strides L_i divisible by J and allow positive gaps d_i=j_i L_i. All nonzero choices j_i>=1 erase P whenever sum_i v_p(b^L_i-1)>=a_p for every p. For a bank containing the single choices j_i=1 this condition is also necessary for uniform excision. This separates the branch-label preservation cost from the conductor deletion cost.

In particular the MINIMAL common stride for k identical plates is
    L=lcm(J, ord_(p^ceil(a_p/k))(b) for active p in P with a_p>0).  (MP-STRIDE)
The characterization follows directly from the order criterion. For computation let D0=lcm(J,ord_p(b) over active p). LTE for odd p gives the equivalent expression
    L=D0 prod_(active p) p^max(0,ceil(a_p/k)-v_p(b^D0-1)).
Other prime factors of the multiplier do not change v_p. For inactive ports no order condition is needed. A bank may be selected from the actual conductor ledger at the history leaf. The formula is deterministic and requires no guess about the real phase. It reproduces #775's ternary stride at J=1,k=2. Heterogeneous plates can allocate required valuations across rounds, rather than using a single common stride; MP-03 pays their different observation horizons. The condition is on phase erasure, not on quantum norm dissipation.

## MP-03. Reversible return records and heterogeneous signed cube inequality

Let a finite cell have n observations at clocks t=a+J x, x=0,...,n-1, unit phases Z=Z_(P,h) and fixed bank. Each declared L_i=J s_i, with s_i positive integer. Choose H_i>=2 shift choices U_i={0,s_i,...,(H_i-1)s_i} on the compressed cell. For a single chosen tuple of positive gaps, the shortened derivative array plus the first d_i/J values of each previous derivative level is an exact recovery record, provided the total shortened length is positive. Indeed Y_(i-1)(x+s_i')=Y_i(x)Y_(i-1)(x), where Y_i is its multiplicative difference and s_i'=d_i/J. Reconstruct in reverse plate order. The record has sum_i d_i/J boundary phase values, and gives back the full original array, not merely its mean. This counts coordinates, not bits or physical cost: exact rational phase labels may be large. Retaining the actual records prevents calling deleted information nonexistent. Recovery is independent of whether a statistical mean is small.

For the averaged observation extend f(x)=Z(a+J x) by zero to the cyclic group of size M=n+sum_i(H_i-1)s_i. For uniform independent choices u_i,v_i in U_i, define the k-cube average using conjugates on alternating vertices and normalized group counting. The standard repeated shift-Cauchy argument gives
    |E_M f|^(2^k) <= E_(x,u_i,v_i) cube(f;x,u,v).
For clarity, the first step bounds the squared mean by E_x |E_(u_1) f(x+u_1)|^2. At each next step write the current cube average as E_(old choices) E_x g(x); Jensen gives its squared modulus <=E_(old choices)|E_x g|^2, and shifting g by the next independent shift set followed by Cauchy–Schwarz gives the expanded next cube. Thus each averaged right side is real nonnegative and bounds the required power. This is valid for different U_i and any chosen data-dependent plate family once fixed on the cell.

There is no wrap on a nonzero cube: the ambient gap has length M-n and the shortest passage across it between support points has length M-n+1, greater than each edge. Lift every connected cube edge to the original interval, then translate to its minimum corner. Absolute differences j_i s_i have weights w_i(0)=1/H_i and w_i(j)=2(H_i-j)/H_i^2 for j=1,...,H_i-1. Both orientations are paired, producing the real part of the signed positive-gap cube. If any j_i=0, the nonzero cube product is exactly one (conjugate pairs), with actual overlap max(0,n-sum_i j_i s_i). Normalize these diagonal terms by n and call their weighted sum D_cell. It satisfies 0<=D_cell<=sum_i 1/H_i. For all positive j_i, MP-02 kills the extracted bank exactly if the certified stride conditions hold. Their weighted signed term is
    R_cell=sum_(j_i>=1) prod_i w_i(j_i) Re[
          (1/n) sum_(valid x) exp(2 pi i h w^(P) prod_i(1-b^(j_i L_i))/b^(a+J x+sum_i j_i L_i))].
The valid x are precisely 0<=x<n-sum_i j_i s_i. Keep the actual incomplete interval and signs. Then
    C_cell=D_cell+R_cell is in [0,1],
    |mean_cell Z|^(2^k) <= (M/n)^(2^k-1) C_cell.         (MP-BOX)
The factors follow from |E_M f|=(n/M)|mean_cell Z| and the exact overlap factor n/M on the right. Nonnegative C_cell is the FULL moment, not R_cell in isolation. No assumed positivity of the individual off-diagonal signed cube averages.

## MP-04. Adaptive proof machine with a paid error budget

Partition the actual B clocks into disjoint history leaves, each a single arithmetic progression intersected with an interval (the adaptive Collatz clock in MC-02/04 has this property). On each leaf select a bank, number k_l<=K of plates, strides, and shift counts, using actual labels or any predeclared arithmetic receipts. Define bad leaves as those where a desired horizon/depth certificate fails; let beta_B be their total sample fraction. Good leaves satisfy M_l/n_l<=1+eta_B. Their literal bank-dependent means sum to W_B(h) within MP-01's uniform transport error. Since C_cell<=1, MP-BOX and Jensen for the concave power 2^-K imply
    |W_B(h)| <= beta_B + (1+eta_B)
        [sum_good (n_l/B)(D_l+R_l)]^(2^-K)
        +O_h(log B/B).                                  (MP-LEDGER)
Indeed increase each k_l to K in the bound on a number in [0,1], then sum with cell weights (give omitted bad weight argument zero in Jensen). This is a certified recursive observation protocol. The source port identities and return record are exact; the selected real estimate has an explicit nonnegative residual moment; the observer cannot merely set it to zero by deletion. Varying the choices by leaf does not require independence, but the cost of extra observer transcript beyond the declared label must still be charged for entropy interpretations (AP-03).

A sufficient target is beta_B->0, eta_B->0, and -log(C_B^good)/2^K->infinity, where C_B^good is the weighted good-cell full moment. Interpret C=0 as immediate success. At fixed K vanishing of the moment suffices. A power-saving signed upper bound on the weighted R_l plus small diagonal budget suffices at growing K under the next theorem. No general reverse implication is asserted.

## MP-05. Growing bank theorem: exact excision beyond fixed-prime/fixed-order arguments

Fix 0<kappa<1, 0<rho<1, lambda>=0, eta>0 with lambda+rho+eta<1. Let k=floor(kappa log_2 log B) for sufficiently large B, H=floor(B^eta). Take a partition into whole-shell residue cells of periods J_l<=C B^lambda (constant C). In particular MC-04 with stopping threshold B^lambda gives such a partition for lambda>0. Each cell may choose its bank among the first floor(rho k) odd primes, omitting absent or inactive ports. Use the minimum common stride MP-STRIDE on each leaf.

The first r odd primes have size at most 2^(r+1) by Bertrand's postulate (or use PNT); consequently prod_(p in bank) p(p-1)=exp(O(r^2))=B^o(1). Since Q_p<=8N, ord_(p^ceil(a_p/k))(b) divides (p-1)p^(ceil(a_p/k)-1), and a safe upper bound is (p-1)p Q_p^(1/k). Thus
    L_l <= J_l B^(rho+o(1)),
uniformly in chosen banks and labels. The cell count is n_l=B/J_l+O(1), so its overhead is O(k H L_l/B)<=B^(lambda+rho+eta-1+o(1))=o(1). All these actual banks, whose permitted cardinality grows like log log B, are erased exactly on the off-diagonal cubes. The diagonal contribution is <=k/H=B^(-eta+o(1)). The root loss is explicitly paid: 2^k<=(log B)^kappa. If the weighted signed complementary R_l obeys an upper bound O(B^-delta) for some delta>0 on the literal source, then MP-LEDGER gives
    |W_B(h)| <= O_h(log B/B) + (1+o(1)) exp(-c (log B)^(1-kappa))
for some c>0 (use the full moment >=0 and its upper bound B^-min(delta,eta)+o(1)). This is a new growing-bank reduction, not a claimed selected upper bound. It can use heterogeneous plate choices, though this existence proof uses common strides within each leaf. All nontrivial fixed harmonics with such a selected estimate would suffice for normality via Weyl and the existing completed-shell/prefix transport. k must not be allowed to grow faster without separately paying the exponential moment root loss.

## MP-06. A genuine selected conductor obstruction

Consider the FULL odd rational terminal phase exp(2 pi i h a b^-t/q), evaluated modulo the odd denominator. For any positive gaps d_i with D=sum_i d_i, its cube has exact reduced denominator
    q_rem=q/gcd(q,h prod_i(1-b^d_i)).
This is because a and b are q-units. The denominator is the product of its surviving reduced odd-primary conductors. It is NOT the binary suffix denominator, and this arithmetic estimate is NOT a lower bound for real-circle discrepancy. From inherited PF-05 (research/2026-11-04/frobenius_prime_saturation/PROOFS.md), log den U_N=(6+o(1))N, hence log q=(12+o(1))B at N=2B+1 (multiplication by 15 changes log denominator by O(1)). For fixed h,
    log q_rem >= log q-log|h|-D log 16.
Consequently for D=o(B) the surviving full odd phase has log denominator (12+o(1))B, and even for the longest valid positive cube contained in the B-clock shell (D<=B-1),
    log q_rem >= (12-log 16+o(1))B.                    (MP-BARRIER)
In particular one cannot erase every original odd port by any finite sequence of positive chronological differences whose entire cube stays inside the shell, no matter how clever the adaptive choices. Complete erasure would require D>=((12/log16)+o(1))B, which is outside this domain. The result uses the actual selected conductor, not merely a common denominator envelope or a random choice of prime. This is a precise boundary on exact excision, not an impossibility theorem for the selected cancellation; a large conductor can represent arbitrarily small real phases. The complementary binary part is also not removed by the odd factors, as MP-02 shows.

## MP-07. Crucible and next attack

A changed no-floor word v=0 with the extracted charges held fixed has w^(P)=[sum_(p in P)c_p Q_p^-1]_S; reciprocity yields Z_(P,h)(t)=exp(2 pi i h sum c_p/(Q_p b^t)), asymptotically near one on most clocks, uniformly even when the bank grows within the original envelope. The exact conductor excisions remain valid, and for sublinear horizons the signed cube can be large. This is a changed word, not the literal zero-seeded recurrence. #773 IF-04 and S3/VQ-02 give stronger same-forcing and same-denominator controls. Conversely an unextracted complement w^(3)=0 may give a mixing ternary phase whose exactly excised cubes are all one. Thus the strong cube target is sufficient, NOT necessary for all normal comparisons. Arbitrary label saturation and arbitrary spectral cuts can also destroy the desired observable, as in #776 AP-01/02. These controls prohibit inferring real cancellation solely from exact excision, conductor growth, or the Collatz branch law.

The immediate selected task is to estimate the signed R_l against the actual unreplaced complement w^(P), retaining exact prime charges, binary winding, incomplete support and branch-dependent shift. Try a bounded-depth plate schedule first, then the growing-bank theorem only after a quantitative residual saving has been established. Combine with CH-01 short predecessor-history balance and MC-STOP's paid projection; do not insert normality, generic independent prime coordinates, or a typical Collatz seed into the estimate. The obstruction MP-BARRIER indicates that the surviving extensive conductor must be controlled as a REAL signed phase, not eliminated wholesale.

Scope and provenance: MP-01–04 finite paper deductions (TC-01/VT-05, DA, VA-05/06 inherited). MP-05 uses elementary Bertrand and actual denominator envelope; MP-06 uses inherited PF-05; MP-07 hostile controls. No priority, physical quantum evolution, Collatz-conjecture proof, pi-normality or RH claim. All selected asymptotic cube/Weyl/purity/entropy bounds remain open.