# One sparse scalar can change the endpoint while preserving every lane minor

Write b=16, xₙ=8n−8, J=(1,4,5,6), c=(4,−2,−1,−1). The literal source starts at U₀=0 and computes Uₙ=16Uₙ₋₁+Σⱼ cⱼ/(xₙ+j). Its endpoint is α=lim 16⁻ⁿUₙ=π/16. The comparison machines use exactly these address computations, four divisions, additions and feedback arrows. Only the numerator at j=1 can change, at a prescribed subsequence of clocks. A time-dependent rational scalar is an input to those machines. Certifying the four *constant* numerator formulas would immediately distinguish them.

## Clock, precision and cost theorem

Fix any increasing infinite sequence of editable clocks n₁,n₂,…, however sparse, and positive numerator tolerances εᵢ≤1. They can decay faster than any specified asymptotic order. Choose an increasing bank of finite prime sets Sᵢ exhausting the primes and let Mᵢ=∏ₚ∈Sᵢ pⁱ. A finite initial protected bank and desired precision can be included from the first stage by enlarging Mᵢ. There is a nonempty open interval about α such that **every** target β in it is the completed endpoint of a comparison machine with all of the following properties.

* The zero seed, three literal lanes and all unlisted clocks are unchanged. At each listed clock the change Δcᵢ in the positive lane satisfies |Δcᵢ|<εᵢ.
* For each fixed p, the difference of the raw states tends to zero in ℚₚ as the clock grows. The numerator changes also tend to zero there. Both machines can still have nontrivial principal parts at p; their eventually vanishing difference specifies the precision retained.
* The reduced denominator of each Δcᵢ involves at most two primes supplied by two consecutive stages. Each newly chosen prime is used as a denominator in at most two stage corrections. At every intermediate clock the normalized cumulative endpoint change has denominator a power of at most one such prime.
* All ordered square minors of the infinite clock-by-lane scalar table have the same nonzero signs as in the literal source. In particular every finite row and column selection has the same rank.

For the construction first tighten εᵢ, if needed, to at most 1/[2(8nᵢ(nᵢ+1))³]. Write dᵢ=8nᵢ−7, tᵢ=εᵢ/(4dᵢ·16^(nᵢ)) and D=β−α. Require |D|<t₁. Put C₀=0. At stage i choose a new prime ℓᵢ outside Sᵢ and all previous denominator primes. Choose a rational Cᵢ=Mᵢ aᵢ/ℓᵢᵉ with

    |Cᵢ−D| < min(tᵢ,tᵢ₊₁,2⁻ⁱ).

This is an ordinary dense real grid as e increases. A choice different from Cᵢ₋₁ can always be made. Computable targets and schedules with computable positive tolerances admit an algorithm using strict rational interval comparisons. Now write

    Δcᵢ = dᵢ 16^(nᵢ) (Cᵢ−Cᵢ₋₁).

The previous stage approximated D to the current budget, so |Δcᵢ|<εᵢ. The forced difference at the tap-sum node is Δcᵢ/dᵢ. Telescoping the actual zero-seed recurrence gives exactly

    U′ₙ−Uₙ = 16ⁿ Cᵢ            for nᵢ≤n<nᵢ₊₁.

Dividing by 16ⁿ and letting n increase proves the endpoint claim. The raw-state difference has vₚ≥i for each p∈Sᵢ there. At stage i≥2 each p∈Sᵢ₋₁ has vₚ(Δcᵢ)≥i−1. Multiplication by the integer dᵢ·16^(nᵢ) cannot introduce denominator primes. These statements prove the place and support claims.

