# PRINCIPIA RENORMALIZATIONIS FIBONACCIANAE
## Exact Fibonacci rank coordinates, critical observation floor, covariant carry, and the nonrational oily address

2026-12-26. **Research-only. Collatz remains OPEN.** Direct additive stack on GT #1118. Source-pinned native Oily-Macaroni PP, TS, LC, DB, computational Gamma GC, and Talisman. Read-only PCC #1110 predecessor through GT's pinned attribution; no sister merge. Fibonacci/Cassini, quadratic norms, Farey arithmetic and nilpotent shift factorizations are classical. This packet establishes their exact coupling to the declared carrier and a constructive nonrationality theorem for a particular coherent infinite itinerary, not universal stopping. "Oily point" here denotes an explicitly defined closed binary-cylinder address and critical observation floor, not an assumed solution of Collatz.

## FR-01. Fibonacci frames are integral, not floating spectral probabilities

Use Fibonacci numbers F_0=0,F_1=1,F_(k+1)=F_k+F_(k-1), k>=1, with phi=(1+sqrt5)/2, psi=1-phi=-1/phi. A rank record is (n,V), n accelerated odd turns and V binary valuation sum. Put b_k=(F_k,F_(k+1)), and

    D_k(n,V)=F_(k+1)n-F_k V.

Cassini: det[b_k,b_(k+1)]=(-1)^(k+1). Proof: the step maps (u,v)->(v,u+v) with determinant -1 and the first determinant is +1. Thus every integer rank pair has **unique integral signed coefficients** (u_k,v_k) in the two-frame basis; no rounding or quotient erases debt. If d is the determinant then

    u_k=(F_(k+2)n-F_(k+1)V)/d,
    v_k=(F_k V-F_(k+1)n)/d=-D_k/d.

For a fixed rank pair, D_(k+1)=D_k+D_(k-1). The exact identity

    D_k=F_k(phi*n-V)+psi^k*n

follows from F_(k+1)-phi F_k=psi^k. This explicitly records the alternating conjugate residual. The limit of D_k/F_k at fixed n,V does NOT authorize dropping the n-dependent residual when k and chronological length vary simultaneously. Consecutive Fibonacci frames are changes of integer coordinates, not independent copies of the same arithmetic history.

In Q(phi) the rank norm is

    N(V-n*phi)=(V-n*phi)(V-n*psi)=V²-Vn-n².

For integer n,V not both zero this norm is nonzero (phi irrational). For V>=n>0, the sign equals sign(V-phi*n) and the magnitude gives |V-phi*n|>=1/(V-n*psi). On Fibonacci budgets it is alternating ±1 by Cassini. This is a quadratic rank diagnostic, not an upper bound on cumulative debt and not an identification of Q(sqrt5) with the Gaussian/Eisenstein coefficient field. The executable uses rational pairs (a,b) for a+b*phi, exact multiplication using phi²=phi+1, and exact sign via comparison of (2a+b)² with 5b² when signs oppose. No floating sign decisions.

## FR-02. The exact critical observation floor, stable Fibonacci horizon

From GT-07, for an authentic accelerated word whose output odd states all stay >=m>=1,

    (x_n+1)/(x_0+1) <= A_m(n,V)
    A_m(n,V)=(3/2)^n ((m+1)/(2m+1))^(V-n).

Retain this as a conditional inequality; it integrates the shifted carry penalty, not just homogeneous H/P. For fixed m, rank budgets add under word composition, hence A_m(b_(k+1))=A_m(b_k)*A_m(b_(k-1)). Logarithms obey the additive Fibonacci recurrence. The complete carry does **not** obey this scalar recurrence.

For m>=2 the asymptotic uniform contraction boundary is

    lambda_m = 1 + log(3/2)/log((2m+1)/(m+1)),
    A_m(n,V)<1 iff V/n>lambda_m (n>0).

At m=1 the same formula has boundary 2, but our Farey implementation restricts m>=2 so its initial upper ratio 2 is strictly contracting. As m increases, lambda_m strictly decreases and tends to log_2(3).

