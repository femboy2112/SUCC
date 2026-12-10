# DODECA II — optimal pole shadows, binary discrimination and the selected macrolag gate

Research only, 2026-12-08. Exact parent DODECA #760 cbb6c0a0ebbb202fe696cd803e2ab5abe6215fc6, main ancestor a050f794e65363fd52d619068240e853390bd98a. Original BBP four-pole rational forcing and literal zero seed are unchanged. Neither TARGET PS, R0/R1, pi normality nor RH is proved. Read-only context: #390/#391 (time extrusion), #437 (signed Hankel determinant and source fingerprint), #434 (critical-log signed lag reduction), #738 (selected lag ladder), #758 (Bernoulli energy), #759 (projected 15U_n and ternary observer, denominator countermodels). The new contribution is optimal three-pole concealment with movable addresses, a binary separating probe, and an exact source-tail transport for polynomial-size macrolag windows. Classical Hankel, Gaussian quadrature, Fourier and Hilbert-space van der Corput principles are not claimed as new.

## DS-01. Sharp movable-pole concealment (DISCLOSED)

For a>0 set
    R(a)=4/a-2/(a+3)-1/(a+4)-1/(a+5),
    P(a)=a(a+3)(a+4)(a+5).
The source's signed moments M_k=sum w_i d_i^k at d=(0,3,4,5), w=(4,-2,-1,-1) begin
    (0,-15,-59,-243,-1043,-4635,-21179,-98883).
The coefficient of a^(-k-1) is (-1)^k M_k.

The exact positive Stieltjes register aR(a)=6/(a+3)+4/(a+4)+5/(a+5) has 3 positive atoms. Its two-node Gaussian comparison uses the monic polynomial
    x²-(327/41)x+622/41
orthogonal to 1,x for the discrete measure 6δ_3+4δ_4+5δ_5: verify using the moments (15,59,243,1043). Its roots d±=(327±sqrt(4921))/82 lie in (3,4),(4,5) by signs. Solving for the two quadrature weights by matching total 15 and first moment 59 gives positive weights, since 59/15 lies strictly between the roots. Polynomial division by the orthogonal polynomial proves exactness for degrees <=3. Dividing the rational Stieltjes comparison by a yields
    R_L(a)=(615a+2486)/[a(41a²+327a+622)].
It is a genuine balanced three-pole model at nonnegative offsets 0,d-,d+. Its Laplace density is positive (each positive Stieltjes atom at d>0 contributes a positive multiple of 1-exp(-dx)). Direct polynomial arithmetic gives
    E_L(a)=R(a)-R_L(a)=120/[P(a)(41a²+327a+622)].
It matches M_0..M_4, and differs at M_5. The first unequal Laurent term is (120/41)a^-6.

Allow an arbitrary three distinct simple poles with constant signed coefficients, with no nonnegative-offset restriction. Any match through M_5 must have three effective nodes, because det H_3=9944 for H_3=(M_(i+j))_(0<=i,j<3). Its monic node polynomial x³+c2 x²+c1 x+c0 satisfies M_(3+i)+c2 M_(2+i)+c1 M_(1+i)+c0 M_i=0 for i=0,1,2. Invertibility fixes it to
    p(x)=x³-(9996/1243)x²+(19181/1243)x+60/1243.
Signs at -1,0; 3,4; 4,5 locate its three simple roots in those disjoint intervals. In particular one negative offset is compulsory. Vandermonde then determines the weights uniquely. The corresponding rational function is
    R_H(a)=(18645a+76603)/(1243a³+9996a²+19181a-60).
Direct algebra gives
    E_H(a)=R_H(a)-R(a)=14400/[P(a)(1243a³+9996a²+19181a-60)].
Matching M_0..M_5 holds, first unequal term order a^-7. No three-atom model, even with complex distinct nodes or fewer effective nodes, can match M_0..M_6 because H_4=(M_(i+j))_(0<=i,j<4) has determinant -115200, previously recorded in #437; a three-atom Hankel has rank at most three. Thus the maximum number of initial moments matched is five for nonnegative real nodes and six for unrestricted nodes. These are sharp within the stated constant-residue, simple-pole model class, not for arbitrary nonlinear functions or models with more poles. The lower model attains the nonnegative optimum; the upper model uniquely attains the unrestricted optimum. Both are source mutants, not alternative proofs of pi.

For all native a>=1, E_L,E_H>0 and R_L<R<R_H. For E_H the denominator cubic has one offset in (-1,0), so its Laplace representation is legitimate on a>=1 even though the associated density can grow for large x. No assertion of positivity of a general arbitrary shadow is needed.

