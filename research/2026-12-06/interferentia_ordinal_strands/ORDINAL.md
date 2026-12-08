# OS-05–08 — residual information-rate, shared-strand synergy and the ordinal report

Parent #720's DC-06/07 proves a one-carrier conditional entropy criterion. #719 ENTROPY_BALANCE at 74241f4721a7928951326c48e7014590e27f0b75 already gives the signed difference of two mutual informations and its iterated normality criterion; credit that result. Here the new input is OS-02/03's joint real mixing for the three literal fixed-prime deep carriers and its survival after the causal peeling OS-04. There is one common complementary signal, with all other observed strands available as side information. The ordinal interpretation follows the typed successor/ideal-colimit/report distinction in docs/FOUNDATIONS.md section 5. No actual physical passage through a transfinite ordinal, computability obstruction, or theorem of carrier-level causal disconnection is asserted.

## OS-05. Three conditional information inequalities for ONE residual

Use the shell, m, q=b^m, Lambda of STRANDS.md. Either the original X_p,Y or the peeled X'_p,Y' obey the same proofs. Denote the chosen fractions X_i,Y and put A_i=floor(q X_i), S=floor(qY), C=floor(q V). All three A_i and S use the same uniform sample of actual indices. For any j=1,...,m let A_(i,j), S_j, C_j be the first j base-b digits of these bin labels (equivalently take bins at b^j). For fixed i retain Gamma_i=(Lambda,A_(-i,m)), i.e. the other two full moving-depth labels. OS-2 and the finite alphabet chain rule give
    j log b-o(1) <= H(A_(i,j)|Gamma_i) <= j log b
uniformly in j<=m, since the discarded suffix of A_i costs at most (m-j) log b. Conditioning on the other two strands is paid by the actual joint theorem, not assumed independent.

The complete return has the exact four-input bin relation
    C_j=[sum_i A_(i,j)+S_j+c_j]_(b^j), c_j in {0,1,2,3}.
Given Gamma_i and S_j, each A_(i,j) allows at most four C_j possibilities, and vice versa. Therefore the carry correction
    Delta_(i,j)=H(C_j|A_(i,j),S_j,Gamma_i)
                -H(A_(i,j)|C_j,S_j,Gamma_i)
has absolute value <=log 4. The chain rule gives the exact signed balance
    H(C_j)=H(A_(i,j)|Gamma_i)
            -I(A_(i,j);S_j|Gamma_i)
            +I(C_j;S_j,Gamma_i)+Delta_(i,j).              (OS-5)
This is the #719 signed balance extended to the actual common residual conditioned against the other two high-real strands. It counts information lost versus information retained by the output, not merely mutual information as a surrogate for destruction. Do not sum the three balances as if independent.

Write R_n=frac((16^d-1)16^n pi/16). Inherited SQ-08 gives circular distance |R_n-V_n|_circle=O_d(B^-3) on the shell. Since b^j<=q=O(B^(1/1024)), each raw bin permits at most three completed bins and conversely for large B; hence their entropy difference is at most log 3, regardless of seam occupancy. For D_(B,j)=j log b-H(floor(b^j R_n)) we obtain, uniformly for j<=m,
    D_(B,j)= I(A_(i,j);S_j|Gamma_i)-I(C_j;S_j,Gamma_i)
               +O(log 12)+o(1),
    D_(B,j) <= I(A_(i,j);S_j|Gamma_i)+log 12+o(1).        (OS-6)
The absolute bounded term is at most log 12 plus the small carrier deficit. There is no inference of independence from the three mixing coordinates alone.

## OS-06. The positive-rate obstruction occurs at every cofinal prefix

If pi is nonnormal, some fixed k and delta>0 have D_(B,k)>=delta along an unbounded sequence of integer shells, for the actual residue-zero stride-four return. To justify this reduction, if all fixed bin laws on those shells approach uniform, dyadic summation of shells yields uniform prefix frequencies on that progression. The completed return satisfies R_(n+4)=b R_n mod1. Equidistribution of R implies equidistribution of frac(16^n pi/16) along this progression: for any weak limit mu of the latter prefix empirical laws, b-invariance follows by endpoint shifts, and multiplication by the nonzero integer 16^d-1 sends mu to Haar. A Haar-null set has Haar-null image under this finite covering, so mu is absolutely continuous with respect to Haar. Its Fourier coefficients vanish at infinity by Riemann–Lebesgue, and b-invariance then forces every nonzero coefficient to vanish. The four residue progressions are transported by multiplication by 16, so normality in base16 follows. This also recovers the needed direction of the earlier SQ-07 rational-affine transfer.

On a bad-shell subsequence with fixed k, subadditivity and the exact chronological stride-four transport (AC-07) imply for every k<=j<=m
    D_(B,j) >= floor(j/k) (D_(B,k)-e_(B,k)),
where e_(B,k)=h_2(m/N)+(m/N)k log b tends to zero. Indeed every shifted k-word law differs in TV by at most m/N from the original law of the k prefix bins. Split the j-word into disjoint k-word blocks and pay that continuity error. The bound is uniform for growing j<=m, not an interchange of two uncontrolled limits.

For every cofinal sequence j=j(B)->infinity with j<=m, (OS-6) proves on this SAME bad-shell subsequence, for EACH i,
    liminf I(A_(i,j);S_j|Gamma_i)/j >= delta/k.          (OS-7)
The signed difference in OS-6 also has this lower bound. In particular at j=m,
    liminf I(A_i;S|Gamma_i)/log B >= delta/(1024 k log b)>0.
