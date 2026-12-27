# PRINCIPIA ORIENTATIONIS MIXTAE
## Mixed-orientation no-go, signed carry commutator coercivity and finite-window Fibonacci debt descent

2026-12-26. **Research only.** Direct additive child of RT #1128 at 9379c0683f50ddc54f5e7363f2545269dae5dad8, hence DT #1125, CA #1123, FR #1121, GT #1118. No archival/core modifications or sister merge. The target is to enforce descent of E=55n-34V on genuine positive integer histories with the actual mixed Fourier carrier, Talisman and chronological Gamma. We recover a signed per-turn commutator that yields an exact conditional gate, prove a quantitative finite-window first-descent/counting theorem, and identify an all-depth aggregate orientation obstruction. We DO NOT prove uniform seed-wise or global-history coercivity. The missing universal assertion is explicit.

## OM-01. Before attempting coercivity: the two mixed energies are identical

RT-04 has the translation dual indexed by (a,b) in F_11 x F_13. For a,b both nonzero its orbits O_+,O_- of 60 characters are indexed by epsilon=chi_11(a)chi_13(b), where chi_p is the quadratic character. Negation exchanges the orientations, since chi_11(-1)=-1 whereas chi_13(-1)=1. Let d be a signed integer translation lane and use the operational character exp(2 pi i (ad/11+bd/13)). It is a translation character, NOT the separate lifted eta character of CA/DT.

For either orbit define displacement energy E_±(d)=sum_{(a,b) in O_±}|character(d)-1|². Then by conjugation E_+=E_- identically: the negative labels give complex conjugates and their modulus is unchanged. More explicitly,

    E_+(d)=E_-(d)=120-R_11(d) R_13(d)
    R_p(d)=p-1 if p|d, else -1.

Indeed the constant term is 120, and the character and its conjugate collectively sum over both mixed orbits. Energies are respectively 0 (both primes divide), 130 (11 only), 132 (13 only), 119 (neither). They detect nontrivial translation modulo 143, but never signed direction. The antisymmetric sum is

    S(d)=sum_{a,b != 0} chi_11(a) chi_13(b) exp(2 pi i(ad/11+bd/13))
        =tau_11 tau_13 chi_11(d)chi_13(d),

where chi_p(0)=0 and tau_p=sum_{a != 0} chi_p(a) exp(2 pi i a/p). The equality follows by substitution when d is a unit; on a zero residue the sum of chi is zero. For the square, in tau_p² put b=a t, use chi_p(a)^2=1 and sum exp(2 pi i a(1+t)/p) over a nonzero. This gives tau_p²=p chi_p(-1). Hence (tau_11 tau_13)²=-143, purely imaginary; S(-d)=-S(d). This is a real signed coefficient in a declared imaginary common basis, not a nonnegative coercive energy. Positive carry need not have positive coefficient because the coefficient is a quadratic character. The exact code independently reduces integer polynomials in Phi_11 and Phi_13, including every mixed energy at d mod143, with no floating sign inference.

## OM-02. All-depth scalar orientation still cannot distinguish descent

For p=11 or 13, r>=1, take the primitive character labels u mod p^r, p not dividing u. The ordinary and Legendre-weighted sums of exp(2 pi i u d/p^r) are

    R_(p^r)(d)=p^r 1_(p^r|d) - p^(r-1) 1_(p^(r-1)|d),
    W_(p^r)(d)=0 unless p^(r-1)|d,
        otherwise p^(r-1) tau_p chi_p(d/p^(r-1)).

Proof: write u=v+p t with 1<=v<=p-1 and t mod p^(r-1); the inner geometric progression vanishes unless p^(r-1)|d. Then reduce the remaining v sum to p, or subtract the nonprimitive labels for R. Thus the mixed orbit-weighted coefficient at depths (r,s) is a product of these prime coefficients. Ordinary mixed displacement energies both equal phi(11^r)phi(13^s)-R_(11^r)R_(13^s): negating exchanges the labels, irrespective of whether the sign classes further split into orbits at higher depths (we assert only this sign-class sum). For a nonzero d the oriented coefficient is supported exactly at r=v_11(d)+1 and s=v_13(d)+1. Higher depths of these **summed** statistics do not progressively disclose the remaining digits of d.

