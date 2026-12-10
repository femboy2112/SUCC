# Rotor discrepancy as a matching of actual BBP clocks

There are two ways to compare the scalar order paths in [TS-06–07](../interferentia_ternary_shuffle/SCALAR_SHUFFLE.md). The signed Bernoulli quadratic form compares the empirical laws. A matching assigns a new clock to each observation and prices the angular displacement. The time displacement of such a matching has a sharp finite-versus-unbounded threshold.

On the original rational moment path put A_n={16X_n}, S_n={16X_n+10I_n}, X_n=15Y_n+I_n. Both letters in this note label *scalar outputs*. Use unit circumference, circle distance d, and clocks B≤n<2B. Write W_B(H) for the minimum of the mean d(S_n,A_p(n)) over permutations p of these B clocks satisfying |p(n)−n|≤H. Allowing fractional matchings gives the same answer by the finite assignment theorem: each doubly stochastic matrix is a convex combination of permutations, and an entry vanishing in it vanishes in every positively weighted summand. Write W_B(∞) for the unrestricted minimum.

## Exact transport prices for the inverse rotor

For two circle probabilities μ,ν, set σ=μ−ν, D(t)=σ([0,t]), w=W₁(μ,ν) using circle distance and J=Σ_(h≠0)|σ̂(h)|²/(2π²h²). All integrals of D below use uniform arclength. Then

    J=2 Var(D),      w=min_c ∫|D(t)−c| dt,      2w² ≤ J ≤ 2w(1−w).

