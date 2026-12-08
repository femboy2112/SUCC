# A sharp stability threshold selects the authentic quarter-turn

Start with the specified inverse problem in [The missing third lane](NULL_BBP_LANES.md). Its inputs are an equal-endpoint quadratic radial trace, its first two measured coefficients, a readout in the span of its angular and radial differentials, a zero terminal response and H(0)=4. These leave the free parameter a>1/4 and the observable

    qₐ=1−t+at²,   Nₐ=1+(a−1)t²,   Hₐ(t)=4(1−t)/(Nₐ qₐ).

The **native observer** sees the actual four-lane projective coordinate γ(t)=(t³,t⁴,t⁵), after division by its first lane. The singular origin of this coordinate is t=0. The Cayley neutral endpoint is t=1. These observations play different roles. Pose a trial on the original readout coordinates: how large can a change in H be for a given change in γ?

**Theorem.** Within the above model the following tests pick out exactly the same parameter.

- For some β>2/3, there are finite L and δ>0 such that |Hₐ(t)−4|≤L‖γ(t)−γ(0)‖∞^β for 0≤t<δ.
- Hₐ is a locally Lipschitz function on the native curve at the origin, including all nearby pairs of points.
- Hₐ is a rational function of the three native channels with a denominator nonzero at the origin (over the coefficient field).
- The lane at address 3 vanishes, the angular displacement is a quarter-turn, and the resulting completed value is π. These select a=1/2.

For 0≤t≤1 the measured distance from zero is exactly t³. Long division gives Hₐ(t)=4+4(1−2a)t²+Oₐ(t³). Thus every rival a≠1/2 satisfies the pointwise bound at β=2/3 and fails for every larger β. Its native change per unit displacement diverges as 4|1−2a|/t. In fact every rival is locally 2/3-Hölder on all nearby pairs: |H′(t)|≤C t, and |t²−u²|≤|t³−u³|^(2/3). For the true response H(t)=4−2t³+O(t⁴), H′(t)=O(t²); integration between two parameters gives a uniform Lipschitz bound from |t³−u³|. The nonzero cubic coefficient also gives sharp pointwise exponent one there. An observer granted the normalized coordinate t sees all these rational functions as smooth. The distinguishing test uses the native metric.

For rational descent, the earlier projective calculation identifies the native algebra as k[t³,t⁴,t⁵]=k+t³k[t] over the real or rational coefficient field k. Any quotient with denominator nonzero at zero has zero linear and quadratic Taylor coefficients. Conversely for a rational function U/V regular at zero with those coefficients zero, multiply U and V by the quadratic Taylor polynomial of 1/V. The new denominator is 1+O(t³) and the new numerator is constant+O(t³). Both are native polynomials. This proves the algebraic equivalence. The [angular reconstruction](NULL_BBP_LANES.md) identifies [t²]Hₐ=8a cos θₐ. The apparatus can therefore apply the stability or algebra test without supplying π, an angle or a normality verdict.

## What finite uncertainty buys

For the compact trial bank 1/3≤a≤1 at 0<t≤1/2, a measured consistency inequality |Hₐ(t)−4|≤L t^(3β)+ε implies

    |a−1/2| ≤ (L t^(3β−2)+ε/t²)/8 + t/3.

Here ε accounts for the whole error in the contrast. To prove it use
(Nₐqₐ)(Hₐ−4)/(4t²)=1−2a+(a−1)t−a(a−1)t² with 0<Nₐqₐ≤1 and (1−a)t(1−at)≤2t/3. For β=1, if the rational trial denominator is at most B, take t=1/[4B(L+1)] and ε≤t²/B. The displayed bound is strictly less than 1/(2B), forcing exact equality to 1/2. Such a one-scale exclusion requires an independently declared L and error bound. No finite collection of nonzero-scale measurements with positive uncertainty isolates 1/2 among unrestricted real trials. Hₐ(t) depends continuously on a. A source with a free infinitesimal change in a can survive those tests. The proof of stability uses arbitrarily fine scales.

## A different source class defeats the inference, and one extra port resolves it

In the fixed-support four-lane model let P=4−2t³−t⁴−t⁵ and Pₑ=P+e t³(1−t)². Small positive rational e retains the four signs and addresses, the endpoint null, its slope and the native Lipschitz response. The true additive change in the completed value is

    16e∫₀¹ t³(1−t)²/(16−t⁸) dt > 0.

These are counterexamples if the radial and angular model assumptions are dropped. With the first numerator, endpoint value and slope calibrated, every perturbation on the original four addresses has exactly this form. Its kick at clock k differs by precisely

    e [1/(8k+4)−2/(8k+5)+1/(8k+6)] = 2e/[(8k+4)(8k+5)(8k+6)].

Thus the real endpoint changes with known sign; four times the single-clock difference has binary valuation v₂(e) at *every* clock. The observer can remove the remaining hypothesis by one calibrated binary measurement at sufficient precision given a height bound, or a known denominator together with a magnitude bound. Alternately positive rational fits to the original complete differential obey [the residue classification](RESIDUE_RECONSTRUCTION.md). These distinguish a model-selection theorem from a verdict about the arithmetic frequency of the selected digits. [Exact rational finite-scale tests](native_sensitivity.py) · [Three-port versus all-clock precision theorem](FINITE_BINARY_OBSERVER.md)
