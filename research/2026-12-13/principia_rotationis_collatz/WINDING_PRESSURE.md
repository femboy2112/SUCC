# RO-19–24 — Winding pressure, the two critical inverse exponents, and exponentially vanishing lift debt

2026-12-13 US Eastern. Author requests continuing the FM-to-integer-winding attack, integrating recent sister-branch insights. Steelman: make the actual positive trigamma source interact with a tilted ternary inverse kernel; determine precisely which part of that kernel supplies genuine integer information and which part is a reference; derive an upper certificate for the earlier Abel defect and a joint sparse-pressure/FM condition for escape.

## Passport and provenance

Continuation of RO-13–18 on open draft #923, parent 6ce059eb7e1479e4d499a50deb40914e6f9a2bfe, Main XXIX observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md and own CHEBYSHEV_FM.md read. Direct read-only donors:
- #924 MODULATIONIS at 75666b5b387e74ad40cff807497a024f7afaae4b, README MD-01–04 (positive arc current and winding/height balance), radicis/README RD-01–09 (root-centered current/height apertures, initial valuation tail, negative-anchor ghost and sharp residual debt), nexuum/README NX-01–02 (source-tagged relational Haar state), caloris_relationalis/README passport and CRL-01 (information/physical-current firewall, new normalized escape detectors surveyed by headings). Credit these as separate instruments; the current certificate below uses their same literal winding identity, not a new physical current.
- #915 QUADRATURAE at 9028b242cb725f5c6e731e8425f3895d2fcff5da, CAUSAL_LOGARITHMS CL-03–05, NEUTRONIZATION, RADIX_FOUR_KERNEL R4-01–09, STELLAR_STABILITY and FELLOWSHIP_SHEETS relevant harmonic transfer/finite-source sections, NORMALIZATION_DEBT_HORIZON and LIVE_FRONTIER_INDEX. R4 already has the s=1 harmonic geometric-gap operator and Tao conditioning bridge. The new contribution below changes the Mellin exponent, derives the original half-cell source's nonminimal-lift law, and retains the exceptional selected source. #915 advanced during this session to 903a9425eebd82c6adbd8cab4df8c757f9949598; compared the five added PONTIS-return files, checked R4's blob 8621d174c8a020528bff4b79cba2bfb19b40d282 unchanged. No claim of a full audit of the new gravitational packet.
- #925 PONTIS DYNAMICA at ae37afec6973b83a1ea911f36b86667e0f7a262e, README passport/PD-01 and FLYWHEEL_NOISE passport/section inventory. Its null focusing and noise results are conditional on declared physical models and retained loading. No gravity estimate is imported as an arithmetic bound. GANDALF #921 and NEGATIVORUM #922 are inherited through RO-07–18, not newly integrated.
Classical antecedents: Bernstein–Lagarias, The 3x+1 Conjugacy Map, Canad. J. Math. 48 (1996), 1154–1169, DOI 10.4153/CJM-1996-060-x; author-hosted paper https://websites.umich.edu/~lagarias/doc/bernstein.pdf abstract consulted. Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022), e12, DOI 10.1017/fmp.2022.8; R4's use of its s=1 geometric-gap mixing is credited, NOT assumed for the tilt here. Elementary geometric sums, Mellin powers, Chernoff, Shannon data processing, CRT and affine-word legality are standard; no priority claim. All local inequalities below are proved directly. No full sibling proof audit. No main, historical source, canonical ledger, donor or workflow changes; no universal Collatz, normality, RH, ER=EPR, or physical pressure theorem claimed.

Notation: original n>=1 has w_n=8/[pi²(2n-1)²]. Aggregate the initial powers of 2 exactly by using x=oddpart(n) with weight

    omega(x)=sum_(ell>=0) w_(2^ell x), x positive odd.

This is a pushforward of the original law, not a fresh prior; sum omega=1. Write y_0=x, y_(i+1)=A(y_i)=(3y_i+1)/2^a_(i+1), a_(i+1)=v2(3y_i+1)>=1, K_i=sum_(k<=i) a_k, K_0=0. The odd map root 1 is fixed with gap 2; the shortened T clock has cycle 1,2. W_bad denotes full original source mass not reaching 1; W_E is the mass of the nonrepeating case. All of the following use actual integer marks unless a reference experiment is explicitly declared. No known positive 3x+1 escape is asserted to exist.

