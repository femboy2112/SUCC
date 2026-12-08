# The counterexample set inside a finite BBP observation

Keep the original four BBP taps, the adaptive critical rational packet Vₙ and its exact error Eₙ=16ⁿ⁻¹π−Vₙ from [the packet theorem](../ordinal_disclosure/PACKET_DECODER.md). The admissible **comparison family** in this note changes the initial real seed s mod 1. At time n its packet is Vₙ+16ⁿ⁻¹s, its completed phase is yₙ={16ⁿ⁻¹(π+s)}, and its error is still Eₙ. The original source has s=0. No competing value of s satisfies an exact zero-seed measurement. This experiment asks what the *finite quantized reports alone* can tell apart.

## The finite observer fiber and its future

An observation consists of H successive packet bytes starting at clock one, each the first two hexadecimal fractional digits. Its nonempty seed fiber I is a single half-open circle arc with

    0 < |I| ≤ 1/(256·16^(H−1)).

The first report specifies a half-open arc of length 1/256. Inductively, lift the previous fiber to an interval whose length at the preceding clock is at most 1/256. After one radix step its image has length at most 16/256. It cannot meet two lifts of the next byte interval, since their intervening gap is 255/256. Intersecting the one available lift gives the new half-open interval and bound. Its endpoints in the seed coordinate are computable rational numbers since each Vₙ is rational. Thus every realizable finite report has interior. Along the genuine infinite record the only seed surviving every byte is zero. Observations beginning later identify the phase at that later start.

At a future clock B choose the uniform initial seed *conditional on I*. Its phase y_B has density relative to uniform circle measure between floor(Q)/Q and ceil(Q)/Q, where Q=16^(B−1)|I|. This follows by counting complete turns and the remaining arc in the image of the unwrapped interval. For Q≥1 every positive-measure future event is possible. For Q→∞ every future event has the uniform reference probability to relative error at most 1/Q, uniformly in the future word length. The reference is over comparison seeds. It gives no distributional claim for s=0.

Let hₙ=floor(16yₙ) and wₙ be the low hexadecimal digit of the integer packet winding at the transition. Equivalently wₙ=floor(Vₙ₊₁+16ⁿs) mod 16. For sufficiently late n, Eₙ∈(0,1) and

    wₙ = (hₙ−1_{yₙ₊₁<Eₙ₊₁}) mod 16.

For each fixed terminal phase u=y_B₊ₗ and each prescribed winding word of length ℓ, there is *exactly one* compatible initial phase among the 16^ℓ preimages of u. Work backwards. At each step the known future determines the subtracted bit and hence selects one of the 16 predecessor digits h. The same argument works at every clock using floor(u−Eₙ₊₁) in place of the negative bit. Each full winding word has uniform-seed measure exactly 16^(−ℓ), and the terminal phase remains uniform conditional on that word. The probability of at most j resets w≠15 in a length-ℓ shell word is exactly

    16^(−ℓ) Σ_{i=0}^j binom(ℓ,i) 15^i.

Conditional on the initial byte fiber, multiply this probability by a factor between the two bounds above. These conclusions tolerate changes in the offset between successive clocks, including packet grade jumps.

## Rational rivals behind finite readings at several places

The continuum family is larger than the rational BBP state space. A different quantifier is available using only rational comparison states. Keep the genuine H-byte fiber I, a finite set of primes with nonnegative precisions kₚ, and a prescribed length-L future winding word. Suppose 16^(B−1)|I|≥2. There exists a **nonzero rational** changed seed s matching the genuine bytes, spelling the prescribed word at B, and satisfying

    vₚ((Uₙ+16ⁿ⁻¹s)−Uₙ)≥kₚ  for every named p and every n≥1.

Here Uₙ is the genuine unwrapped rational state. This port measures an additive p-adic congruence of Uₙ, also meaningful when its denominator contains p. An exact seed, exact full state, or full reduced-denominator audit is a stronger instrument. The conclusion allows all-time access at each named *fixed* precision.