**The exact oily floor is 13.** Use the consecutive bracketing ratios 55/34<phi<34/21, proved directly by quadratic sign or Cassini/Binet. At floor 12,

    A_12(21,34)=3168180591351240083536359/3125000000000000000000000 > 1,

so even 34/21 fails (and phi, smaller, fails). At floor 13,

    A_13(34,55)=558545864083284007/562220051373121536 < 1,

so even 55/34 contracts (and phi, larger, contracts). Monotonicity proves the minimum positive integer floor at which the asymptotic golden direction contracts is exactly 13. No decimal approximation establishes this result.

In fact all Fibonacci ratios b_k for k>=8 lie between 55/34 and 34/21, since the next ratio is the mediant of its two predecessors and the intervals are nested. Their least sufficient integer floor is therefore exactly 13 as well. The early budgets do NOT share a fixed horizon: k=1..8 give respectively no finite floor, 2, no finite floor, 6, 29, 11, 14, 13. For arbitrary positive n,V with V>=n, a finite floor exists iff 2^V>3^n, by monotonicity and the strict homogeneous limit A_m→3^n/2^V; the finite search doubles until a passing floor then binary searches (integer comparisons only). Larger k does not monotonically improve the early floors. The appearance of 13 as a prime split in the common cyclotomic geometry is consistent but not a derivation of this analytic floor: the exact inequality above is the reason.

## FR-03. Systematic sharpening of the rank gate, not a new proof of Collatz

Given a rational slope p/q>lambda_m with positive integer q and p>=q, put E=p*n-q*V and r=A_m(q,p)<1. The exact identity

    A_m(n,V)^q = r^n ((2m+1)/(m+1))^E

follows by substituting q*(V-n)=(p-q)n-E. Thus if a genuine hypothetical infinite itinerary remains above floor m and E is bounded above along *any unbounded subsequence of turn counts*, the endpoint height would tend to zero along that subsequence, impossible. An even weaker sufficient condition is limsup V/n>lambda_m (choose a strictly intermediate rational rank), not a uniform in-time debt bound. Entry below the floor must separately be certified terminating.

For m=13, the first simple lower golden convergent 55/34 is already passing:

    E_F=55n-34V,
    ((x_n+1)/(x_0+1))^34
      <= (7^21/(2^13*3^29))^n (27/14)^E_F.

The base equals the exact A_13(34,55)<1 above. All odd core x<13 (1,3,5,7,9,11) reach 1 by finite literal replay. Therefore this is a **strictly weaker conditional requirement** than GT's bounded 13n-8V above 11 (its slope is higher; the extra core is certified), not a proof that any genuine itinerary satisfies the new gate.

There is an exact Stern-Brocot algorithm for any finite denominator cap. Maintain lower non-contracting L=(q,p) and upper contracting U, beginning (1,1),(1,2) for m>=2. Test the mediant by integer/rational signs; replace the endpoint on its side and retain determinant 1. Stop when denominator sum exceeds cap. Every fraction strictly between unimodular neighbors has denominator at least the sum: express its primitive rank in the consecutive basis, coefficients positive integers. Thus there is no better contracting fraction of denominator<=cap than U. Independent exhaustive fractions at small caps check both endpoints. For m=13, cap 34 gives 55/34; cap 128 gives 186/115; cap 1024 gives 1137/703, bracketed below by 1454/899. The latter gives exact conditional debt 1137n-703V and base (3/2)^703*(14/27)^434<1. These fractions are not all Fibonacci convergents; golden renormalization initializes a more general arithmetic search. We have shrunk the conditional requirement toward lambda_13, not forced the true valuation average to cross it.

