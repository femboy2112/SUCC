# Which BBP weights does a scalar-normalized twin have to remember?

At zero-based clock k the four addresses are 8k+j with j in {1,4,5,6}. A common clock generates all four denominators. With c=(4,−2,−1,−1) the injected row is r(k)=Σⱼ cⱼ/(8k+j). The unwrapped state starts at U₀=0 and advances by Uₖ₊₁=16Uₖ+r(k). Its completed value in the BBP summation convention is π=lim 16⁻ᵏUₖ₊₁. Some linked notes index the update by its destination n=k+1, so lim 16⁻ⁿUₙ there is π/16. [Bailey, Borwein and Plouffe, original formula](https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/19970009337.pdf)

| Scalar or operation | Computational dependence | What a replay needs |
| --- | --- | --- |
| Denominator 8k+j | One clock and a fixed lane label | Keep the event address. Replacing neighbouring reciprocal values by one number can destroy rank. |
| Numerator cⱼ | One constant per lane | With the signs retained, restore +3 on lane 1 and −1 on lane 4 before division. Both corrections are on at every authentic clock. |
| Row gain | One at each authentic clock | A time-varying change common to the four lanes preserves their ratios. Retain the gain or the lost row injection for exact replay. |
| Feedback factor 16 | One per elapsed update | At destination clock N, an injection error at k carries the multiplier 16^(N−k−1). |
| Readout | Sum of lanes, followed by the declared observation | An integer disappears under a fractional readout and remains available to the unwrapped register. |

### Exact equivalence and a discriminating mirror

A coordinate change can run the authentic computation even with unit injections. If Lₖ is the vector of unweighted lanes after k events, Dₖ=diag(8(k−1)+j) for k≥1 and Bₖ=DₖLₖ, then the transport from Bₖ to Bₖ₊₁ is 16Dₖ₊₁Dₖ⁻¹ and the output at k is cᵀDₖ⁻¹Bₖ. Set the first unit injection directly from the zero seed. For arbitrary interventions, each unit vector input is replaced by the same intervened input. The weights have moved onto the transport and readout arrows. Two concurrent drafts work out the lane-state and whole-history versions, building on the seed-intervention and prime-envelope results. [Unit-injection transport, #730](https://github.com/femboy2112/SUCC/pull/730) · [Causal history conjugation, #731](https://github.com/femboy2112/SUCC/pull/731) · [Seed interventions, #728](https://github.com/femboy2112/SUCC/pull/728) · [Operator and prime envelope, #729](https://github.com/femboy2112/SUCC/pull/729)

A different question is how far an observer can follow a genuinely changed source. Make the four signed numerators have unit magnitude and the incidence is intact, but the coefficient-Hankel rank rises from four to eight. If that rank must stay four there are exactly two real choices up to scale. The mirror (4,2,−1,1) has the same singular values on every finite coefficient-Hankel section as the authentic kernel. One orientation bit distinguishes them after the scale is fixed. At clock 17 the prime principal parts at 37 and 73 agree across these two runs. At 43 the residues of 43U₁₇ modulo 43 are 34 and 26, respectively. [Classification of the fixed-weight mirrors and prime discriminator](LANE_RIGIDITY.md)

| What the observer retains | What can be recovered or changed |
| --- | --- |
| Clock and two switchable numerator corrections | The unwrapped real endpoint decodes from the oldest switch forward. The low 4L−1 bits of a dyadic register decode the last L switch pairs in reverse. Fractional observation loses exactly the first lane-1 switch. [Proof](TWO_CORRECTIONS.md) |
| A normalized clock-by-lane matrix approaching one in each cell | Four signed moments recover the weights. A cubic truncation keeps rank four and first visibly diverges after 5 log₁₆ N+O(1) ticks from an authentic restart at N. [Cauchy normalization and precision](CAUCHY_CLOCK.md) |
| Lane ratios, all clock-by-lane minor signs and all odd prime principal parts | These survive a common positive row multiplier at sparse gates. Almost every independent fair setting produces a hexadecimal normal comparison endpoint for each fixed starting value, including π. [Construction and proof](SPARSE_NORMALIZATION.md) |
| The whole gate pattern and the corrected output | Synchronized addition of the paired displacement recovers the original at every time. Its normality question becomes a question about dependence between two individually normal streams. [Pairing and entropy](PAIRED_NORMAL_STREAMS.md) |

### Where a genuine π bias could survive

Write X=π−Z for the changed endpoint and Z for the correction from the *same* gate tape. For an appropriate computable tape both X and Z are normal in base 16. At every clock n their circular sum is the original phase {16ⁿπ}. In the joint Fourier test with integer frequencies (a,b), the correction appears with multiplier b−a. The sparse-clock estimate cancels every off-diagonal test. The diagonal test is exactly the original Fourier test, including at finite depth. This gives a timing discriminator. Adding the correction with any fixed nonzero clock offset yields a provably normal output. Restoring the proper radix gain puts the reading back on the diagonal. [Integer filter theorem](PAIRED_NORMAL_STREAMS.md#which-replay-timings-can-still-see-a-bias)

If μ is any subsequential prefix law of the original phase, the shared information rate of the two streams in the corresponding stationary limit equals 4−h(μ) bits per clock, where h is entropy in base-two units. Base-16 normality of π amounts to this rate vanishing for every such limit. Establishing that vanishing requires an estimate for the authentic coefficients. Merely checking marginal digit frequencies, reconstructibility or matching ranks cannot decide it. This realizes the proposed information-conservation question with two specified records and a specified common clock. [Proof and finite bias witness](PAIRED_NORMAL_STREAMS.md) · [Earlier observer-relative counterexamples](../observer_rivals/README.md) · [Inferential complements and the possibility space](../../../docs/LAW_OF_INFERENTIAL_DICHOTOMIES.md)

### Precision and program cost

- The fair one-bit clock family has a sharp universal spacing threshold on annuli 16ᴶ≤k<16ᴶ⁺¹. Taking dⱼ=ceil(√J) makes the gate density tend to zero while leaving arbitrarily many live gates per logarithmic window. Freezing the quadratic payload within each annulus defeats the construction from baseline zero. [Spacing threshold](GATE_THRESHOLD.md) · [Effective selection and lookahead bounds](COMPUTABLE_MASK.md)
- Giving those same sparse clocks larger integer alphabets fills an entire interval. Any fixed authentic prefix can precede either a computable normal endpoint or a rational one. Covering an interval costs four bits of available program capacity per physical clock to leading order. The one-bit construction for a single normal comparison needs only a vanishing rate. [Capacity theorem](PROGRAM_CAPACITY.md)
- With independent common row gains at every clock, finite alphabets distinguish a full-dimensional null set from an interval. Changing only one lane at arbitrarily sparse clocks instead can match prescribed finite real and prime-place precisions by paying denominator height. [Finite alphabets and row scaling](ROW_SCALAR_RANGE.md) · [Single-lane construction and height cost](SPARSE_SCALAR_TWINS.md)

### Reproducing the evidence

Each of the ten proof notes links its Python probe. From the repository root run, for example, `python research/2026-12-07/scalar_twins/paired_streams.py` and compare stdout with `paired_streams_receipt.json` in this directory. Each probe has a corresponding JSON receipt. They exercise exact finite identities, cutoff effects and deliberately altered inputs. The statements at infinite depth rely on the arguments in the notes.

A [continuation on retained zero readings](../j0_observer_disclosure/README.md) identifies the original kernel with two rational trials in an explicit quadratic family. It also gives the clocked intervention that learns the paired decoder and the ambiguity that persists with different lag choices.
