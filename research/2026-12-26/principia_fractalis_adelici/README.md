# PRINCIPIA FRACTALIS ADELICI
## LIMINIS VACUI + RENORMALIZATIONIS VACUI + FRACTALIS ADELICI
### Exact vacuum floor, real affine flow, marked adelic lift and integer fold

2026-12-26. Research-only additive continuation of CCa #1093, exact parent c7137336d14a8ef9a7771c200b96dd7299d59a6a. Includes the two preceding unpublished chat derivations plus the new adelic loop and a finite fractal projection. Read-only OA and SA (SOURCE_BLOBS). No imported code modified. No proof of Collatz convergence, pi normality, selected independent primes or physical dynamics.

**Steelman.** The all-2 fixed word is a nonzero compensated signed history. Subtract that vacuum, retain affine marks and the real coordinate, realize the same rational arrows across every place, reconstruct the binary/ternary coordinates from the chronological word where possible, carry extra prime reports through the seam, and fold the marked object back to the integer. The fractal should not silently identify p-adic and real distances or create information from a scalar real projection. Pass: an exact marked round trip on actual integer trajectories with verified local precision, explicitly separated from the more ambitious arbitrary-real lift. Fail: nonunique lift, forgotten carry, artificial independent histories or a scalar real contraction presented as Collatz. The remaining lamp is a selected arithmetic descent/escape invariant.

## LV-01. Vacuum subtraction and exact signed floor [PROVED LOCAL]

For w=(a_1,...,a_n) of positive valuation letters use CCa n,A_j,P_j=2^A_j,C_w=sum 3^(n-1-j)P_j, F_w(x)=(3^n x+C_w)/2^A. The trivial word V_n=(2,...,2) has C*=4^n-3^n, P*=4^n, F_V(1)=1. Center the full affine arrow around 1, using ALL its marks:

    E_w=C_w+3^n-2^A,
    2^A(x_n-1)=3^n(x-1)+E_w,
    E_(w,a)=3 E_w+2^A(4-2^a),
    E_w=sum 3^(n-1-j)P_j(4-2^a_(j+1)).
    E_uv=3^|v| E_u+2^A_u E_v.

This equals the carry twisted derivation minus the multiplicative-character coboundary 2^A-3^n, not simply subtracting C* at arbitrary A. Depth 1 forcing +2, depth 2 force 0, deeper forcing negative. For x>1 and n>=1, E_w<=0 implies 2^A>=3^n+C_w>3^n and D_w=(2^A-3^n)(x-1)-E_w>0. Hence every positive odd x>1 in that word cylinder strictly descends. It is sufficient but not necessary for descent: x=7 reaches5 while E>0 at its first descent.

Let q_n=2^A_n/4^n, e_n=E_n/4^n, c=3/4 and L_n=q_n+e_n. Then e_(n+1)=c e_n+q_n-q_(n+1), L_(n+1)=c L_n+(1-c)q_n, L_0=q_0=1. The exact geometric Gamma filter is

    L_n=c^n+(1-c) sum_(j<n)c^(n-1-j)q_j,
    q_n x_n=L_n+c^n(x-1).

The initial reference cannot be deleted. q_n>=L_n is equivalent to E_n<=0. This real normalized causal kernel is q=3/4, not the BBP q=1/16 nor the CCa reciprocal carry q=1/3 or binary cylinder ensemble q=1/2. No probabilistic path law is used.

If a selected positive odd x>1 never crosses this floor, q_n<L_n and L_n decreases for n>=1, remains positive, and converges to L∞>=0. The difference L_n-L_(n+1)=(1-c)(L_n-q_n) tends to zero, so q_n→L∞. Since q_n is an integer power of2, if L∞>0 then q_n is eventually constant; all subsequent valuations are 2, so x_n-1 contracts by3/4. Nonnegative even integrality forces x_n=1 eventually, contradicting E_n>0. Thus perpetual floor avoidance requires L_n,q_n→0 and A_n-2n→-infinity. Existence of an eventual floor crossing for every positive odd x>1 is equivalent to Collatz termination: sufficient by strong induction, necessary because when x_n=1, E_n=-3^n(x-1)<0. Do not mistake the reformulation for proof.

## LV-02. Binary/ternary vacuum orientations and exact defect localization [PROVED LOCAL]

For V_r=(2)^r, E_(V_r w)=4^r E_w and E_(w V_r)=3^r E_w by the twisted composition. More generally

    E_(u V_r v)/4^r=3^|v|(3/4)^r E_u+2^A_u E_v.

So a positive prefix defect and negative suffix defect can be made overall negative by inserting enough vacuum letters. This is a word-level operation on DIFFERENT integer cylinders, not freely available at a fixed seed. Example u=(1,1,1), v=(3), E_u=38, E_v=-4: normalized defect 114(3/4)^r-32, first negative at r=5.

