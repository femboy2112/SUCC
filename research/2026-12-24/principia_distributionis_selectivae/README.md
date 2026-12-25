# PRINCIPIA DISTRIBUTIONIS SELECTIVAE
## Gaussian birth geometry, protected prime incidence, and selected Gamma discrepancy

Research-only child of ES #1037 (6146c3790057c0e271928cdc21a5c17a4511e48b). Read-only prior TR-02/03 (#940), DG #1035, PA #1036, and CV #1038. All original source lanes, mixed dyadic/odd CRT, winding and shared real completion are retained. No selected ordinary-angle asymptotic cancellation or pi normality claimed.

### 0. Scope, target and novelty

ES supplies the exact selected rational generator of each sufficiently late BBP critical row (via the two arithmetic rails and a real certificate). DG supplies the single-pole packet through both endpoints of a fixed cut lag. CA gives authentic depth cohorts and exact dyadic anti-alias. PA-02/03 already gives the contact-subset prime lag sieve and inverse complementary tracking criterion. CV-04 gives a one-dimensional mesoscopic collision criterion; TR-03 already uses order counting to bound an off-passport transverse average. We reuse the elementary order method, not claim it as new. Here it bounds **actual selected prime-column loss and angular port incidence** across the full two-class packet, with an exact Gaussian representation and coherent signed birth rational. The new finite selected real instrument uses the one common source variable and tests an ES-fiber-preserving hostile clustering control. It does not treat local port incidence as global angular incidence.