This gives a decisive actual-turn alias: K_a=4-2^a (the root-defect kick below) has K_1=2, K_6=-60. Both are units at 11 and 13, and chi_11(K)chi_13(K)=+1 in both cases. Hence both have the same two energies and the same signed aggregate orientation coefficient at EVERY (r,s), even cofinally. Their signs are opposite and their Fibonacci debt increments are +21 and -149. They are genuine legal turns, realizable above the core by taking a sufficiently large actual PP quotient. The conclusion persists for normalized K_a/2^a since powers of 2 are units with mixed character +1. This refutes any attempt to recover even the local sign of debt from just those all-depth aggregate measurements. It does not refute unsummed phase observations or an independently supplied complete integer mark.

For any FIXED p-power aperture M=11^r13^s one can also choose arbitrarily large b=1+8 phi(11^r)phi(13^s). Then 2^b=2 mod M, CA's entire turn lift agrees (s^8=1), and both affine turn maps coincide modulo M, including the phases. Yet b has arbitrarily negative local debt as r,s or multiples of the period grow. The unwrapped valuation rank distinguishes them. This is a fixed-port alias, not equality of full chronological reports at every depth.

## OM-03. Root commutator: a load-bearing signed kick, not a spectral proxy

A single authentic accelerated turn with exact a=v_2(3x+1)>=1 is the affine map A_a=(3/2^a,1/2^a) with raw GT mark (a,1,1). The primitive root map is A_2=(3/4,1/4). With the RT orientation [A,B]=ABA^-1 B^-1, the affine commutator is translation

    t_a=2^-a-1/4=K_a/(4*2^a),
    d_a=4t_a=4/2^a-1, K_a=4-2^a.

This follows from c(1-g)-e(1-h), since each normalized slope is three times its shear. The commutator is a diagnostic constructed in the invertible affine group, not an assertion that its inverse steps occur in positive Collatz chronology. In the DT/RT 13-pair Fock extension, the eta-character phases of a group commutator cancel and the actual pair-color permutation is translation by t_a mod13. It preserves the inherited charge and Virasoro operators on the fixed model; this sees the finite reduction of t, not its real sign. The two mixed 60-dimensional sectors are joint 11/13 observations, not additional modes silently compressed into the 13-dimensional matter module.

The exact oriented **unsummed** phase at a joint primitive (1,1) label is exp(2 pi i (K_a/11^r+K_a/13^s)), with exponent index I=(11^r+13^s) K_a mod M. Since gcd(11^r+13^s,M)=1, I determines the residue modulo M, and if M>2B >=2|K_a|, signed decoding determines K_a itself. In the executable obtain the two primitive residues from RT's actual same-source Talisman masked turns on a row containing both prime powers; evaluate the index and reconstruct, independently compare with RT.odd_decode. The two OM-02 aliases already split at M=143: index 48 for K=2 and index 133 for K=-60. This is a declared exact phase/rational character comparator, not a measurement oracle for a hidden unknown integer. For large K use the authentic fixed 81*143 odd conductor and cofinal binary depth, then recover P=4-K and the exact a by checking it is a positive power of 2. All raw K, P, rank, C and root defect remain attached to the original DT.Event; no replacement of arithmetic by an averaged intensity.

## OM-04. Sharp dyadic kick coercivity: an exact local and cumulative debt inequality

For each actual turn the inherited Fibonacci debt E=55n-34V increments by

    Delta E = 55-34a = -13 +34 log_2(1+d_a).

This is exact (1+d_a=2^(2-a)). The signed normalized kick is 1 for a=1, 0 for a=2, and -1+2^(-k) for a=2+k>=3. In particular log_2(1+d)<=d at every allowed discrete kick: equality at d=0,1; for k>=1, -k<=-1+2^-k. A stronger chord on the negative rail gives log_2(1+d)<=d+min(d,0), since -k<=-2+2^(1-k) (equality for k=1, strict for k>=2). These are exact dyadic inequalities, NOT a claim that log_2(1+d)<=d for every continuous d in [0,1].

Let N1,N2,N3 count a=1, a=2, a>=3 respectively. Let b_a=1,0,-1/2 on those classes. Then d_a<=b_a and

    E_n <= 34 sum d_a -13n <= U1_n=21 N1-13 N2-30 N3
         =17(2N1-N3)-13n.

The stronger negative chord/clipped valuation bound is

    E_n <= U2_n=21 N1-13 N2-47 N3 <= U1_n.
    E_n <= 34 sum (d_a+min(d_a,0))-13n.

