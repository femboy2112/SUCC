# Every infinite winding tape occurs after a finite BBP observation

Fix the original critical packet, a realizable finite byte record with seed fiber I, and a future start B such that 16^(B−1)|I|≥2. Then **every infinite hexadecimal tape** occurs exactly from B as the winding residues of some real-seed continuation agreeing with the bytes. The entire original future forcing and polynomial cutoff schedule are retained. The real seed can vary with the desired tape. The zero-seeded source retains its one prescribed future.

An arbitrary sequence of quantizers can lose tapes at the endpoints of its half-open cells. For this BBP packet a specific arithmetic property removes that obstruction. The reduced denominator of Vₙ contains each prime congruent to one modulo four in an interval of length asymptotic to 4n. This prevents any one comparison seed from returning to a quantizer endpoint infinitely many times.

## The prime dividing the shifted integral

Write M=4n−floor(log₄ n). The rational state satisfies

    Vₙ = ∫₀¹ (16ⁿ−x^(8n)) P_M(x) dx,
    P_M(x) = (1/4) Σ_{j=0}^{M−1} x^j ((1−x/2)^(j+1)−(x/2)^(j+1)).

The shell construction and coefficients are given in the [critical packet proof](../ordinal_carrier/CRITICAL_PACKET.md). The polynomial P_M has dyadic coefficients and degree at most 2M−1. Its power series through degree M−1 agrees exactly with the infinite packet: the omitted terms all start in degree at least M. Summing the two geometric series at zero gives [the literal four-tap kernel](../../2026-10-26/OILY_TOTIENT_THIRD_SHADOW.md),

    R(x)=(4−2x³−x⁴−x⁵)/(16−x⁸).

Let p be a prime in (8n,8n+M). The first integral uses denominators no larger than 2M≤8n. The second uses 8n+1 through 8n+2M≤16n, so p is the unique denominator in either integral divisible by p. It occurs at degree d=p−8n−1<M. For p≡1 mod4, d≡0 or 4 mod8. Hence c=[x^d]P_M equals respectively 4/16^(floor(d/8)+1) or −1/16^(floor(d/8)+1). Its numerator is coprime to p. In p-adic arithmetic pVₙ≡−c mod p, and vₚ(Vₙ)=−1 exactly. For p≡3 mod4 the coefficient is zero and vₚ(Vₙ)≥0, defining a hostile residue-class check on the same interval.

