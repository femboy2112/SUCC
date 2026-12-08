# What survives passage to an infinite digit history?

Throughout, one tick emits one hexadecimal digit and entropy is measured in bits. The results in §§1–3 concern the authentic moving prime of #719. Section 4 constructs a rival law to test the quantifiers. Its construction does not select a rival for the actual digits of π.

## 1. Keep the joining of the two strands

On each shell [B,2B), take the selected prime p of [#719](../inferential_dichotomies/PRIME_FIBERS.md). Set a_n=ρ_p(U_n), y_n={16^{n−1}π} and c_n={y_n−a_n}. Thus c is the complementary fraction **with the actual BBP tail included**. The raw complement differs by that tail, uniformly O(B⁻²) on the circle. Let T(x)=16x mod 1. On this entire shell a and y follow T, and consequently so does c. The prime may change on the next shell.

Take any subsequential weak limit of the empirical pairs (a_n,y_n) on the two-torus. Compactness gives a limit after extraction. Comparing the shell average of a continuous function with its one-step shift costs at most two endpoints divided by B. Each limit is T×T-invariant. Its a marginal is Haar by the actual prime estimate. Its y marginal ν is the completed shell limit under investigation. The map (a,y)↦(c=y−a,y) is a continuous invertible torus map commuting with T×T. All statements below concern that same joining. No mixing assumption about c enters the argument.

Write h(Z) for entropy per tick and i(Z;W)=h(Z)+h(W)−h(Z,W). The half-open radix digit partition generates the circle. Canonical digits give the terminating expansion at radix endpoints. In the invariant joining use its stationary two-sided extension to speak about histories. A word of k digits at time zero is the q=16^k bin of the starting phase. Since Haar has independent uniform digits, h(a)=4. The shear preserves joint entropy and gives

    4−h(y) = i(a;c)−i(y;c),       h(c) ≥ 4−h(y).

Indeed h(a,c)=h(y,c)≥4 and h(y,c)≤h(y)+h(c). Finite-bin carries have disappeared from the rate identity because this change of coordinates is invertible on paths. Every invariant non-Haar ν has h(y)<4. Some finite word law then differs from uniform, and subadditivity bounds the entropy rate by that word's strictly submaximal entropy per digit. Conversely h(y)=4 forces uniform words at every length. Shell convergence to Haar is equivalent to the prefix version of normality by subtraction of prefix sums in one direction and geometric subdivision of the prefix in the other. Thus nonnormality would give at least one such joining with a strictly positive defect. No ergodicity assumption or uniform defect across all shells is needed.

## 2. A zero-entropy output forces an exact joint law

Let A^k denote k carrier digits, and let 𝒴 be the entire two-sided output digit history. Then

    I(A^k;𝒴) ≤ k h(y).

For any fixed past/future padding s, tile an interval by N adjacent k-blocks of A. They are independent. Their joint information with the output over the interval padded by s bounds from below the sum of each block's information with its own padded output window. This follows by conditional entropy subadditivity and stationarity. The information on the left is at most the entropy of Nk+2s output digits. Divide by N, let N grow, then let s grow using convergence of conditional probabilities for the finite variable A^k. This proves the bound even for nonergodic joinings.

If h(y)=0 every finite carrier word is independent of the complete output history. Stationarity gives the assertion on any time interval. At time zero the entire joining of (a,c,y) therefore has the unique law

    y ∼ ν,     a ∼ Haar independently of y,     c=y−a mod 1.

Conditioning on the whole y trajectory leaves each separate current strand Haar, since translation and sign preserve Haar. Together they recover the output exactly. This is the Bernoulli/zero-entropy disjointness phenomenon in the specific BBP joining. Classical context is [Furstenberg, Peres and Weiss, Perfect filtering and double disjointness, pp. 455–456](https://www.numdam.org/item/AIHPB_1995__31_3_453_0/). The block proof above suffices here.

One arithmetic consequence is a lower rung with a concrete counterexample test. If a fixed nonzero Fourier coefficient of the completed complementary marginal stays bounded away from zero on **every** sufficiently large shell, every shell limit has positive output entropy bounded away from zero. The quantitative estimate avoids any assumption about semicontinuity. For a k-bin conditional law of a given 𝒴, Pinsker and Jensen bound mean total variation from uniform by sqrt(k h(y) ln(2)/2). For a frequency h≠0 with q=16^k>|h|, moving each phase to its left bin edge changes its character by at most 2π|h|/q. The uniform grid character averages to zero. Since c=y−a,

    |E exp(2πih c)| ≤ 2π|h|/q + 2 sqrt(k h(y) ln(2)/2).

The phase exp(2πih y) is measurable in 𝒴. More generally the bound applies to E exp(2πi(ua+vc)) for any u≠v, replacing |h| on the right by |u−v|, since ua+vc=(u−v)a+vy. Choose k to make the first term smaller than half the stipulated bias. The resulting entropy floor rules out single fixed-point shell limits and hence implies the repository's [R1 and R0](../../../docs/PI_NORMALITY_FRONTIER.md). It suffices that the maximum absolute coefficient over a **fixed finite bank** of such modes stays bounded below on every late shell. In fact it implies limsup_B |E e(h y)|<1 for each fixed h≠0, with e(t)=exp(2πit). Equality in the limit would force the output law onto a single character fiber with at most |h| points. Such a law has entropy zero. This would give positive lower shell density of digit changes at each fixed lag by the repository's character criterion. The all-shell bias premise remains open. The same argument applies to raw c at fixed frequencies by the tail bound.

The [source probe](shell_characters.py) takes three disjoint shells and six predeclared characters. It certifies the completed output independently by the four BBP taps and Machin's formula, then encloses separate real and imaginary parts by rational bounds. For (u,v)=(2,1) the real-part intervals on B=3,001, 6,173 and 12,547 are [0.012651,0.012732], [0.011197,0.011278] and [−0.004094,−0.004013]. The third shell reverses the sign seen in the first two. The all-shell magnitude or entropy lower bound remains unmeasured. [Raw enclosures for all 18 coefficients](shell_characters_receipt.json)

## 3. What a causal recorder can infer

Let A_i,C_i,Y_i denote digits of the stationary joining. Let K_i=floor(a_i+c_i). Then

    Y_i = A_i+C_i+K_{i+1}−16 K_i.

In particular, given both past digit streams up to time −1, one bit K_0 determines the **entire** past output by backward recursion. Given the current k residual and output digits, K_k determines the k carrier digits, by arithmetic modulo 16^k. Let S=(A_{i<0},C_{i<k}). These two carry statements imply

    H(A_{0:k}|S) ≤ H(Y_{0:k}|Y_{i<0}) + 2 = k h(y)+2.

To see this, add the past output to S at a cost of at most one bit. Then give the k output digits at a cost bounded by their entropy conditional on their past, and finally supply K_k. The notation 0:k excludes k. Since A is independent of its own past,

    I(A_{0:k}; C_{i<k} | A_{i<0}) ≥ k(4−h(y))−2.

Thus in every bad stationary limit the residual record available **by the end of a block** supplies information about that block, even if the observer already has the entire stationary carrier past. This is an inference about delayed readout. A bit read from C at the end of the block need not have predicted its first digit beforehand. The infinite stationary past is also a different experiment from giving a finite-shell observer a prime-period echo or a complete clock at known B.

Every particular bad limit also has a finite, simultaneous two-strand witness. With canonical k-digit words, I(A^k;C^k)/k → i(a;c) ≥ 4−h(y). For transfer to empirical shell laws at a bin seam one may use continuous tests instead. An invariant joint limit with positive mutual-information rate is a nonproduct measure. Some finite Fourier pair separates it from the product of its marginals by uniqueness of Fourier coefficients. In fact the Haar a marginal implies there exist integers u≠0,v≠0 with E exp(2πi(ua+vc))≠0. The fixed character passes to the shell subsequence without a seam error. A character at equal frequencies u=v directly reads the sum along each level set a+c=y. A specific finite witness can depend on the limit.

## 4. Exact masks for every preassigned finite depth

Choose r≥1, N=16^r−1 and let μ be uniform on the N-grid. Let

    ν_r=(N² μ−δ₀)/(N²−1).

This is a positive probability: its mass at zero is 1/(N+1) and every other grid point has mass N/(N²−1). Multiplication by 16 permutes that grid and fixes zero. The output y with law ν_r is periodic pointwise, hence has entropy zero. Take an independent Haar a and put c=y−a. Both separate strands are Haar. For EVERY k≤r their first k digits are exactly independent and uniform as a pair. At infinite depth their mutual-information rate is nevertheless four bits per tick.

Here is the count behind exact finite independence. Put q=16^k, m=(N+1)/q. Given carrier bin i, write qa=i+u with u uniform in [0,1). For a grid point y=s/N and j=floor(qc), the conditional law of (i+j) mod q puts mass {qs/N} at floor(qs/N) and the remaining mass one cell earlier. First take the uniform grid μ. The points with floor(qs/N)=w have s=mw+t, 0≤t<m, with the last t omitted at w=q−1. Their fractional parts are (w+qt)/N. For w≤q−2 the mass collected at w from its bin and the next bin, multiplied by N², is m(N−1)=(N²−1)/q. The missing last term from the next bin would carry zero weight. Normalization supplies one extra unit at w=q−1. Consequently the μ histogram is (1−N⁻²)Uniform+N⁻² δ_{q−1}. At y=0 the histogram is δ_{q−1}. The definition of ν_r removes exactly this excess. All equalities hold for the half-open bins, since a is continuous.

The independent Haar output control gives the same finite two-strand histograms and zero information rate between the strands. The periodic output control gives four bits. In particular a universal finite observational cutoff fails even at the largest possible entropy defect. The joint limiting law as r→∞ is the independent Haar pair, whereas the rate at every fixed r is four. This exhibits a noncommutation of depth and source-family limits. It also shows why a claim of statistical independence inferred from an apparently complete finite dichotomy can fail. The exact match is specified for carrier/residual bins alone. Additional instruments, such as direct output words, change the question.

### One control defeats both finite instruments at once

Fix any frequency cutoff H as well as r. Put Q=16^r, choose M≡−1 mod Q with M>H, and put D=Q+1. Write μ_j for the uniform j-grid. Use the periodic output law

    ν=(D² μ_{MD}−μ_M)/(D²−1).

It is a probability: the grid of M points is contained in the finer grid, and its points receive strictly positive mass. Both grids are permuted by T. Both denominators are congruent to −1 modulo every q=16^k for k≤r. Apply the preceding count on both grids. The excess at bin q−1 cancels since D²/(MD)²=1/M². Hence all the finite pairs of digit words remain exactly independent. Moreover E exp(2πih y)=0 whenever 0<|h|≤H, since neither denominator divides h. In the joint character of (a,c) the independent Haar factor annihilates unequal frequencies, and the equal-frequency character is exactly the corresponding character of y. Thus **all** joint Fourier coefficients with |u|,|v|≤H also match those of the independent Haar pair, simultaneously with the exact histograms. Nevertheless the two strands share the maximal four bits per tick in the rate limit.

This separates two quantifiers in the [Law of Inferential Dichotomies](../../../docs/LAW_OF_INFERENTIAL_DICHOTOMIES.md): every individual invariant rival with an entropy defect has a finite witness; every proposed finite bank of the specified word and character instruments has a rival it accepts exactly. The latter rival is constructed after the instrument is fixed. Neither conclusion identifies the actual BBP joining.

**Status.** Sections 1–3 are deductions conditional on the published moving-prime estimate in #719. The finite-mask theorem is an unconditional construction. Neither an entropy floor nor entropy four for the selected π output has been shown here. An all-shell, source-derived complementary Fourier bias would settle the lower rung above; near-independence of the joint strands must confront these arbitrarily deep masks. [Exact counting checks](stationary_mask_probe.py)