U2 is exact for a=1,2,3; large valuations only improve the true debt; the actual a is never erased. U1 is a bounded first-order geometric commutator bound; U2 is its stronger three-class dyadic refinement. These are coercive comparison inequalities for signed local kicks aggregated along a **genuine** common history, not uniform negative drift estimates. The threshold U1<=0 is 2N1-N3<=13n/17, and U2<=0 is equivalently 21N1<=13N2+47N3 (or mean of min(a,3)>=55/34). We do not assume the threshold frequency for a fixed integer.

The inherited FR-03 carry-aware shifted-height gate, for an authentic prefix whose outputs stay >=13, is

    ((x_n+1)/(x_0+1))^34 <= beta^n R^E_n <= beta^n R^U2_n,
    beta=A_13(34,55)=558545864083284007/562220051373121536<1,
    R=27/14.

**Finite descent certificate (proved).** For x_0>=13, if beta^n R^U2_n<1 then some state at or before n is below x_0. If any output is <13 this is immediate; otherwise apply the inequality. Likewise beta^n R^U2_n < (14/(x_0+1))^34 proves that some output is below 13. The finite odd core below 13 reaches the root by literal replay (max six accelerated steps), so the latter certificate gives termination for that seed. Using U2<=0 is sufficient for the first test but not necessary. The executable performs exact rational comparisons and checks real replay. Strong induction would prove Collatz if a qualifying first-descent prefix exists for every x_0>=13. That universal existence is **OPEN**.

If a true positive history survives above 13 indefinitely, the same inequality forces the signed lower bound

    E_n >= kappa n +34 log_R(14/(x_0+1)), kappa=-log_R(beta)>0.

Consequently U1,U2 must each obey that lower bound along every surviving prefix, and sum d_a must have a sufficiently positive linear deviation. Any upper bound U2_n=O(1) on an unbounded subsequence, or liminf U2_n/n<kappa, would exclude the survivor. This is a rigorously quantified conditional coercivity target, not an unconditional inference from finite-group orientation.

## OM-05. Chronological Gamma makes the signed book exact, not automatically negative

Native PP chronology gives P_(i+1)=2^a P_i, H_(i+1)=3H_i, C_(i+1)=3C_i+P_i; p_i y_i=H_i x_0+C_i at each prefix (here p_i=P_i). Retain the actual signed DT payload and complete word/state tape, prefix C,V,F0 and CA longitudes alongside the local K_a,P_a=2^a,d_a and debt kicks. The actual native Gamma G_s(rho)=(I-rho S)^(-s) is triangular with inverse G_-s; coefficients are evaluated exactly. G_1(1) applied to the debt and upper kick lanes gives the chronological prefix sums E and U2. For s>0, rho>=0, all convolution coefficients are nonnegative, preserving the pointwise comparison of true debt kicks and U2 kicks. For general s or rho, do not infer positivity; inversion still retains the lanes. Do not infer a real sign or nonlinear logarithm by filtering K/P without both original lanes or by applying the quotient after a convolution. Gamma transports the proven signed inequality, cannot make the unknown drift estimate true.

RT's exact phase gauge and Galois intertwiner remain in force on the inherited marked charge module. Our 13-color commutator permutation is a translation with correct orientation and unchanged phase-charge metric. The all-depth scalar no-go does not contradict that intertwiner. The added primitive mixed phase and cofinal Talisman ports supply a signed comparator from the declared known lane, while DT full replay rejects cross-world/mutated carry. This is a joint marked construction, not physical field dynamics.

## OM-06. A nontrivial quantitative theorem — exact finite-window first descent, not all integers

On the normalized odd 2-adic Haar cylinder measure, every finite exact valuation word (a1,...,an) has mass 2^-V=product 2^-ai. This is directly PP.word's odd-index residue modulo P=2^V; it gives independent geometric valuation labels under this MEASURE, not independent deterministic Collatz iterations from one positive integer. The three clipped classes have exact weights 1/2,1/4,1/4. Therefore E[U1 kick]= -1/4 (the quarter is a consequence of this clipping+measure, not RT's distinct bipolar-limit quarter theorem); E[U2 kick]=-9/2. Neither expectation is a universal estimate for a chosen seed.

For a rational t>1, the inequality 1_(U>=0)<=t^U gives the following exact Chernoff bounds:

    Pr(U1_n>=0) <= r1^n,
    r1=(1/2)t1^21+(1/4)t1^-13+(1/4)t1^-30<1, t1=4097/4096.
    Pr(U2_n>=0) <= r2^n < (987/1000)^n,
    r2=(1/2)t2^21+(1/4)t2^-13+(1/4)t2^-47, t2=503/500.