By the prime number theorem for the fixed progression 1 mod4, the sum of log p over this interval with p≡1 mod4 equals 2n+o(n). This uses θ(x;4,1)=x/2+o(x) in the convention without a prefactor and M=4n+O(log n). In particular there is such a prime >8n at every sufficiently large n, and the logarithm of the odd part of the reduced denominator of Vₙ is at least 2n+o(n). [MIT 18.785, Problem Set 9, Problem 5](https://math.mit.edu/classes/18.785/2021fa/ProblemSet9.pdf)

## Finite repairs give an exact infinite continuation

Use the start-phase t={16^(B−1)s} for the seed displacement. A phase t∈[0,1) produces winding symbol at the jth future tick

    w_{B+j}(t)= floor(V_{B+j+1}+16^(j+1)t) mod 16,     j≥0.

An endpoint or seam at this tick is a t where the argument is an integer. Such t is rational. Conversely, write t=a/q in lowest terms. If this tick is a seam, the odd denominator of V_{B+j+1} must divide q. At every sufficiently large m=B+j+1 there is a cancelling obstruction p in the certified interval, in particular p>q. Thus *every* start-phase has only finitely many seams over its whole future. No bound on the last seam uniform in t is needed.

Take any infinite tape. By [finite backward inversion](ANCHORED_RIVALS.md) every finite prefix has at least one realization. Choose a realization for each length and extract a convergent subsequence on the circle with limit t*. Refine to equality with t* or convergence from one side in a local circular coordinate. At every fixed tick away from a seam the emitted digit is continuous at t*. The target and actual t* tape therefore agree at all sufficiently late ticks, as the total number of seams for t* is finite. Choose J after their last disagreement. Fix the terminal phase {16^J t*}. The finite inverse-word bijection realizes the desired first J digits with exactly this terminal phase, giving a phase t′. Every later value agrees with the canonical t* continuation. Thus t′ realizes the infinite tape exactly. The projected interval 16^(B−1)I contains a full turn in its interior and supplies a lift of t′ in the interior of the retained byte fiber. This step uses compactness to supply a limiting seed. The finite word decoder and the all-F witness below give explicit computations. No procedure computing a real seed from every possible infinite input tape with a prescribed convergence rate is implied. Moreover each one-tape fiber has Hausdorff dimension zero: its first L windings constrain the start phase to at most L+1 ordinary radix cylinders of length 16⁻ᴸ, by the inverse-branch partition in the finite observer proof. Lifting through a fixed finite initial gap only multiplies this covering count by a constant.

In particular if the prescribed tape and π have opposite normality verdicts, the recovered phase gives a genuine alternative endpoint in the real-seed family. For a changed endpoint, the same [winding entropy proof](../ordinal_disclosure/WINDING_DIGITS.md) applies: the exact packet error Eₙ is the same and the phase still advances by multiplication by 16. The normality verdict on the original zero seed remains open. The half-open convention matters. Replacing all P_M by the fixed zero polynomial gives Vₙ=0, so the outputs become the canonical hexadecimal expansion. Every finite run of F exists but the infinite tape FFFF… has no realization in [0,1). Zero is a seam at every tick. This control has the same forward per-digit permutation and uniform finite word probabilities.

## A finite rational witness whose infinite witness leaves ℚ

Consider the tape that is F forever after a given tick. A sufficiently late winding with residue F must be the integer winding 15, by the packet lift bounds. In the [true digit and carry identity](../ordinal_disclosure/WINDING_DIGITS.md), hₙ=15−16eₙ+eₙ₊₁, the two unequal choices for the adjacent carry bits would give an impossible digit −1 or 16. Thus the carry is constant on the infinite F tail. Carry zero would require all authentic digits to be 15, impossible for a canonical fractional phase in [0,1). Carry one gives all digits zero, hence phase exactly zero at the start of the late tail. Conversely zero phase emits F whenever 0<Eₙ₊₁<1. Inverting a finite prefix now fixes its preimage uniquely at B. An eventually-F winding tape has a terminating hexadecimal completed endpoint at B.

Every rational comparison seed s has irrational endpoint {π+s} and irrational phase at each tick. It therefore fails to realize this infinite tape. Every finite F word can nevertheless be realized by a rational seed that matches the retained bytes and arbitrarily many specified fixed-place congruences at every time, by [the rational rival theorem](ANCHORED_RIVALS.md). The coherent infinite witness exists among the real seeds. This sharp change in the admissible witness set is independent of the unknown normality verdict for π.

## One sequence of rational histories viewed at every place

In the normalization above the displacement s is added at clock one. The original recurrence written from clock zero has initial displacement s/16. Fix the byte anchor, take B sufficiently late, and lift the phase y_B=0 to an interior s* of its real fiber. Then π+s* is a terminating hexadecimal rational and s* is irrational. This refines the comparison of real and local computations in [the concurrent adelic work, PR #725](https://github.com/femboy2112/SUCC/pull/725).

For each L take a nonzero rational s_L with vₚ(s_L)≥L for the first L primes and

    0 < s_L−s* < 16^(−(B+L))/32,

shrinking the right side further to stay in the byte fiber. The rational grid from [the finite-place construction](ANCHORED_RIVALS.md) supplies such points in any open interval. Each s_L gives F for the first L windings from the *same* B. Indeed at the zero-phase orbit Vₙ₊₁+16ⁿs* equals an integer minus Eₙ₊₁ for n≥B, where 1/32<Eₙ₊₁<1/8. For B≤n<B+L the perturbation 16ⁿ(s_L−s*) lies strictly between 0 and 1/32, so it preserves that integer floor. Its low digit is F. At each fixed prime the initial displacement tends p-adically to zero, as does the shift 16ⁿ⁻¹s_L of the raw state at every fixed n. At clock zero the dyadic valuation of s_L/16 loses four bits, which preserves the limit.

Thus in the unrestricted coordinatewise topology the diagonal rational displacements converge to (s*,0,0,…) in ℝ×∏ₚℚₚ. They do not converge to this point in the restricted adelic topology. Choose a real neighborhood of s* disjoint from the integers. Its product with ∏ₚℤₚ is an adelic neighborhood of the proposed limit containing no diagonal rational, since a rational integral at every prime is an integer. Every sufficiently late s_L is nonintegral in the ordinary sense, but its reduced denominator avoids the first L primes. The sequence can meet each fixed finite bank while sending the denominator beyond its view. [Restricted product and diagonal embedding, MIT 18.785, lecture 25](https://math.mit.edu/classes/18.785/2025/LectureNotes25.pdf)

**Validation.** The probe verifies every eligible prime and its opposite residue control over selected genuine clocks through 96, including the two grade boundaries. The predicted pVₙ residue uses the original kernel series, independently cross-checked against a finite binomial coefficient sum and exact integrated states. Two rational phases are placed at actual seams. The probe checks left itineraries, directly edits the finite prefix by inverse branching, and certifies exact agreement of the forward phases from their common terminal clock onward. The prime theorem and compactness are needed for the infinite claim. [Probe](winding_surjection.py) · [Receipt](winding_surjection_receipt.json)
