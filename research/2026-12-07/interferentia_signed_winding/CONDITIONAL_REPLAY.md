# SW-06–08 — Constructive same-period null gauges, full-order replay covariance, and carry entropy

Use SW-04/05 notation and I_B={B<=n<2B, n=0 mod4}, N=|I_B|. The key new resource is the *actual* rational null marker xi_(B,n), whose consecutive differences are bounded above and below by constants times the physical clock difference divided by B. No seed randomization, independent prime sampling or unproved selected-digit distribution enters this packet. Credit #732 PAIRED_NORMAL_STREAMS and #735 LAG_INFORMATION: those construct different comparison programs and obtain paired-stream information identities. The present construction instead varies a single rational coefficient in the genuine exact same-period null direction, delays the raw observation, and then restores its actual future source convolution. It is a moving-shell family, not one new infinite canonical source. Read #726 for the common fixed-space escape obstruction.

## SW-06. A deterministic conditional mixing theorem for the normalized delayed comparison

First prove a finite estimate, uniform over any retained label partition independent of the trial index j. Let L>=2 be an integer and sample j uniformly from 1,...,L only for the proof of a finite existence/selection bound. For nonzero integer h, any complex a_n with |a_n|<=1 independent of j, and a label Gamma on the actual N starts with C_B nonempty cells, one has
    (1/L) sum_(j=1)^L E_Gamma
       | E_B[a_n e(h j xi_n)|Gamma] |^2
      << (C_B/N)(|h|+(B/L)(1+log L)).                 (SW-8)
Here xi_n abbreviates xi_(B,n); the empirical cell weights are actual counts/N.

Proof. Fix a clock n. The values h(xi_m-xi_n) over all m in the shell lie in an interval of length O(|h|) and are strictly ordered with spacing at least |h|/(512B) per unit physical clock, by SW-3. For 0<delta<=1/2 the number with distance to an integer at most delta is therefore O(|h|+B delta): there are O(|h|) possible integer centers, and each interval of length 2delta contains O(1+B delta/|h|) sample clocks. This estimate includes the diagonal and does not assume that the clocks in a label cell are consecutive. The geometric average satisfies
    |L^-1 sum_(j=1)^L e(j u)| <= min(1,1/(2L ||u||))
with value 1 at u in Z. Count the pairs with ||h(xi_m-xi_n)||<=1/L, then the dyadic bands (2^k/L,2^(k+1)/L] up to 1/2. Each row sum of absolute geometric kernels is O(|h|+(B/L)(1+log L)); the |h| terms sum geometrically and the B/L terms have logarithmically many bands. On a cell with s elements expand the squared conditional mean, average over j, and bound by s^-2 times the sum of these s row bounds. Multiplying by s/N and summing over C_B cells proves SW-8. This exact second moment argument needs only the signed null source and geometry of chronological spacings.

For each fixed rank m>=1 take the actual prime-power source-address bank X_i(n) of LD-04/05 with its fixed distinct primes p_i=1 mod4. Use the same shell address parameters
    k=m+1, theta=(2k+1)/(2k(k+1)), delta=1-k theta,
    sigma=delta/2^(k+1), Delta_B as in LD-04,
    Lambda=n mod Delta_B,  Delta_B=O(B^(m theta)).
Write rho=1-m theta>0 and beta=b^4. Set
    kappa=min(sigma/(2m),rho/(64(m+1))),
    eta=rho/8,
    q=beta^floor(kappa log_beta B).
All these depend on fixed rank (and q on B); q->infinity very slowly at high rank. Define actual delayed atom bins and original return bin
    A_i=floor(q X_i(n+ell_B)), i=1,...,m,
    A_0=floor(q S_n),  S_n=V_(n+ell_B),
    Gamma=(Lambda,A_1,...,A_m,A_0).
Keep the source addresses from the ORIGINAL B shell, so no address is changed at n+ell_B. In LD-04's polynomial on each fiber, the delay multiplies the starting atom numerator by the unit b^ell_B at its odd prime. Therefore all leading denominator bounds and Weyl saving of LD-05 remain valid for these delayed atom bins. Using q<=beta^floor((sigma/(2m)) log_beta B), the actual (Lambda,A) bin law is at TV distance
    t_atom=O_m(B^(-sigma/2)(log B)^m)