Both strict inequalities are certified by ordinary rational integer arithmetic (no sampled means or floating precision). Borel-Cantelli, or simply summing the geometric tail bound over times, shows U2_n<0 eventually for Haar-almost every such 2-adic itinerary. This is a count theorem for cylinder words, not a stopping claim in the 2-adic space.

One can transfer the finite-count statement WITHOUT relying on infinite 2-adic measure to the explicit finite positive odd window [1,2^(D+1)). For fixed n, each word with V<=D occurs on exactly 2^(D-V) odd-index residues there, disjointly. Those with V>D are counted by the complement: the exact tail fraction is 2^-D sum_(j=0)^(n-1) binom(D,j), with j<=D. Proof: total V is the number of Bernoulli(1/2) bit draws until the nth success under the geometric cylinder law, and the event V<=D is the union of disjoint observed cylinders of allowed depth; the complement in the actual window has identical mass. The independent integer DP counts those cylinders by V and U2, and is checked by literal integer enumeration.

For n>=6, every actual seed in the window which has neither reached 1 nor ever strictly descended below itself by n belongs to the U2>0 or excessive-depth set: the finite core succeeds, and for x>=13, U2<=0 invokes OM-04. Hence their fraction is at most

    min(1,r2^n + 2^-D sum_(0<=j<n,j<=D) binom(D,j)).

In particular D=4n: geometric E[(4/3)^a]=2, so Pr(V>4n)<2^n(3/4)^(4n)=(81/128)^n. We obtain an explicit exact finite-window bound

    FAIL fraction among the 2^(4n) positive odd seeds below 2^(4n+1)
      <= (987/1000)^n + (81/128)^n    (n>=6).

This is an elementary quantitative first-descent counting theorem, not a claim of novelty over classical finite stopping results and not a density-one full termination result. The constants are conservative and arise from the exact signed commutator comparison. There can be arbitrarily many exceptional seeds even while their fraction vanishes. It does NOT follow that every seed is in the typical set, at any scale, or that induction transfers a density-one first descent estimate to stopping at 1.

## OM-07. Crucible: why global coercivity is still unpaid truth debt

The all-ones hostile rail x_0=2^(n+1)-1, n>=3, realizes a=1 for n successive turns (its ith state is 3^i 2^(n+1-i)-1). All outputs are above 13 and strictly increasing. Its debt is 21n, normalized signed kick d=1 at every step, U1=U2=E. Thus no uniform seed-independent finite-prefix bound, fixed-block debt decrease, or local every-state strict Lyapunov sign on this kick can hold. In particular a putative global seed-dependent inequality E<=A log_2(x_0+1)+B (fixed B) needs A>=21 by this family. This obstruction is not evidence of an actual infinite escaping integer: different n use different seeds.

The stronger all-depth aggregated alias of OM-02 shows even an arbitrary cofinal schedule of **summed** orientation/energy observations cannot determine the sign of authentic local debt. Unsummed phase plus Talisman recovers K within a bound, so the sign ambiguity is resolved there, but this is observability, not a law forcing the sign to decrease on every trajectory. The full carry can distinguish words while their positive drift remains a real possibility locally. Similarly universal negative Haar drift is not universal negative integer-history drift: the ordinary positive integers are a countable null subset of the Haar completion. Finite density estimates and tests cannot exclude a single exceptional integer.

**Next verdict-changing lamp:** construct a seed-relative information-cost or cofinal signed-current theorem giving, for each actual above-core infinite survivor, liminf U2_n/n<kappa (or an unbounded subsequence with U2_n bounded above), enforcing OM-04. It must account for the increasing run obstruction with at least its seed-scale debt cost, act on actual same-root chronological cylinders (not Fibonacci-substituted virtual histories), and separate the all-depth scalar alias without replacing rank by arithmetic phase. An alternate exact sufficient target is a bound on the first-descent exceptional cylinder's minimal positive representative, excluding each fixed integer on an unbounded subsequence. The finite-window bound alone gives only cardinality, not this minimum. No candidate source-derived estimate yet supplies the missing step. Collatz, physical string identification, pi normality and RH remain OPEN.

Provenance: exact remote RT, DT, CA, FR, GT, PP, Gamma and native Talisman source blobs pinned. Gauss/Ramanujan-sum identities, elementary probability, finite-cylinder counting and representation facts are classical and derived here in the stated form, no priority claim. New packet contributions: exact all-depth aggregate no-go for the actual root-defect kicks, unsummed mixed sign recovery, signed root-commutator debt comparison and explicit source-window count bound, all coupled under the same marked chronology.