The first equality follows from D′=σ on the circle and Parseval after removing the constant. The second follows from Kantorovich duality and integration by parts: the derivatives of periodic 1-Lipschitz potentials are precisely zero-mean functions bounded by one. Subtract any median c, then choose the sign of D−c with a suitable value on its zero set to attain the supremum. This also proves the formula for discontinuous cumulative flux, with endpoint conventions immaterial to arclength. [Rabin, Delon and Gousseau, Transportation distances on the circle](https://arxiv.org/abs/0906.5499)

For the lower bound use a mean as trial center for w and Cauchy–Schwarz. For the upper bound, D has oscillation at most one since differences give the signed mass of one arc. Translating it into [0,1], take a median c there and write u=∫(D−c)₊, v=∫(c−D)₊. Then w=u+v, u≤(1−c)/2, v≤c/2 and Var(D)≤(1−c)u+cv−(u−v)²≤w−w² since cu+(1−c)v≥4uv. Both endpoints are sharp at every w∈[0,1/2]. Traveling one unit atom through distance w gives the upper equality. Compare δ₀ to (1−2w)δ₀+2wδ_(1/2) for the lower equality.

There is also an exact transport interpretation of the *one-law* rotor energy C(μ)=J(μ,Haar). For quadratic geodesic cost on the unit circle it satisfies C(μ)=2W₂(μ,Haar)². Indeed the circle quantile formula for empirical uniform mass at N points x_j in increasing order minimizes ∫(F⁻¹(t)−t−a)²dt over the choice of shift a. On the j-th interval of length 1/N, center t at (j−1/2)/N. This gives W₂²=1/(12N²)+Var_j(x_j−j/N). Twice this is exactly the [signed BBP rank formula](../opposed_green_reflection/BERNOULLI_GAPS.md). Approximate arbitrary circle laws weakly by equal-mass empirical measures; the continuous Bernoulli kernel and quadratic optimal transport distance on the compact circle pass to the limit. [Circular quantile and uniform-reference formulas, Quellmalz et al.](https://page.math.tu-berlin.de/~quellm/paper/QueBeiSte23.pdf)

In particular the primitive radix-m tent identity and the bounds in BERNOULLI_GAPS at m=16 directly compare TARGET PS to squared transport from the uniform circle, including their stated finite raw-register error. For general pairs the quadratic flux cost J differs from twice squared quadratic transport: δ₀ and δ_t have W₂²=t², J=2t(1−t), for 0<t<1/2.

## Every finite chronological lookaround fails

The #758 limiting law of (X,I) is invariant under (X,I)↦(16X,I) and has I Haar. The genuine recurrence has I_(n+j)−I_n→0 and X_(n+j)−16^j X_n→0 on the circle for every fixed j≥0. The following small-ball bound uses only these proved structural properties. For integers a, b with b≠0, any R≥1, and ε>0, every such invariant law has

    Pr(d(aX,bI)≤ε) ≤ 1/R + 2ε Σ_(j=1)^(R−1)(16^j+1).

Indeed if two of the R consecutive iterates visit the target, with time difference j, the triangle inequality forces d((16^j−1)bI,0)≤(16^j+1)ε. The probability of the union of these exceptional I is bounded by the displayed sum by its Haar marginal. Outside the exceptional set at most one of the R iterates can visit. Average over iterates using invariance. This bound is uniform in a,b; at fixed small ε it gives O(1/log(1/ε)) by taking R near half of log₁₆(1/ε).

For k≥0 the window test d(S_n,A_(n+k)) is asymptotic to the left test with a=16(16^k−1), b=10. For k=−j<0 start at n−j and use a=−16(16^j−1) with the same b. Endpoint losses vanish. Along every convergent subsequence the closed sublevel test obeys the upper limit bound by Portmanteau. Thus the shell fraction with any hit within ε at |k|≤H has limiting supremum bounded by (2H+1) times the displayed expression. Taking ε→0, then R→∞, makes it zero at each fixed H. For every fixed H one can choose R and ε so that this fraction is at most 1/2 in the limit. Every matching using only these lags then costs at least ε/2 in the limiting inferior. More generally, whenever a sequence of matchings has mean angular cost tending to zero, its mass sent through |k|≤H tends to zero for every fixed H; split the mass at distance ε and apply Markov to the larger distances. Under the same-index matching d(S_n,A_n)=‖10I_n‖, with mean tending to 1/4 without any normality assumption.

## Every diverging lag budget suffices on the normal branch

Suppose π is base-16 normal. The [product conclusion in #758](../opposed_green_reflection/OBSERVER_INFORMATION.md) then gives independent uniform X,I. At any fixed lag k the limiting probability d(S_n,A_(n+k))≤u equals 2u for 0≤u≤1/2: the nonzero multiple of the independent uniform I makes the difference uniform also at negative lags after shifting the time origin. Taking a union bound on the 2H+1 lags and integrating the resulting tail of the minimum distance gives

    1/[4(2H+1)] ≤ liminf W_B(H) ≤ limsup W_B(H) ≤ 1/√[6(H+1)].

For the upper bound put L=H+1 and divide the shell into blocks of L consecutive clocks. The optimal unrestricted matching on each block uses only allowed lags. Average over the L possible starting offsets for the division, treating its two partial blocks by the identity at cost ≤L/B. The resulting upper bound tends at most to the expected cost of one L-block in the limiting product law. More explicitly each full start is counted once over all offsets, the integrand for fixed L is the minimum of finitely many continuous functions of the limiting (X,I), and the actual and limiting recurrences agree to o(1) for this fixed lookahead. In this law the A points are 16^(j+1)X, 0≤j<L, and all S points are their common translate by the independent uniform shift 10I. The mean squared norm of the amplitude difference is exactly

    E[J_block]=1/(3L).

For each integer h≠0 the L exponentials e(h16^(j+1)X) are orthogonal, giving average squared empirical coefficient 1/L. The independent shift multiplies this coefficient by a difference from one of mean square two. Summing the inverse-rotor weights gives (2/L)(1/6). Apply the sharp lower transport inequality and Jensen to get the asserted upper bound. This estimate uses finitely many consecutive true clocks per block before it takes a shell limit.

**Equivalent source target.** For any prescribed integer H_B→∞, however slowly, π is normal if and only if W_B(H_B)→0. In the forward direction apply the constant-H upper bound and monotonicity, then send H→∞. Conversely W_B(∞)≤W_B(H_B); the upper quadratic-flux inequality then sends J_B to zero, which implies normality by TS-06–07. It suffices to prove this for one such budget. Every bounded budget fails on this same source regardless of which alternative eventually holds. This gives an exact finite-to-unbounded observation threshold under a declared chronology and angular cost.

## One reindexing works pointwise if and only if π is normal

Equivalently, there exists a single permutation p of all positive clocks such that

    p(n)=n+o(n),        d(S_n,A_p(n))→0.

For the forward implication, normality gives Haar limits for both scalar series on prefixes and hence on any interval of endpoints cN+O(1),dN+O(1) with fixed 0<c<d. On dyadic blocks [2^j,2^(j+1)), subdivide into a fixed number M of consecutive equal-as-possible pieces. In each piece sort both arrays as points in [0,1) and pair by rank. Weak convergence to the continuous uniform law makes the cumulative distributions converge uniformly (bracket by a fixed fine grid), so the maximum paired real displacement tends to zero over these finitely many pieces. Choose increasing M along dyadic blocks sufficiently slowly that this maximum still tends to zero. The maximum time displacement is at most 2^j/M+1; concatenating the within-piece permutations defines a single p. For the converse, p(n)=n+o(n) makes the difference between a prefix of clocks and its permuted set o(N) in cardinality, by bounding its upper overflow and using bijectivity. Pointwise angular convergence and uniform continuity yield agreement of all continuous prefix averages; subtract two prefixes to get agreement on doubling shells. TS-06–07 gives normality.

Every such permutation spends asymptotically zero density within any fixed time distance of its input by the small-ball theorem. A permutation of positive integers constrained by p(n)≥n at all clocks is identically n by induction, and its mean angular discrepancy is 1/4. The intermediate-scale conclusion concerns a reordering with memory. The proof does not produce the required small-cost matching on the original arithmetic without a normality hypothesis. Establishing a constructive upper bound there would settle the equivalence.

[Finite transport probe](chronological_transport.py) · [Exact enclosure receipt](chronological_transport_receipt.json). The probe calibrates the signed Green energy against direct Bernoulli sums and a bounded-lag dynamic program against exhaustive permutations. Its shell outputs use genuine rational innovations, directed 48-bit quantization and certified errors in each reported cost. Finite costs leave all asymptotic source targets open.
