# A persistent Fourier mode pays a forward prediction score

The baseline observer assigns probability 1/16 to each next hexadecimal digit. Its compartment boundary is an observable prediction error, measured by the extra log score of a specified corrected observer on the same digit. No claim about physical information entering a system is required. The exact correction below is constructed from a candidate Fourier frequency and phase. Its transition probabilities require no training on π.

Fix an integer base b≥2, a canonical digit expansion x=.d₀d₁… and T(x)={bx}. For a window n=s,…,s+N−1, denote the average of exp(2πihTⁿx) by W(h). At a frequency divisible by b, cancel powers bᵏ in h by shifting the clock start by k. On identical-length windows at the original start the means differ by at most 2k/N. Thus an asymptotically persistent mode has a representative h with b not dividing h, including when h and b have a smaller common divisor.

## The constructive forward theorem

Fix such h, a direction θ, a lookback length m≥0 and a finite tilt λ>0. There exists a strictly positive causal order-m digit predictor Q⁺ specified entirely by these parameters. For every digit string, start s and length N, its forward score on the N outputs d at indices s+m through s+m+N−1 satisfies, in nats,

    N⁻¹ log ∏ₙ [b Q⁺(dₙ₊ₘ | dₙ,…,dₙ₊ₘ₋₁)]
      ≥ λ [Re(e^(−iθ) W(h)) − π|h| / b^(m+1)] − log cosh λ − 4λm/N.

The product runs from n=s to s+N−1. At each prediction only the preceding m digits are read. Tuning on an entire observed trace can select a witness for a proved existential statement; as a statistical test on new data one can predeclare the parameters or charge the cost of searching.

**Build the observer.** For an m-digit word u following a digit j, take tᵤ to be the midpoint of its radix interval (1/2 if m=0). Set

    f(j,u)=cos(2πh (j+tᵤ)/b−θ),
    Q⁻(j|u)=exp(λ f(j,u)) / Σₗ exp(λ f(l,u)).

Here the superscript minus denotes assigning the preceding digit given a future word. For each u the average of f over j is zero by the finite root sum. Convexity between −1 and 1 gives b⁻¹Σ exp(λ f) ≤ cosh λ. For every digit window the difference between f and the true projected character is at most π|h|/b^(m+1), including at an endpoint of the half-open bin.

Use Q⁻ to prepend one digit to the m-word and drop its last digit. This finite transition matrix has a unique positive stationary law ρ: after m steps every state can reach every m-word with positive probability. For m=0 use the single empty state. At a word j u of length m+1 let v be its m-digit prefix and k its final digit. Define

    Q⁺(k|v)=ρ(u) Q⁻(j|u) / ρ(v).

Stationarity makes each forward row sum to one. Along a window the forward/reverse likelihood ratio telescopes to ρ(last m-word)/ρ(first m-word). Every reverse digit probability lies between exp(−2λ)/b and exp(2λ)/b, so any fixed m-word has stationary mass between the mth powers of those bounds. The two endpoint terms cost at most 4λm nats for the *whole* window. These facts and the bound on f prove the displayed theorem. Genuine and reversed chronological observations use the same digit history. A nonreversed table fed past digits generally gives the wrong score.

**Size and recurrence.** Suppose W(h) tends to a complex number of magnitude ε>0 on a sequence of arbitrarily long windows. Choose θ along that coefficient, and m so that η=ε−π|h|/b^(m+1)>0. For 0<η<1 the best lower bound from the theorem uses λ=atanh η, giving

    J(η)=[(1+η)log(1+η)+(1−η)log(1−η)]/2 ≥ η²/2.

Thus a single causal predictor achieves at least J(η) nats per digit in the subsequential lower limit. For ε=1 take η<1 or use the limit J(1)=log 2. One can approximate θ and λ by predeclared dense lists while retaining a strict positive gain. Memory m costs bᵐ states. A given gain g>0 below this limit forces a recurring boundary on those windows: log(bQ⁺) is at most log b on each tick, hence at least the fraction (g/2)/(log b−g/2) of ticks score at least g/2 whenever the average is at least g. A subsequence of prefixes or blocks does not imply this frequency on every subsequent block.

