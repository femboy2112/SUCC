# Read the last causal change in the denominator of a real approximation

At genuine clock n let Xₙ=16ⁿ⁻¹π and let Vₙ be the rational critical packet. Define the integer Bₙ=floor(Vₙ)+1, the rational approximation Aₙ=Bₙ/16ⁿ⁻¹, and the signed real displacement uₙ=Xₙ−Bₙ. The packet alone computes Bₙ and Aₙ. Its analytic error Eₙ=Xₙ−Vₙ lies in (1/32,1/8) eventually, so Eₙ−1≤uₙ<Eₙ. Put cₙ=Kₙ−15, where Kₙ is the integer winding obtained from two consecutive packet bytes. For every sufficiently late n,

    Bₙ₊₁=16Bₙ+cₙ,     uₙ₊₁=16uₙ−cₙ,     Aₙ₊₁−Aₙ=cₙ/16ⁿ,     −15≤cₙ≤2.

These follow by subtraction. Both signed updates have the same measured input. At a reset cₙ≠0 one has |uₙ|>1/512, since |cₙ+uₙ₊₁|≥1−|uₙ₊₁|>1/32. At a quiet step the displacement expands by 16 in real magnitude, and Bₙ contracts by 1/16 in 2-adic norm. [BBP winding and previous reset bound](../ordinal_disclosure/WINDING_DIGITS.md)

## One rational value, two directions of time

Take consecutive late reset clocks r<s. There are infinitely many by irrationality. On the entire integer interval r<n≤s the rational Aₙ is constant. Its reduced denominator Q and its real error are

    Q=16ʳ/2^v₂(cᵣ),       |π−Aₙ|=16⁻⁽ˢ⁻¹⁾ |uₛ|,        1/512<|uₛ|<1.

Indeed v₂(Bᵣ₊₁)=v₂(cᵣ)≤3; each quiet step adds four to the valuation. The reduced denominator increases strictly to a higher power of two at every reset. The single integer Q recovers the *exact last reset* r=ceil(log₁₆ Q). At the same clock, the real error recovers the next reset to within an absolute additive constant on a logarithmic scale. More precisely, throughout the interval,

    |uₙ| · |Bₙ|₂ = Q · |π−Aₙ| = 16^{−(s−r−1)} · 2^{−v₂(cᵣ)} · |uₛ|.

The small real factor early in the interval becomes the small 2-adic factor late in the interval. Their product is invariant until the next reset. No statistical independence of the two places of π is used. The pair (Bₙ,uₙ) also gives the exact genuine history coordinate Bₙ+uₙ=Xₙ at that clock.

The reset word generates a cofinal family of strong dyadic approximations. If an odd numerator p and Q=2ᵏ satisfy |π−p/Q|<1/(256Q) for sufficiently large k, put n=1+ceil(k/4). Then 16ⁿ⁻¹p/Q is an integer and differs from Xₙ by less than 1/32, since 16ⁿ⁻¹≤8Q. The half-open interval [Eₙ−1,Eₙ) contains (−1/32,1/32); only one integer can produce such a displacement. Hence Aₙ=p/Q. Conversely every plateau already supplies the two-sided error above. If μ₂ denotes the limsup of −log|π−p/2ᵏ|/log(2ᵏ) over reduced approximants as k→∞ (different from some conventions for a restricted exponent), then

    μ₂ = limsup over successive resets r<s of s/r.

The plateau error and denominator give exponent (s+O(1))/(r+O(1)); the limsup comparison also holds if it is infinite. Every exponent bounded above 1 by a fixed positive margin is captured by the 1/(256Q) test, and the infinite sequence of plateaus gives limsup at least 1. The analytic content is that the particular rational BBP packet enumerates all such good dyadic approximants. Long radix runs and restricted exponents already appear in the [November frontier](../../2026-11-15/pi_interference_atlas/FRONTIER_MAP.md). Exponents alone do not count the frequency of typical resets.

## Concentration at both places and an observable rotation

On any sequence of shells [N,2N) with N→∞, vanishing reset density is equivalent to the empirical law of (uₙ,Bₙ) converging to the point (0,0) in the product of the real line and the 2-adic integers. In fact either marginal concentrating at zero suffices. If resets have density tending to zero, for any fixed k all but a vanishing fraction of clocks have k quiet steps before and after them, by a union bound with O(k/N) endpoint cost. At those clocks |uₙ|<16⁻ᵏ and v₂(Bₙ)≥4k. Conversely |uₙ|>1/512 on each reset, and Bₙ₊₁ mod 16 is nonzero on precisely those clocks. This is an equivalent two-place description of a failure of the original R0 saving. A proof must control the distinguished source sequence.

At larger precision there is a direct way to rotate the comparison. With L future ticks the residue Bₙ₊L mod 16ᴸ, divided by 16ᴸ, is within circular distance 16⁻ᴸ of the *present* true phase. This follows from Xₙ=16⁻ᴸ(Bₙ₊L+uₙ₊L). Thus a single rational integer report stores the continuum coordinate at any desired resolution after the corresponding delay. Equivalently, on [N,2N), the mean of exp(2πihBₙ/16ᴸ) differs from the genuine present Fourier mean by at most 2π|h|16⁻ᴸ+2L/N for n−L sufficiently late. Choosing L=ceil(log₁₆ N) gives a fully specified growing integer observation. The [previous raw register result](../ordinal_disclosure/RAW_CARRY_DISCLOSURE.md) concerns a different port and a finite-shell clock decoder.

For the critical packet π is hexadecimal normal exactly when Bₙ becomes equidistributed in the 2-adic integers, meaning its residues modulo every fixed 2ᵃ approach uniform frequency. For the forward direction choose d=ceil(a/4). Normality makes {Xₙ₋d} Haar on every fixed positive-length portion of every power-of-four annulus, by subtracting prefix frequencies. Thus {Xₙ/2ᵃ} is Haar there as well, being the image under integer multiplication by 16ᵈ/2ᵃ. Subtracting Eₙ/2ᵃ preserves this conclusion over a full annulus or a partial annulus: partition the normalized clock n/4ʲ into short intervals on which the uniform profile Eₙ=D/√(n/4ʲ)+o(1) varies little, then let their size tend to zero. Uniform real phase gives uniform counts of floor(Vₙ)+1 modulo 2ᵃ using the 2ᵃ equal bins. Conversely, for any continuous test on the circle use the approximation by Bₙ₊L/16ᴸ at fixed L, take the clock average and then send L to infinity. The uniform residue grids converge to Haar. This gives equidistribution of {Xₙ} and hence normality. For the earlier real-place transport of packet equidistribution see [the critical packet proof](../ordinal_carrier/CRITICAL_PACKET.md). The present equivalence selects the low digits of the one integer Bₙ as a complete set of measurements. Haar equidistribution of that integer sequence remains open.

**Status.** Integer and real identities, denominator recovery and the two-place equivalences are deductions on the authentic BBP packet. They give neither a positive lower density of resets nor cancellation of the observed growing-conductor exponential sums. [Checks of genuine plateaus, strong dyadic approximants and an off-by-one mutation](approximant_probe.py)
