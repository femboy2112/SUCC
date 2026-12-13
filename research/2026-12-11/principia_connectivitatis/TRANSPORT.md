# CT-01–05. Source-selected connectivity and the cost of causal reach

## CT-01 — Complete balanced cycles and the finite-order Weyl echo (DISCLOSED)

Take base b>=2, a deterministic infinite digit tape, J_n its digit at n, V_L(n) its next L digits. When applying to pi use the exact completed radix orbit x_n={b^n pi/16}, b=16, J_n=floor(b x_n), V_L=floor(b^L x_(n+1)); uniform sample on the actual I_B=[B,2B). The native source has literal zero boundary. A word w_n=(J_n,V_L(n)) retains its chronological mark. Let N_(j,v) count its occurrences; no source averaging. The pairwise rotation capacity from DFU-03 is M=sum_(v,j) min(N_(j,v),N_(j+1,v)), tau=1-M/B. The maximal coverage by disjoint complete b-cycles with same suffix and all b predecessor digits is exactly

    C=b sum_v min_j N_(j,v), beta=1-C/B.

Necessity is counting, sufficiency by grouping the first, second, ... occurrences of each digit in each suffix fiber. Each full cycle contributes b edges. For conditional digit counts a_j in a fixed fiber, M_v=sum a_j-(1/2)sum|a_j-a_(j+1)|. Let a_min, a_max denote extrema. Then N_v-b a_min<= (b-1)(a_max-a_min), and a_max-a_min <= (1/2)sum cyclic differences (two arcs join extrema). Sum and divide:

    tau <= beta <= (b-1) tau.

Construct a permutation U on the B clock basis states rotating each full cycle by one digit and fixing the remaining clocks. U^b=I and U|Omega>=|Omega> for |Omega>=B^(-1/2)sum_n |n>. All suffix and chronological labels remain available; this is a bijective relabeling, not a new digit tape. Let D_r|n>=e(r J_n/b)|n>, Z_h|n>=e(h x_n)|n>, e(t)=exp(2 pi i t). For r not divisible by b,

    ||(U* D_r U-e(r/b)D_r)|Omega>||²=|1-e(r/b)|² beta.

The equality holds also for normalized Hilbert–Schmidt squared norm. It is an exact selected clock quantum echo; arbitrary extension of an optimal pairwise matching need not have order b. On good clocks x_(U n)-x_n differs modulo one from 1/b by at most b^(-L-1). On bad clocks U fixes the original phase. Thus

    ||(U* Z_h U-e(h/b)Z_h)Omega||²
      <= beta |1-e(h/b)|²+(1-beta)(2 pi |h| b^(-L-1))².

Using the invariant ket and taking its matrix element recovers |1-e(h/b)| |W_B(h)| <= beta |1-e(h/b)|+(1-beta)2 pi |h| b^(-L-1). No quantum randomization of the selected sample. For pi normality equivalent to beta_B(L)->0 at every fixed L by DFU-03. Equivalently there exists a slowly increasing L_B with beta->0. This is a canonical exact SUCC/FUCC operator witness, not an existence proof for actual cofinal near-perfect coverage.

## CT-02 — Chronological locality, Hall certificates, and signed interval discrepancy (DISCLOSED)

Restrict rotation edges further by |n-m|<=H, an integer clock-distance bound. Let M_B(L,H) be optimal matched size, delta=1-M_B/B. No spatial metric is assumed. For each suffix v and adjacent digit pair j,j+1 the left and right clock lists A,C are increasing, with independent roles across fibers. Greedy matching is exact: if earliest a in A, c in C satisfy a<c-H or c<a-H, discard the too-early vertex, which has no possible partner. Otherwise match them. An optimal matching using both in separate edges (a,c'),(a',c), with a'>=a,c'>=c, can replace these by (a,c),(a',c') since a'-c'<=a'-c<=H and c'-a'<=c'-a<=H. If one/both are unused, substitute/add without decreasing size. Induct. After sorted grouping the scan costs O(B+b times number of distinct suffixes), excluding label construction.

There is no advantage from coherent amplitudes for the specific SINGLE-transition score. For any unitary V on the clock space, success s(V)=B^(-1)sum_good |V_(m,n)|² <= M_B/B. For a Hall witness S of left clocks, its good outgoing mass is at most |N(S)| since each right row has squared mass one; the remaining left columns contribute at most B-|S|. Use Hall deficiency. Equality is attained by extending a maximum matching to a full permutation (not necessarily finite order b). This also holds for arbitrary doubly stochastic transition weights. It is not a statement about quantum computational speed, multistep adaptive channels, or different success metrics.

For each fiber pair let

    D_(j,v)=max over consecutive intervals I subset I_B
                |#(A intersect I)-#(C intersect I)|,
    D_total=sum_(j,v) D_(j,v).