## DS-02. Extruded missing-channel ranks 6 and 7 (DISCLOSED)

Let Q_4(x)=4-2exp(-3x)-exp(-4x)-exp(-5x). Its Laplace transform is R and 0<Q_4(x)<=15x. Each positive residual E_L,E_H is a constant times a product of respectively six/seven simple reciprocal factors. Write k=6,7 and c_6=120/41, c_7=14400/1243. The inverse Laplace density V_k is c_k times the positive half-line convolution of the corresponding k exponentials, counting a zero offset as the constant 1. All offsets in the lower case are nonnegative; the upper case includes one offset in (-1,0). For x→0, integration over the simplex gives V_k(x)~c_k x^(k-1)/(k-1)!; globally V_k(x)<=c_k exp(x)x^(k-1)/(k-1)! in both cases. With the original per-word time-extruded sensor at A=8(n+m-j)-7, j>=0, use residual measures exp(-Ax)(1-exp(-8x))^j V_k(x) dx. For k=6 these are original minus lower; for k=7 upper minus original. These measures are positive and obey the same n/m diagonal conservation as ET-1. The exact residual masses are
    E_(k,j)(A)=sum_(l=0)^j (-1)^l binom(j,l) E_k(A+8l).
The original per-word mass C_(4,j)(A) replaces E_k by R in this formula. For fixed j, after scaling y=Ax, the normalized residual law tends to Gamma(j+k,1), while the original tends to Gamma(j+2,1). Proof: use 1-exp(-8x)<=8x, Q_4<=15x and the convolution bound; for A>=2 the scaled dominating density is a constant times exp(-y/2)y^(j+k-1), with the analogous original bound. Dominated convergence pays the normalization and gives
    E_(6,j)(A)/C_(4,j)(A) ~ [prod_(r=2)^5(j+r)]/(615 A^4),
    E_(7,j)(A)/C_(4,j)(A) ~ 4[prod_(r=2)^6(j+r)]/(3729 A^5).
In particular j=0 gives 8/(41 A^4) and 960/(1243 A^5), respectively. Sign is preserved in the chosen residual measure; subtracting separately normalized posteriors is not this operation. These extend the fixed-address rank-four result of DD-06 and quantify how model flexibility changes the accessible truth depth. None is a law for selected pi digits.

## DS-03. The binary place detects both deeper shadows at every clock (DISCLOSED)

At native a=8n-7, n>=1, v2(P(a))=3 (the even factors a+3 and a+5 have valuations 2 and 1). Since a≡1 mod 8,
    41a²+327a+622≡6 mod 8,
and 1243a³+9996a²+19181a-60≡8 mod 16 (check a≡1,9 mod 16). Thus
    v2(E_L(8n-7))=-1,   v2(E_H(8n-7))=0.
The original kick is 2-integral because its two even-address terms combine as -(3n-1)/[(2n-1)(4n-1)]. The exact lower shadow is not 2-integral. The upper shadow is 2-integral but has the opposite residue modulo 2 from the authentic kick.