**Escape firewall.** For any nonperiodic rational odd accelerated orbit with finite valuations, its states lie in the fixed lattice d^-1 Z, d an odd positive initial denominator. Determinism implies all states are distinct; hence eventually |x_i| exceeds every finite bound. Sign may switch negative to positive at most once; positive remains positive. If eventually negative, |y|=(3|x|-1)/2^a<3|x|/2^a, so limsup V/n>log2(3) contradicts positive lattice spacing on an expanding prefix subsequence. If eventually positive, choose arbitrary sufficiently large integer floor m with lambda_m below the hypothetical limsup; after a finite prefix all states are above m, and deleting a fixed prefix does not change limsup. The exact GT bound contradicts eventual escape along that subsequence. Thus any nonperiodic rational trajectory must have limsup V/n<=log2(3). An eventually periodic itinerary has rational limiting average, so cannot have an irrational limiting frequency. In particular no rational with finite itinerary at all finite stages has golden limiting valuation density. This statement does not assert all positive integers must be periodic: low-density escapes remain live. For nontrivial integer cycles min>=13 after the finite core check, periodic average must be <=lambda_13 (otherwise repeat the contracting word indefinitely). The trivial root has density 2 and is not an above-13 survivor.

## FR-04. Authenticated Fibonacci words, exact noncommutative carry and virtual address

Define w_1=(1), w_2=(2), w_(k+1)=w_k followed by w_(k-1). These are positive valuation words; n_k=F_k and V_k=F_(k+1). Every finite word has an exact PP binary cylinder, canonical odd representative and exact terminal index, no random assumption. The prefix chain begins at w_2 (w_1 is not a prefix of w_2). From k>=2 each w_k is a prefix of w_(k+1). PP's native mark M=(V,n,C) obeys GT composition; thus

    P_(k+1)=P_k P_(k-1), H_(k+1)=H_k H_(k-1),
    C_(k+1)=H_(k-1) C_k+P_k C_(k-1).

The normalized shear lanes u_k=C_k/H_k, c_k=C_k/P_k obey

    u_(k+1)=u_k+(P_k/H_k)u_(k-1),
    c_(k+1)=(H_(k-1)/P_(k-1))c_k+c_(k-1).

This is the actual chronological order; reversing concatenation changes C in general. GT decoder recovers the full word from the triple. Every block keeps PP (U,W), payload and raw chronology; the exploratory canonical q=0 does not constrain arbitrary q>=0. The Gaussian/Eisenstein clocks g=(1+i)^V,e=(1-omega)^n both multiply, as do their norms, while the cross phase and diagonal alone do not recover C. The split-clock b and compact projective coordinate xi are exactly GT-01. Unwrapped phases 3V±2n obey the Fibonacci recurrence, but their reduction modulo24 is periodic (pair (F_k,F_(k+1)) mod24 returns to (0,1) first at 24, verified by every finite state of the recurrence). The wrap loses increasing ranks and carry; not a new period of the actual integer trajectory.

The nested exact source cylinders x≡2U_k+1 mod 2P_k determine a unique odd x_* in Z_2. Proof by compatible residue inverse limits; V_k→∞. Exact source congruence also gives x_*≡(P_k-C_k)/H_k mod 2P_k. Every finite prescribed valuation is exact (the legal cylinder excludes the higher valuation), so the infinite itinerary exists in Z_2. Equivalently

    x_* = -sum_{i>=0} P_i/3^(i+1)  in Q_2,

where i indexes actual turns and P_i=2^(cumulative a before turn i). This follows from x=-C/H+(P/H)y and P→0 2-adically; the series is NOT asserted convergent over R. No nonnegative integer is supplied as a witness for this infinite chain. The ordinary integer representatives for different finite words are different potential starting seeds, not a single observed integer trajectory.

## FR-05. Uniform Fibonacci carry compactness and a constructive rational obstruction

Here the *whole* carry matters. Every finite prefix of the infinite word decomposes into Fibonacci blocks with strictly decreasing indices: recursively either it is inside the first block, or take that block and descend into its second part. Base w1,w2 each length one. Thus each index occurs at most once. From Binet/Cassini the signed excess for a whole block w_k is V_k-phi*n_k=psi^k. For an arbitrary prefix of length i, write e_i=V_i-phi*i. Positive terms in its decomposition are from even k, negative from odd k. Sum the infinite geometric bounds:

    -1 < e_i < phi-1.

The empty prefix e_0=0 also satisfies this. In particular for any contiguous subword of length r>=1 from i to j,

    V_j-V_i = phi*r+e_j-e_i > phi*(r-1).