For nonvacuum w let r count leading twos and a be first different valuation. The first nonzero term in E_w has binary valuation 2r+min(a,2); all later terms have strictly greater valuation (factor P_j includes first nonvacuum exponent and each nonzero force is even). Hence v2(E_w)=2r+min(a,2). In particular E_w=0 iff w=V_n. Appending r twos increases v3 of a nonzero E by r. Along an actual seed x>1, first mismatch occurs after floor((v2(x-1)-1)/2) twos: each initial two reduces v2(x-1) by 2 via the centered vacuum contraction. First mismatch is 1 when remaining v2(x-1)=1, at least3 when it is 2. This is an exact arithmetic mark, not independent information in a smooth real derivative.

## RV-01. Real renormalization and affine Lie flow [PROVED LOCAL]

With y=x-1, delta=a-2, T_a(x)=2^(-delta)[1+(3/4)(x-1)]. The real branch is the time-one vacuum flow X=log(4/3)(1-x)d/dx followed by time-delta dilation Y=-(log2)x d/dx. The usual vector-field bracket [X,Y]=-log(4/3)log2 d/dx, exposing the affine translation generated by two centers. The branch family extends smoothly to real delta, but selected valuation letters are discrete.

Define r_w=(3/4)^n, q_w=2^A/4^n, e_w=E_w/4^n. Then

    F_w(1+y)-1=(r_w y+e_w)/q_w,
    (r,q,e)_(uv)=(r_v r_u,q_u q_v,r_v e_u+q_u e_v).

The renormalized history matrix is scalar division by4^n and fixed coordinate conjugation of CCa; invertible on marked words, with n,A retained. No selected dynamics is lost. On odd 2-adic z apart from -1/3 (and exclude any histories reaching it for forward iteration), a(z)=v2(3z+1) selects the branch. The skew product (z,y)→(T(z), (3y+4)/2^a-1) has real continuous affine fibers and locally constant branch selection in the binary place. Integer x initializes (x,x-1), recovering the real trajectory. This is a real *controlled* system, not a uniquely defined autonomous continuous R map. Exact nonzero consecutive positive real states in a compatible trajectory reveal a through 2^a=(3x_j+1)/x_(j+1). Finite noisy data require a certified separation of candidate powers of2.

## RV-02. Exact rational attracting cycles as hostile controls [PROVED LOCAL]

For nonempty w the composition has unique fixed point x*=C_w/(2^A-3^n), denominator nonzero and odd. C_w odd; thus x* is an odd 2-adic rational. The fixed equation gives 3^n x*+C_w=2^A x* ≡2^A mod2^(A+1). By OA-06's exact binary cylinder (valid for odd Z2 by the same inverse construction), the itinerary is w and repeats, with possible smaller fundamental period. The real multiplier is 3^n/2^A. Contracting words have x*>0; the shift relative to vacuum is x*-1=E_w/(2^A-3^n). Word (1,1,3): 19/5→31/5→49/5→19/5, exact binary valuations and real multiplier27/32. Hence real attraction and positivity without diagonal integer integrality do NOT establish Collatz. Real periodic point is not necessarily in Z. The prefix of any binary cylinder can be extended by a sufficiently large exponent to yield a contracting rational periodic word. Thus these positive rational periodic points are dense in odd Z2 (choose a positive integer in a binary open ball and enough of its actual prefix to lie in that ball). This does not imply positive integer periodic points.

## FA-01. Full adelic affine branch and exact Haar-volume exchange [PROVED LOCAL]

Use the rational adele ring A_Q=R x restricted product Q_p (all but finitely many components in Z_p). The affine arrow L_w(X)=(3^n/2^A)X+C_w/2^A is a continuous bijection with inverse affine arrow on the additive ring. Every rational diagonal is transported to the same rational diagonal, not to independently selected prime points. This is an arrow on the full additive adele ring, not the quotient by diagonal Q (that quotient erases every integer diagonal; retain representatives and word if folding back). The real coordinate is unchanged by the lifting procedure and then follows exactly the same real F_w; vacuum renormalization is an invertible marked coordinate change at each place.

The norms of the common multiplier are

    |lambda|_R=3^n/2^A, |lambda|_2=2^A, |lambda|_3=3^-n,
    |lambda|_p=1 (p>=5).

Their product is exactly 1, so on each declared branch product additive Haar measure is preserved, by translation invariance and multiplicative scaling of each local Haar. This is branchwise, not a statement of global invertibility or measure-preserving selected T after forgetting branch labels. The 2-adic source cylinders are disjoint but the image ternary classes can overlap for different words. E.g. single letters 1 and3 have same terminal class mod3; a branch label cannot be silently erased.

