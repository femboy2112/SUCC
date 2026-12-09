# PT-05/06 — authentic two-sided prime folding and the signed admission aperture

## Scope and inherited source

Use RAIL/NEUTRAL, original R_n=R_n^+, alpha_n=R_n/b^n, b=16. The actual positive terminal forbidden seed root for a depth-one prime p dividing the reduced denominator of R_N is f_p=-[p alpha_N]_p, by OR-03 (#792), where brackets denote p-integral rational reduction to Z/p. This is the root entering the signed admission coefficient in parent #807 NO-08. #804 PO-02 derives the local positive pulse s_(m,r); read-only #808 NO-02 gives its complete-block sums alpha_K^eta, with eta=+ for p=1 mod4 and eta=- for p=3 mod4. We extend that exact folding to the bilateral native continuation and use both signs, then give an unconditional signed prime-band estimate. No distribution of the selected time-clock phases is assumed.

## PT-05. Common-terminal two-sided fold (paper proof)

For integers N,K>=1, define the full-block band of primes
    B(N,K)={ p: 8N/(8K+1)<p<=N/K, p>max(8K,7), p^2>8N }.
For each p in this band put eta=(-1)^((p-1)/2). All positive source addresses are <=8N and the negative addresses used between -N and 0 have absolute value <=8N-1. For any p in the band, exactly the multiples mp, 1<=m<=8K-1, need be inspected on each side; m=8K is inactive (residue zero mod8), m>=8K+1 is outside both cutoffs. The edge offset is a in {7,4,3,2} with signed coefficient c_a in {60,-30,-15,-15}, respectively. The depth-one condition p^2>8N ensures every contributing multiple is a p-unit times p, and p alpha_±N is p-integral. There is at most one active multiple per row because p>7.

In the positive rail, the active residue mr mod8 selects a by mp+a=8n, and the scaled charge contribution reduces to
    [c_a epsilon^m/(m 2^((m+a)/2))]_p,
    epsilon=(2/p).
This follows from b^n=2^((mp+a)/2)=epsilon^m 2^((m+a)/2) mod p by Euler's criterion. In the negative rail take -mp+a=8n, n<=0. The backward signed sum alpha_-N=-sum_(n=-N+1)^0 b^-n g(n) introduces the extra minus sign, cancelling the negative address -mp. Its contribution is
    [c_a epsilon^m 2^((m-a)/2)/m]_p.
Both exponents are integers at active residues; negative exponents are valid units modulo odd p. Direct residue bookkeeping gives the following coefficients for m=8j+u, with the positive column multiplied by b^-j/m and the negative column by b^j/m; blank means zero:

|u|positive eta=+|positive eta=-|negative eta=+|negative eta=-|
|--:|--:|--:|--:|--:|
|1|15/4|0|0|15/2|
|2|0|-15/4|-15|0|
|3|0|-15/8|-15|0|
|4|-15/8|-15/8|-30|-30|
|5|-15/16|0|0|-30|
|6|-15/16|0|0|-60|
|7|0|15/32|60|0|
|8|0|0|0|0|

The r=1,5 cases give the identical eta=+ table because the factor epsilon^m compensates for the residue swap in odd lanes; r=3,7 likewise give eta=-. Thus, collecting complete blocks,
    c_p^+(N):=[p alpha_N]_p=[alpha_K^eta]_p,
    c_p^-(N):=[p alpha_-N]_p=[alpha_-K^eta]_p.          (PT-FOLD)
The positive identity is the existing #808 folding at N=Kp extended over the full terminal band (no additional active pulse). The negative identity and matched bilateral terminal chart are the new part. The minus companion is a short-clock rational evaluation, not a second independent source tape or another observed physical history.

The exact dyadic conductor separation from PT-03 is
    v2(alpha_K^eta)=v2(K)-4K,
    v2(alpha_-K^eta)=v2(K)+4K.
The negative and positive folded source values therefore differ by 8K in valuation. This is in the common rational short-clock representation; the mod-p labels themselves do not have a 2-adic valuation invariant under a change of representative.

A direct mesoscopic survival consequence, no PF-05 saturation premise: let L_K=2 lcm(1,...,8K). Every denominator in the finite formulas for alpha_±K^eta divides b^K L_K (and for alpha_-K^eta actually L_K). All these rational values are nonzero (signs in PT-03); their absolute real values are O(b^K), since both source sequences are bounded. Chebyshev's classical psi bound log lcm(1,...,x)=O(x) yields a uniform exp(C_0 K) bound on the absolute reduced numerators and denominators for some constant C_0. Hence for a sufficiently small fixed c>0 and all 1<=K<=c log N, p in the band exceeds these nonzero numerators and all denominator prime factors for large N. More explicitly choose c so exp(C_0 K)<=N^(1/2), while p>=8N/(8c log N+1)>N^(1/2); also p^2>8N for large N. It follows both c_p^+(N), c_p^-(N) are nonzero, so the actual two terminal source states have exactly depth one at these primes. This establishes survival in these specified complete-block bands down to order N/log N. No statement about all intermediate bands, all primes of this size, or smaller prime powers. The finite replay keeps actual survival exceptions rather than asserting asymptotic height conditions at small N.

## PT-06. A source-specific signed prime-band aperture (paper proof)

Fix nonzero integer h and any integer k. Let 0<=j<=K and suppose
    d_2=4(K-j)-v2(K)-v2(h)>=3.                          (PT-APERTURE)
Write the rational common chart
    z_eta=b^j(h alpha_K^eta+k alpha_-K^eta)=a/d
in lowest terms with d>0. By PT-03 the forward term has valuation -d_2, while the backward term has nonnegative valuation (or is zero). Thus v2(d)=d_2 exactly and a is odd. This is where the actual negative-rail and short-clock source signs enter the phase-conductor calculation; no random prime charges have been introduced.

At any prime p in the band, p is coprime to d because p>8K and b is a p-unit. Rational reciprocity, retaining the signed real correction, gives
    e([z_eta]_p/p) = e(-a p^(-1)/d) e(z_eta/p),        (PT-RECIP)
where e(x)=exp(2pi i x), and the inverse in the first term is mod d. Indeed if r=[z_eta]_p then dr=a+m p, m=-a p^(-1) mod d. The first factor is constant on prime-residue classes. For any unit u mod d pair it with u+d/2. Since 8|d, these are both units, in the SAME mod-four class, and their inverses differ by d/2 mod d (multiply them to check). Since a is odd, the two first factors are exact opposites. Thus their sum over the complete unit classes with either fixed eta is ZERO. This is an exact finite character cancellation in the permitted common residue frame, not yet a prime number theorem.

Use the classical Siegel–Walfisz theorem: for any fixed A_0,T>0, uniformly for q<=(log X)^A_0 and gcd(u,q)=1,
    pi(x;q,u)=Li(x)/phi(q)+O_(A_0,T)(X log^(-T) X)
for x comparable to X. Reference: Kedlaya, Notes on analytic number theory, Error bounds for primes in arithmetic progressions, Theorem 10.11 / 11.5, https://kskedlaya.org/ant/chap-errorbounds2.html (uniform log-power range); standard statement also follows from the usual exponential sqrt(log X) form. This external prime-distribution theorem is unconditional; no nontrivial zero positions are used as source inputs.

Fix C>0 and take 1<=K<=C log log N, with N sufficiently large. For the fixed h,k and j<=K, log d=O(K) as in PT-05, so d is bounded by a fixed power of log N. Also |z_eta|<=O_(h,k)(b^(2K)), so e(z_eta/p)=1+O_(h,k)(K b^(2K)/N). The band endpoints X=N/K and X*8K/(8K+1) are comparable. By the prime theorem mod4 each fixed eta band has cardinality asymptotic to half the Li difference, of order N/(K^2 log N), uniformly here. Apply Siegel–Walfisz to the d-residue classes at both endpoints (and any intermediate upper endpoint). Pair cancellation removes the main terms EXACTLY. The total error before normalization is O(phi(d) X log^(-T) X). Divide by the eta band cardinality; since K and phi(d) are polylogarithmic, taking T large gives, for every fixed A>0,
    |mean_(p in B_eta(N,K)) e(b^j(h c_p^+(N)+k c_p^-(N))/p)|
       <<_(C,h,k,A) (log N)^(-A),                       (PT-SIGNED)
uniformly over j,K satisfying PT-APERTURE. The rational correction is absorbed because polylog(N)/N is smaller than every negative log power. The same estimate holds for weighted means with positive weights 1/(p-1): summation by parts with the uniform prefix error bounds the weighted sum of the first factors by O(max weight times the unweighted absolute prefix bound); divide by total weight, which is comparable to (max weight) times the count. The rational correction bound remains uniform. The proof uses a growing modulus only in the permitted Siegel–Walfisz range. It is not inferred from the finite prime-band diagnostic (which may be sparse and have large observed means).

Corollary: for K->infinity with K<=C loglog N and j=0, all fixed mixed Fourier coefficients with h!=0 vanish, even if the backward marginal does not converge. By compactness of the circle product, every limiting joint law of the actual forward/backward prime labels on either eta band has Haar forward marginal independent of its own backward marginal: Fourier uniqueness gives the product law, since its h=0 coefficients are the backward marginal and all h!=0 coefficients vanish. This is source-selected averaging over a defined prime band, NOT over arbitrary seed defects or over the chronological late shell.

Connection to the actual signed primordial vertex: for N=2B+1, these primes are born by B for sufficiently large B, and survive by PT-05; with retained bank 3,5 they are omitted depth-one charges. When K=1 they belong to the large-prime regime of OR-02 (up to its optional order cutoff); for larger K they can be a separately declared mesoscopic omitted bank, since p need not exceed B. Define
    M_(N,K)=sum_(p in B(N,K))1/(p-1) (comparable to Li-band-mass times K/N),
    V_(N,K,j)(h)=prod_(p in B(N,K)) [1+e(h b^j f_p/p)/(p-1)],
    f_p=-c_p^+(N).
Here M is of order 1/(K log N). These are exactly the local full-order admission coefficient factors NO-08 for this bank, with calibrated terminal roots and a common EARLY transport clock j. PT-SIGNED at k=0 with sign -h bounds their weighted first-order sum by O_A(M log^(-A) N). Because |e(...)/(p-1)|<=1/(p-1), the convergent logarithm series gives
    log V = sum_p e(h b^j f_p/p)/(p-1)
                  + O(sum_p(p-1)^(-2)).
The error is O(M/p_min). Consequently V-1=O_A(M log^(-A)N) for every fixed A in the stated aperture. This is a genuine signed improvement over the triangle bound O(M), without averaging or changing the source numerator. The logarithm here is the finite sum of convergent local series, not an ambiguous global branch. Higher-order local terms are paid by their absolute convergent tail, not omitted.

Essential hostile control: K=1, eta=+, alpha_1^+=47/16. At j=0 its primitive 16-conductor has the exact paired class cancellation; at j=1, b alpha_1^+=47 is an integer and the first factor in PT-RECIP is 1, so e(b f_p/p)=e(-47/p)->1. In this spent-aperture plus class, the weighted signed mean tends to one, and (V-1)/M tends to one on that class by the same logarithm expansion. Thus the short-clock cancellation cannot be extrapolated past the available dyadic conductor. The previous late-clock full-order vertex has j=n in [B+1,2B], far beyond the proved range j<=K=O(loglog N). A shift of the observer coordinate does not magically transport the actual late mode back into this aperture: its character frequency and the source/readout reference must be transported together. The full selected cancellation estimate remains OPEN. The next probe should seek a source-authenticated transport that replenishes primitive dyadic conductor in the selected late contraction, or bounds the signed coupling of these prime-band currents to the actual binary carries; simple reindexing or replacing the target by early-frame averages does not do so.