D_(j,v) is the range of the signed prefix-count walk, including the initial zero. Hall deficiency on the interval graph has a useful finite dual: for any S subset A, partition its sorted clocks at gaps >2H (for integer clocks, gaps 2H+1 can also be left separate). For each component with endpoints a,c, its union of radius-H intervals is [a-H,c+H]; replacing component S by all A in [a,c] cannot decrease deficit. Expanded intervals of different components are disjoint. Its deficit is <= #(A intersect [a,c])-#(C intersect [a,c]) <= D_(j,v), including boundaries. Number of components <=1+floor((B-1)/(2H+1)). Summing over disjoint label pairs gives

    delta_B(L,H) <= [1+floor((B-1)/(2H+1))] D_total/B.    (INT)

In particular D_total=o(H) with H<=B and L->infinity suffices for selected Weyl decay by DFU-03. This is a genuine reduction to chronological signed interval count discrepancy, not merely vertex degree. The source-specific upper estimate is OPEN. For any fixed nonzero signed lag r, two admissible starts are separated by at least L+1: if w_n and w_(n+r) differ only in their first digits with same L-digit future, every next L predecessor digits at those two shifted clocks coincide. Thus at most 1+floor((B-1)/(L+1)) successful starts per lag. For a matching of M>0 edges, the empirical successful-lag law has maximum probability <= (1+floor((B-1)/(L+1)))/M, so its min-entropy is at least log(M/(1+floor((B-1)/(L+1)))) (or zero if negative). A single fixed lag cannot carry near-complete rotation at increasing depth.

## CT-03 — Sharp exponential causal horizon (DISCLOSED, arbitrary tape)

Suppose L=L_B->infinity and delta_B(L,H)->0. Without loss cap H at B-1; then H>=1 eventually. We prove

    liminf log(H+1)/L >= log b.                            (LOC)

Finite estimate first. Partition I_B by cuts of spacing R, 1<=R<=B, with offset chosen uniformly among R integers. Each edge spans a cut with probability <=min(1,|m-n|/R)<=H/R. Some offset loses at most M H/R edges. Let block label K, sizes N_i<=R, number of nonempty blocks K_count<=B/R+2; let eps_bar=sum_i min(L,N_i)/B. Use the DFU-03 rotation total-variation bound on the joint law (J,V_L,K) (the retained within-block edges certify its tau<=delta+H/R). Set c_b=floor(b²/4)/b, d0=min(1-1/b,c_b(delta+H/R)); actual conditional TV from uniform predecessor times (V_L,K) marginal is <=d0. Common-mass conditional entropy continuity as DFU-02 yields

    H(J|V_L,K) >= log b - d0 log b - h_2(d0).

The function d log b+h_2(d) increases on [0,1-1/b]. Apply DFU-02 independently to each actual block: for N_i>L, cyclic comparison bound log N_i/(L+1)+ (L/N_i)log b+h_2(L/N_i); for N_i<=L use trivial log b, paid by eps_i=1. Weighted sum, Jensen for h_2, yields

    H(J|V_L,K) <= log R/(L+1)+eps_bar log b+h_2(eps_bar),
    eps_bar <= min(1,(B/R+2)L/B).                          (BLOCK)

No random sampling of tape or clocks other than the proof device of choosing a partition offset.

Global delta->0 implies global conditional entropy H(J|V_L)->log b via the same TV bound. If L/log B were unbounded along a subsequence, compare its conditional entropy to depth min(L,floor(sqrt B)), where DFU-02 bounds it by o(1), contradiction. Thus L=O(log B); apply DFU-02 again to get log B >= (1-o(1))L log b. Suppose a subsequence log(H+1)<=(1-eta)L log b for some eta>0. Choose R=ceil(max((H+1)b^(eta L/2),L²)). Eventually R=o(B), H/R->0, eps_bar->0, and log R/L<= (1-eta/2)log b+o(1). BLOCK lower tends to log b, upper has a strict smaller limsup, contradiction. This proves LOC. The result holds for complete-cycle transport as a stronger requirement. It is sharp in exponent: cyclic de Bruijn words of order L+1 (length b^(L+1)) have every (J,V_L) once, and full rotation with H<=b^(L+1)-1. They can also be repeated into longer tapes and matched within complete blocks, up to boundary choices; they do not prove the selected irrational orbit follows this reference.

## CT-04 — Local collision sufficient gate and near-optimal slow schedules (DISCLOSED)

For 1<=R<=B, K=b^(L+1), for each length-R sliding window starting s within I_B let p_s be the empirical distribution of the ACTUAL length-(L+1) words starting there, using their true future even beyond a block boundary. Define

    chi_s=K sum_w p_s(w)^2-1,
    Xbar=(B-R+1)^(-1)sum_(s=B..2B-R) chi_s.