When exact x_R is a known rational, there is a canonical rational diagonal lift (same numerator/denominator at every place). For an arbitrary real scalar there is NO continuous lift R→A_Q extending all integer diagonals: its Q_p projection would be continuous from a connected space to a totally disconnected one, hence constant, contrary to 0 and1. Even selecting one set-theoretic lift needs a choice; the word does not reconstruct independent p>=5 origins. Integer reconstruction therefore requires exact rationality/diagonality or the finite marked fold below.

## FA-02. Binary future and ternary past reconstruct complementary places [PROVED LOCAL]

Given a finite real valuation itinerary w, its binary source follows the class x=(2^A-C)3^(-n) mod2^(A+1); its ternary terminal follows y=C 2^(-A) mod3^n for any Z3 initial coordinate. Thus A+1 binary source digits and n terminal ternary digits are forced by the SAME word without an initial ternary coordinate. Differences at 3 acquire n extra valuations; at 2 the forward word removes A binary valuations. All p>=5 have constant difference valuation under any w; a word cannot reconstruct their missing origin even after arbitrarily many steps. For example, start two arbitrary additive adele lifts of identical real and binary state with p>=5 coordinates differing by 1 at p; every later p-difference stays a unit. These are hostile lifts, not alternate integer diagonals.

The inverse binary branches I_a(z)=(2^a z-1)/3 on odd Z2 are similarities of ratio2^-a, and disjoint images (v2 of numerator of forward step determines a). Any infinite future w determines a unique source

    x_2=-sum_(j>=0)2^A_j/3^(j+1)

in odd Z2, via the nested cylinder contraction (discarded terminal contribution tends to zero in Z2). For a formal bilateral valuation word (...,a_-2,a_-1,a_0,...), the infinite past determines a unique bounded-integral ternary state at time0:

    x_3=sum_(j>=1) 3^(j-1)/2^(a_-j+...+a_-1).

This converges in Z3, unit at each time. Direct index shift gives x_3'=(3x_3+1)/2^a_0; the 2-adic code likewise shifts. Uniqueness among histories staying Z3 follows from contraction by3^n for a common past. Higher primes remain affine isometric fibers with their initial marks. Neither future nor past determines a general real anchor. Ternary past reconstruction does NOT invert the past labels: a unit y3 admits infinitely many predecessors I_a(y3) that remain units, since for the required parity of a, modulo9 exactly one of three exponent classes gives I_a=0 mod3 (the other two give units). Retain the chronological labels for the natural extension. A positive integer inverse-terminal branch need not have an infinite *integer* past; the bilateral construction is a formal local lift.

Ground control: all-one future determines x_2=-1, while the real same-word trajectory is (3/2)^n(x_R+1)-1, divergent for x_R>0. These cannot fold as a positive integer diagonal. Real word paths by themselves are not the integer dynamics.

## FA-03. Exact finite CRT fold, aperture conservation, and Gandalf admission [PROVED LOCAL]

Let b>=A+1, s>=0, e_p>=0 for finitely many p>=5, and M=2^b3^s product p^e_p. A compatible source report at all these powers is one residue r mod M by CRT. Every integer in that progression is legal for w provided its source binary class is correct. Under F_w the report transports to exactly one residue r' mod

    M'=2^(b-A)3^(s+n) product p^e_p=(3^n/2^A)M.

Proof: local maps on residues at 2 consume A bits; at3 create n digits with exact target constraint; at p>=5 are units. The inverse recovers the full input residue (explicit division/congruence code). Equivalently F_w(r+Mk)=F_w(r)+M'k for all k in Z; choose appropriate positive k for positive trajectories. This is full lattice bijection on a marked word, not merely congruence implication.

With closed observed real interval I, retain it and carry; its affine image I'=F_w(I) satisfies |I'|/M'=|I|/M, the finite product Haar volume of the report box. If |I|<M, at most one integer fits I and r; if it exists and is positive/legal, exact fold selects it. Then I',r' folds to the same computed integer output. Inverse fold recovers the source, no guessed winding. If no compatible integer exists, explicitly reject; if width>=M, cannot claim uniqueness from that width bound (there are aliases for width=M); exact real coordinate may of course give more information. Add a new prime or more depth only when aperture is insufficient, using authentic source cofinality from SA/TL when scheduling is requested; multiplying M by that factor multiplies M' by the same factor. Prime admission costs independent marks not generated by the word. There is NO automatic selected convergence, nor does the conserved aperture ratio grow on its own.