Indeed the inverse construction proved below puts the future word on at most L+1 ordinary cylinders or parts of cylinders, of total length 16^(−L). In one full turn within the image of I choose a component, then pull it back to a seed interval of length A≥16^(−(B+L−1))/(L+1). Write M=∏p^{kₚ} over positive kₚ, including every zero-precision prime once if integrality is also requested there. On the rational grid s=M a/q with q≡1 mod M, choose q=M ceil(5/A)+1. The spacing is less than A/5, so there is a nonzero grid point strictly inside. A lift of I next to zero keeps |s|≤1. The reduced rational height max(|numerator|,denominator) is at most O(M(L+1)16^(B+L−1)). It pays explicitly for the future word, the named places and the physical start.

Each such rational rival has the same hexadecimal normality verdict as π. For a rational translation the added radix phase is eventually periodic, say of period d. If the original orbit is equidistributed, its d residue-class subsequences all have uniform limits: along any subsequence their limiting laws are invariant under multiplication by 16^d, average to uniform measure, and uniform measure is ergodic under that map. Translating each of those limits by its fixed residue-class offset preserves uniformity. Apply the same argument to the opposite translation for the reverse implication. Thus a rational arithmetic rival can realize arbitrarily many zero resets in one future shell while sharing every chosen p-adic congruence and preserving the global normality verdict. The earlier [rational seed surgery for raw carry digits](../../../docs/PI_NORMALITY_FRONTIER.md) addressed a different output and precision schedule. [Rational splices](RATIONAL_SPLICES.md) impose an exact eventual return to the authentic real orbit with their stated prime restrictions.

## How large is the family of escaping rivals?

Let A_ρ be the endpoints β={π+s} for which the lower limit, over **all integers B→∞**, of the fraction of resets in [B,2B) is at most ρ. Inside every finite byte fiber, in the ordinary Euclidean metric,

    dim_H(A_ρ ∩ ({π}+I)) = (1+f(ρ))/2,              0≤ρ≤15/16,
    f(ρ) = [−ρ log ρ−(1−ρ) log(1−ρ)+ρ log 15]/log 16.

Use 0 log 0=0. In particular the actual critical winding's failure set for [R0](../ordinal_disclosure/WINDING_DIGITS.md) has local dimension **one half**. It has measure zero and contains a dense Gδ in the interval. Every ρ≥15/16 gives full local dimension. The earlier [dimension 7/8 theorem](../../2026-11-15/three_count_hail_mary/EXCEPTIONAL_SET.md) concerns a different digit mask and provides the free-prefix/exceptional-shell counting precedent.

**Upper bound.** For each winding word of length ℓ, vary the terminal real phase u in [0,1). Each backward stage gives an injective map of u to the current phase. Its current radix digit is piecewise constant on the existing partition. On each existing half-open piece the intermediate phase has the form (a+u)/16^r for a fixed ordinary prefix integer a, and its rth iterate is u. Distinct u therefore cannot map to the same threshold. A threshold in the interior of an image splits one piece. A threshold at an existing boundary adds no piece, with equality assigned by the fixed half-open convention. Replacing digit 15 by 0 under the residue operation changes which prefix integer is selected and adds no second cut. Thus at most ℓ+1 ordinary length-ℓ digit words occur. Each corresponds to a cylinder of diameter 16^(−ℓ). For ℓ=B, include the arbitrary B−1 earlier digits. Cover the shells with reset fraction at most η by at most 16^(B−1)(B+1) Σ_{i≤ηB} binom(B,i)15^i cylinders of depth 2B−1. For η<15/16 the sum is 16^(B f(η)+o(B)) by the binomial estimate. Summing the Hausdorff costs over all B converges for every exponent above (1+f(η))/2. Let η decrease to ρ. The endpoint 15/16 uses the ambient dimension bound.

**Lower bound.** First take 0<ρ≤15/16 and fix 0<ρ′<ρ. For each length-m winding word having exactly floor(ρ′m) resets, its inverse construction on the terminal parameter u has a piece of length at least 1/(m+1) with one fixed ordinary digit word. Inside that piece put an ordinary terminal cylinder of length 16^(−g), where g=ceil(log₁₆(m+1))+2. This gives an (m+g)-digit cylinder whose first m windings realize the chosen word regardless of the continuation. Distinct words give disjoint cylinders. There are D=binom(m,floor(ρ′m))15^floor(ρ′m) choices at each such block, even with a different E schedule at every position.