from P(Lambda) times the independent uniform q-grid. The cardinality of the enlarged label Gamma is at most
    C_B=O_m(B^(m theta+(m+1)kappa))
        =O_m(B^(1-63rho/64)).
No joint mixing of A_0 and these bins has been assumed.

Choose the single common trial range
    L_B=max(1,floor(B/(1+floor(log_2 B))^2)).
For 1<=|h|<=B^eta, SW-8 with a=1 bounds the averaged conditional squared coefficient by O_m(B^(-55rho/64)), since (B/L_B)(1+log L_B)=O((log B)^3)=O_m(B^eta). Cauchy-Schwarz gives averaged absolute coefficient O_m(B^(-55rho/128)). The one-dimensional Erdős–Turán inequality applied to each conditional law of frac(j xi_n), with frequency cutoff floor(B^eta), then gives its averaged interval discrepancy O_m(B^-eta): the weighted coefficient sum costs at most O(log B), dominated by the preceding larger exponent. (Classical discrepancy inequality as in LD-05, applied to the finite empirical measure; no statistical model of pi.) Put M_j=floor(q frac(j xi_n)) and
    t_(B,m)(j)=TV(P_(Gamma,M_j), P_Gamma x Uniform_q).
The error of each of the q half-open bins is bounded by its interval discrepancy, so
    (1/L_B) sum_(j<=L_B) t_(B,m)(j)
         = O_m(B^(kappa-eta)).                         (SW-9)
This tends to zero at a power rate for every FIXED m. Multiplication by log q still gives a vanishing average. The huge implied thresholds of inherited Weyl bounds are not estimated by the finite tests.

One can choose a SINGLE computable j_B in [1,L_B] working for every fixed finite rank (no uniform growing-rank Weyl assertion). Choose a nested bank of distinct primes congruent to 1 mod4, for example by an increasing enumeration. Let M(B)=floor(log_2 B). For each m<=M(B) compute the finite rational score
    s_(B,m)(j)=min(1, (log_2 q_(B,m)) t_(B,m)(j)).
If the finite bank/address parameters are not yet available, assign score 1 independent of j. Every fixed rank is available eventually; all bin and clock computations are finite rational operations. q is an integer power of beta, so its logarithm in this score is an integer. Select the smallest minimizing j of sum_(m=1)^M(B) 2^-m s_(B,m)(j). This needs no efficiency assumption and uses actual rational source bins, not an input of pi's normality. The mean of that sum tends to zero: split at fixed m0, apply SW-9 to the finite initial ranks, and bound the tail by 2^-m0. Its minimum is no greater than its mean. Hence for every fixed m,
    t_(B,m)(j_B) log_2 q_(B,m) -> 0.                   (SW-10)
The proof does not exchange rank and shell limits. An implementation of this full expensive multi-rank search is not claimed; the executed finite search in replay_probe.js minimizes the exact TV for smaller declared label banks. The limiting deterministic selection procedure is proved here.

All W_(B,j_B)=P+mu_(B,j_B) Z have the SAME real endpoint pi/16 and exact binary zero anchor. Their angular coefficient is one, the known null derivative records their changed mu, and the ordinary observation transport is paid by SW-04. Yet the delayed marker is asymptotically uniform even conditional on the genuine original output bin and every fixed bank of genuine atom bins and source-time address labels. This is a same-period, zero-seeded comparison theorem; it is NOT a second normal endpoint or an alternate run of the exact canonical four-pole weights.

## SW-07. Full-order cancellation BEFORE replay; the original defect reappears in conditional covariance

Use the selected j_B of SW-06, and H=H_(B,j_B,n), C=C_(B,j_B,n) from SW-4. Write X_i=X_i(n+ell_B), A=(A_1,...,A_m). For any fixed nonzero integer h define conditional phasors on the actual bin law
    g_H(lambda,a)=E[e(h(H-sum_i X_i))|Lambda=lambda,A=a],
    g_C(lambda,a)=E[e(h C)|Lambda=lambda,A=a],
    g_R(lambda,a)=E[e(h(H+C-sum_i X_i))|Lambda=lambda,A=a].
Use zero on empty empirical cells. These are all observations of the SAME clock sample, with the exact replay correction, not independently sampled ports.

On Gamma=(Lambda,A,A_0), the phase in g_H differs from
    e(h(A_0-sum_i A_i)/q) e(h M_(j_B)/q)