This is exactly a local collision count: chi_s+1=(K/R²)sum_(0<=i,j<R)1[w_(s+i)=w_(s+j)]. It is nonnegative, no iid premise. On a block its unconstrained rotation loss <=2 TV(p_s,unif_K)<=sqrt(chi_s). Complete-cycle loss <=(b-1)sqrt(chi_s) by CT-01. Partition with offset mod R, ignoring the at most 2R endpoint clocks in partial blocks. Each full sliding window is counted once over the R offsets. Jensen gives some partition with loss fraction at most

    delta_B(L,R-1) <= 2R/B+sqrt(Xbar).                     (COLL)

For complete cycles of span <=R-1 the analogous bound is 2R/B+(b-1)sqrt(Xbar). Thus Xbar->0 with L->infinity and R=o(B) proves normality, a positive short-window criterion complementary to the canonical signed far-pair tent.

Converse, under normality, for fixed L,R as B->infinity, every involved finite word distribution is uniform. The collision probability of two length-(L+1) words at any fixed positive lag is 1/K under the uniform digit reference, INCLUDING overlap: equality imposes periodicity over the overlap and leaves exactly r free digits in a word of length r+L+1 for lag r<=L+1; for larger lag disjoint words are independent. Hence Xbar->(K-1)/R. For each fixed L choose R_L=ceil(K (L+1)²), giving eventual complete-cycle deficiency O_b(1/(L+1)). Select increasing shell thresholds ensuring each fixed L bound and R_L/B small. This produces a slowly increasing schedule L_B->infinity with full-cycle loss->0 and log R_L/L->log b, attaining LOC's exponent. Given ANY prescribed divergent lag cap H_B (even o(B)), choose thresholds later so R_L<=H_B+1. No claim of an arbitrary preassigned growing depth under normality. Conversely any such selected rotation schedule implies normality by DFU-03. This also gives a diagonal schedule for Xbar->0. The hard new arithmetic task is to show actual Xbar or signed interval count discrepancy small at some growing paid aperture; this equivalence does not give the estimate.

## CT-05 — A native colored dyadic short-span separator (DISCLOSED, distinct from normality)

Use literal original rational four-pole force r(k) and unwrapped recurrence U_n=b U_(n-1)+r(n), b=16. The following also holds for any fixed or moving common real seed. r(k) has odd reduced denominator: combine the two even lanes into -(3k-1)/((2k-1)(4k-1)). Let F_j=sum_(i=1..j)b^(j-i)r(n+i), and Q=lcm of the reduced forcing denominators for i=1..t (odd). For 0<s<t,

    A=(b^t-1)F_s-(b^s-1)F_t
     =(b^t-1)(U_(n+s)-U_n)-(b^s-1)(U_(n+t)-U_n).

A is rational with denominator dividing Q; the incoming state cancels exactly. Suppose the circular differences from n are within epsilon of d_s/b and d_t/b, d_s,d_t integers not congruent mod b. The target for A is congruent to (d_t-d_s)/b mod 1. Since Q odd and b a power of two, this lies at circle distance >=1/(b Q) from every rational with denominator dividing Q. By triangle inequality,

    epsilon >= 1/[b Q (b^t+b^s-2)].                       (COLOR)

This distinguishes differently colored later visits to a common future-suffix cell without needing the noninteger forcing proof of IA-1 in FOCALIA. The essential ingredient is the dyadic incompatibility with the SHORT odd forcing conductor, not the entire huge historical denominator. Q divides lcm(8n+1,...,8(n+t)); the factorial floor argument in IA-1 bounds log Q=O(t log(eB/t)) for n,n+t in I_B. Thus COLOR gives exp[-O(t log(eB/t))] separation (constants uniform). For cofactor phases replace epsilon by epsilon+2/H_B (canonical H_B lattice, not the lag cap H); for completed phases pay the additional tail O(B^-2) or instead use the exact unforced radix identity. Do not apply raw rational separation below the paid completion error to infer completed statistics. A triple with all later labels equal needs another argument (FOCALIA IA-1); no new estimate on all coarse selected pairs. This is a rigorous arithmetic obstruction for overly local, overly fine colored rewires, not the needed lower expansion bound. It also survives same-forcing changed seeds: a reminder that COLOR cannot alone establish normality.

## Research verdict

CT-01–05 are paper deductions with exact finite checks; no external priority claim. The new finite capacities and locality exponent are independent of any conjectured pi statistics. Only the selected source-conditioned upper discrepancy/collision estimate would certify TARGET PS. The constructive local matching proof supplies explicit deficient subsets and a cheap algorithm for fresh probes, but an arbitrarily large list of finite favorable shells cannot discharge the asymptotic debt.