## RO-19 — Compile the entire winding journal by its exact source and target apertures (PROVED LOCAL; affine gate inherited)

For a j-event word w=(a_1,...,a_j) of positive gaps define K=K_j, B=3^j,

    C_w=sum_(i=0)^(j-1) 3^(j-1-i) 2^K_i,
    2^K y=B x+C_w.

The exact source congruence is

    x=r_w mod M_w, M_w=2^(K+1),
    r_w = (2^K-C_w) B^-1 mod M_w, 1<=r_w<M_w.

The residue is odd because C_w is odd. To prove the gate, compile the shortened word with ones at positions K_i, length K. The congruence modulo 2^K selects this word by RO-01's binary parity induction; the extra bit modulo 2^(K+1) makes the final endpoint odd. Each intervening odd mark and its following halving run has exactly the specified valuation. Thus for every positive odd x in the residue class, the actual first j gaps are w, with odd endpoint y as displayed. Conversely every x belongs to exactly one such class. Its affine ray is

    x=r_w+M_w l, y=y_w+2 B l, l>=0, y_w=(B r_w+C_w)/2^K.

The reciprocal endpoint gate is y=2^-K C_w mod3^j on positive odd endpoints. This is sufficient for a legal positive odd predecessor: remove the final gap by reducing modulo3, giving an integral positive odd inverse (2^a y-1)/3, and induct on the remaining word. The inverse is unique for a fixed word. This is the actual arithmetic gate, not a probability on unrelated 2-adic and 3-adic states. On bounded source x<=H, K<=floor(log_2 H)+2j since 2^K y=x product_(i<j)(3+1/y_i)<=4^j x. Finite compilation needs only those K and their binomial composition bank. The full word bank is countably infinite over K and expensive even at finite truncation.

## RO-20 — The trigamma source has exponentially vanishing nonminimal-lift mass (PROVED LOCAL)

For a fixed depth j>=1 call a source minimal if x=r_w for its actual j-gap word w, otherwise nonminimal. This is a deterministic source/word mark. The source probability of a nonminimal lift is

    A_j=sum_w T_w,
    T_w=sum_(l>=1) omega(r_w+M_w l).

It is not the mass of all histories with a given winding and not physical hidden entropy. Use c=8/(3pi²) and the exact elementary bounds

    c/x² <= omega(x) <= (c/x²)(1-1/(2x))^-2.

Indeed factor 2^(ell+1)x from each half-cell denominator and sum 4^(-ell-1)=1/3. For u_w=r_w/M_w in (0,1),

    c M_w^-2 zeta(2,1+u_w) <= T_w
       <= c M_w^-2 zeta(2,1+u_w) (1-2^(-j-2))^-2.

The upper factor uses x>=M_w>=2^(j+1) on the nonminimal tail. Here zeta(2,1+u) is the ordinary positive series sum_(l>=1)(l+u)^-2, i.e. trigamma, not a regularized mass. In particular it lies between zeta(2)-1 and zeta(2). Since every j-composition occurs once,

    sum_w 4^-K = [sum_(a>=1)4^-a]^j = 3^-j.

As M_w^-2=4^-K/4, the exact uniform two-sided result is

    (1/9-2/(3pi²)) 3^-j <= A_j
       <= (1/9)(1-2^(-j-2))^-2 3^-j.

The constants are strictly positive; use zeta(2)>1. Thus the total original source mass on nonminimal lifts is Theta(3^-j), not merely o(1). For any bounded 0<=f(x,w)<=1, the difference between the actual expectation and the sum of its values at the minimal representatives with the original weights omega(r_w) is nonnegative and <=A_j. Different words cannot share one minimal source at fixed j, by RO-19. No renormalization is necessary. This uniform truncation applies to any actual bounded phase, pressure, or winding observable, including joint observations. It removes only a vanishing part of the actual source, without replacing the surviving part by a random tape.

**Exact effective tilt of the disappearing tail.** Let q_2(a)=3/4^a, a>=1. Then the product probability on j-gap words is pi_j(w)=3^j4^-K. The conditional law of w given that the original odd source is nonminimal is T_w/A_j. Its density relative to pi_j is bounded above and below by constants uniform in j,w. Specifically the upper ratio is at most

    R_j=(1-2^(-j-2))^-2 zeta(2)/(zeta(2)-1),