by O_(h,m)(1/q+B^-1), using SW-5 and the bin edges. The g_C phase differs from e(-h M_(j_B)/q) by O_h(1/q+B^-1+L_B/B^2). For q>|h| the uniform marker bin mean of either nontrivial character is zero. Average the conditional discrepancies on Gamma and use Jensen after forgetting A_0. Thus the empirical L1 norms of g_H and g_C are
    O_(h,m)(t_(B,m)(j_B)+q^-1+B^-1)=o(1).
Their magnitudes are <=1, so their squared L2 norms also tend to zero. Transport to the LD-06 reference Hilbert space P(Lambda) x Uniform((Z/q)^m) costs at most 2t_atom in these squared norms. Let P_full=product_i(I-E_i) be the full-order orthogonal projection there. We obtain
    ||g_H||_ref ->0,  ||g_C||_ref ->0,
    ||P_full g_H||_ref ->0.                            (SW-11)
Thus a deterministic, exactly anchored same-period moving null chart can suppress *every fixed-rank delayed residual prediction*, including its complete signed interaction, before the missing future weights are restored. This is not an upper bound for the original canonical g_R.

Indeed, exact conditional multiplication gives the bilinear identity
    g_R = g_H g_C + K,
    K=Cov(e(h(H-sum_i X_i)), e(h C)|Lambda,A),          (SW-12)
with no complex conjugation in this signed covariance. The product term tends to zero in L2(ref) because |g_C|<=1. But SW-4/5 show
    H+C=S+O(L_B/B^2) mod1.
Use LD-06's full-order identity for this pair, on the unchanged atom bank:
    E_B e(h S)
       = E_ref[ product_i e(h A_i/q) P_full K ] + o_m(1).
The error consists of O_h(L_B/B^2), the atom bin-edge and TV costs, and ||g_H g_C||_ref. The delay shift itself changes the original selected shell average by O(ell_B/B). This proves the following quantitative, actual-source conclusion:

If pi is nonnormal, fix the SAME nonzero mode h and witnessing shells B_j of LD-06 and pass to a subsequence with original Weyl mean -> z_* !=0. For EVERY fixed rank m, along those shells,
    E_ref[ product_i e(h A_i/q) P_full K ] -> z_*,
    liminf ||P_full K||_ref >= |z_*|.                  (SW-13)
All hypothetical persistent signed bias has been localized in the conditional replay covariance, despite the vanishing individual conditional phasors. This is a particularly sharp realization of the retained-information principle: apparent cancellation after an unpaid delayed projection is not a selected-source proof. The exact correction term must be paired with the same record. It is not valid to average or discard it independently.

There is also a law-level formulation. Along any weak limit nu of the actual (X_1,...,X_m,S) empirical records, (SW-10) and q->infinity imply that the added marker frac(j_B xi) has independent Haar law in the joint limit. Proof: approximate continuous functions of the finite phases by bin-constant functions uniformly; t_(B,m) controls their joint law, then pass to the limit. No convergence assertion about the source marginal itself. In particular if S has limit law mu, the pair (H,C) has limiting law (s+u,-u) with s~mu, u~Haar independently. Both marginals are Haar. The pair is Haar on T^2 iff mu is Haar, because its sum is s and the corresponding integer torus coordinate map is invertible. This is a same-period delayed analogue of #732/#735, not a fixed modified endpoint. If all actual source shells have Haar limits, the pair is jointly Haar on all shells; if not, a joint defect survives. These assertions use the selected j_B, not a separate random j at every n.

## SW-08. Exact carry support and the reappearing information rate

Use logarithms base two. Let
    B_1=floor(q H), B_2=floor(q C),
    A_0=floor(q S), M=floor(q frac(j_B xi)).
All phases are represented in [0,1). By SW-5 the two small error lifts have magnitude <1/q for large B. Taking floors gives the following exact finite support relations (not a claim that carries are zero):
    B_1 = [A_0+M+c_1]_q,   c_1 in {-1,0,1,2},
    B_2 = [-M+c_2]_q,      c_2 in {-2,-1,0,1}.
Consequently given (A_0,M) there are at most 16 pairs (B_1,B_2), and conversely (B_1,B_2) allow at most 16 pairs (A_0,M). These counts remain valid with extra conditioning.

For F=(Lambda,A) or for F empty, SW-10 and the elementary finite-alphabet entropy bound imply
    H(M|A_0,F)=log_2 q-o(1).
