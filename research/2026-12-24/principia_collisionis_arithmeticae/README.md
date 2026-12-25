# PRINCIPIA COLLISIONIS ARITHMETICAE
## The native 2-adic Newton fold, stationary phase and selected collision sieve

**Parent:** IU draft #1030, pinned head `667bf4e9e0a641dfc585228dbd0c830daed3d0ea`, tree `885d76d67cf04cbb21acac2cdfc68c20a41898f3`. **Pi normality remains OPEN.** Two distinct results: genuine high-conductor **exact-address** anti-clustering on the actual selected reference, and square-root **complete-conductor** cancellation for its native 2-adic analytic function. Neither is by itself a bound on selected ordinary-circle near-collisions.

**Scope:** b=16, canonical Duck/IR r and A=pi/b, VA upper boundaries and critical source-cut staircase, VS signed row CRT history, IU Green/collision equivalence. Fixed k>=1, m=b^k-1, chronological start s>=0 and finite N, native pair q_ij=m(b^(s+j)-b^(s+i)), p_ij=q_ij B_(D_j). This packet develops an analytic 2-adic extension of exact rational source coefficients and classical stationary-phase/Abel/van der Corput instruments; no new general classical exponential-sum theorem claimed. No physical mass, vacuum or EHHS identification. The analytic interpolation of coefficients at negative 2-adic labels is a computational completion of the modular history, not a new real BBP source.

## CA-01 — Native 2-adic Newton fold

Write r(z)=(120z²-89z+16)/[(2z-1)(4z-1)(8z-7)(8z-3)], g(z)=(r(z+1)-r(z+2))/15. These are integral-valued 2-adic analytic functions on Z2, since each denominator is an odd constant plus coefficients divisible by 2. More strongly they are in Z2<z>, the restricted power series ring: coefficients tend to zero 2-adically. The inverse of each denominator is the convergent geometric series in the even nonconstant polynomial; translation by an integer preserves the ring. Define

    U(z) = -sum_(l>=0) 16^l g(z-1-l).

This converges in the restricted series norm. It inherits U(z+1)=16 U(z)-g(z). VA's finite rational lift V_J=16^J B_J satisfies V_(J+1)=16 V_J-g(J), and for integer J>=d,

    V_J ≡ U(J) mod 16^d.