**Authentic Gandalf schedule.** CCa and TL give the actual BBP raw source R_N and denominator ladder D_N (the factor15 and all four signed lanes retained). Take b>=A+1, M_N=2^b D_N and admit the first native row with M_N>|I|. Cofinality of the authenticated odd denominator ladder supplies eventual admission for a fixed finite I. For each p^e|D_N report the marked integer x by CCa's exact paired phase (chi_(1/p^e)(iota(R_N+x))/chi_(1/p^e)(iota(R_N))) = exp(2pi i x/p^e). Thus prime reports on the authenticated source lift yield the input residue and transport to the target report with exact local marks. The probe x is known in these tests; no independent authentication or source-derived selection law is asserted. If interval width grows, no uniform bound on admission time is proved. A branch word alone does not produce these odd-origin reports.

Concrete w=(1,1,2), seed7 and target13. Use depths (b,s,e_5,e_7,e_23)=(5,2,1,1,1): M=231840, M'=391230, report residues 7 and13 respectively. Source 3-adic precision increases 2→5, binary precision decreases 5→1, and p>=5 precision unchanged. The actual local residues transport and invert exactly. Input [0,20] maps to [19/16,559/16] (for w, F=(27x+19)/16); each interval yields the unique marked integer, 7 and13.

## FA-04. A genuine binary fractal and a finite adelic projection [PROVED LOCAL]

Fix finite alphabet of valuations {1,...,K}, K>=2. Let F_K be odd 2-adic sources whose entire forward itinerary belongs to that alphabet. By FA-02 it is the image of the full symbolic shift under a continuous injective coding; inverse I_a branches are contracting, disjoint, and map it into itself, giving a compact self-similar set. Each word cylinder has binary diameter at most2^(-A-1), disjoint nesting, and exact Haar mass 2^-A on odd Z2. Its Hausdorff dimension d_K is the unique solution

    sum_(a=1)^K 2^(-a d_K)=1.

Proof upper bound: cover by all length n cylinders; for exponent t>d_K the sum of diameter^t is bounded by2^-t (sum 2^-at)^n→0. Lower bound: assign product probability with weights 2^-a d_K. For an intersecting binary ball of radius2^-k choose x in the set and its longest prefix whose cylinder precision A+1<=k. Its next precision increases by at most K, so A+1>k-K. The ball is inside that prefix cylinder, giving mass <=2^(-A d_K)<=2^((K+1)d_K)2^(-k d_K). Any countable sufficiently small ball cover must have sum of diameters^d_K bounded below by a fixed constant (ultrametric sets fit balls of same diameter). Thus dimension >=d_K. K=2 gives d_2=log_2((1+sqrt5)/2), K increases toward dimension1. This is a proved p-adic symbolic fractal, not a claim of a real homogeneous fractal or a Hausdorff dimension of the selected positive integer basin.

For the displayed FINITE adelic projection, use a source word cylinder x mod2^(A+1) and terminal y mod3^n. Reverse low digits into ordinary [0,1] coordinates: binary digits of (x-1)/2 at length A, ternary digits of y at length n, then take corresponding interval midpoints. These are exact rational chart coordinates, with each binary interval width2^-A and ternary interval width3^-n; the terminal class is unit so empty bottom third is forced. Color by sign E (below/equal/above virtual vacuum; not actual descent classification for positive E). Plot depths 3,5,7 with allowed a=1..4, 64+1024+16384 marked words. Binary source intervals nest on extension; ternary target classes have suffix, not prefix nesting. The two-dimensional picture is a finite word projection, not proof of an invariant planar fractal nor evidence of termination. Renderer uses floating point for display only, exact coordinates/signs calculated first. All marks remain in the generating words; projected points alone cannot reconstruct full history.

## Verdict / next discriminator

SURVIVES: canonical compensated vacuum, exact real affine flow, typed adelic transport, complementary forward/backward place reconstruction, branch Haar preservation, adaptive finite CRT fold, genuine self-similar binary coding. REFUTED: arbitrary real continuous lift extending integer diagonals, recovery of missing odd-prime origins from the word alone, real contraction implies integer convergence, and unmarked quotient can preserve integer diagonals. OPEN: characterize those local two-sided/finite branches that can be glued onto one globally positive integer trajectory, then prove eventual vacuum crossing or smaller marked ancestor. A specific next attack is to combine the exact source cylinder with the real vacuum inequality for every prefix and constrain the surviving diagonal positive integer representatives; no finite fractal rendering or local volume invariance eliminates all hypothetical exceptional trajectories.

## Follow-up: prime-resolved rational cycle aperture

[FA-05/06: exact earliest above-vacuum denominator obstructions at 23, 29, 31 and arbitrary prime-power cofinality](CYCLE_APERTURE.md). The rational fixed-point denominator is coprime to 6; an authentic paired Talisman port can witness failure of integrality at extra primes. Explicit 29-cycle cancels raw factor23. This strengthens the arithmetic-lift obstruction without solving selected integer descent.