The interval contains a rational target and a known hexadecimal normal target sharing an arbitrarily long prefix of α. Choose a sufficiently deep radix cylinder in the interval. Take a terminating endpoint in that cylinder and, separately, a prefix in the same cylinder followed by the consecutive positive integers written in hexadecimal. The latter is normal by the arbitrary-base concatenation theorem of [Copeland and Erdős](https://users.renyi.hu/~p_erdos/1946-01.pdf). Consequently the two sparse scalar twins have proven opposite normality verdicts regardless of π's unknown verdict. Finite rational tap changes alone alter the endpoint by a rational translation and preserve base-16 normality, as proved for rational shifts in [the earlier finite splice construction](../observer_rivals/RATIONAL_SPLICES.md). Infinite scalar precision and access to the prescribed target are part of this construction. A native BBP computation supplies neither counterfactual target.

## Why even the oriented minors survive

Change column signs once to make the unperturbed table positive. Every original k×k minor is positive by the Cauchy determinant formula,
det(1/(xᵢ+yⱼ))=∏ᵢ<ᵣ(xᵣ−xᵢ)∏ⱼ<ₛ(yₛ−yⱼ)/∏ᵢ,ⱼ(xᵢ+yⱼ), times the product of the positive numerator magnitudes. Only one column can differ. For a minor containing address 1 its determinant changes, relative to its original value, by Σᵢ(Δcᵢ/4)Lᵢ with an index at every included row (zero at unchanged rows). By the ratio of the cofactor and full Cauchy determinants,

    |Lᵢ| = ∏_{y≠1} (xᵢ+y)/|y−1| · ∏_{r≠i} (xᵣ+1)/|xᵣ−xᵢ|.

Each first factor is at most 8nᵢ. Each second factor is at most 1+(xᵢ+1)/8≤nᵢ+1 since distinct row addresses differ by at least eight. Thus |Lᵢ|≤[8nᵢ(nᵢ+1)]^(k−1). Our choice of tolerance makes the total relative change at most k/8≤1/2, simultaneously for every row and column selection. Restoring native column signs proves the stated result.

The sixth-power protection scale for arbitrary independent row edits is sharp in order. Take all four columns and the four consecutive rows n,…,n+3. With only the first row's positive numerator edited, the signed leverage L of that entry is positive and grows on the order of n⁶ by the preceding product. Setting Δc=−4/L makes the determinant zero at size Θ(n⁻⁶), even though this entry remains positive for large n. A bare claim that any small positive reweighting preserves all ranks would fail this exact control.

## Where the hidden information lives

For any nonzero reduced numerator perturbation a/h, requiring vₚ(a/h)≥kₚ at a protected finite bank and |a/h|<ε forces h>(∏pᵏᵖ)/ε. The product divides a; the estimate follows immediately. Thus reducing the differential in both real and finite-place coordinates *increases* the denominator required to carry it. If all scalar denominators are constrained to a **fixed finite set** of prime factors, eventual integrality at those factors and εᵢ→0 force Δcᵢ=0 eventually. Literal integer numerators have the same rigidity already at |Δcᵢ|<1.

For an unwrapped pair of state histories, replay at a single edited tap uses exactly

    Δcₙ = (8n−7) [(U′ₙ−Uₙ)−16(U′ₙ₋₁−Uₙ₋₁)].

The same operation on circle phases recovers Δcₙ/(8n−7) modulo one. If its magnitude is known to be below 1/2, the centered representative fixes it exactly given exact phases. A finite-resolution recording requires a precision budget.

A digital version makes the cost of universal control transparent. Prescribe arbitrarily large integer cutoffs hᵢ≥nᵢ increasing strictly. At stage i, replace the ordinary endpoint digits in positions hᵢ+1,…,hᵢ₊₁ by a desired word, with integers Tᵢ and Aᵢ the new and old length-Lᵢ words, Lᵢ=hᵢ₊₁−hᵢ. Inject the single dyadic numerator

    Δcᵢ = dᵢ 16^(nᵢ−hᵢ₊₁) (Tᵢ−Aᵢ).

The endpoint correction is exactly 16^(−hᵢ₊₁)(Tᵢ−Aᵢ). The disjoint blocks telescope digitwise; choose a canonical target tail. Its numerator edit has magnitude less than dᵢ16^(nᵢ−hᵢ), arbitrarily small for a long guard. Given the old word, all 16ᴸⁱ possible target words produce different values at this scalar. A fixed-length lossless code for that universal choice needs at least 4Lᵢ bits. A single predetermined BBP computation carries no such arbitrary-message lower bound. Unlike the growing-place construction, these dyadic edits generally change the binary denominator. Determining the original and requested block uses those far digits or an algorithm for them; advancing their effect to an earlier tap does not give a causal digit oracle.

**Scope and provenance.** [#725](https://github.com/femboy2112/SUCC/pull/725) maintains the authentic odd denominator envelope and a binary successor isometry by a clockwise Newton construction. [#727](https://github.com/femboy2112/SUCC/pull/727) prescribed finite winding words by changing a seed while retaining all forcing. The result here keeps the zero seed, permits fresh rational numerator denominators, confines all edits to one lane on an arbitrarily sparse schedule with prescribed magnitude, and controls every Cauchy minor. Coordinatewise limits have no implied uniformity over all primes. Normality of the exact constant-numerator source remains open. [Exact calibration and hostile rank control](sparse_scalar_twins.py) · [Receipt](sparse_scalar_twins_receipt.json)
