# A critical Oily lag clock for the selected hexadecimal orbit

A single alteration of the observation, a source-computed phase shift on each shell, characterizes the open selected-orbit target. The exponent three and the coefficient 1/32 come from the Oily endpoint and a one-step lag. One turn at the left endpoint is a choice of calibration. Throughout, phase is in turns, and the character of integer order h is exp(2πihx).

## Source and quantitative control

Fix x = π/16. The authenticated BBP state has U₀ = 0, Uₙ = 16Uₙ₋₁ + r(n), where

$$
r(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2}.
$$

Write zₙ = {16ⁿx}, pₙ = {Uₙ}. The tail identity gives {Uₙ+Tₙ} = zₙ with

$$
T_n=\int_0^1 t^{8n}R(t)\,dt
=\sum_{j\ge1}16^{-j}r(n+j),\qquad
R(t)=(1-t)G(t),\quad
G(t)=\frac{1}{4(1-t+t^2/2)(1-t^2/2)}.
$$

This uses the Oily tail from [the arithmetic-lag packet at its source](https://github.com/femboy2112/SUCC/pull/751). The [Virtualis transport paper](https://github.com/femboy2112/SUCC/blob/58c5a07ef5b28f2acc43a1804a03943d50ac29eb/research/2026-12-08/principia_virtualis/SELECTED_TRANSPORT.md) supplies a related rigidity gate for an affine clock. Here the phase is made from two adjacent authentic Oily tails.

**Lemma 1 (native lag).** Put Θₙ = Tₙ−Tₙ₊₁. For every n ≥ 1,

$$
0\le \frac{1}{32n^3}-\Theta_n\le\frac{45}{512n^4}.
$$

Indeed, set N = 8n and S(t) = 1+t+⋯+t⁷. Then Θₙ = ∫tᴺ(1−t)²G(t)S(t)dt. Both factors increase on [0,1], G(1) = 1, and the logarithmic derivative of G is at most 2, by 1−t+t²/2 ≥ 1/2, 1−t²/2 ≥ 1/2 and (1−t)+t = 1. Since S ≤ 8 and S′ ≤ 28, the product obeys 0 ≤ 8−GS ≤ 44(1−t). Its integral against tᴺ(1−t)² therefore lies between 16/P₃−264/P₄ and 16/P₃, where Pⱼ = (N+1)⋯(N+j). Finally 0 ≤ 16/N³−16/P₃ ≤ 96/N⁴ by 1−∏(1+j/N)⁻¹ ≤ ∑j/N. This gives 360/N⁴ for the total error. The same tail integral bounds Tₙ ≤ 1/[(8n+1)(8n+2)].

## A selected single-discrepancy criterion

On the integer shell B ≤ n < 2B, let μᴮ be the uniform empirical law of pₙ, and νᴮ its paired translate, the uniform empirical law of pₙ+kᴮΘₙ modulo one. Use the positive Bernoulli discrepancy

$$
J(\sigma)=\iint B_2(\{x-y\})\,d\sigma(x)d\sigma(y),
\qquad B_2(s)=s^2-s+1/6 .
$$

For real zero-mass signed measures, the Fourier expansion gives J(σ) = ∑ₕ≠₀ |σ̂(h)|²/(2π²h²). Thus J = 0 exactly at σ = 0, and it is continuous under weak convergence of differences of probability measures. If each of two laws moves by mean circular distance d₁ and d₂, the change in J of their difference is at most 4d₁+4d₂ by the 1-Lipschitz periodic kernel.

**Theorem 2 (critical shell).** For kᴮ = 32B³, π is normal in base 16 if and only if

$$
\lim_{B\to\infty} J(\mu^B-\nu^B)=0
$$

over integer B. The all-rational shift (B/n)³ gives the same criterion. Its discrepancy differs from the native one by at most 45/(4B), using Lemma 1 and transport of the second law only.

*Proof.* The shell parameter tₙ = n/B tends in distribution to uniform measure on [1,2]. Take any subsequential weak limit η of the joint laws (zₙ,tₙ). Telescoping across the two shell boundaries, and uniform continuity in t under the shift 1/B, give invariance under (z,t) ↦ (16z mod 1,t). The conditional laws ηₜ are ×16-invariant almost everywhere, as follows by testing products of continuous functions in the two coordinates. For each nonzero integer h let gₕ(t) = ∫exp(2πihz)dηₜ(z). Invariance yields g₁₆ₕ = gₕ almost everywhere.

Base-16 normality is equivalent to uniform distribution of zₙ. In that case the angular shell marginal is Haar, by subtracting two prefix sums. Haar is ergodic under ×16 (its invariant measurable sets have trivial measure, equivalently by Fourier coefficients of invariant square-integrable functions). Hence it is extreme among invariant probability measures, and the conditional laws ηₜ equal Haar almost everywhere. Translating each by t⁻³ preserves Haar. The raw angular tail error and Lemma 1 vanish uniformly on shells.

Conversely, vanishing discrepancy makes the limiting angular marginal and its t⁻³ translate equal. At character 16ʳh this gives, simultaneously for every r ≥ 0,

$$
\int_1^2g_h(t)\,dt
=\int_1^2g_h(t)\exp(2\pi i\,16^rh\,t^{-3})\,dt .
$$

Under t ↦ t⁻³ the weighted density on [1/8,1] is gₕ(u⁻¹ᐟ³)/(3u⁴ᐟ³), which is integrable. The Riemann–Lebesgue lemma sends the right-hand side to zero. Every possible angular shell marginal is therefore Haar. To recover arbitrary prefixes, successively halve their endpoints. Each resulting block differs from a shell [B,2B) by at most one endpoint, and after any fixed number j of halvings the omitted prefix has relative length at most 2⁻ʲ+o(1). First let the prefix length tend to infinity and then j tend to infinity. This proves uniform distribution, hence base-16 normality. ∎

**Dyadic reduction.** It suffices to establish the same vanishing along B = 2ʲ. On every subsequence of these shells the argument above first forces a Haar angular marginal, and then ergodicity forces the entire joint limit to be Haar times dt. Thus each fixed nonzero angular character has unnormalized sum o(B) over a dyadic shell. The same o(B) estimate holds for its initial subinterval with any varying endpoint aᴮB, 1 ≤ aᴮ ≤ 2. Indeed, pass to a subsequence aᴮ → a; dt assigns zero mass to the endpoint, so convergence of the joint laws applies to the restricted integral. Any prefix contains one such partial shell and all preceding whole dyadic shells. Their normalized errors tend to zero by geometric summation. The forward implication follows immediately from Theorem 2. This reduces the open all-scales estimate to a single geometric sequence.

## Scale controls and an exact obstruction

**Subcritical controls.** Whenever kᴮ = o(B³), the maximal shift tends to zero by Lemma 1. The energy tends to zero for *every* starting seed, including a locked seed. This instrument has no separating power at those scales.

**A window above the critical scale.** Theorem 2 also holds for every positive sequence with liminf kᴮ/(32B³) > 0 and kᴮ = o(B⁴). To see this, set λᴮ = kᴮ/(32B³). If a subsequence tends to a finite λ > 0, the same proof simply replaces t⁻³ by λt⁻³. If λᴮ → ∞, Lemma 1 gives uniform shift error O(λᴮ/B) = o(1); adjacent surrogate shifts differ by O(λᴮ/B) as well. For h ≠ 0 the Riemann sum of exp(2πihλᴮt⁻³) differs from its integral by Oₕ(λᴮ/B), and the integral tends to zero by Riemann–Lebesgue. Thus the wrapped surrogate shift has Haar marginal. A joint limit of angle z and shift s is invariant under (×16,id); its conditional angle laws are invariant. In the forward direction their barycenter is ergodic Haar. For the reverse direction equality of the angle and translated-angle marginals again gives ∫gₕ(s)ds = ∫gₕ(s)exp(2πi16ʳhs)ds; Riemann–Lebesgue applies against Haar ds. Every subsequence has a further subsequence covered by one case. At $B^4$ the native phase acquires an order-one change per tick. The [next-tick argument](RANK_AND_ACTION.md) establishes the endpoint result separately.

**Altered-seed control.** Keep the forcing r and tails T, but set U₀ = −π/16. The completed orbit is identically zero, since Uₙ+Tₙ = 16ⁿ(U₀+x). The raw orbit lies at circular distance at most Tₙ from zero. At kᴮ = 32B³ the limiting signed measure is δ₀−law(V), where V = t⁻³ for t uniform on [1,2]. It has an exact positive energy. Expanding the quadratic kernel using V∈[0,1] gives

$$
J(\delta_0-\operatorname{law}(V))
=2\mathbb{E}V-2(\mathbb{E}V)^2-\mathbb{E}|V-V'|
=\frac7{32},
$$

where V′ is an independent copy, EV = 3/8 and E|V−V′| = 2∫₁²(3−2t)t⁻³dt = 1/4. This seed is a control only. The proof for the selected seed always uses U₀ = 0.

**Open arithmetic step.** No estimate here forces the selected zero-seed discrepancy to vanish. A sufficient quantitative target would be a sequence ε(B) → 0 with J(μᴮ−νᴮ) ≤ ε(B) for all sufficiently large B. Equivalently, prove cancellation at every fixed nonzero character h of the signed shell average of exp(2πihUₙ)[1−exp(2πih(B/n)³)]; the summable energy weights then give the criterion by dominated convergence. Small finite energies do not establish either limit. This transfer uses ordinary unitary characters of the circle. The exponent and the lock energy are dimensionless.

## Reproducible finite readout

Run `python3 oily_clock_probe.py` from this directory to regenerate [the exact grid-energy receipt](oily_clock_results.json). The script iterates the selected raw angle modulo one with exact rational arithmetic; it reads no digits of π. To observe the genuine Oily clock, it sums the first L = 22 terms of each positive tail series. The forcing decreases, since r(n+1) = ∫t⁸ⁿ(16−t⁸)R(t)dt; this identity also follows directly from (16−t⁸)R(t) = 4−2t³−t⁴−t⁵. On a shell each omitted tail is in [0,E], E = r(B+L+1)/(15·16ᴸ), so the difference of two omitted tails is at most E in absolute value. Both phase clouds are then rounded downward onto a grid of D = 2⁴⁸ points. The exact rational J of the two grid laws is in the receipt with common denominator B²D². The selected native J lies within 8/D+4kᴮE of that rational, the altered-seed native J within 8/D+4(kᴮ+2)E, and the all-rational surrogate J within 8/D. The decimal values below are rounded for display.

| Integer shell B | Selected, native | Selected, rational shear | Altered seed, native | Altered seed, subcritical 32B² |
|---:|---:|---:|---:|---:|
| 8 | 0.04680812 | 0.02494823 | 0.23338118 | 0.05336284 |
| 32 | 0.00243411 | 0.00333502 | 0.22283198 | 0.01495992 |
| 73 | 0.00429519 | 0.00455896 | 0.22058455 | 0.00671762 |
| 257 | 0.00074753 | 0.00074433 | 0.21927881 | 0.00193472 |
| 509 | 0.00034037 | 0.00033206 | 0.21901779 | 0.00097955 |

Every grid rational in all seven shell records has a certified radius of at most 2.85 × 10⁻¹⁴. Exact two-cloud fixtures verify the signed-sum normalization against a separate direct Bernoulli evaluation, including collisions and the antipodal unit point mass with energy 1/2. The increase between B = 32 and B = 73 illustrates why a decreasing fit would be unwarranted.