Indeed iterate d steps; the raw difference from the first d terms is 16^d V_(J-d) (retained in VS's history), which is zero **only at this modulus**. Terms l>=d of U vanish at that precision; their negative arguments do not add actual source information. Thus U interpolates precisely the native binary address function, not a chosen surrogate.

**Coefficient computation (not a pointwise fitted polynomial):** in (Z/16Z)[z], numerical sign convention as in canonical Duck,

    numerator(r)=8 z²+7z,
    denominator(r)=8z²+2z+5,
    inverse denominator=8z³+12z²+14z+13,
    r=8z⁴+4z³+10z²+11z,
    g=12z²+8z+13,
    U=-g(z-1)=4z²+15.

All congruences are coefficientwise. Inverse polynomial is obtained by the nilpotent geometric expansion, and multiplying it by the denominator gives 1 mod16. The same expansion mod32 gives U=16z⁴+4z²+16z+15, hence U'/8=z+2 mod4. Because formal differentiation preserves restricted series, F(z)=U'(z)/8 lies in Z2<z> and F(z)=z+2 G(z) for G in Z2<z>. Every such G is 1-Lipschitz: x^a-y^a is divisible by x-y and the convergent sum preserves divisibility. Consequently

    v2(F(x)-F(y))=v2(x-y),     x≠y in Z2.

F is bijective: for any target, there is one solution modulo 2, and each lift to the next bit chooses exactly one of two preimages by isometry. Completeness yields a unique root alpha of F, alpha even, alpha≡2 mod4. No numerical estimation of a real-valued root is involved.

Expanding U at alpha, U'(alpha)=0, the quadratic Taylor coefficient is 4 mod16 and every higher Taylor coefficient is 0 mod16. Translation preserves the coefficientwise congruence. Therefore for any nonzero eta in Z2,

    U(alpha+eta)-U(alpha)=4 eta² * (2-adic unit),
    v2(U(x)-U(alpha))=2+2v2(x-alpha),
    v2(U'(x))=3+v2(x-alpha) for x≠alpha.

This is genuinely a **single 2-adic quadratic fold of the native Gamma history**, not an assumed random digit function. All Taylor coefficients of order >=2 at any x are divisible by 4. For x,y in the same local ball v2(x-alpha)=r, v2(y-x)>=r+2, the linear term has valuation 3+r+v2(y-x), and all higher terms have valuation >=2+2v2(y-x)>3+r+v2(y-x). Thus

    v2(U(y)-U(x))=3+r+v2(y-x).

The analytic construction uses odd-denominator aggregate r; one must NOT reduce original individual even-denominator pole lanes in Z2 independently. The signed lanes are retained separately in the exact rational history.

## CA-02 — Explicit fibers and complete-conductor interval discrepancy

Let n>=1 and q=2^n. For a target y mod q, put u_c=U(alpha) mod q. If y=u_c, the fiber is precisely x=alpha mod 2^max(0,ceil((n-2)/2)). Otherwise v2(y-u_c)=2+2r must be an even integer >=2; if not, the fiber is empty. When admissible, all possible x lie on the single annulus v2(x-alpha)=r, consisting of two balls

    x=alpha+2^r or alpha+3*2^r mod 2^(r+2).

On each ball the scaled local isometry is onto one image ball modulo 2^(2r+5), by lifting one bit at a time. At precision n the target has at most one residue class on each such source ball, of modulus 2^max(r+2,n-r-3). This gives explicit fibers by bit lifting, without scanning q addresses. The critical and noncritical cases imply

    sup_y # {x mod q: U(x)=y mod q} <= 2^(1+ceil(n/2)).

For the noncritical case see count <=2 min(2^(n-r-2),2^(r+3)); maximize across r. The critical fiber count is 2^(n-max(0,ceil((n-2)/2))). The claim includes all small n.

Stronger: a complete uniform residue ensemble x mod 2^n has **ordinary-angle** discrepancy bounded by O(2^(-n/2)) even though native final hex digits are restricted. For r with 2r+5<=n, each source ball's image occupies a complete coset of 2^(2r+5) modulo 2^n with equal multiplicity. Its normalized representatives on the real circle are equally spaced, so the mass discrepancy on any half-open circular arc is <=2^(2r+5-n). The two balls together have weight 2^(-r-1). For R=floor((n-5)/2)>=0, sum over r=0..R and keep critical tail weight 2^(-R-1):

    D_n <= min(1,2^(R+5-n)+2^(-R-1)) <= min(1,8*2^(-floor(n/2))).

For n<5 take D_n<=1. Multiplication by any odd m (including -m) permutes the image coset and preserves the bound. An arbitrary constant odd rotation on each individual source ball also preserves that ball's discrepancy bound. This is AMONG COMPLETE RESIDUE SAMPLES, not the chronological triangle. It does not imply uniformity in the pro-2 topology, nor does it presume the actual odd rotation is constant on these balls.

## CA-03 — Native high-conductor exact anti-clustering (actual selected reference)

For genuine mature pair J=D_j<=s+j, d=J-s-i>0, the primitive dyadic CRT numerator is

    R_ij=-m U(J) mod 16^d, u_ij=R_ij/16^d.

It is odd and has exact order 16^d. In particular R_ij mod16 is 3 if J odd, 15 if J even, so the inverse orientation -u has last digit 13 or 1, disjoint.

Fix a depth d and let n=4d. All its actual J labels lie in an ordinary interval of length L<=N (staircase increments 0 or 1). From CA-02, if

    2^floor((n-2)/2) > L,

every fiber residue class has period >L: the critical modulus has exponent ceil((n-2)/2), each other modulus exponent max(r+2,n-r-3)>=ceil((n-1)/2). Since multiplication by -m is invertible, **at most two distinct native source-cut labels** in the entire interval have any given binary numerator.

There can be repeated cut visits. VA's positive split r_(J+1)=sum_(c,w=(3,6),(4,4),(5,5)) w/[a(a+c)], a=8J+1, implies r_(J+2)/r_(J+1)>=(a/(a+8))². Thus delta_J/delta_(J+1)<=16(1+8/a)²<16³, and for J>=1 <16². The increasing endpoint degree q_j multiplies by 16 each row, and the cut condition q_j delta_J>=1>q_j delta_(J+1) is a half-open interval of multiplicative width <16³. At most three j share a J (at most two for J>=1). At fixed d,J the column i=J-s-d is unique. It follows:

    each deep normalized dyadic atom has multiplicity <=6
    among ALL actual ordered signed pair phases at those depths.

Different d have different exact dyadic order; opposing signs cannot coincide by the last-digit restriction. The full CRT phase equality implies equality of the dyadic component, so each full exact atom has multiplicity <=6 as well. This conclusion allows arbitrary odd phase but is applied to the actual native CRT history. No ensemble is substituted for the source. It is an exact-atom anti-clustering theorem, not ordinary interval packing.

For fixed k,s, SC/VA D_j=s+j+log_b m-2 log_b j+O(1), hence maturity holds except for finitely many rows, and at most O(log N) columns per row fail the deep condition using L<=N. The deep ordered pair measure nu_N (unnormalized probability mass weights N^-2 for each ordered pair, excluding diagonal) has mass 1-O(log N/N), and

    sup_x nu_N({x})<=6/N²,
    sum_x nu_N({x})²<=6/N².

The full pair-measure complement includes the self diagonal, bounded shallow/maturity sectors, and all repeat visits, not lost measurement information. The bound concerns rational **upper-reference** coordinates p_ij, not exact equality of the unknown A phases. Near-collisions at fixed angular resolution may remain despite vanishing individual atoms: distinct points can cluster at the same limit. An exact high-conductor address can be almost invisible to the coarse Green readout. This is the specifically identified remaining resolution gap.

## CA-04 — Euler stationary phase with arbitrary linear twists

The unique analytic derivative coordinate proves a nontrivial complete exponential-sum bound. Let e(x)=exp(2pi i x), h odd, a any integer, q=2^n. Set

    S_n(h,a)=sum_(J mod q) e((h U(J)+aJ)/q).

For n>=7 choose t=ceil((n-2)/2). Write J=x+2^t y with 0<=x<2^t, 0<=y<2^(n-t). Taylor coefficients of U of order >=2 are divisible by 4, so 2+2t>=n implies exact modular linearization U(J)=U(x)+2^t y U'(x) mod q. The inner geometric sum over y vanishes unless h U'(x)+a=0 mod 2^(n-t). Hence a must be divisible by 8, and if so the condition reduces to

    F(x)= -a/(8h) mod 2^(n-t-3).

F is a bijective isometry. Exactly 2^(t-(n-t-3)) residues x survive if 8|a, none otherwise; t>=n-t-3. The total absolute sum satisfies

    |S_n(h,a)| <= C_n=min(2^n, 8*2^t) <= 8*sqrt(2^n).

For n<7 use C_n=q. The bound holds with arbitrary linear twists, not just the zero twist. Probe checks the full cyclotomic polynomial of S_n versus its stationary blocks in Q[X]/(X^(q/2)+1), no floating FFT. There is no assumption of statistical independence. This is classical stationary phase applied to the new exact native F.

**Incomplete interval (completion).** For L consecutive J, strip floor(L/q) full periods, complete the remainder via finite Fourier transform of its indicator. The sum of absolute Fourier coefficients divided by q is bounded by 1+H_(q/2)<=n+2: geometric sum and |sin(pi a/q)|>=2 min(a,q-a)/q. Uniformly over all prefixes of length <=L, odd h,

    |sum e(h U(J)/q)| <= B_n(L)=min(L,C_n(floor(L/q)+n+2)).

For even h strip v2(h) bits of conductor, and for trivial modulus n=0 use L. Multiplication by -m preserves oddness. This is a square-root bound that can be useful on **incomplete** chronological strands when L is large compared with sqrt(q)log(q); it is not an assertion about q exponentially beyond L.

## CA-05 — Actual odd Gamma history and a finite knockout inequality

At fixed depth d, choose the first actual visit j=j(J) at each mature source cut (i=J-s-d), retaining all duplicate row visits separately as exact complements. Consecutive cut J->J+1 as represented can advance t=j'-j>=1 ticks. With T_j=m b^(s+j)B_J, V_(J+1)=bV_J-g_J, a direct substitution gives

    p' = b p + Delta,
    Delta=(b^t-b)T_j
          -m(b^(s+j'-J-1)-b^-d)g_J.

Both terms retained; the first is the plateau endpoint contribution. The second is the same authentic four-pole Gamma force as VS/IU. Splitting Delta into dyadic and odd components by signed CRT gives exact u'=b u+Delta_2, o'=b o+Delta_odd mod1. The rational receipt keeps all signed windings, component phases and pole lanes. Odd phase variation is not zero just because g shrinks in real norm.

For a contiguous first-visit run of length L write e(hp_J)=e(-hm U(J)/2^(4d)) w_J, w_J=e(h o_J). Define

    n_h=max(0,4d-v2(h)),
    TV_h=sum_J min(2,8 |h| ||o_(J+1)-o_J||_T).
    |sum_run e(hp_J)| <= min(L, B_(n_h)(L)(1+TV_h)).

This follows from Abel summation with all prefix sums bounded by CA-04 and |e(hx)-e(hy)|<=min(2, 2pi|h| ||x-y||)<=min(2,8|h| ||x-y||). The rational bound equals a real finite instrument, not an invented estimate of the odd phase. Use L for trivial conductor. In each harmonic total C_h(N), sum these bounds over runs and add one unit per duplicate pair or nonmature/zero-depth complement. Then C_h≥|sum_(i<j)e(hp_ij)| and C_h<=N(N-1)/2. No pair omitted.

IU's tent tau_b has Fourier coefficients b^-1 sinc²(pi h/b) (direct convolution of uniform boxes). Thus, writing Xi_b^0=bP_b^0(0)-1 and retaining the source-selected error e_src= b eps_b from IU,

    0 <= Xi_b <= e_src + (b-1)/N
         + (4/N²)sum_(h=1)^H w_h C_h(N) + 2b²/(9H),
    w_h = 0 if b|h, else min(1,b²/(9h²)).

Here pi>3 is sufficient for the rational coefficient/tail cap; sum_(h>H) h^-2<=1/H. The estimate bounds |Xi_b^0| with the same RHS absent e_src, and Xi_b itself by its elementary ceiling b-1 if smaller. Every term is explicit and verifiable on the authentic reference, with common source completion error and signed lane refinement. This is a rigorous **finite knockout inequality**: if the normalized harmonic budgets tend to zero for each fixed harmonic in the nonzero tent rail, then take H->infinity to prove pi normality by IU.

**Verdict of the crucible:** this particular budget cannot close the proof. Even with zero odd variation, for the dominant depths d proportional to N, modulus 16^d is exponentially larger than the number of sampled J<=N, and the complete square-root bound is larger than the trivial L. It only pays short-conductor strands (roughly d<2 log_b N, further limited by variation); these are O(N log N) pairs out of O(N²). It is not legitimate to use complete residue discrepancy across the unsampled high-conductor region. The receipt reports the finite caps even when vacuous. No implication from exact-address sparsity to a uniform real-angle law.

## CA-06 — Signed van der Corput on the unresolved high rail

A second instrument avoids assuming long conductor windows. In each actual run D, define z_(D,J)=e(hp_(D,J)) and extend by zero outside its own first-visit interval. Let P be the total number of representatives, C the number of nonempty runs and R>=1. Define

    Z=sum_(D,J) z_(D,J),
    Q_r= sum_D sum_(J,J+r in D) e(h(p_(J+r)-p_J)).

Averaging R translates of all zero-padded runs and Cauchy–Schwarz over their enlarged supports of size P+(R-1)C gives the signed van der Corput inequality

    |Z|² <= (P+(R-1)C)/R
             * [P+2 sum_(r=1)^(R-1)(1-r/R) Re Q_r].

The proof expands the square of the R-term translated sum, counting R-r overlaps at lag r. No absolute values on individual run contributions inside Q_r, so their signed cancellations are retained. Complement pairs from CA-05 have a separate unit bound in the full harmonic sum. Each lag phase has the EXACT Newton block

    p_(J+r)-p_J=(b^r-1)p_J + sum_(l=0)^(r-1) b^(r-1-l) Delta_(J+l).

Each Delta carries its actual Gamma kick, plateau endpoint and CRT marks. This turns high-depth certification into fixed-lag signed correlations instead of huge complete periods. The probe reconstructs each block from native source increments and evaluates outward rational complex-exponential intervals using SC's Machin/Taylor oracle (direct sum and differenced upper bound). No floating fitted trend.

For fixed s,k, maturity is eventually permanent because s+j-D_j is nondecreasing. For each depth the additional condition J>=s+d is monotone. Hence at most one run per depth, C=O(N); one first representative per (d,J) loses only O(N log N) pairs (plateaus count O(log N) from SC/VA staircase, complement depths fixed/maturity). P/N²->1/2. If for fixed h,r>=1 the **signed** upper limit Re Q_r/N²<=0, then fixing R, N->infinity, followed by R->infinity, yields |Z|/N²->0; CA-05 with actual harmonic sums then proves pi normality. This is a sufficient discriminator, not a claim of cancellation or equivalence for Q_r. It includes high depths. It is not established by local source redshift: the term (b^r-1)p_J carries the old phase. On nonplateau steps at fixed r the Gamma kicks are O_r(1/j), so using only that magnitude would merely replace the problem with the high harmonic h(b^r-1), not prove it. The source-specific sign/coherence estimate on the block is the still unpaid debt.

## CA-07 — Adversarial alignment: exact anti-clustering is not near-anti-clustering

For every actual deep primitive dyadic u, take a common odd integer M_o>2^n for every sampled denominator and put

    o_mut=floor(M_o {-u})/M_o.

All mutant full phases u+o_mut retain the entire dyadic normalized residue, exact order, and dyadic atom multiplicity bound (their odd part has odd denominator). Yet ||u+o_mut||_T<1/M_o, so every tent weight exceeds 1-b/M_o. This wrong-source mutation can concentrate almost ALL exact-distinct high-conductor atoms in one coarse collision bin while matching the native dyadic address perfectly. It explicitly violates the real odd historical coupling (source coordinates not changed in any true witness). No conclusion of this countermodel is imputed to the canonical BBP source. This separates exact-alias contact from operational near-collision discrimination.

**Carry ledger:** exact rational p, odd/binary CRT and signs, source-cut history with complete prefix Gamma lanes and raw reconstruction remainder, duplicate and immature pairs, plateau increment, signed linear twists, 2-adic completion tail at stated finite modulus, actual weighted odd variation, finite stationary geometric cancellation and explicit unresolved high-depth error, signed van der Corput block and padding boundary, source unknown interval and signed lane refinement. Unknown-unknown is the admitted unresolved remainder, not proof that unspecified information is encoded. Physical EHHS, real-clock calibration and normality remain open.

**Next verdict-changing lamp:** develop a source-specific sign bound for the normalized fixed-lag Q_r or a nontrivial bound on the weighted high-depth harmonic budgets at J-length O(N), conductor 16^d with d comparable to N. It must use the true odd Gamma history, defeat the odd-alignment control and pay the finite blocks/unknown source completion. A more extensive finite chart will not by itself establish the required uniform asymptotic estimate. The most concrete success here is high-conductor exact-address rigidity plus exact Newton critical fold and stationary phase; the normality-equivalent tent overlap is still at coarse **ordinary-circle** resolution.

Reproduce stdout: `python research/2026-12-24/principia_collisionis_arithmeticae/probe.py`; archived receipt: `gzip -dc research/2026-12-24/principia_collisionis_arithmeticae/receipt.json.gz`. See CLAIMS and VALIDATION.