For source histories with the same literal zero seed, put U_n=16U_(n-1)+R(8n-7), L_n=16L_(n-1)+R_L(8n-7), H_n'=16H'_(n-1)+R_H(8n-7). Induction via the ultrametric inequality gives v2(U_n-L_n)=-1 and v2(H_n'-U_n)=0 for every n>=1, since the old residual gains four binary valuations on each tick and the new residual has the stated fixed valuation. Therefore one local binary-integrality or parity probe distinguishes these shadows at every clock, despite arbitrarily small real innovation discrepancies at late n. In the unrestricted at-most-three-simple-pole comparison class, exact M_0..M_5 together with the authentic mod-2 kick at any one native clock rules out every such model: either the moment bank already separates it or DS-01 forces R_H and the parity probe separates it. This is a precise cross-place observation boundary; it does not imply that a finite prime observation forces a real angular occupation estimate. The same forcing with a different real seed can still lock the orbit.

## DS-04. Actual 3/4 phase seam, not just abstract cycle labels (DISCLOSED)

Keep raw U_n and completed Z_n=U_n+T_n=16^n pi/16, where T_n=sum_(j>=1)16^-j R(8(n+j)-7). Write D_(n,s)=U_(n+s)-U_n and z_n={Z_n}. Direct recurrence gives
    D_(n,4)-16D_(n,3)=15U_n+r(n+4)
    D_(n,4)-16D_(n,3)-D_(n,1)=r(n+4)-r(n+1).
For completed phases, set y_n={15Z_n}; the two gap readings are (273 y_n,4369 y_n) mod 1 because 16³-1=15*273 and 16⁴-1=15*4369. The Bezout relation 4369-16*273=1 recovers y_n exactly. The two-dimensional joint lives on a one-dimensional closed subgroup, not an independent pair of Haar circles. This is an authentic frequency transport for the 3/4 seam. On the finite raw rational register, the corrected gap combination determines 15U_n mod 1; the missing fiber is contained in (1/15)Z/Z, and retaining the 3- and 5-primary components distinguishes its elements by CRT. This last statement is for rational raw observations, not for the irrational completed coordinate.

The source-tail transport is especially favorable for actual gaps: by the positive Laplace representation, R(a)<=15/a² and -R'(a)<=30/a³. For n>=1 and every integer s>=1,
    0<T_n-T_(n+s)<=min(1/(8n+1)²,16s/(8n+1)³).
Proof: sum the bound on R(a)-R(a+8s) by integrating -R', using sum_(j>=1)16^-j=1/15. Then
    D_(n,s)=(16^s-1)Z_n+T_n-T_(n+s).
Unlike approximating (16^s-1)Z_n by (16^s-1)U_n, this exact raw lag readout has no exponentially amplified tail error. This is the key distinction from the earlier critical-log transport in #434.

## DS-05. A necessary and sufficient polynomial-window Bernoulli lag gate (DISCLOSED reduction; selected bound OPEN)

Let b(x)=B_2({x})=1/6-{x}(1-{x}). It is real, periodic, 1-Lipschitz on the circle, range [-1/12,1/6], and Fourier expansion b(x)=sum_(h>=1)cos(2πhx)/(π²h²). Use the real Hilbert feature map phi(x) with pair of coordinates (cos(2πhx),sin(2πhx))/(πh) for h>=1. Its norm is 1/sqrt(6), its inner product is b(x-y). For B>=1 set C_B=||B^-1 sum_(B<=n<2B)phi(z_n)||². By Fourier uniqueness and the Weyl criterion, C_B→0 over all integer B iff base-16 normality; equivalently the original raw Bernoulli energy tends to zero (error <=2/(8B+1)²).

Fix any positive integer stride s (especially 3 or 4) and integer L>=1. Define the computable actual raw sliding-window energy
    Ahat_(B,s,L)=1/B sum_(n=B)^(2B-1) ||(1/L) sum_(i=0)^(L-1)phi({U_(n+si)})||².
Its completed analogue A uses z. Define
    M_B(h)=1/B sum_(n=B)^(2B-1) b(D_(n,h)),
    G_(B,s,L)=1/(6L)+(2/L²)sum_(d=1)^(L-1)(L-d) M_B(sd).
The last is a single signed real observable including the diagonal, using O(BL) raw rational pairs, no cosine evaluation, no phase reconstruction via enormous dilation, no far-pair maximization. Bound
    e=min((L-1)/(L(8B+1)²), 16s(L²-1)/(3L(8B+1)³)),
    f=s(L-1)(L-2)/(12BL).
For L=1 take f=0. Then |A-Ahat|<=e by DS-04 and the Lipschitz property, summing off-diagonal pairs at distance sd, using sum d(L-d)=L(L²-1)/6. Also |Ahat-G|<=f: for each d and 0<=i<L-d, shifting a shell of length B by si changes its b-average by at most si/(4B) (kernel range 1/4). Sum the costs, using sum_(k=1)^(L-1) k(k-1)/2=(L-1)L(L-2)/6.

Hilbert Jensen and endpoint replacement give the finite inequality
    sqrt(C_B) <= s(L-1)/(B sqrt(6)) + sqrt(G_(B,s,L)+e+f).
Indeed the difference between the full shell mean and the mean of its shifted windows is at most 1/L sum_i 2si/(B sqrt(6)); the norm of the latter is at most sqrt(A). G+e+f>=0 by A>=0. The same proof gives the sharper certificate with Ahat+e replacing G+e+f. The raw empirical energy itself obeys the same inequality using Ahat and e=0.

**All-shell equivalence.** For ANY fixed s and ANY chosen integer L_B→∞ with L_B=o(B), including floor(sqrt(B)), the actual pi orbit is normal iff
    limsup_(B→∞) (2/L_B²) sum_(d=1)^(L_B-1)(L_B-d) M_B(sd) <= 0.
Sufficiency follows immediately from the finite inequality. For necessity, normality gives shell equidistribution of z and for every fixed K the completed K-window energy tends to 1/(6K): each off-diagonal gap is a nonzero integer multiple (16^(sj)-16^(si))z and b has Haar integral zero. Decompose a window of length L_B into floor(L_B/K) consecutive K-windows plus a remainder of length <K. Convexity of squared Hilbert norm bounds its energy by the convex combination of the subwindow energies and the remainder's maximum 1/6. Shifting the shell by up to sL_B changes any fixed K-window energy average by <=sL_B/(6B), since its values lie in [0,1/6]. Hence limsup A<=1/(6K) for every fixed K. Let K→∞, and apply e,f→0. This proves necessity even for the specified growing windows, not merely an iterated-limits criterion. The nonnegative window energy is an all-frequency van der Corput instrument, not a source-specific bound of that energy.

There is a simpler quantitative projected-frequency route: put m_s=16^s-1 and ν_B=(x↦m_s x)_*μ_B for completed μ_B. For h>=1, average e(h16^(si)x) over i=0..L-1 and use Cauchy-Schwarz and shell endpoints. The resulting squared average has differences at frequencies divisible by m_s. Therefore
    |W_B(h)| <= s(L-1)/B + sqrt(1/L + (2/L²)sum_(0<=i<j<L) Re νhat_B(h(16^(sj)-16^(si))/m_s)).
The expression under the root is nonnegative. Since |νhat_B(k)|<=π|k|sqrt(C(ν_B)), this is bounded by replacing the sum with πh(16^(s(L-1))-1)sqrt(C(ν_B))/m_s. The actual raw lag-D_(n,s) empirical energy estimates C(ν_B) within 2 min(1/(8B+1)²,16s/(8B+1)³). Thus even one projected lag-gap distribution approaching Haar suffices, with an explicit finite bound. The polynomial-window gate above avoids exponentially amplified tail errors and supplies a fixed choice of L_B without having to estimate every separate harmonic. This is a quantitative refinement of the projected 15U_n criterion in #759, and an all-frequency growing-window counterpart to #434. No priority claim beyond this repository comparison.

## DS-06. Genuine finite discrimination and a sharper next obligation (OBSERVED / OPEN)

The exact same-forcing changed seed -pi/16 makes every completed phase zero and hence A=1/6 for every window. Its raw window energy is at least 1/6-1/(8B+1)². This survives arbitrarily large B; the new bound does not smuggle in a source-independent cancellation law. Separate triangle/quadrilateral label balance, denominator retention, and auxiliary independence remain insufficient (see #437 and #759). Arbitrarily close wrong sources or different seeds can still match any finite sample. A finite window result is not an all-shell theorem.

The next obligation is to prove limsup of the actual signed scalar in DS-05 <=0 for s=3 OR s=4, fixed L_B=floor(sqrt(B)), authentic zero seed, every sufficiently large integer B. One may instead prove the same criterion for a shorter growing L_B if that is analytically accessible. The upper bound must keep the actual reduced numerator at each signed chronological lag. Compare genuine cofactor and primary conditional energies with the locked seed, exact lower/upper three-pole mutants, and a denominator-matched locked mutant. The binary discriminator is positive source identification, not a transfer of real occupation. Try exact 3/4 frequency transport in DS-04 to relate signed lag banks under the shared prime-primary 3/5 lift; the outstanding selected numerator bound is not inferred from prime averages. Predeclare the all-shell error budget and separate auxiliary from selected terms. If the proof only yields uniformity averaged over prime characters, label as auxiliary and do not promote.

Validation: see probe.py and receipt.json. Native Python Fraction/integer arithmetic replayed 896 exact extruded mass comparisons (a=1..64,j=0..6,both comparisons), 2,048 binary residual checks (512 clocks, both source and historical residues), 128 tail checks, and exact signed lag calculations at B=79,149,293,587, s=1,3,4, L=floor(sqrt(B)). Shells chosen before this run, not independently blinded or remotely preregistered. For B=79, independent direct Fraction recurrence and pair sums checked common-denominator and sorting arithmetic. Separately executed symbolic SymPy moment determinants, polynomial roots and rational factorization during derivation. Exact inequalities use rational/integer arithmetic, displayed decimal values are rounded for reporting only. No full suite/provenance/Lean/hosted CI or independent referee claim. One additive commit to the existing draft, with skip-ci marker for supported push/pull_request triggers to avoid restarting the long suite; exact-head CI must still run before integration. No main, canonical, root test, formal or workflow edits.