and lower at least 1/R_j. R_j<6 for all j>=1, using 3/2<zeta(2)<2 (or pi bounds) and the factor <=64/49. This is not exact iid in the actual tail: the retained factor zeta(2,1+u_w) depends on the actual word's minimal residue, and the half-cell correction is a uniform multiplicative 1+O(2^-j). Since the geometric reference has mean gap 4/3, bounded-density comparison transfers its exponentially small fixed-deviation probabilities to this conditional actual tail (Chernoff, using E t^a=3t/(4-t) for 0<t<4). Thus K/j->4/3 in probability under this moving conditional law. This is below alpha=log_2 3, but the law's *unconditional* mass tends to zero at rate 3^-j. It is not the winding distribution of the remaining minimal sources. This separation is essential to the interpretation of trigamma.

## RO-21 — Tilted ternary inverse pressure: two exact critical exponents (PROVED LOCAL reference and actual-word bound)

Extend R4-01's s=1 geometric-gap reference by a Mellin exponent s>0 (different from the winding K). Declare

    t=2^s, q_s(a)=(t-1)t^-a, a>=1.

These are normalized positive geometric weights. Under j independent reference gaps, set the endpoint residue z_w=2^-K C_w mod3^j, and let nu_(j,s) be the pushforward distribution on Z/(3^j). Reversing the iid word writes z_w as

    sum_(i=1)^j 3^(i-1) 2^(-(a_j+...+a_(j-i+1))) mod3^j,

so the distributions are compatible under reduction by a factor of 3. Equivalently their recursion is the finite affine reference z->2^-a(3z+1) with new independent a, at the next ternary level. For fixed j all infinite gap sums can be evaluated exactly when t is an integer: sum weights over a class modulo P=2*3^(j-1), the order of 2 modulo3^j (LTE or elementary induction). The weight of representative a in 1..P is (t-1)t^(P-a)/(t^P-1). This is not a claim of iid gaps of the selected Collatz source.

Define normalized ternary density D_(j,s)(z)=3^j nu_(j,s)(z) and the inverse height-power pressure kernel

    P_(j,s)(y)=3^(sj) sum_(w:z_w=y mod3^j) 2^(-s K)
              = F(s)^j D_(j,s)(y mod3^j),
    F(s)=3^(s-1)/(2^s-1).

The Haar mean of D is 1 and hence the mean of P is F(s)^j. This is an exact finite inverse-word kernel in the original arithmetic units; each positive odd target y has the legal predecessors of RO-19. The pressure omits the literal finite-height +1 correction, accounted for below. It is not the actual pushforward probability density of the selected source.

The two critical exponents are

    F(1)=F(2)=1, F(s)<1 for 1<s<2, F(s)>1 for 0<s<1 or s>2.

Proof: log F(s)=(s-1)log3-log(2^s-1) is strictly convex, with second derivative (log2)^2 2^s/(2^s-1)^2>0. Two zeros and the derivative signs at them (log3-2log2<0, log3-(4/3)log2>0) prove the inequalities. Its unique minimum is at s_* = log_2(alpha/(alpha-1)), with alpha=log_2 3, since the derivative vanishes when the reference mean gap 1/(1-2^-s) equals alpha. The exact appearance of 1 and 2 is an arithmetic two-exponent law (harmonic and inverse square), not a physical critical exponent theorem. F(s)<1 is decay of the mean reference pressure over the ENTIRE conductor, not a source-selected contraction.

**Actual inverse weight versus pressure.** For each admitted positive predecessor x with distinct pre-states y_0,...,y_(j-1), write
    H_w=product_(i<j)(1+1/(3y_i)).
Then y=(3^j/2^K)x H_w, so exactly

    x^-s = y^-s (3^j/2^K)^s H_w^s.

Distinctness of positive odd states gives
    log H_w <= (1/3)sum_(i<j)1/y_i
             <= (1/3)[1+(1/2)log(2j-1)],
using the j smallest odd positive integers and decreasing integral comparison. Consequently H_w^s<= e^(s/3)(2j)^(s/6). The sum of actual inverse power weights of all distinct admitted predecessors at a fixed y is bounded by

    sum_(x:A^j(x)=y, distinct pre-states) x^-s
        <= e^(s/3)(2j)^(s/6) y^-s P_(j,s)(y).

