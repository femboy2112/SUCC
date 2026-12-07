# One moving hexadecimal window controls all arcs and all long subwindows

Let A be the [translated one-digit window statistic](PRIMITIVE_COLLISIONS.md) on all B *raw* BBP clocks n=B,…,2B−1. For circle arcs J put D(ν)=sup_J |ν(J)−length(J)|, with half-open endpoint convention. Write D_raw and D_* for this discrepancy of the raw and completed empirical measures. Completion uses zₙ={16ⁿπ}. All estimates below are deterministic. In particular the all-arc supremum can select its interval after observing the data.

**Finite bounds.** For B≥1 put ε=1/[64(B+1)²]. Then

    A ≤ 256 D_raw²,     D_*³ ≤ 9(A+9/B²),     D_raw ≤ D_*+2ε.

Thus the single period-one integral over window origins controls reports from every arc, including arbitrary finite hexadecimal words, in absolute probability. The estimates make no uniform relative-error claim for arbitrarily small cells.

Proof. Each individual translated window differs from its expected mass by at most D_raw. Squaring, multiplying by 16² and integrating gives the first inequality. The paired raw and completed clocks have circle distance at most ε by the four-tap tail estimate in [the observer theorem](CAUSAL_MODE_OBSERVER.md). Enlarging each arc at both ends gives the last inequality in both directions. The triangular pair kernel is 256-Lipschitz, giving A_*≤A+512ε.

Put b=16 and x=b⁻². Let W(k) be a completed shell Fourier coefficient, and define N²=Σ_{k≠0}|W(k)|²/k². For b∤s the sinc weight in A_* is at least c/s² with c=b²sin²(π/b)/π². Chronological shifts give |W(bʲs)−W(s)|≤2j/B. Splitting each k into its primitive index s and shift j, and taking the Euclidean triangle inequality with the 1/|k| weights, gives

    N ≤ sqrt(A_*/[c(1−x)]) + (2π/(B√3)) sqrt(x(1+x)/(1−x)³).

We used Σ_{s≠0}1/s²=π²/3 to enlarge the primitive sum. At b=16 the first multiplier is <2 and the second term <1/B. These coarse constants follow from sin(π/16)≥2/16 and π<4. Hence N≤3 sqrt(A+9/B²).

For the completed empirical measure take the centered periodic primitive F of ν−length, obtained by subtracting the integral mean from ν([0,t))−t. Parseval yields ∫F²=N²/(4π²). A positive excursion of size u costs at least u³/3 in this integral since F descends at speed at most one, and the same is true before a negative excursion. Use either one-sided limit at a jump, extend periodically, and let u approach the essential supremum of |F|. That supremum is ≤1 since the oscillation of F is the arc discrepancy ≤1. It follows that D_*³≤24∫F²=(6/π²)N², proving the assertion.

**A contiguous hidden subwindow.** Suppose I is any contiguous set of N clocks inside [B,2B), h is a nonzero integer and K≥1 is an integer. Its completed mean obeys

    |W_I(h)| ≤ (K−1)/N + sqrt( (B/N) [1/K + 4π|h|16^(K−1) D_*] ).

The corresponding raw mean costs at most another 2π|h|ε. To verify the bound, replace the one-time phasor by F_K(t)=K⁻¹Σ_{j<K} e(h16ʲt). Shifting each individual subwindow costs at most 2j/N. Cauchy–Schwarz on I and positivity bound its mean magnitude by the square root of (B/N) times the full shell mean of |F_K|². Under circle length, distinct frequencies are orthogonal and that integral is 1/K. For any circle measure of arc discrepancy D_*, integration by parts bounds the integration error by D_* times the total variation of |F_K|², at most 4π|h|16^(K−1). This proves the estimate simultaneously for all placements of I. Subwindows of vanishing relative size incur the explicit B/N loss.

**Only doubling shells are needed.** Hexadecimal normality of π is equivalent to A evaluated at B=2ʲ tending to zero. Necessity follows from normality and the summable sinc-square weights. For sufficiency the arc bound gives Haar convergence on these completed shells. Their geometrically weighted union gives Haar convergence of prefixes ending at 2ʲ. Every intermediate prefix of length n, 2ʲ≤n<2ʲ⁺¹, is dominated as a measure by twice the prefix measure at 2ʲ⁺¹ (starting at clock zero). Every subsequential limit is therefore absolutely continuous relative to Haar. The single missing endpoint in a shift costs at most 2/n, so the limit is invariant under multiplication by 16. Its coefficients obey μ̂(h)=μ̂(16ʳh), and the right side tends to zero by the Riemann–Lebesgue lemma for its density when h≠0. This proves Haar convergence on every prefix. Equivalently the preceding finite subwindow bound detects every fixed persistent harmonic on a positive fraction of a shell.

Arbitrarily sparse shells can miss a defect. For example take B_j=2^(2^j), insert the first B_j+j digits of a fixed normal stream starting at clock B_j, and fill intervening positions with zeros (discard finitely many initial conflicts). Each measured shell sees an initial segment of that normal stream, with at least j further matching digits at its final clock. Its one-digit window statistic tends to zero. Prefixes just before the insertions are overwhelmingly zeros. This control concerns the general radix implication; the zero-seeded BBP recurrence has no such editable positions.

## Certified full-shell controls

The [integer probe](full_shells.py) evaluates the four BBP lanes to a fixed binary scale. After scaling by 16^m, the signed lane floors for the first m rows have absolute error at most 8m, and the tail costs less than 9 additional units. There are 33 hexadecimal guard places beyond the maximum clock. The extracted phase differs from the completed phase by less than 2 units of a 48-bit grid. Subtracting eight individually rounded native tail rows adds at most (8+8/15) further grid units and a true omitted tail bounded by 16⁻⁸/[64(B+1)²]. The latter follows by shifting the positive four-tap tail estimate eight rows. The triangular energy error is at most 512 times this combined phase error. Sorting the grid points yields both the triangular sum by interval prefix sums and the exact arc discrepancy by the jumps of their empirical distribution function. Moving every point by the phase tolerance changes the discrepancy by at most twice that tolerance.

All ten complete doubling shells with 64≤B≤32768 were used. The first three enclosures also contain the exact fractions computed by two other paths. Every shell passed both finite all-arc inequalities with the adverse enclosure endpoints. Seven larger shells were fixed before evaluating them. The [receipt](full_shells_receipt.json) lists rigorous intervals in billionths. A limit claim requires all sufficiently large shells.
