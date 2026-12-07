# Two causal directions measure the same next-digit defect

Use the zero-seeded critical rational packet Vₙ and its winding from [the winding theorem](../ordinal_disclosure/WINDING_DIGITS.md). At every sufficiently late n the instrument reads

    aₙ = [floor(Vₙ₊₁) − 16 floor(Vₙ)] mod 16 = floor(Vₙ₊₁) mod 16.

Two consecutive fractional byte reports also determine this symbol. The winding theorem proves that a is normal exactly when π is hexadecimal normal. All frequency conclusions here concern this particular source. The finite identities apply to any digit tape. Put b=16.

## A reflected continuum coordinate from one history

Keep the coded digit tape at the radix point …a₋₂a₋₁ | a₀a₁…. Write x=0.a₀a₁… in base b and y=0.a₋₁a₋₂… in base b. Successor shifts the divider, sending (x,y) to ({bx},(floor(bx)+y)/b). On any fixed digit strip the derivative is diag(b,1/b). Exchanging x and y reverses successor: on the tape the reflection sends aⱼ to a₋₁₋ⱼ and conjugates the shift to its inverse. On square coordinates use the chosen digit itineraries at points with two radix expansions. The symbolic statement holds on every tape. One may pad the finite initial past with zeros; after n clocks its contribution lies below depth n. This is the classical baker representation. The solenoid realization retains the past in the 2-adic register. Reflection as used here is a map on digit histories; a continuous identification of the real interval with the 2-adic integers is unnecessary. [Baker map and symbolic coding, Knill](https://abel.math.harvard.edu/archive/118r_spring_05/handouts/text.pdf) · [Earlier SUCC solenoid](../../../docs/CLAIM_SUPPLEMENT_SOLENOID_NATURAL_EXTENSION.md)

A genuine clock gives **two** continuum coordinates from the same record. A rectangle specifying k past digits and one future digit corresponds to a single ordinary (k+1)-letter word. Given the past u, the rival puts probability 1/b on each possible next digit. Its mass for (u,a) equals the observed past mass p(u)/b. This defines a conditional comparison in the larger symbolic model. The original fixed-seed source supplies all observed masses. The rival and the actual source can have different admissible transitions when a complete physical state is disclosed.

## Forward and reverse have the same squared defect

For the uniform sample of N consecutive block *starts*, take the observed (k+1)-block law p. Its length-k prefix and suffix marginals are p₋ and p₊. For the empty word use mass one. Put C(p)=Σ p(v)². The forward and backward defects are

    D⁺ₖ = Σᵤ,ₐ (p(ua)−p₋(u)/b)² = C(p)−C(p₋)/b,
    D⁻ₖ = Σᵤ,ₐ (p(au)−p₊(u)/b)² = C(p)−C(p₊)/b.

The equalities follow by expansion. The prefix and suffix samples differ by replacing at most one clock. Replacing one observation alters a collision probability by at most 2/N, by counting its ordered collision partners. Thus |D⁺ₖ−D⁻ₖ|≤2/(bN) at **every depth**, with no restriction on k beyond access to the sampled digits. For stationary laws and full cyclic samples the two defects agree exactly. The laws of individual forward and reversed words may still differ. On the uniform phase of the directed cycle 0→1→⋯→15→0 the two-digit support and its reflected support are disjoint, but both D₁ equal 15/256. Their common value detects the deterministic extension.

On any stationary law write Cₖ for its k-word collision probability, C₀=1. Then

    b^L C_L − 1 = sum from k=0 to L−1 of b^(k+1) D_k.

Thus all Dₖ vanish exactly when every finite word is uniform. If any L-word has probability differing from b⁻ᴸ by ε, then C_L−b⁻ᴸ≥ε². This identity is a decomposition into successive nonnegative conditional defects of the word collision already used in [the BBP collision program](../../2026-12-03/curvatura_unavoidable_defects/ARITHMETIC_WELD.md).

## One bounded two-clock reading detects every surviving rival

Sample I,J independently and uniformly, with replacement, from [B,2B). Let r(I,J) be the length of their common preceding suffix, reading backward from clocks I−1,J−1. If all letters match let r=∞. Choose any fixed padding before the beginning of the actual tape. Define the signed score

    S(I,J) = (1{aᵢ=aⱼ}−1/b) (1−2⁻⁽ʳ⁺¹⁾),       E_B = mean S(I,J).

The last factor is exactly Σₖ≥₀ 2⁻ᵏ⁻¹ 1{r≥k}. For each k, independence of the two *sampled indices* gives the mean of that summand's signed factor as D⁺ₖ for the actual block ending at the sampled clock. This equality counts the same-clock pairs as well; it assumes no stochastic independence of the digits. Hence E_B≥0. Retaining only k≤K costs at most 2⁻ᴷ⁻¹ in absolute value. Dropping self-pairs and sampling without replacement costs at most 1/N for N=B>1. Finite padding cannot change any term k<B−O(1) on late shells.

**Theorem.** π is hexadecimal normal if and only if E_B→0 over all integer B→∞. For normal windings every fixed block law in the shell tends to uniform, and summability gives E_B→0. Conversely pass to any subsequential stationary symbolic shell limit, using compactness and the O(1/B) endpoint change under shifting a fixed cylinder. Dominated tails identify the limiting energy with Σ₂=Σₖ≥₀2⁻ᵏ⁻¹Dₖ. If the energy tends to zero, every Dₖ vanishes and the limit is the uniform Bernoulli law. Uniformity on all dyadic shells [B,2B) gives prefix uniformity by dividing a prefix into successively halved intervals, paying only O(1) per rounding and truncating the geometric tail. Apply the winding theorem. Quantitatively, an L-word deviation ε in a stationary limit gives Σ₂≥2⁻ᴸ ε² by the preceding telescoping formula. This is a single fixed two-clock test; the unresolved assertion concerns its actual BBP limit.

The reflected version reads common *upcoming* digits after each clock and checks the digit immediately before them. On centered shell clocks the forward (k+1)-block start and the backward start differ by k. Their collision probabilities differ by at most 2k/N; the shorter marginals differ by at most 2(k+1)/N. Weighting over k shows the two full scores have means within (2+4/b)/N for every digit tape, including nonnormal ones. This compares readings of shared histories in two directions and supplies the finite endpoint price.

For every fixed δ>0, a positive shell mean E_B≥δ on an unbounded subsequence forces genuinely distant earlier–later comparisons: pairs at distance <δB/8 have total weight at most δ/4+O(1/B), and |S|≤1. The remaining ordered pairs therefore contribute at least δ/2 for large B. In particular a positive fraction of physical gaps of order B have positive signed average bounded away from zero on this subsequence (the contribution of h and −h together is at most 2/B per gap). A single moving lag does not control the shell mean. Contrasts at individual lags may have either sign. The exact open estimate is to prove that the total signed excess of matching *next* digits among genuine BBP clocks with matching *past* tends to zero.

## A counterexample family whose first defect retreats to infinity

For each m≥1 choose the periodic repetition of a cyclic b-ary de Bruijn word of order m, of period b^m, with its starting phase uniform. Such a word is obtained from an Euler circuit on (m−1)-letter vertices with the m-letter words as directed edges; every vertex has b incoming and outgoing edges and the graph is connected by successive letter appendings. Every block of length k≤m is uniform. Once k≥m, its first m letters identify the unique cyclic starting position. Therefore C_k=b^(−k) for k≤m and C_k=b^(−m) thereafter. Its exact defects and full mirror energy are

    D_k = 0 for k<m;    D_k = (1−1/b)b^(−m) for k≥m;
    E = (1−1/b)(2b)^(−m).

**Extremal theorem.** Among all uniformly phased periodic rivals of period at most b^m, this is the smallest achievable full mirror energy. Equality singles out the de Bruijn cycles of period exactly b^m, up to the choice of phase. Summing the previous collision differences gives

    E = (1−1/(2b)) sum over j≥1 of 2^(−j) (C_j−b^(−j)).

For period P≤b^m there can be at most min(b^j,P) occupied j-words. Cauchy's inequality yields C_j≥max(b^(−j),b^(−m)) at each depth. The de Bruijn law attains all these lower bounds simultaneously. Equality in the positive sum requires uniformity of the m-word law on all b^m words. At period at most b^m that requires exactly one occurrence of each m-word in one period, the defining de Bruijn property. The numerical lower bound also holds for any stationary law supported on at most b^m points. The single-cycle characterization assumes a single periodic orbit.

Each length-m observed winding transcript occurs exactly once on that cycle. Rotate the cycle to that unique phase to match the observer's entire transcript, then continue periodically. The match is exact even for a transcript from the actual BBP path. Requiring that transcript at the marked clock leaves the sharp minimum intact. The construction is authorized only for an observer whose possibility set admits arbitrary symbolic continuations; the specified zero seed and four taps impose a narrower source contract. For each increasing anchored window the distinguished periodic histories converge in the digit topology to the actual one-sided history, whatever its normality verdict. Meanwhile their *uniform invariant orbit laws* converge to Haar regardless of the history used to choose the marked point. On an all-zero anchored tape these two limit operations demonstrably give different answers.

Every member is periodic, has entropy rate zero and has positive E. At arbitrarily deep *fixed* resolutions eventually the entire family agrees with Haar, and E decreases to zero. Its weak limit is Haar. The first distinguishing depth moves with the chosen counterexample; the limit has lost precisely the nonnormality being tested. This gives an explicit quantitative model of escape even for the single observation that separates every fixed nonnormal stationary tape. Choosing truncation K=ceil(log₂ N) in the actual score gives error ≤1/(2N), independent of the input; plain prefix histograms at each depth suffice to compute it from the observed tape.

**Calibration.** [Exact probe](mirror_energy_probe.py) measures both orientations on authentic rational winding digits, directly enumerates pair matches, and verifies the two formulas on finite word populations. A cyclic hexadecimal de Bruijn word of order two cancels D₀ and D₁ exactly while D₂>0. This hostile zero at both shallower observations gives a finite example of the proposed rival escaping into future resolution. The cyclic control and altered histories are comparison sources. No Haar assumption or numerical fitting enters the proof.

## Arbitrary periods and the cost of a single extra state

Fix an exact positive period P, let t=b^j and r=P mod t. Among histograms of P observations in t boxes, shifting one count from a box at least two ahead to a smaller box strictly decreases the sum of squares. Thus the smallest j-word collision is

    C*_j(P) = 1/t + r(t−r)/(t P²).

For t≥P this is 1/P. The simultaneous attainability of every one of these separate minima is a substantive input: Nellore and Ward construct a cyclic word of length P having floor(P/t) or ceil(P/t) occurrences of every j-word for j≤P. These counts at j=P force all P positions distinct, and therefore also settle all larger j. Their cycle has least period P. Positivity of the preceding Abel sum makes its minimum F_b(P) equal to that sum with C_j replaced by C*_j(P); equality characterizes precisely the cycles with all these balanced counts. For any requested m-letter observed transcript, P≥b^m ensures it occurs, so taking the appropriate starting phase meets the anchor at no extra score. At budget H the optimum without an anchor is min over 1≤P≤H of F_b(P). For an anchor, the same formula applies whenever an unconstrained minimizer contains the anchor; this holds through the interval below. [Nellore and Ward, CPM 2022, theorem and construction](https://doi.org/10.4230/LIPIcs.CPM.2022.9)

For P=b^m with m≥2, allowing up to P+s states gives **exactly the old de Bruijn optimum** throughout 0<s<P/(b+1). At exact period P+P/b the optimum becomes strictly smaller than the old one. Here s is integral. To verify this, set A=1−1/(2b) and compare F_b(P+s) to F_b(P). For 0<s≤P/b all depths j≤m contribute nonnegative rounding errors for the longer cycle. Depths beyond m together contribute −A 2^(−m)s/[P(P+s)]. At j=m−1 and j=m the simultaneous gain in rounding error, multiplied by (P+s)^2/A, is

    2^(−m) s [3−(2b+1)s/P].

At s=P/b the j=m−1 term is zero, as the formula gives. These two depths alone yield a lower bound A 2^(−m)s[2−(2b+2)s/P]/(P+s)^2 for the total difference. It is strictly positive on the asserted interval. At s=P/b every lower depth divides P+s, so the bound is an equality and is strictly negative. In hexadecimal the sharp scores for exact periods 256 and 257 are respectively 15/16384 and 3899/4227136. The difference is 7409/1082146816. The optimum under a budget of 257 states still occurs at 256; the first exact period improving on 256 is 272 (here m=2 so the two-depth calculation is exact). This result concerns uniformly phased periodic tapes. A finite-state stochastic generator can produce IID digits with one state.

The probe exhausts small binary periods, checks the integer histogram formula in non-power cases, and constructs the 257-letter balanced cycle directly by doubling one zero within the unique run of two zeros in the hexadecimal de Bruijn cycle of order two. Every ordered digit pair still occurs once except 00, which occurs twice with different following digits. Thus all triples are distinct. Counts of longer words follow from this uniqueness.
