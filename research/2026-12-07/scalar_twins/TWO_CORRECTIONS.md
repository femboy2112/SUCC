# The chronological corrections can be read in both directions

Use zero-based BBP clocks k, lane addresses j=1,4,5,6 and row carry 16. Keep the reciprocals (8k+j)⁻¹ and the signs. Normalize the numerators (4,−2,−1,−1) to (1,−1,−1,−1). Four consumer edges remain active at every clock. The two corrections needed for literal replay are +3 on lane 1 and −1 on lane 4. With an optional reinjection bit on each edge write

    aₖ=3/(8k+1),     bₖ=1/(8k+4),
    dₖ=aₖ uₖ−bₖ vₖ,     (uₖ,vₖ)∈{0,1}².

Thus the restored output is the signed-unit endpoint plus Z=Σₖ₌₀^∞16⁻ᵏ dₖ. The ordinary BBP table uses both bits at every clock. Its side program is constant; it does not need an incompressible chronological tape. The results below address independently variable interventions on these same two edges. Setting all numerator magnitudes to one can change the minimal rank of the evaluated kernel; [the pole classification](LANE_RIGIDITY.md) distinguishes that rank from consumer incidence.

## The real endpoint reads interventions from earliest to latest

At clock k the ordered possible corrections are −bₖ, 0, aₖ−bₖ, aₖ. Their least separation is bₖ since aₖ>3bₖ. The diameter of every program's remaining tail, in local units at k, is

    Tₖ = Σ_{l≥1}16⁻ˡ(aₖ₊ₗ+bₖ₊ₗ) < 4bₖ/15.

Indeed aₖ₊ₗ<3bₖ and bₖ₊ₗ<bₖ. Two programs first differing at k therefore yield endpoint corrections separated by at least (11/15)16⁻ᵏ bₖ. At each stage subtract the already decoded digits and check which of four disjoint translated tail intervals contains the residual. Even with finite endpoint uncertainty smaller than the gap, there is at most one possible prefix through that clock. The bound is uniform over all future choices. Conversely a change confined to the v-bit at clock k changes the endpoint by just 16⁻ᵏ bₖ. Thus the worst-case precision scale is sharp up to an absolute factor. After taking the fractional part, the first u-bit becomes invisible because a₀=3. These are the only aliases: the v₀ shift is 1/4 and its remaining total tail diameter is <1/15; after the first clock the complete tail lies in a real interval of width <1/15. Hence equality modulo one forces all other bits to agree. This statement applies to the completed endpoint, with the common baseline known.

The set of these real outputs has Hausdorff dimension 1/2. More precisely its Hausdorff measure for the small-radius gauge g(r)=√(r log(1/r)) is finite and positive. A length-N cylinder has diameter comparable to 16⁻ᴺ/N by the tail estimate and its first undisclosed v-bit. Distinct length-N prefixes are separated by at least a constant times the same scale by the first-difference bound. There are exactly 4ᴺ cylinders. The cover gives the finite upper estimate because 4ᴺg(16⁻ᴺ/N) is bounded. Under independent fair bits, a ball at that scale meets a bounded number of cylinders of mass 4⁻ᴺ. Consecutive scales have bounded ratio, giving the lower estimate by the mass distribution principle. The usual dimension-1/2 Hausdorff measure is zero. These statements quantify how many corrections the endpoint can hold, independently of digit normality.

## The unwrapped arithmetic state reads the same interventions backward

Set D₀=0, Dₖ₊₁=16Dₖ+dₖ for the raw difference between the edited and unit runs. Rₖ=4Dₖ has odd denominator, so residues at powers of two are defined by modular inversion of that denominator. It obeys

    Rₖ₊₁=16Rₖ+Aₖuₖ+Bₖvₖ,
    Aₖ=12/(8k+1),     Bₖ=−1/(2k+1).

At clock k+1 the parity of Rₖ₊₁ reads vₖ. Subtract Bₖvₖ; the parity after division by four reads uₖ since Aₖ/4 is odd. Subtract both and divide by 16 to expose the preceding state. The last L pairs can be decoded from **4L−1 low bits** of a single native register, with the end clock known. Each backward step uses three low bits and consumes four precision bits, except for the final decision. This depth is necessary in the worst case: toggling only the oldest u-bit of the window changes the final R by a number of 2-adic valuation 4(L−1)+2. Its first detectable bit is consequently number 4L−1 counted from one. The precision statement measures a contiguous low-bit port, not Shannon entropy. Two arbitrary intervention bits per clock have only 2L bits of unstructured payload.

Thus a discarded real fractional integer can stay recorded in the dyadic history, and the precision needed to recover it increases exactly with its age. An exact clock, a declared baseline and a choice of readable register are part of the result. [Exhaustive finite schedules, origin alias and precision mutations](two_corrections.py)