Fix b=16, s>=0, k>=1, m=b^k-1, nonzero integer h and r>=0. r=0 means individual row, r>=1 an actual cut-lag bank. Let J=D_j be the critical cut of row j, and for r>0 choose an actual later row j' with D_j'=J+r (probe uses first later representative). Let B_J be the native rational upper reference and A=pi/b the shared real source. ES decodes B_J and B_(J+r), with unwrapped winding; a missing certificate is explicitly uncertified. Each row column i=0,...,j-1 corresponds to q_i=m(b^(s+j)-b^(s+i)). On a lag take i'=i+r and q_i'=m(b^(s+j')-b^(s+i+r)). Since chronological cuts advance by at most one, j'−j>=r, so i'<j'. The raw reference X_i=h q_i B_J or h(q_i' B_(J+r)-q_i B_J). The true source phase is a_i A, where a_i=h q_i or h(q_i'−q_i). Keep all raw integer windings, signed Gamma forces and analytic corrections a_i A−X_i. No mutation in native records.

### DS-01 — Gaussian birth geometry: two radii, one chronology

For an odd rational prime p, the first eligible BBP pole occurs at p if p=1 mod4, or 2p if p=3 mod4. Its exact birth tick is

    n_p=(p+7)/8 (p=1 mod8),
    n_p=(p+3)/8 (p=5 mod8),
    n_p=(p+1)/4 (p=3 mod4).

Exclude 2 (ramification/dyadic rail); p=3,5 may occur in poles but DG protects neither because of the upper correction factor 15. This is first literal pole birth, not a statement that subsequent rational sums cannot cancel a prime.

**Gaussian lift:** in Z[i], p=1 mod4 splits into two nonassociate primes of norm p (eight signed/rotated lattice points total), and p=3 mod4 stays prime on the axes (four points, norm p²). The prime 2 ramifies. This classical splitting identifies the exact two birth classes, not just a visual analogy. See Montgomery and Vaughan, *Multiplicative Number Theory I*, §4, exercise 10(b), [Gaussian factorization](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/08.0_pp_108_136_Primes_in_arithmetic_progressions_I.pdf#page=25).

For the DG joint packet at J,r the split Gaussian primes lie in the norm annulus 2(J+r+1)<|z|²<=8J; the inert ones lie in the radius annulus (8(J+r)+6)/3<|z|<=4J, with p>5. Divide the counts of lattice points by 8 and 4 respectively to recover the exact packet cardinality; do not count conjugates/units as new independent prime information. These are two different radial clocks.

All Gaussian prime points in an origin disk of radius R>=sqrt(2) number exactly

    G(R)=4+8 pi_1(R²)+4 pi_3(R),

where pi_a(x) counts rational primes <=x with residue a modulo four. The split part is asymptotic to 2 R²/log R and the inert part to 2 R/log R. For a fixed center c, disks of radii R−|c| and R+|c| at the origin sandwich the translated disk. PNT-AP proves the same leading asymptotics for each class; indeed this works for |c|=o(R). The fixed relative-width annuli therefore have the corresponding differences of asymptotics. Exact packet equality is for the origin-centered lift, not arbitrary shifted disks.

For all literal odd pole births through J the prime count is pi_1(8J)+pi_3(4J)=(6+o(1))J/log J. The fraction of ticks containing ANY such birth is at most (6+o(1))/log J (births need not occur at distinct ticks). But the sum of log p over births is (6+o(1))J. Thus **zero natural density of prime-birth ticks can carry linear logarithmic conductor information**. For the protected DG packet with fixed r,

    #P1=(3+o(1))J/log J, #P3=(2/3+o(1))J/log J,
    W=log prod_P p=(11/3+o(1))J.

Classical fixed-modulus PNT-AP: [§9](https://math.colorado.edu/~rohi1040/expository/analytic.pdf#page=33). No Gaussian angular-sector theorem, RH, or Gaussian-prime spacing conjecture required. Gaussian angle is not the CRT angle.

### DS-02 — the signed prime birth residue literally simplifies

DG's authentic rho_p=w_p a_p^(-1) b^(-n_p) mod p reduces to

    rho_p=4^(-1) mod p,   p=1 mod4,
    rho_p=−8^(-1) mod p,  p=3 mod4.

For p=1 mod8, 4n_p=(p−1)/2+4, w=4; Euler's criterion gives 2^((p−1)/2)=+1 mod p. For p=5 mod8, 4n_p=(p−1)/2+2, w=−1, and the same power is −1. Both yield 1/4. For p=3 mod4, 4n_p=p+1, w=−1, a_p=2; Fermat gives b^(-n_p)=2^(-p−1)=1/4. Thus the opposite sign is native to the two-pole inert class. No prime-local phase reassignment.

Consequently the entire packet has a coherent **real rational representative** (distinct from sum of normalized primary projections):

    8 B_J = S_J + C_J,
    S_J = 2 sum_(p in P1) 1/p − sum_(p in P3) 1/p.

C_J is p-integral at every protected p, and the same S_J works for B_(J+r). The equality is over Q, including raw winding; a rational 1/p term with integer numerator is its p-primary contribution modulo one. By PNT-AP and partial summation,

    S_J ~ [log 4 − (1/2)log(3/2)] / log J.

The signed birth projection is positive and slowly shrinking in raw real scale for fixed r at late cuts. C_J contains the full other odd and dyadic conductor, not an error assumed negligible. On chronological phases, multiplication by b^i may amplify the projection; raw redshift alone does not imply signed selected cancellation.

### DS-03 — native affine prime-column orbit

Let g_p=h m b^s rho_p mod p. The p-primary numerator of X_i is exactly

    R_p(i) = alpha_p − beta_p b^i mod p,
    (alpha,beta) = (g b^j, g)                       [row]
                 (g(b^j'−b^j), g(b^r−1))          [lag].

This follows by taking the signed exact primary projection of both endpoints, which have the same birth rho. It includes the plateau t=j'−j in alpha. For fixed s,k,r,h all sufficiently late packet primes have beta nonzero (p only has to avoid fixed nonzero h m and, on lag, b^r−1). All finite degenerate slopes are charged in full. The prime-local orbit has period d_p=ord_p(b), with no repeats within a period, independently of alpha,beta. This is an exact orbit of the selected columns, not an averaging over a prime or different source.

For any interval of L consecutive column labels and any half-open circular arc I_p of width w_p, chosen separately per p but fixed across the labels,

    # {i: R_p(i)/p in I_p}
       <= min(L, ceil(L/d_p) min(d_p, ceil(p w_p))).

Proof: within a complete period all values distinct and the p-grid has at most ceil(p w_p) points in the arc. A shorter final period has no more than a full period. In particular the count of **vanishing p marks** is at most ceil(L/d_p) (target one residue; not a zero-width half-open arc). If beta=0 use L.

The full native bank (including maturity boundaries) has L=j asymptotic to J. On late mature first-representative strands the retained subset is contained in this consecutive bank; CA's aggregate O(N log N) early-depth and duplicate-cut losses are still separately accounted for. No requirement of complete exponential dyadic sampling.

### DS-04 — unconditional prime loss and shrinking-angle exceptional density

Let W=sum_P log p. For each d, all packet primes of exact order d divide b^d−1, hence their product divides it. Therefore for T>=1,

    sum_P log(p)/d_p
        <= sum_(d<=T) (1/d) log(b^d−1) + W/T
        <= (log b) T + W/T.

With T≈sqrt(J), this is O(sqrt J). This is the elementary order estimate also used in TR-03 in a different transverse-averaging setting; here it is log weighted and applied to the actual affine selected marks across both Gaussian classes. The finite implementation uses integer weights floor(log2 p), with sum at order d<=4d, and exact reciprocal bound 4T+W_bits/T (T integer); log2 vs floored weights differ by at most one per p, o(J).

Define Z_i=sum_(p: R_p(i)=0) log p (annihilated packet log mass). Double count using DS-03 and L∼J:

    (1/L) sum_i Z_i <= sum_P log p/d_p + W/L = O(sqrt J).

Thus the fraction of columns with Z_i>=eta W is O(1/(eta sqrt J)), for fixed s,k,r,h, late J and any eta>0. In particular using threshold J^(3/4), the fraction is O(J^(-1/4)). Outside this exceptional subset,

    log odd_conductor(X_i) >= log P_J−J^(3/4)
                             = (11/3−o(1))J.

DG's uniform lower bound used log multiplier and lost up to (log16)J; this density theorem shows **almost every column keeps asymptotically ALL protected log conductor**, stronger than merely surviving some primes. No conclusion that the remaining p-integral complement is small.

Across the chronological triangle up to N, fixed r, h, s, k, first representative mature columns obey the same estimate (as a subset of full banks). Summing O(j^(3/4)) exceptional counts over j<=N yields O(N^(7/4)); normalized by N², O(N^(-1/4)). The omitted immature, duplicate and end-boundary visits have the inherited CA O(N log N) count, charged separately; no disappearance of all original pair carry. For r fixed, missing upper boundaries contribute O(rN). This is density of **large protected-prime conductor loss**, not density of real-circle contacts.

More generally if all p-local arc widths <=w and p<=8J, the log-weighted prime-column incidence is at most

    min(1, (8J w+1) (sum_P log p/d_p + W/L)/W)
      = O(min(1,(J w+1)/sqrt J)).

Unweighted version follows since log p comparable to log J. This is a shrinking-angular-resolution bound, useful at w=O(1/J), where incidence is O(J^-1/2). Markov gives fraction O(J^-1/4) of columns with >=J^-1/4 of protected log mass hitting such arcs. This holds for any fixed p-specific target arcs, even selected using all the data **as long as they do not follow individual columns**. It is not a fixed-width equidistribution theorem. It does not say p-local phases are probabilistically independent.

### DS-05 — selected real discrepancy and an explicit complementary tracking debt

For each p and column, let v_p(i)={X_i−R_p(i)/p}, the full selected complement, and c_p(i)=floor(p v_p(i)). Keep v, c and the actual primary. In a true real arc of width w, with maximum absolute source correction e from the shared interval, the reference X_i must be in the padded closed arc of width min(1,w+2e). If the complement bin belongs to one of D nominated bins for this p, the primary residue must lie in at most D lists of <=min(p,ceil(p(w+2e))+2) grid residues. Each is a consecutive list (wrap allowed). Applying DS-03, let tau_p(D) be the fraction of columns outside the D most frequent complement bins. Then for the actual real contact fraction F_I,

    F_I <= min_p min(1, tau_p(D) +
          D ceil(L/d_p) min(d_p,p,ceil(p(w+2e))+2)/L).

For degenerate slopes charge full local L; capping width at one is harmless. The log-weighted average of these individual prime bounds also bounds F_I. At w+2e=O(1/J), that average is bounded by

    F_I <= average_log_weight tau_p(D) + O(D/sqrt J).

This is a finite deterministic selected **arc discrepancy upper instrument** (near-contact upper side), and conditional exceptional-arrival estimate. It proves vanishing selected near-contact fractions if the *actual* complements can mostly be reported using D=o(sqrt J) bins per prime with vanishing tail. The true complement-tail debt is not assumed small; PA's inverse theorem already warns that high contact may require spread complementary tracking. On a family of rows Markov bounds the fraction with selected F_I>=eta by the average of the displayed right hand side divided by eta. At the stronger PA/CV mesoscopic near-collision target one must also pay its rate, not merely o(1). The finite probes report actual list cap, even when it equals one, and make no automatic claim about complement compressibility. The next target is bounding this dependence with the common zero-seed Gamma history or proving a different cancellation estimate.

**Exact common-source discrepancy certificate:** use a declared K deeper than both cuts, A in [A_K,A_K+delta_K]. The actual phases are a_i A, so the correction from X_i is a single affine parameter, not N independent intervals. For a half-open arc [c,c+w) mod1 the membership of each a_i A can change only at a_i A=c or c+w mod1. Collect all such roots in the closed source interval; evaluate all endpoints and one representative of each open cell. This yields exact min and max possible contact counts over that one shared interval, including seams, zero and negative coefficients. For empirical circular discrepancy D_circ=max_I |mu(I)−|I||, let F(x)=mu([0,x))−x. Its oscillation (using both sides of all atoms) equals D_circ. Order changes or winding crossings occur only at (a_i−a_l)A=0 mod1 and a_i A=0 mod1. Between these breakpoints F at each one-sided atom is affine in A, hence its oscillation is a convex max of affine functions. The discrepancy is continuous in the atom locations in the circle metric (perturbations <=e change each direction of arc discrepancy by <=2e using arc expansion/contraction). Thus the maximum over the shared interval is attained at the breakpoints/endpoints; an exact finite upper bound with receipts. Direct decoded reference discrepancy is retained separately, since inconsistent reference rows need not share a single A. Both instruments can be computationally expensive. No use of unknown A as an exact number. A finite low discrepancy does not certify its asymptotic vanishing.

### DS-06 — Gamma sewing, exact countercontrol and remaining obstruction

The actual signed lag bank uses decoded endpoints from ES; the signed Gamma block is retained exactly:

    B_(J+r)−B_J=−sum_(t=J)^(J+r−1) g_t/b^(t+1),
    X_i=h[(q'_i−q_i)B_J+q'_i(B_(J+r)−B_J)].

All four signed g_t lanes, both source intervals and raw winding, all original authenticated prime and complementary projections and a shared source certificate are available in replay. The exact p-primary formula DS-03 is checked against direct decomposition of each decoded phase.

A hostile **ES-fiber** control sharpens the remaining obstruction without changing any protected mark. Let x_0+Z/M_J be the ES row fiber; choose a wrong member z within 3/(2M_J) of zero in its signed lift z*. Two adjacent indices suffice if the closest is actual. For i<ell with b^(ell+margin)<=M_J, its phases H_i z lie in a common real circle arc of radius 3/(2(b−1)b^margin) about b^j z*/(b−1). This follows from H_i z=b^j z*/(b−1)−b^i z*/(b−1) mod1. For fixed margin or margin→∞ slowly, ell/j→7/(3 log16)≈0.84157. Hence the wrong CRT member can have circular discrepancy >=ell/j−3/((b−1)b^margin), asymptotically at least 0.84 for slowly increasing margin. All authenticated dyadic and packet marks, including their affine column incidence, are exactly preserved. The unobserved residual odd index changes, and the true real screens reject the wrong candidate whenever ES uniqueness holds. This is not a second admissible BBP path; no chronological Gamma sewing asserted on wrong rows. It proves the protected mark statistics ALONE cannot give the selected ordinary-angle discrepancy. The actual residual index and authenticated real screen remain load-bearing.

**Verdict:** genuine Gaussian split/inert birth identification, sign simplification, exact prime-column incidence, unconditional exceptional loss-density theorem, and exact finite selected discrepancy/arc bounds. Not established: actual prevailing near-contact density of the selected real angles at normality-relevant scale, cancellation of native signed CA Q_r, control of actual tau_p(D), or π normality. The next discriminating target must account for the **cross-prime complementary tracking of the selected residual index** under Gamma transport, not Gaussian prime counts or orders alone. No physical EHHS/GR claim.

Reproduce: `python research/2026-12-24/principia_distributionis_selectivae/probe.py`; exact replay in receipt.json.gz; see CLAIMS, VALIDATION, SOURCE_BLOBS and SHA256SUMS.