For the half-cell omega weights use the RO-20 bound at s=2 (uniform factor <=4c), or for 1<s<2 use omega(x)<=4c x^-s. This is a genuine arithmetic link to the original source, paying the actual positive forcing by only a polynomial factor on distinct histories. It is not a probability or independence assumption for y.

## RO-22 — The inverse-square reference and actual nonminimal sector do not whiten (PROVED LOCAL)

The pressure-neutral exponents do not have interchangeable spectral behavior. Since nu is a deterministic pushforward of independent geometric words,

    sum_z nu_(j,s)(z)^2 >= sum_w pi_(j,s)(w)^2
                       = [(t-1)/(t+1)]^j.

The inequality drops only nonnegative cross-word collisions. Hence on the full conductor, with normalized Haar counting,

    ||D_(j,s)||_2² >= [3(t-1)/(t+1)]^j.

At s=1 the elementary lower bound is one (R4's much finer s=1 estimates are not asserted here); at s=2 it is (9/5)^j. The entropy of the output is at most the j-word Shannon entropy j[s log2/(1-2^-s)-log(2^s-1)], by deterministic data processing. At s=2 this is j[(8/3)log2-log3] < j log3. More decisively the TV distance of the inverse-square reference from full ternary Haar tends to one, not zero.

Proof: restrict to words K<=floor(3j/2). Under q_2 the upper-tail bound by t0=4/3 is
    Pr(K>3j/2) <= [ (3 t0/(4-t0)) / t0^(3/2) ]^j
                = (sqrt(243/256))^j.
The number of positive j-compositions with sum at most floor(3j/2) is binom(floor(3j/2),j)<=2^(3j/2) (stars and bars). Their images in Z/(3^j) have cardinality no greater. The Haar fraction is <=(sqrt(8)/3)^j. The event of this image set therefore proves
    TV(nu_(j,2), Haar) >= 1-(sqrt(243/256))^j-(sqrt(8)/3)^j.

This is a statement on growing finite conductors, not a new positive infinite carrier. The same concentration transfers to the actual original source conditional on nonminimal lifts: each word has probability between (1/6) pi_j and 6 pi_j by RO-20, and its actual endpoint has precisely the z_w residue by RO-19. Its TV to ternary Haar is therefore at least 1-6(sqrt(243/256))^j-(sqrt(8)/3)^j, tending to one. Its squared normalized L2 density is at least (9/5)^j/36. This is a genuine selected-source statement for an explicitly identified vanishing subensemble. Its weight A_j is exponentially small. It is false to apply this conditional reference to the remaining minimal representatives, or to infer that the actual full positive source tends to a singular distribution from a subensemble of vanishing mass.

**Firewall for imports from #915:** a harmonic reference mixing bound with t=2 cannot simply be claimed at t=4. These are explicitly different positive kernels, with provably different possible full-conductor TV behavior. This does not refute Tao's actual fine-scale results or their legitimate harmonic application in R4. A fixed coarse projection of either measure may also have special behavior; no universal all-aperture no-mixing claim is made.

## RO-23 — An escaping coherent FM history owes exponential ternary pressure (PROVED LOCAL conditional; exclusion OPEN)

Suppose a particular positive odd orbit is nonrepeating. For every j the actual word contributes to its target residue's pressure:
    P_(j,s)(y_j) >= (3^j/2^K_j)^s = (y_j/(x H_w))^s.

By RO-21, for any fixed 1<s<2,

    D_(j,s)(y_j mod3^j)
      >= e^(-s/3) (2j)^(-s/6) (y_j/x)^s F(s)^(-j).

In particular, since y_j>=1, for fixed x the actual selected endpoint must see exponential density relative to the uniform ternary reference, at rate at least -log F(s)>0 in liminf log-density/j. This conclusion is a NECESSARY conditional statement for every hypothetical escape, and holds with the same finite inequality on any distinct pre-state prefix. It is not a proof of escape or evidence that a particular positive integer fails. Markov's inequality for the normalized full-conductor density shows that the fraction of cells with density >=R is <=1/R. The conditional escape requires repeated selection of exponentially sparse high-pressure cells. A high density is not a large unconditional probability for the original seed.

For a fully rational finite pressure test take t=3, i.e. s=alpha=log_2 3 in (1,2). Then D is an exact rational finite convolution, and the actual word alone supplies
    D_(j,alpha)(y_j) >= 6^j / 3^K_j.

If x<=H and the j pre-states are distinct,
    H_w <= product_(i=1)^j (1+1/i)=j+1,
    2^K_j <=3^j H(j+1).
Set b_j(H)=floor(log_2(3^j H(j+1))) by exact bitlength minus one. Every such endpoint lies in the exact rational pressure set
    S_j(H)={z mod3^j: D_(j,alpha)(z)>=6^j/3^b_j(H)}.
Its Haar fraction is <=3^b_j(H)/6^j. For fixed H this bound tends to zero exponentially up to polynomial factors: b_j(H)<=j alpha+log_2(H(j+1)), and 6>3^alpha because alpha<8/5 (3^5<2^8) and 6^5>3^8. The factor j+1 is conservative; the sharper bound above uses j^(1/6).

RO-14's FM bandwidth theorem applies to the same distinct pre-states: for h!=0 their finite normalized temporal Fourier power mu_(j,h,x) puts mass >=1-L on |z-lambda_h|<delta, with L=(16|h|+4)/(j delta²), lambda_h=e^(2pi i h alpha). Therefore for L<1,

    W_E <= sum_(x>H, odd) omega(x)
           + (1-L)^-1 sum_(x<=H, odd) omega(x)
               1_(2^K_j<=3^j x(j+1))
               1_(y_j mod3^j in S_j(H))
               mu_(j,h,x)(|z-lambda_h|<delta).

Every escaping x<=H passes both exact arithmetic gates and has at least 1-L band power. All other terms are nonnegative. The original n tail bound 4/[pi²(2H-1)] also bounds the oddpart tail. The whole joint observable has an inverse-bank evaluation by RO-19/18 with finite H,j and explicit numeric phase enclosure if used quantitatively. It is not a multiplication of marginal probabilities. Asymptotic vanishing of the genuine joint term would be sufficient for W_E=0; no such bound established.

**Hostile native spike.** The actual finite source x=2^(j+1)-1 has first j gaps all 1 and y_i+1=3^i 2^(j+1-i), i<=j. In particular it is the minimal residue M_w-1 of that word (K=j) and y_j=2*3^j-1 has residue -1. Thus D_(j,alpha)(-1)>=2^j. It also passes the distinct-prefix FM bound. This gives genuine positive finite prefixes in arbitrarily high pressure cells, with exponentially small original individual source weights omega(x)=O(4^-j). They vary with j and are NOT a fixed escaping seed. RD-07's richer joint negative-anchor ghosts are credited; the present exact spike shows that a uniform pressure bound over *all* residues or finite allowed prefixes is false. For a fixed hypothetical escaping seed, also y_j<=x (3/2)^j e^(1/3)(2j)^(1/6), since K_j>=j. Thus its native endpoint aperture lies below the full ternary conductor 3^j for sufficiently large j. A full-period pressure mean or count of sparse cells cannot decide what happens in this much smaller, source-selected aperture. The desired estimate is on the actual marked residue/height relation, not another full-conductor moment.

## RO-24 — Exact monotone winding sieve and an upper bound on the original Abel response (PROVED LOCAL; vanishing OPEN)

Let M>=3 be an odd positive threshold, with all positive odd states below M certified to reach 1 (M=3 is unconditional; M=5 follows directly from 3->5->1 in the odd clock). If x is a bad seed, every y_i>=M. For each i>=1 the literal height identity gives
    2^K_i y_i = x product_(k<i)(3+1/y_k) <= x (3+1/M)^i.
Since y_i>=M too,
    M^(i+1) 2^K_i <= (3M+1)^i x.
Define the actual winding-only gate B_j(M) of odd initial labels by x>=M and these integer inequalities for EVERY 1<=i<=j. It is a necessary condition for staying above M through j, not sufficient. Let U_j(M)=sum_(x in B_j(M)) omega(x). Then
    1>=U_0>=U_1>=...>=W_bad,
    lim_(j->infinity) U_j(M)=W_bad.
Proof: all bad seeds pass forever; any good seed reaches 1 after finite odd time and thereafter its winding is K_i=2i+constant. Because (3M+1)/M<4, its inequality eventually fails. These nested sets therefore decrease to precisely the bad set; continuity from above for the normalized summable original law proves the limit. This is an unconditional scalar criterion and monotone upper bounds on W_bad at every finite j. It uses only the winding journal and initial label, not an artificial assumption about odd gap frequencies or observation of the entire orbit. It has not proved U_j->0. A certificate U_j<w_H excludes every bad natural label n<=H because w_n>=w_H.

There is a stronger direct analytic bank implementation: for each word w of j gaps put
    L_w(M)=max(M, max_(1<=i<=j) ceil(M^(i+1)2^K_i/(3M+1)^i)).
On its actual ray x=r_w+M_w l, the gate passes exactly when l>=l_w=max(0,ceil((L_w-r_w)/M_w)). Thus
    U_j(M)=(8/pi²) sum_w sum_(ell>=0)
        [2^(ell+1) M_w]^-2
        psi_1(l_w + (2^(ell+1)r_w-1)/(2^(ell+1)M_w)).
Here psi_1 is the positive trigamma series. This exact countable sum uses the compiled word and nothing from a forward trajectory. Tonelli is justified by nonnegative terms and unique cylinder partition. Alternatively the minimal-only sum
    V_j(M)=sum_w omega(r_w) 1_(r_w>=L_w)
satisfies
    V_j(M)<=U_j(M)<=V_j(M)+(1/9)(1-2^(-j-2))^-2 3^-j
by RO-20. This removes the lift tail exponentially with its actual source weights. Truncating original n at H pays its source tail; words for x<=H have K<=bitlength(H)+2j, so no infinite gap bank is needed for a finite certificate. Do not treat this exponential error as the total remaining exceptional mass; V_j remains the genuine unsolved part.

**Upper bound on the original normalized shortened-clock defect A_+ of RO-05.** For M=3, if a source fails B_j(3), it must hit odd root 1 by time j: if every y_0,...,y_j were >=3, all inequalities would hold. For n<=H, reaching 1 within j odd events costs at most D=bitlength(H)+2j shortened ticks including initial even steps, by the literal height identity. Thus A_n(rho) <= 1-rho^D on these sources, since all post-hit defect marks are zero. The bad finite window need not contain a repeat. Let Q_(H,j)=Pr_w{n>H OR oddpart(n) in B_j(3)}. Then exactly the following upper inequality holds for every 0<rho<1:
    A_+(rho) <= 1-rho^D(1-Q_(H,j)).
On the exceptional union use A_n<=1. Q_(H,j)<=U_j(3)+Pr(n>H), but if a finite head plus tail certificate was evaluated for Q directly, do not add the source tail a second time. For fixed H this gives a uniform bound for all rho near one, and H can be increased separately. It is a new winding-only upper bound for the original trigamma defect, not a decay theorem. The inverse-bank calculation of the gate is exponential; no shortcut through precomputed actual large histories claimed. This upper bound also implies W_bad<=Q and a related odd-clock root occupation/current bound from MD-03 and RD-04: 1-b_rho <=1-rho^j(1-U_j), since on the complementary seeds first root entry is <=j. No claim that these upper bounds are sharper than every existing direct finite verification.

**Actual finite certificate.** For H=8191, j=128, the executed oracle calibration below gives Q_(H,j) <=
    9240522029907546040 / 372785616099154350065707
    < 0.000024787765.
The inequality is an exact rational enclosure with outward-rounded arithmetic. Taking rho>=1-10^-8, D=13+256=269, Bernoulli gives 1-rho^D<=269*10^-8, and hence
    A_+(rho) < 0.00002748
for ALL such rho. This is a rigorous finite-computation bound on the entire original response with source tail, not an empirical fit and not proof that A_+->0. The large calibration used the literal direct odd oracle, not execution of its enormous inverse bank. The smaller exact inverse-bank runs separately verify the compilation and weighted gate; this is not a new Collatz verification height record. Since the tail over n>H is of order 1/H rather than 1/H², it cannot generally exclude all n<=H via the individual weight gap. 

Next verdict-changing lamp: bound V_j(3) by a quantity tending to zero on the genuine *minimal representative* winding bank, or derive a selected small-aperture estimate excluding RO-23's pressure spike along every fixed positive source. Need the dependence of minimal r_w on the binary journal and ternary pressure, not just the number of words or a proof of geometric-gap mixing under a different measure. Test any proposed bound against the high -1 finite shadows and the 5x+1 positive cycles (for a different multiplier the reference band, terminal condition and F(s) must be recalibrated). The reference contraction between 1 and 2 is not yet a selected transfer inequality; the whole-conductor estimates and the exponentially vanishing alias part cannot decide the minimal source. This is a pathway/probe gap, not a claim of logical impossibility.

## Execution, adversarial controls and status

Executed local Python winding_pressure_probe.py; Git blob 8ac2797a23694cd2163b39385ee5bfaaefe17074, exact committed match. Independent finite fixed-budget compilation at (multiplier,H,J)=(3,127,6),(3,255,5),(5,63,4),(9,31,3): 18 banks, 50,220 word entries, 1,200 selected positive odd labels and 1,200 exact direct comparisons including winding, endpoint and minimal/nonminimal mark (515 nonminimal label occurrences). Reference convolution t=2,3,4 through j=6, exact integer weights and total mass, 1,092 projective consistency checks, 768 genuine t=3 pressure lower-bound checks and the distinct-prefix sparse threshold when applicable. Collision/L2 lower envelopes checked by exact integers at each depth. At t=4,j=6 observed normalized L2 squared 43.7446892354756 and TV 0.8168312139552116; these are decimal renderings of exact fractions, not claims about individual Collatz orbit statistics. 2,000 exact half-cell nonminimal-tail term bounds and affine ray checks. Large original half-cell source H=8191, j<=128: 1,048,448 direct oracle odd transitions. Enclosures of U_j use sums over the original n labels, 2^-64 rational outward grid for raw weights, and integral tail sum_(n>H)(2n-1)^-2<=1/[2(2H-1)]; lower normalizer is the head lower sum, upper the head upper plus this tail. Thus the upper also bounds Q_(H,j). Report exact fraction above; at j=1,2,4,8,16,32,64,128 finite upper approximate decimals are 0.06447291034, 0.02148894191, 0.01699598701, 0.003025488744, 0.002110919204, 0.001892251671, 0.000111452507, 0.000024787765. These are conservative display ceilings (exact outputs are regenerated by the script). No fit or asymptotic extrapolation. 

Separate exact JS winding_gate.mjs, executed in tool isolate: 72,326 compiled entries in 12 small (H,J) cases and 448 independent selected odd-label replays; 24 exact weighted gate upper certificates for M=3,5 obtained with compiled words, using the direct oracle only for comparison and checking that gate exclusion gives a small hit. 248 high positive all-gap-one prefix comparisons through J=128 confirm the hostile finite-shadow control (these are not known escaping paths). Both implementations are by the same researcher; distinct arithmetic formulations/test regimes are not blind independent witnesses. Run python winding_pressure_probe.py and node winding_gate.mjs. Exact arithmetic tests and proofs, no external numerical zeros or pi digits. No physical field computation or full source-selected joint FM numerical certificate run. Full repository checkout, required root provenance/unittest/observer/ordinal suite, Lean and hosted CI not certified. Draft only.

Status: RO-19 inherited affine gate; RO-20 exact actual source alias reduction; RO-21/22 declared reference pressure and genuine conditional-lift comparison; RO-23 conditional necessary escape signature and finite joint bound; RO-24 exact monotone certificate and finite original upper estimate. Universal vanishing of U_j or V_j, selected pressure control, nontrivial positive integer cycle exclusion and Collatz remain OPEN. Refuted: equating the two critical-exponent reference laws; claiming inverse-square ternary Haar mixing across the entire growing conductor; expecting uniform absence of high pressure in all finite distinct native prefixes. No refutation of Tao's actual theorem or of Collatz. Fellowship: Frodo retains literal source and winding, Sam preserves original half-cell weight and both residue apertures, Smeagol proposes pressure tilt, Gandalf certifies gap/positivity, alias tail and integer inequalities, Gollum replaces the minimal-residue sector by independent geometric gaps. CUCC retains the same-source FM/winding/pressure relation. 