Every normal x has asymptotic score ≤0 against the uniform benchmark for *every* fixed positive finite-memory predictor, by uniform frequencies of (m+1)-digit words and concavity of log row by row. Conversely failure of normality supplies a Fourier witness on a subsequence of prefixes by Weyl's criterion, giving a strictly positive score for one of the displayed predictors. This is a quantitative construction of a witness for the classical finite-state gambling characterization. Its added content here is the explicit transported angle, memory budget, forward conversion and finite penalty. The characterization is equivalent in difficulty to normality when one must rule out *all* such observers on the authentic source. [Lutz, Nandakumar and Pulari, Weyl criterion for finite-state dimension](https://arxiv.org/abs/2111.04030) · [Prior joint-stream accounting](../scalar_twins/PAIRED_NORMAL_STREAMS.md)

**Raw BBP calibration.** With the literal zero seed, write r(k)=Σⱼ cⱼ/(8k+j) and Uₙ₊₁=Σₖ≤ₙ16ⁿ⁻ᵏr(k). Decompose r(k) as 2 times the difference of the lane-1 and lane-4 reciprocals, plus the differences of lane 1 with lanes 5 and 6. All are positive, and for k≥1 this gives r(k)≤15/(64k²). Therefore

    0 < 16ⁿπ−Uₙ₊₁ = Σₗ≥₁ 16⁻ˡ r(n+l) ≤ 1/[64(n+1)²].

Using the measured raw phase in W(h) in the theorem costs at most another (2πλ|h|/64N)Σₙ(summed window) (n+1)⁻². The predicted digits are those of π; the raw phase estimate needs no claim that rounding a nearby real always yields the correct digit. This specifies an original-weight, finite-clock interface. A saving on its genuine limiting W(h) remains open.

## Entropy and the frequency of model boundaries

For any stationary radix law μ use its stationary digit process; let p(j|t) be the conditional predecessor probability given the full future t=Tx. Since the digit/future pair reconstructs x,

    cₕ = ∫ exp(2πih t/b) Σⱼ [p(j|t)−1/b] exp(2πihj/b) dμ(t).

In particular ∣cₕ∣ ≤ 2 E TV(p,uniform). A positive ε=|cₕ| implies positive measure of futures for which the predecessor predictor differs from uniform. Quantitatively, for any 0≤τ<ε/2 the measure of TV>τ is at least (ε/2−τ)/(1−1/b−τ). On an ergodic stationary digit path these *future-conditioned* discrepancies recur with the corresponding frequency almost surely. The deterministic forward scoring theorem gives a past-only alternative.

For every m, the expected forward score under μ is bounded above by log b minus the entropy rate h(μ) in nats. Indeed the optimal predictor on the m-digit context is the true conditional distribution; replacing it loses conditional KL in expectation. The m-context conditional entropy is at least the stationary entropy rate. Integrate the finite score theorem, send N to infinity, then m to infinity and optimize λ. This yields

    log₂ b − h₂(μ) ≥ J(|cₕ|)/log 2 ≥ |cₕ|²/(2 log 2).

This estimate is uniform in the primitive harmonic. Multiple radix copies of the same coefficient cannot be added as separate entropy bills. A finite-memory correction guaranteed to extract a positive rate need not account for the entire entropy deficit.

## Hostile controls on the physical interpretation

Take independent digits, each sampled from (1−a)Uniform({0,…,b−1})+a·δ₀, 0<a<1. Every word has positive probability. The past and future are independent across every temporal cut. Yet at h=1 the Fourier coefficient is a times E exp(2πi Tx/b), since the leading digit's root mean is a and it is independent of Tx. Its modulus is at least a cos(π/b), positive for b=16. A one-state predictor storing the changed digit probabilities attains the entire excess score log b−H(digit). There is a recurring error for an observer committed to uniformity even in a full-support process with no statistical compartments. No stream of new exterior information is needed.

For an example with an actual hidden compartment, pick once, with equal weights, one of two distinct strictly positive iid digit tables of the above kind, then retain it forever. Along either component the uniform model pays a positive rate. The shared hidden label has entropy one bit, so mutual information across *any* disjoint past and future blocks is at most one bit by conditional independence and data processing. A Bayesian two-model predictor starts with no label and has cumulative excess log loss relative to the correct component at most one bit on **every** observed word: its mixture assigns at least half the component's probability. Nevertheless any fixed finite suffix can have positive probability in both components. The arbitrarily long lifetime of the predictive correction, the one-time uncertainty in its identity and the per-clock cost of an incorrect model are separate measurable quantities.

[Exact reversal, boundary factors, hostile orientation and native-tail controls](causal_mode_observer.py) · [Receipt](causal_mode_observer_receipt.json)