One sufficient route to pi normality is therefore sublinear conditional mutual information at this depth for ANY ONE strand, even after retaining the other two. The weaker sufficient signed difference bound o(m) also suffices. Neither bound is established for the actual residual. The moving-depth condition is not claimed necessary for normality; #719 gives the appropriate iterated criterion at fixed depths.

This is a joint synergy constraint on one signal: all three conditional information rates must be positive in case of nonnormality. It is NOT a sum of three independent entropy charges. Exact hostile control: for independent uniform A_i on Z/q, choose S=-(A_1+A_2+A_3) mod q. Then every individual A_i is independent of S without conditioning, but I(A_i;S|A_-i)=log q for all i; the joint I(A;S) is just log q, and the sum locks. A shared coded signal can do this. Conversely S=A_1, or S=-A_1 alone with two other independent strands, can give uniform output despite a highly informative residual. Thus a bound on one-strand *marginal* correlations or a summed lower bound on all three conditional information costs is invalid. This sharpens the inferential dichotomy: the needed test is a source-specific conditional signed interaction or actual residual reconstruction budget, not marginal decorrelation.

## OS-07. Recursive information grades and escaped information

For each B and i keep Gamma_i fixed as j increases. Write I_j=I(A_(i,j);S_j|Gamma_i), I_0=0; let a_j,s_j be the new b-ary symbols. Exact chain rule:
    I_j-I_(j-1)
       = I(a_j;S_(j-1)|A_(i,j-1),Gamma_i)
         +I(A_(i,j-1);s_j|S_(j-1),Gamma_i)
         +I(a_j;s_j|A_(i,j-1),S_(j-1),Gamma_i).
The first term is at most log b; the last two together are at most log b by the chain rule again. Thus 0<=I_j-I_(j-1)<=2 log b. This is a causal information ledger in the declared nested observation alphabets, not a physical energy or an assumption that the numerical sequence itself is random.

If the bad-shell obstruction (OS-7) holds, then for any fixed 0<c<delta/k eventually I_m>=c m. At least c m/(4 log b) of the refinement grades have increment >=c/2: otherwise the sum of increments bounded by c/2 on the other grades and by 2 log b on these grades is <c m. Moreover (OS-7) holds for every cofinal prefix, not just the final one. A nonnormality witness requires sustained information across growing report depths, not merely a finite extra carry or a terminal positive cost.

The interchange failure itself is real in general finite-array observations. For independent uniform m-bit A and a uniform independent first floor(m/2) bits of S, set the remaining S suffix equal to A's suffix. Then the first j bits obey
    I(A_j;S_j)=max(0,j-floor(m/2)) log 2.
For every fixed j this is eventually zero, yet I(A_m;S_m)/m tends to (log 2)/2. Such information escapes every fixed prefix while persisting in the diagonal moving report. This is a synthetic triangular array, not a BBP source or a nonnormality example. In the actual stationary completed orbit, nonnormality cannot be completely hidden from ALL fixed-depth reports: (OS-6) and chronological amplification force sufficiently large fixed j to witness a conditional loss as well. Do not elevate a noncommuting-limit example to an assertion that an exact analytic proof is impossible.

## OS-08. Operational finite-stage record bound

For one strand i, model an observer stage L as a retained record W_(B,L) and an attempted prediction of the full moving-depth residual bin S. The stage may use Gamma_i and W_(B,L), and may output a list of at most K_(B,L) possible bins; let eps_(B,L) be the actual uniform-sample failure probability that S is outside this list. This is a declared observation contract, not an assumption on available computation. Chain rule and the binary failure indicator give
    I(A_i;S|Gamma_i)
       <= H(W_(B,L)|Gamma_i)+H(S|W_(B,L),Gamma_i)
       <= H(W_(B,L)|Gamma_i)+h_2(eps)
             +(1-eps)log K_(B,L)+eps log q.             (OS-8)
The bound allows seam-safe lists rather than demanding an unjustified exact digit at a boundary. It is classical entropy/list prediction accounting; no complexity lower bound on every algorithm follows.

Suppose for EACH fixed finite L the extra record has entropy o(m) and log K=o(m), while the approximation satisfies
    lim_(L->infinity) limsup_(B->infinity) eps_(B,L)=0.
Then (OS-8) implies I(A_i;S|Gamma_i)=o(m) and hence normality. Conversely nonnormality with fixed delta,k yields on the same bad subsequence for every such fixed L
    liminf eps_(B,L) >= delta/(k log b)>0.
In particular no bounded-capacity finite-stage observer can achieve asymptotically vanishing prediction error for that residual on the bad subsequence. At each FIXED finite B an observer may keep refining until it resolves the entire finite sample, possibly by retaining the full chronological label. This does not give the uniform finite-stage condition above: a full-clock label costs order log B bits. The order of limits and the record budget are indispensable.

This is a precise conditional version of the author's ordinal boundary/oily-macaroni intuition: the ideal report over increasing clocks cannot be substituted for a family of actual bounded retained records without a uniform transport proof. Information beyond a declared projection is not thereby destroyed, nor is the observer physically or mathematically unable to use a different instrument. Proving that the actual BBP residual admits such a low-cost prediction family, or a signed estimate that bypasses it, remains OPEN.

Next probe: exploit OS-3 and the original four-lane/odd decimation identities to bound the real signed fresh-injection residual (OS-4) or its actual conditional record cost (OS-8), with genuine plateau/time cutoffs. Test cubic-fit claims with explicit residual seams; retain the outside-prime history. No source-selected Weyl bound, HARMONICA, R0, pi normality or RH proof is claimed.