Start inside an arbitrary ordinary cylinder contained in the desired byte fiber. Choose integer Bⱼ growing so fast that Σ_{i<j} Bᵢ=o(Bⱼ). In each [Bⱼ,2Bⱼ) concatenate these coded blocks, leaving fewer than m+g final digits free. Give each block choice equal mass and every unconstrained digit uniform mass. For sufficiently large fixed m the fraction of resets on these shells is at most (floor(ρ′m)+g)/(m+g)+o(1)<ρ. At depth n the free positions cost log(16) each and each completed constrained block costs log D. At most m+g currently uncompleted positions can be lost from this bound; all earlier shell remainders are free. The limiting upper proportion of positions in the chosen shells among the first n is 1/2, attained near n=2Bⱼ. Therefore the lower exponent of cylinder mass is at least (1+log₁₆ D/(m+g))/2, uniformly over cylinders with positive mass. Intervals of size 16^(−n) meet at most two depth-n cylinders up to endpoints. The mass distribution bound, followed by m→∞ and ρ′↑ρ, proves the lower estimate.

For ρ=0 instead force the ordinary digits in [Bⱼ,2Bⱼ+2] to zero, leaving all other digits free. For all large n the offset exceeds 1/32. Two successive future zeros force the future phase below that bound. Hence every winding in the selected shells is 15. The free positions have lower asymptotic density 1/2, giving the matching lower dimension. For the category assertion, the interiors of ordinary cylinders containing such a forced shell beyond any prescribed N form a dense open set. Intersect over N. The exact binomial probability and summability of the lower-tail probabilities for fixed η<15/16 prove the zero-measure assertion. The upper-density endpoint of the spectrum also follows from the strong law for the IID uniform winding stream under a uniform seed.

## A concrete rival saturates the logarithmic reset bound

In *any* finite genuine byte fiber choose an interior ordinary hexadecimal cylinder for β whose closure avoids the authentic endpoint {π}, and append the digits of ξ=Σ_{j≥1}16^(−2^j). The resulting β equals a rational offset plus 16^(−k)ξ for a finite prefix of length k. Its irrationality exponent is exactly two. The lacunary expansion formula for ratios nⱼ₊₁/nⱼ≥2 gives μ(ξ)=limsup nⱼ₊₁/nⱼ=2. Rational affine changes with nonzero slope preserve μ by transporting rational approximants and their denominators. [Bugeaud–Krieger–Shallit, equation (1)](https://doi.org/10.4064/aa149-2-7)

From position k onward the only nonzero digits are 1 at n=k+2^j. Away from these positions yₙ≤1/240. At them yₙ→1/16. Their annular coordinate n/4^floor(log₄ n) tends to 1 along even j and to 2 along odd j. By the genuine packet offset estimate Eₙ=(√π/16)/√(n/4^floor(log₄ n))+o(1), Eₙ>yₙ at *every* sufficiently late clock. At the isolated digits this uses √(π/2)>1. Therefore

    wₙ=0 at each sufficiently late k+2^j,    wₙ=15 everywhere else late.
    #{n≤N : wₙ≠15}=log N/log 2+O(1).

The [earlier unconditional logarithmic reset bound](../ordinal_disclosure/WINDING_DIGITS.md) is attained at μ=2 inside every finite observed fiber of this real-seed family. The example passes even the smallest possible irrationality exponent for an irrational endpoint and defeats positive reset density. Its altered seed depends on the initial fiber. The comparison changes the real seed. It leaves the four taps intact and can change rational or p-adic state measurements available to a stronger observer. The same fixed zero seed is required for a π theorem. To advance R0 one must exclude β={π} from A₀ using arithmetic of that single source. R0 alone would supply the first Fourier saving.

**Status.** The finite fiber, conditional law, dimension spectrum and explicit rival are deductions for the stated offset and observation policy. The probe uses exact rational packet states to check fibers, future probabilities and a wrong-winding control. It also exercises the sparse rival on late clocks using certified π enclosures. A single changed-seed endpoint compatible with every genuine byte would contradict the shrinking-fiber result. The law of inferential dichotomies requires the observer to declare which of the two source families is admissible before inferring a normality verdict. [Exact probe](anchored_rivals.py) · [Receipt](anchored_rivals_receipt.json)