The same proof establishes frequency phi, without assuming the classical Sturmian coding. Since phi>8/5, letting r=5q+s, 1<=s<=5, gives

    V_j-V_i >= 8q + floor(8(s-1)/5)+1.

The exact prefix expansion of normalized carry is

    C_N/P_N = sum_{r=1}^N 3^(r-1) 2^(-(V_N-V_(N-r))).

Group the upper bound by 5q+s. The finite-sum correction is bounded above by the infinite geometric series with ratio 3^5/2^8=243/256. The five coefficients sum to 1/2+3/4+9/16+27/32+81/128=421/128. Therefore for every finite prefix (including arbitrary non-Fibonacci lengths)

    0 <= C_N/P_N < (421/128)/(1-243/256) = 842/13.
    H_N/P_N <= 2 (3/2^phi)^N <= 2.

The latter follows from e_N>-1 and phi>log2 3, the latter implied by 3^5<2^8 and phi>8/5. No carry approximation or probabilistic assumption. This bound is deliberately coarse; its utility is the uniformity across the entire infinite symbolic itinerary.

**Nonrationality of the 2-adic oily address.** Suppose x_*=p/d in Q∩Z_2 (p,d odd, d>0, since x_* odd). If all finite valuations agree, the rational numerator after each turn lies in d^-1 Z, because 3p+d divided by its exact binary valuation is an odd integer and no new denominator is introduced. The affine formula for every prefix, valid over Q, implies |x_N|<=2|p/d|+842/13. Thus all actual rational states lie in a finite lattice box and must repeat. A repetition under a deterministic map makes the itinerary eventually periodic. Any such valuation word has rational limiting average. But the prefix discrepancy proves the infinite Fibonacci itinerary has average phi irrational. Contradiction. This is an exact nonrationality theorem, not just failure to find a small integer input, and covers negative rationals too. It does NOT prove universal integer termination or preclude arbitrary virtual words. A general version: any infinite word with irrational limiting average alpha>log2(3) and uniformly bounded V_i-alpha*i has uniformly bounded affine shadow by the same suffix geometric sum, so its unique binary address is nonrational. FR-03 gives an even broader obstruction without bounded discrepancy.

**Constructive finite horizon for any rational seed.** Set K=2 floor(2|p|+842d/13)+1, a bound on the number of possible numerator lattice points. A matching prefix of length N>=K+5K² forces a repetition among first K+1 states, with period l<=K starting at some i<K. For a repeated block of l letters and valuation sum v (l<=v<=2l), the integer norm v²-vl-l² is nonzero, hence

    |v-phi*l| >= 1/(v-psi*l) >= 1/(phi²*l).

The full prefix discrepancy implies any segment has absolute excess <phi. For t repeats of that block, t*|v-phi*l|<phi, hence t<phi³*l<5l. A run of 5l copies (length 5l²) is impossible. Determinism would force that run within the remaining matching prefix, contradiction. This gives an explicit (coarse) integer horizon for any fixed odd rational p/d. There remain arbitrarily long finite legal Fibonacci prefixes by PP, realized by growing ordinary seeds. A universal finite prefix exclusion independent of seed is false. We therefore have a genuinely constructive restriction on **one** nonrational virtual itinerary, not all possible divergent schedules.

## FR-06. The two distinct real carry limits of one binary address

At block indices k set h_k=H_k/P_k. Both h_(k+1)=h_k h_(k-1) and c_(k+1)=h_(k-1)c_k+c_(k-1) hold exactly (FR-04). Since c_(k+2)-c_k=h_k c_(k+1)>0, each parity subsequence increases. By FR-05 it is uniformly bounded, so has a real limit. The h sequence decreases from k>=5 because h_4,h_5<1; for j>=k>=6, h_(j+1)/h_j=h_(j-1)<=h_(k-1)<1. Therefore each parity's remaining carry increment is bounded by

    0 < c_inf,parity-c_k <= (842/13) h_k/(1-h_(k-1)).

This uses all lag terms, not a fitted extrapolation. At k=14,15 the exact rational intervals satisfy

    79/5 < c_inf,even < 791/50    (15.80 < value < 15.82),
    321/20 < c_inf,odd < 803/50   (16.05 < value < 16.06).

