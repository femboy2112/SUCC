# What the free-rotor trace measures on the original BBP paths

This research branch extends [#761 at dea76c7](https://github.com/femboy2112/SUCC/pull/761) on its actual four-lane rational registers. It also uses the [#758 innovation](../opposed_green_reflection/DIAGONAL_DRIFT.md), the [parallel #759 trace and observer results](https://github.com/femboy2112/SUCC/pull/759) and the [#760 moving-prime and complementary-gauge comparison](https://github.com/femboy2112/SUCC/blob/6578d74d3fba4998d4dae30e40403003f7865d96/research/2026-12-08/dodeca_prism/THEOREMS.md). The last result controls a prime marginal; its unpaid cofactor estimate does not give a bound on the real arcs below.

Let a_k=16X_k, z_k=16X_k+10I_k be the ordinary and shuffled rational readings. Their signed empirical measure on B≤k<2B is σ_B. In this packet the target is base-16 (equivalently binary) normality of π. The original J_B=⟨σ_B,H⁻¹σ_B⟩→0 criterion is inherited. The upper bound for the actual scalar path discrepancy remains open.

## Three results closest to the normality question

1. **The shifted branch already samples normal points.** Every limiting law of z_k gives full measure to base-16 normal numbers under future digit iteration. Its overlap with the ordinary limiting law is exactly the latter's Haar component. Its total variation distance to the ordinary law equals the ordinary law's mass on nonnormal points. These are statements about limiting measures; each individual finite reading is rational. [Normal-points and total-variation theorem](SHUFFLED_NORMAL_POINTS.md) · [Quantitative clock filter](UNIFORM_CLOCK_FILTER.md)
2. **The ordinary path gives a one-step derivative test.** Its radix error shrinks automatically. Base-16 normality is equivalent to little-o rather than merely big-O of B⁻¹ᐟ² in a particular **quartic Bernoulli energy** of that error. The instrument needs two adjacent rational readings. An exact divided difference instead sweeps a positive probability along each true chronological segment. At order zero, O(B⁷ᐟ⁴) distinct overlapping ordered pairs on every late shell would suffice. Higher compensation can improve the approximation to π while making this overlap proof impossible. [Single-register gate](CRITICAL_SCALAR_RESPONSE.md) · [All-order calibration and endpoint correction](CHRONOLOGICAL_DERIVATIVE.md) · [Swept-arc identity and upper-bound target](SWEPT_ARCS.md)
3. **A nonzero bias forces a positive chronological echo.** A limiting rotor energy E>0 produces a positive signed moving-width tent response of order at least E³ᐟ² at a lag of order at most E⁻³ᐟ². Its width is read from the original innovation at that clock. The polynomial exponent for the temporal zero-atom estimate is optimal under the observer assumptions. An independent transport theorem shows every fixed clock-lag matching budget fails even on the normal branch. Vanishing cost with any prescribed diverging budget is equivalent to normality. [Temporal spectrum and witnesses](TEMPORAL_ROTOR.md) · [Chronological transport and permutation theorem](CHRONOLOGICAL_TRANSPORT.md)

## Trace, resolution and the retained rational correction

| Question | Result |
| --- | --- |
| Which trace actually equals ζ(2)? | The conventional Dirichlet Laplacian on (0,π) and the positive dimensionless rotor sector both have ordinary inverse trace ζ(2). Both directions with the stated unit-circle kinetic coefficient give 1/6. A single twisted rotor realizes π²/9. [Spectrum, determinant and reflection](ROTOR_TRACE.md) |
| Where does the literal source enter the trace? | Convolving by the actual signed scalar measure before taking the trace gives its measured Fourier energy exactly. Its high-frequency residue is √2/(πB) at spectral order 1/2 on every sufficiently late shell, from joint binary and real separation of the two paths. [Selected trace and pole theorem](SELECTED_TRACE.md) |
| How do the tent and momentum observables act? | Invariance makes a single primitive tent comparable to full rotor energy. Translation, radix reindexing, and Schrödinger evolution have different actions. [Operator identities and constants](OBSERVABLES.md) |
| Can finite observations evaluate the continuum expression? | A cycle graph computes the exact continuum result on its rational grid. Nested affine projections give translated dyadic tent readings with certified remainder. Arbitrary sample locations have an exact unresolved trace and optimal weights in terms of their circular gaps. [Finite rotor and dyadic bounds](FINITE_ROTOR.md) · [Sample trace](ROTOR_SAMPLE_TRACE.md) |
| What happens if the weak discrepancy is amplified? | The alternate path's entire ladder has bounded total inverse-rotor energy. A growing bank of actual radix amplifications recovers the ordinary digit energy with a quantitative error. [Finite and limiting recovery](AMPLIFIED_DEFECT.md) |
| Where can apparent normality already be proved on the rational readings? | There are growing finite blocks of typical digits on both branches, at different depths. Rational successive corrections extend physical accuracy by one log₁₆ B per fixed order. Beyond a given accuracy threshold both correction channels become Haar; the sole remaining spectral line in their joint law carries exactly half the actual digit energy under the two-dimensional rotor. [Clock windows](SHUFFLED_CLOCK_WINDOWS.md) · [Rational compensation and joint law](COMPENSATED_CHANNEL.md) |

## Verification and scope

These are paper proofs under the stated hypotheses, with finite tests and controls. No upper bound proving the selected O(B⁷ᐟ⁴) arc count, little-o quartic energy or general signed-echo estimate has been obtained. The finite probes run with standard Python from a checkout. Each prints its corresponding checked-in receipt.

| Probe | Receipt |
| --- | --- |
| [Selected spectral residue](selected_trace.py) | [Both paths and a growing finite bank](selected_trace_receipt.json) |
| [Grid and dyadic energies](finite_rotor.py) | [Exact cycles and rational enclosures](finite_rotor_receipt.json) |
| [Gram and trace](rotor_sample_trace.py) | [Finite observation costs](rotor_sample_trace_receipt.json) |
| [Genuine time windows](shuffle_windows.py) | [Source and changed-source controls](shuffle_windows_receipt.json) |
| [Temporal spectrum](temporal_rotor.py) | [Grid spectra and signed lags](temporal_rotor_receipt.json) |
| [Transport](chronological_transport.py) | [Restricted and free costs](chronological_transport_receipt.json) |
| [First derivative](critical_response.py) | [Quartic-spline checks](critical_response_receipt.json) |
| [Compensated derivative](compensated_channel.py) | [Three authentic orders](compensated_channel_receipt.json) |
| [Swept arcs](swept_arcs.py) | [Winding, support and density](swept_arcs_receipt.json) |
