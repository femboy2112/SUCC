# PRINCIPIA NUCLEI QUATERNARII — common radix-four kernel, growing apertures and the selected-word bridge

Additive continuation of NEUTRONIZATION.md NZ-01–08 at 3bec78a91b2e152d976dee522c6a62dbeb0c2d67 (draft PR #915). Author cue: the two valuation parities are 4^j and 2*4^j; preserve the irreducible arithmetic kernel and develop its finite-difference/spectral dynamics on repo. Date 2026-12-13 UTC. Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read at predecessor. Read-only donors NZ-01–06, CAUSAL_LOGARITHMS.md CL-05, COMPRESSION_RAILS.md CR-01–05, CUCC_DESCENT.md CD-04/05, FELLOWSHIP_SHEETS.md FS-06, DEGENERACY_PRESSURE.md DP-01–03, STELLAR_STABILITY.md STB-05/06. No imported code or canonical ledger modified. The arithmetic carrier remains positive integers; finite residue arrays are declared observation instruments, not a replacement carrier. No assertion that the whole Collatz graph is irreducible, physical nuclear dynamics, independent Tao theorem, universal termination, RH, pi normality or scholarly priority.

External theorem used explicitly, only in R4-05/07/08: Terence Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum of Mathematics, Pi 10 (2022), e12, DOI 10.1017/fmp.2022.8, https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/almost-all-orbits-of-the-collatz-map-attain-almost-bounded-values/1008CC2DF91AF87F66D190C5E01C907F . Publisher HTML Proposition 1.14, (1.26)/(1.27), (1.29), Remark 1.16 and section 6 checked; see also https://arxiv.org/abs/1909.03562 . Tao's fine-scale estimate is a load-bearing established input, not derived from the resolvent spectrum here. His theorem about forward minima already implies the weaker logarithmic common-future-minimum conclusion. The two-stage fixed-power corollary below is derived from the finer Proposition 1.14, not merely from the main logarithmic-density statement. No claim of novelty over the literature.

## R4-01 — exact species factorization and source passport (PROVED LOCAL)

Use accelerated odd C(x)=(3x+1)/2^v2(3x+1) on positive odd integers, and shortened T as in NZ. The two native odd forms give 3(4k+1)+1=4(3k+1) and 3(4k+3)+1=2(6k+5). An odd ternary-unit endpoint y has actual inverse x=(2^a y-1)/3 iff a>=1 and 2^a y=1 mod3. The inverse is then positive odd and its valuation exactly a. Hence y=1 mod3 forces a even, y=2 mod3 forces a odd. The sibling R(t)=4t+1 increments a by2 at a fixed endpoint. The parity weights sum over positive a to 1/3 and 2/3 respectively.

Declare X_m=Z/(3^m) with normalized counting measure (including X_0 singleton). Functions may be complex/signed; probability densities additionally require nonnegative values and mean1. The following is an EXACT FINITE REFERENCE operator, not an unqualified pushforward of a finitely truncated harmonic law on actual odd integers:
    L_m f(y)=3 sum_(a>=1:2^a y=1 mod3) 2^-a f((2^a y-1)/3 mod3^m),
    y in X_(m+1).
The inverse quotient is well-defined from residue y modulo3^(m+1) and the legal guard. Every residue has an odd positive representative when actual odd states are needed. Equivalently, sample source density f on X_m and independently choose a positive geometric gap a with probability 2^-a; the affine residue map y=2^-a(3x+1) mod3^(m+1) yields output density L_m f. Each fixed a maps X_m bijectively onto the appropriate species. The density factor3 is the ratio of counting volumes. This is a reference experiment; do not identify the geometric choices with an independent infinite trajectory of a fixed integer.

Put N=3^m, U_R f=f composed with R, and
    A_m=3 sum_(j>=1)4^-j U_R^j=3 U_R(4I-U_R)^-1.
Indeed 3(R^j(t)-t)=(4^j-1)(3t+1). The elementary lifting valuation v3(4^j-1)=1+v3(j) follows from factoring out multiples of three (or LTE). Thus v3(R^j(t)-t)=v3(j), and R is one cycle of length N on X_m. Define B_m g on X_(m+1) by
    (B_m g)(3t)=0,
    (B_m g)(3t+1)=g(t),
    (B_m g)(2(3t+1))=2g(t).
These are two disjoint unit species, with the third species set to zero. The last formula's arguments are residue labels, not actual even endpoints. Multiplication by2 gives a bijection from the first species onto the second.

For y=3t+1 the legal gaps are a=2j (j>=1), and x=R^j(t); for y=2(3t+1) the legal gaps are a=2j-1 and the identical inverse x=R^j(t) occurs. Therefore
    L_m=B_m A_m.
The equality of the paired profiles after division by their 1:2 species weights holds for every incoming residue profile, not merely for f=1. It is a symmetry of the normalized leading reference operator. On actual harmonic weights, 1/x=3/(2^a y-1) rather than 3/(2^a y); the finite cutoff also matters. NZ-04/05 established a specific summable reference error for the two-rail conversion, not an arbitrary selected-source iterate. No silent exact identification of these distinct measures.

## R4-02 — finite difference, spectral law and pressure budget (PROVED LOCAL)

Using normalized counting norms on each X_m, B preserves mean and L1 norm (absolute for complex/signed values), and
    ||B g||_p^p=((1+2^p)/3)||g||_p^p for 1<=p<infinity;
in particular squared L2 gain is 5/3. A is an average of permutations and contracts every such norm. In the R orbit coordinate its eigenvalues are lambda_h=3 exp(i theta_h)/(4-exp(i theta_h)), theta_h=2pi h/N. Their magnitudes are 3/sqrt(17-8 cos(theta_h)); constant mode1, all nonconstant strictly below1 for fixed aperture. The nonconstant spectral radius tends to1 with gap of order N^-2 as m grows. This is the spectrum in the R orbit basis, not the ordinary additive Fourier basis without the coordinate transport.

Let g=A f. The inverse f=(4/3)U_R^-1 g-(1/3)g gives by expanding the norm
    ||f||_2²=||g||_2²+(4/9)||U_R g-g||_2².
Hence
    ||L f||_2²-||f||_2²=(2/3)||g||_2²-(4/9)||U_R g-g||_2².
Exact decrease iff ||U_R g-g||²>(3/2)||g||². This is the competition between the species embedding and smoothing. No physical energy is implied by the dimensionless quadratic form. Separately for a nonnegative mean-one density write D_m(f)=E_uniform f log f, with 0 log0=0. Jensen gives D_m(A f)<=D_m(f); the exact species embedding gives D_(m+1)(B g)=D_m(g)+(2/3)log2. Thus
    D_(m+1)(L f)-D_m(f)=(2/3)log2-[D_m(f)-D_m(A f)].
This is a conditional-information ledger, not a proof that pressure relaxes over all apertures. Relative entropy to the uniform UNIT reference on the output differs by subtracting log(3/2); retain which reference is declared.

## R4-03 — finite aperture refinement and detail evolution (PROVED LOCAL)

Let i_m lift a function on X_m to X_(m+1) by reduction, and P_(m+1) average a function on X_(m+1) over the three representatives of each residue on X_m. The affine forward maps in R4-01 intertwine reduction; they are bijections between corresponding source/target fibers for each legal a. Therefore
    L_m i_(m-1)=i_m L_(m-1),
    P_(m+1) L_m=L_(m-1) P_m (m>=1).
This also follows directly from the A/B formulas, with R commuting with reduction. Define f_0=1 and f_(m+1)=L_m f_m. Then P_(m+1) f_(m+1)=f_m by induction (base m=0 is mean1). These are compatible FINITE reference laws; no completion is needed. Set d_m=f_m-i_(m-1)f_(m-1), m>=1. It has mean zero on every last-digit fiber and
    d_(m+1)=L_m d_m,
    ||d_(m+1)||_1<=||d_m||_1.
Its L2 energy satisfies R4-02 exactly. Orthogonality to lifted coarse profiles gives
    ||f_m||_2²=1+sum_(j=1)^m ||d_j||_2².
In the additive character basis the detail space consists of frequencies not divisible by3; this follows by summing the character over the last-digit fiber. The coarse and fine subspaces are also invariant under R on a fixed aperture. Thus contraction along the actual changing apertures is the issue, rather than mere decay of each fixed-aperture nonconstant eigenmode.

The laws f_m/3^m are exactly the finite Syracuse-offset laws of Tao (1.29). For independent gaps a_i with probability 2^-a_i, repeated affine forward maps starting from zero yield
    Z_s = sum_(i=1)^s 3^(s-i) 2^(-(a_i+...+a_s)) mod3^s.
Reversing the independent gaps gives Tao's displayed order. This identification uses the finite law and does not invoke an independent random approximation to a selected orbit.

## R4-04 — hostile top-conductor packet: no uniform fixed-step contraction (PROVED LOCAL)

The following obstruction is to a proposed UNIFORM operator bound on arbitrary fine detail inputs, not to Tao's fine-scale mixing of the special sequence f_m. It also survives one authenticated species embedding, so excluding arbitrary profiles off that image does not repair it.

For each large starting aperture m choose J=floor((1/2) log_2(3^m)), so J->infinity and 2^J/3^m->0. For all n=m,...,m+r+1, with r fixed and the SAME J, define the complex dyadic packet
    g_n(x)=J^-1/2 sum_(j=0)^(J-1) exp(2pi i 2^j x/3^n).
Its frequencies are distinct and prime to3, hence ||g_n||_2=1 and P_n g_n=0. For any fixed coarse profile p on X_l, lifted to X_n, the product p g_n is again a top detail when n>l. For fixed l and all sufficiently large n the packet has conditional L2 norm1 on every coarse residue, by orthogonality of its distinct frequencies modulo 3^(n-l). Therefore ||p g_n||_2=||p||_2 exactly.

For any fixed a, the packet at the legal inverse x=(2^a y-1)/3 has the expression
    J^-1/2 sum_j exp(-2pi i 2^j/3^(n+1)) exp(2pi i 2^(j+a)y/3^(n+1)).
This expression extends to all y for purposes of the norm estimate. It differs from g_(n+1) in L2 by at most sqrt(2a/J)+2pi 2^J/3^(n+1) for sufficiently large m (fixed a<J and no wrap of the relevant frequencies). Proof: first remove the small coefficient phases by orthogonality, then compare the two frequency intervals, which differ by a entries at each end. For all a the difference is <=2 by orthogonality, since multiplication by2^a permutes the residues. Multiplying by the bounded lifted coarse profile evaluated on its legal inverse and the indicator cannot increase this bound beyond 2||p||_infinity. The gap weights sum to1. Dominated convergence over a in R4-01 therefore proves
    || L_n(p g_n) - (L_l p) g_(n+1)||_2 ->0
as m->infinity at any fixed offset n-m. Here coarse profiles on the RHS are lifted to the larger aperture. Iterating a fixed number of steps is valid since ||L_n||_(2->2)<=sqrt(5/3) uniformly. In particular L^k g_m differs in L2 by o(1) from f_k g_(m+k), for every FIXED k.

For L1, put G_J(t)=J^-1/2 sum_j exp(2pi i 2^j t) on [0,1]. Its L2 norm is1 and integral |G_J|^4=2-1/J by uniqueness of unordered sums of two powers of2 (including equal powers). Holder gives integral |G_J| >=1/sqrt(2). Its absolute value is Lipschitz with constant <=2pi 2^J/sqrt(J). On any fixed coarse residue class the normalized discrete mean of |g_n| approximates integral |G_J| with error <= this Lipschitz constant times 3^l/3^n, uniformly in the class. Thus for nonnegative coarse density p of mean1, ||p g_n||_1 = integral |G_J|+o(1). Applying this to f_k proves ||L^k g_m||_1/||g_m||_1 ->1.

To require admissible species profiles, start at h_(m+1)=L_m g_m. This is a top detail in the exact image of B_m, with the required zero and 1:2 pairing. For every fixed k>=1, ||L^k h||_1/||h||_1 ->1. The complex obstruction implies the real one: if a uniform strict L1 contraction held for all real top details in this image, apply it to Re(exp(i phi) h) and integrate in phi; the average absolute real part equals (2/pi) times the absolute complex value. Such real perturbations can be embedded in differences of actual positive reference densities on the finite array: choose sufficiently small epsilon and take L_m(1 +/- epsilon Re(exp(i phi)g_m)), which are nonnegative mean-one and have identical lower marginals. This is an exact scope control; no assertion that the perturbation equals an actual selected arithmetic-source distribution.

Even L2 can grow on this admissible detail family. The first coarse reference is f_1=(0,1,2), with ||f_1||²=5/3. A_1 f_1=(8/7,11/7,2/7), as follows by summing the geometric weights over the cycle of length3. Hence ||A_1 f_1||²=9/7 and ||f_2||²=15/7. By the packet modulation proof and exact conditional L2 norms,
    ||L_(m+1) h||_2²/||h||_2² -> (15/7)/(5/3)=9/7.
At least one real or imaginary part achieves a ratio no smaller than the complex ratio, by summing their squared norms. Therefore no universal one-step L2 nonexpansion on all admissible fine details. This is a mathematical countermodel to a naive uniform relaxation argument, not a counterexample to Collatz, and not a refutation of decay of the special f_m sequence.

## R4-05 — what Tao's established fine-scale mixing pays for this model (DERIVED FROM CITED THEOREM)

Use Tao 2022 Proposition 1.14, which states in our normalized density notation, for every fixed A>0 and 1<=l<=s,
    || f_s - i_(l->s) f_l ||_1 <= C_A l^-A.
Compatibility of the finite reference laws was established above. This is an imported theorem, not a consequence of R4-02. In particular successive detail TV delta_s=||d_s||_1/2 is superpolynomially small in s for s>=2.

It pays a useful entropy bound for the exact geometric-gap reference. By the chain rule D_s(f_s)-D_(s-1)(f_(s-1)) equals the average conditional KL of each fine-digit law against uniform three choices. For a probability on three cells with density ratio t in [0,3], convexity gives t log t <=(3 log3/2)(t-1) on 1<=t<=3; the terms at t<1 are nonpositive. Therefore that KL is at most (3 log3/2) times the conditional TV. Average over coarse probabilities, obtaining
    0<= D_s-D_(s-1) <= (3 log3/2) delta_s.
Consequently the exact reference entropy deficit is bounded uniformly in s, and its remaining increments beyond l are O_A(l^-A) for every fixed A>0 (use the imported estimate with exponent A+2). This makes precise the cumulative compensation between relaxation and species injection in R4-02, for the actual reference sequence. It does not imply bounded L2 energy, nor independently establish fine-scale mixing. CR-03's uniform fixed-weight source ensemble is a different conditioned law; it cannot silently inherit this entropy estimate.

## R4-06 — exact conditioning bridge to native fixed-weight words (PROVED LOCAL)

Let m>=0, 0<=s<=m, X=2^m,G=3^s. The first m shortened parity bits of native sources n in [X,2X) give each binary word exactly once (QD-23). For a word w of weight s, the endpoint is G+z_w with z_w in [0,G) and z_w=2^-m B_w mod G. Write its uniquely marked decomposition
    w = 0^g0 (1 0^(a_1-1)) ... (1 0^(a_s-1)),
    g0>=0, a_i>=1, g0+sum_i a_i=m.
The last gap may end at an even endpoint; it is a literal shortened word, not an assumption that the last gap completes an odd-to-odd return. In the modulus G the affine offset is precisely the Z_s of R4-03; the even prefix g0 does not affect it because the convolution exponent and denominator cancel that prefix. The zero-odd case is the singleton offset0 modulo1.

Take independent reference variables g0 with probability 2^(-g0-1) and a_i with probability 2^-a_i. All marked tuples of total cost m have the SAME probability 2^(-m-1), and their number is binom(m,s), including s=0. Let D_s=g0+sum_i a_i. (This symbol is a total clock, not the entropy D_m(f).) Then
    Pr(D_s=m)=binom(m,s) 2^(-m-1).
For every endpoint residue set E_s, the exact integer multiplicity is
    sum_(z in E_s) M_(m,s)(z)
      =2^(m+1) Pr(Z_s in E_s AND D_s=m).
Equivalently uniform fixed-weight word distribution is precisely the geometric-offset reference conditioned on the total clock. The conditioning event must be kept. This identity compares actual source words with a declared independent ensemble, not with the history of one random selected integer without the clock guard. It gives the desired bridge without asserting full affine-map mixing (cf. Tao Remark 1.16). Two exact independent enumerations below test complete distributions.

## R4-07 — sparse-set transport through the literal native aperture (DERIVED FROM TAO + R4-06)

Let E be ANY fixed subset of positive integers with #E intersect [1,H]<=C H^eta for all H>=1, where 0<=eta<1. Write E_s={z in X_s:3^s+z in E}, so |E_s|<=C 2^eta 3^(eta s). Under the uniform refinement of the law at coarse level l, each fine residue probability is at most 3^(l-s). By Tao Prop 1.14 (R4-05),
    Pr(Z_s in E_s)<= |E_s| 3^(l-s)+(C_A/2) l^-A.
For large s take l=floor((1-eta)s/2)>=1. First term decays exponentially in s, second gives O_{A,C,eta}(s^-A) for every A>0, uniformly over all E with the stated cardinality bound. This does not require pointwise bounded density.

Define the deterministic native compression D(n)=T^floor(log2 n)(n), with m determined by integer bit length. On the complete dyadic shell [2^m,2^(m+1)), the exact fraction with D(n) in E is
    2 sum_(s=0)^m Pr(Z_s in E_s AND D_s=m)
by R4-06. Split at s=m/4. The contribution with s<m/4 is at most 2^-m sum_(s<m/4)binom(m,s), exponentially small by the elementary binomial tilt. For the remaining s discard the cost event to upper bound, then sum the superpolynomial estimate over at most m+1 terms. Taking its exponent A two larger than any required exponent B gives
    #{n in shell m:D(n) in E}/2^m = O_B((1+m)^-B), for EVERY fixed B>0.
The implicit constant also depends on C,eta and Tao's constants. This is a rigorous estimate on the actual literal source words. No claim of an independent proof of the imported mixing theorem. In harmonic mass, each shell's unnormalized sum of 1/n on this bad set is <= the same shell fraction; summing m>=floor(log2 N) with arbitrarily large B proves
    sum_(n>=N:D(n) in E) 1/n = O_B((1+log N)^-B), for every fixed B>0.
The bad-source set has natural density zero as well (bound on complete shells, including a partially covered last shell by overcounting the whole shell). The conclusion remains valid for a uniformly power-sparse family E if its count constant and exponent are uniform. It is a one-stage transfer theorem for power-sparse targets, not general transport of arbitrary density-zero sets.

In CD-05 the declared CUCC residual is power sparse. If a fixed lawful port rule selects a lane source v(y) with T^ell(v)=y, ell<=24, v<120y for unit endpoints y, its pullback of the residual is power sparse: for y<=H, v<=120H and each such v has at most25 possible T^ell(v) endpoints. Thus R4-07 applies also to that target (and to a union with any other fixed power-sparse failure set). This pays the first-stage sparse-residual avoidance using Tao as a donor. Subsequent selected laws are not reset to uniform words by this argument.

## R4-08 — explicit two-stage power compression corollary (DERIVED FROM TAO; no novelty claim)

Let kappa=log(3)/log(4), choose kappa<alpha<1, and set E_alpha={n:D(n)>n^alpha}. This is power sparse unconditionally by the native parity-register count: if s<=theta m for fixed 1/2<theta<alpha/log_2 3 then D(n)<2*3^s<=n^alpha at sufficiently large m. Its exceptional shell count is bounded by 2^m exp(-m I(theta)) with I(theta)>0 the usual Bernoulli relative entropy, as in STB-06. Summing shells gives O(H^eta) for some eta<1. In particular sum_(n in E_alpha)1/n<infinity.

Outside E_alpha union D^-1(E_alpha), both actual compression stages succeed and
    D(D(n))<=D(n)^alpha<=n^(alpha²).
These are literal shortened forward iterates and therefore also states in the original Collatz forward orbit. The union has finite reciprocal mass by R4-07; indeed its shell fractions are O_B((1+m)^-B) for every B>0. Thus for every fixed beta>kappa² (kappa²~0.628026532173), almost every positive integer in NATURAL density has an actual forward iterate <=n^beta, with a finite-reciprocal-mass exceptional set, by choosing alpha between kappa and sqrt(beta) when beta<1 (beta>=1 trivial). This is a derived corollary of Tao's published stronger fine-scale lemma combined with the exact native shell/conditioning argument; not asserted as a literature-first result or an independent improvement of Tao. The earlier Korec-scale bound was only the starting stage.

The same proof DOES NOT iterate indefinitely: D^-1(E_alpha) has a superpolynomial logarithmic shell bound, but we have not shown it is power sparse. For a merely logarithmically sparse target, the proof of R4-07 must take l much smaller and the subsequent sum over costs can consume the imported mixing error. Nor does it give a uniform law of the jointly conditioned affine multiplier and offset at a source-selected stopping depth. These are explicit next proof obligations. No conclusion of arbitrary natural-density diverging thresholds, no independent Tao analogue, and no Collatz proof.

## R4-09 — verification, status and next probe

Actually executed connector JS radix_four_kernel_probe.mjs (rerun of final committed function): 14 exact profile cases (two per m=0..6), R cycle, normalized means, embedding L1 and L2, exact quadratic ledger, projection and lift commutation, compatible reference/detail recursion. For m<=4 independent forward geometric-gap affine summation agrees exactly with resolvent construction. All 8191 native positive shell sources across m=0..12, 8191 enumerated gap/prefix compositions, 91 complete (m,s) distribution comparisons; all exact counts agree. The rational arrays use BigInt; decimal reporting is approximate, not interval certified. Independently executed Python radix_four_independent.py at /mnt/data/succ_radix4: direct rational forward enumeration and independent finite resolvent sums, 10 exact profile cases, 55 complete conditioned distribution cases across m<=9 with 1023 histories and 516 occupied-cell counts (summed over cases), independent coefficient extraction by clock cost and direct carry formula. All exact comparisons pass. Local Git blob 01198efcbd87d3b9738ae7cdbf3c140cfcde7db1 matches committed readback. Same authoring model, different implementations, not independent referees.

Observed reference profile diagnostic (n, detail TV, normalized L2 energy):
1, .3333333, 1.6666667
2, .2380952, 2.1428571
3, .2028702, 2.6044318
4, .1712564, 3.0686462
5, .1486072, 3.5341612
6, .1313389, 4.0003299
7, .1174259, 4.4658213.
These small-aperture numbers are not an asymptotic rate. Separate NumPy hostile packet diagnostics m=4,6,8,10,11, with J=floor(log2(3^m)/2), use geometric tail truncation after32 terms (tail bounded by 4^-32||f||infinity before embedding; floating-point roundoff not interval certified). Observed consecutive admissible-packet L1 ratios .941455,.951240,.963832,.967195,.971982 and L2 energy ratios 1.141679,1.168229,1.192572,1.204606,1.214833. Analytic proof of limiting ratios1 and9/7 in R4-04, not numerical extrapolation. Exact small reference profiles agree across methods; full raw numerical receipts stored separately.

Disclosed: R4-01–04 and R4-06 within their stated domains; R4-05/07/08 derived from cited Prop 1.14, not independent. Refuted: a uniform fixed-step strict L1 contraction on all admissible top details; even universal one-step L2 nonexpansion. Observed: finite results above. Open: derive quantitative mixing specifically for actual f_m without importing Tao; or control the conditional offset law given total gap cost/selected affine multiplier; then pay multi-stage harmonic Hall/collar transport with actual source-specific costs. Next probe: extend R4-06 to jointly tagged blocks (conditioning on their gap totals) and test which pairwise interchange phases persist after selection; use hostile packet controls against an unjustified operator norm bound, and distinguish fixed-weight from unrestricted offset mixing. If a useful transport estimate is claimed, apply it to the actual successive native word laws and the DP/STB harmonic cut deficit, not just a uniform residue picture.

Full checkout, provenance/observer/ordinal/Lean suites not executed in this turn. Additive files on existing draft, no main edits, merge, release, tag, archive rewrite, or manual CI dispatch.