Disjoint, verified by exact inequalities on GT's complete recursive mark. Since h_k→0, the formal real affine endpoints y_k=h_k*x+c_k for any fixed real x have these same two distinct block-index parity limits. The original *binary* address converges to one 2-adic irrational point, while the real formal block-view has at least these two different accumulation values. These are not consecutive actual integer orbit states, not claimed integer cycles and not identified with the 1-cycle. Nothing is being averaged away. The limits' arithmetic nature beyond these brackets is open.

## FR-07. Fibonacci chronological Gamma factorization and Talisman

Ordinary native chronological Gamma on a finite tape is G_s=(1-qS)^(-s) for nilpotent shift S. All scalar lanes n,V,C,c,u,rank debt, unwrapped phase and four coefficients of each Gaussian/Eisenstein clock or cross product remain raw. We apply the actual GC.apply(s,q,...) to every lane and invert. At the separate *renormalization-block index* (not the original chronological step), define

    G_s^F=(I-qS-q²S²)^(-s)
         =(I-q*phi*S)^(-s)(I-q*psi*S)^(-s).

Factorization follows from phi+psi=1, phi*psi=-1, commuting finite shift polynomials. This is a product of native Gamma factors extended into Q(phi), with exact rational output. For order s rational, coefficient at index r is

    q^r sum_{j=ceil(r/2)}^r binom(s+j-1,j) binom(j,r-j).

One implementation computes this via the nilpotent polynomial; the second uses native GC.coefficients for both factors and exact quadratic pair convolution; irrational lanes cancel identically. Integral order one reconstructs any discounted tape z_i=q^i L_i from impulse f_i=z_i-q z_(i-1)-q² z_(i-2) (negative indices zero). Inverse G_-s^F recovers every signal and forcing. For rank and unwrapped phase the post-seed forcing vanishes, but complete carry has nonzero forcing:

    f^C_(k+1) = q^k [(H_(k-1)-1)C_k+(P_k-1) C_(k-1)]
    f^c_(k+1) = q^k (H_(k-1)/P_(k-1)-1)c_k
    f^u_(k+1) = q^k (P_k/H_k-1)u_(k-1).

Here block index k starts at 1 so discounted signal at block k uses exponent k-1; these are derived directly from FR-04. Dropping either correction silently manufactures an impossible pure-Fibonacci carry tape. All individual GT native per-turn Gamma/quotient lanes remain available, as do the original raw matrix and source addresses. The block operator is an additional finite filter, not a replacement for physical elapsed time or proof of irreversible information loss.

For complete native signed reconstruction, use inherited actual source row with conductor divisible by 3^4. At block n<=4 use GT's exact word-specific native ports P,H (and bounded carry C) with the actual source pair. Larger blocks use explicit binary depth satisfying cofinal aperture bound for C, fixed ternary 81, and separate signed root defect C+H-P with its declared bound. This is a source-faithful comparator on known values, not a source-independent extraction oracle; no unrealized huge native 3^n source is generated. Canonical representatives and payload stay separate. Tests replay rational seeds of both signs on finite exact cylinders, actual integer histories via GT and Talisman, and independent quadratic Gamma kernel. Finite phase modulo24 or a fixed modulus alone fails to determine unwrapped chronology; endpoint compensation does not prove correct intermediate history.

## Remaining load-bearing question

We have a constructive nonrational obstruction for a highly structured infinite virtual itinerary, an exact critical floor, paired carry accumulation brackets, and a sharper general rational rank gate. A genuine nonperiodic integer counterexample would have to avoid the high-density Fibonacci cone (limsup V/n<=log2 3), not necessarily be inconsistent with the carrier. A possible next attack is showing every authentic integer itinerary avoiding the finite core has infinitely many prefixes above lambda_13, or quantitative grouped height contraction along some witnessed blocks. No present proof yields this. In particular all-a=1 finite legal prefixes with arbitrarily large length have large positive rank debt (e.g. 55n-34V=21n), and no contradiction to known arithmetic. Do not use Fibonacci substitution, finite phase periodicity, or bounded carry of a chosen virtual itinerary to impose a universal law on all integer trajectories.