For clarity, a conditional coupling to uniform of mismatch probability t gives entropy loss <=h_2(t)+t log_2 q; use concavity and the actual averaged conditional t. The selected t log q->0, not just t->0. The two joint bin entropies H(B_1,B_2|F) and H(A_0,M|F) differ by <=4 bits. Also given A_0,B_1 there are at most four M values, and given B_2 at most four M values. This gives both marginal conditional entropies of B_1 and B_2 between log_2 q-2-o(1) and log_2 q. Combining,
    I(B_1;B_2|F)=log_2 q-H(A_0|F)+O(1)+o(1),          (SW-14)
with absolute bounded carry term (eight bits suffice). With F empty this is an actual moving-bin information ledger for the signed delayed pair. It does not add separate information charges for different ranks or identify mutual information with physical energy. Keeping the actual pair rather than its two marginals is load-bearing.

The raw bin A_0 and the true completed return word of SW-2 have entropy difference <=log_2 3 by the tail transport, also with the same fixed side labels. In particular the unconditional rate in (SW-14) is the original moving-depth digit entropy deficit up to a bounded error. If nonnormality holds, choose a fixed k-word deficit delta_0>0 on an unbounded witnessing shell sequence of the stride-four completed orbit, as in AC-07/OS-06. Split its J=log_beta q word into disjoint k-word blocks. The empirical law of every shifted k-block differs from the first by at most J/N in TV, because the completed stride-four evolution is exact multiplication by beta and the sample is chronological. Their entropy differences are o(1) uniformly for fixed k and J=O(log B). Subadditivity gives
    D_J >= floor(J/k)(delta_0-o(1)).
The shift ell_B=O(log B) costs o(1) for the fixed k-word law. Therefore a nonnormality witness forces positive liminf of I(B_1;B_2)/J on that sequence. Conversely an all-shell bound I(B_1;B_2)=o(J) at ANY ONE fixed rank proves every fixed deficit vanishes, and hence normality. This is a sufficient moving-depth gate, NOT asserted necessary at this prescribed growing resolution for all normal sequences.

On a stationary limiting law mu of the original completed stride-four phase, the pair law above is the image of mu x Haar by (s,u)->(s+u,-u), which commutes with the common beta multiplication. Its bin entropy rate is h_beta(mu)+log_2 beta (bounded seam cost for each finite word). Both marginal rates are log_2 beta. Equivalently on the limiting law apply the same exact carry support with independent Haar u at each word depth and divide by word length. The information rate of the two paired streams is therefore
    log_2 beta - h_beta(mu).
This statement takes the stationary measure limit BEFORE the word-length limit, allowing atoms of mu at bin boundaries, and is distinct from claiming convergence of the prescribed empirical moving-depth rate. Maximal entropy for the radix partition implies every finite word uniform by subadditivity; no independence assumption about actual pi digits. Thus the only remaining rate to estimate is genuinely the source-selected one. A synthetic lock S=0 passes the comparison marginal mixing but has full paired deficit, as the law-level formula explicitly shows.

## Frontier and verdict

The new positive result SW-8–11 is a uniform finite-partition smoothing theorem for a rational trial direction obtained from the ACTUAL null source. All selected moving charts compute the original period and have exact binary anchors; even their ordinary HARMONICA verdict transports at negligible normalized cost. However, they do not share both normalized jets of the authentic P (their first derivative records mu), and their unpaid high-frequency delayed readings are not faithful replay. SW-13/14 locate precisely the signed interaction and information debt restored by causal reinsertion. This provides a strong hostile control against any proposal that a convenient normalized mixing view, or constructibility of the angular circle, proves the selected arithmetic distribution.

Two possible next genuine source estimates are (i) the signed delayed commutator SW-6 on all late shells, or (ii) the full-order replay covariance SW-13 / unconditional information rate SW-14. These are not claimed independent proofs; both retain the actual Weyl obstruction. The known smooth marker can be averaged away only while its inverse correction is not simultaneously read. If the observer retains the exact physical clock, the marker and its replay correction are deterministic and conditional uniformity cannot follow. Increasing the clock-bin resolution enough to predict that correction adds a real label budget to SW-8; one cannot apply the small-cell estimate with no charge. The cofinal rigidity of #734 identifies the program, not the statistics of its selected tape. No selected-source commutator or covariance saving has been established; R0, HARMONICA, pi normality and RH remain OPEN.

