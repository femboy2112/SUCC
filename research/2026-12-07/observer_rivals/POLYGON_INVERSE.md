# A complete Fourier test from the same fifteen anchor readings

The binary [escape test](HARMONIC_ESCAPES.md) recognizes concentration at a fixed phase. To measure a bias of any size, allow the two nearest anchors to share a reading. The reconstruction below uses one predetermined observation function at every integer harmonic. It applies directly to each finite BBP shell, before passage to an invariant measure.

## Circular linear interpolation and the alias operator

Write e(x)=exp(2πix), ζ=e(1/15) and t₊=max(t,0). At phase x define

    Hⱼ(x)=(1−15||x−j/15||)₊,       P(x)=Σⱼ₌₀¹⁴ ζʲ Hⱼ(x).

The two adjoining weights add to one. At rational x all weights are rational, so the phase score belongs to the fixed cyclotomic field Q(ζ). Its optimal Lipschitz constant in circular distance is L=15|ζ−1|. Linear interpolation and the squared-sinc transform of its triangular kernel are classical. [Triangular first-order hold, university notes](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/b/10258/files/2021/02/ImageSampling.pdf?bid=10258#page=28)

Let a=(15 sin(π/15)/π)². The exact, absolutely convergent Fourier expansion is

    P(x)=a Σ_{k≡1 mod 15} e(kx)/k².

Indeed the periodic tent H₀ is 15 times the circle convolution of the indicator of [−1/30,1/30] with itself. Its k-th Fourier coefficient is (1/15)sinc²(πk/15), with sinc(t)=sin(t)/t. Translation to the other anchors multiplies this by e(−kj/15). The sum with ζʲ vanishes except at k≡1, where sin²(πk/15)=sin²(π/15). At x=0 the expansion sums to one. In particular ρ=Σ_{k≡1,k≠1}1/k²=1/a−1<0.015, where k ranges over signed integers. Absolute convergence justifies pointwise evaluation even on an anchor.

For any probability μ on the circle, including an empirical shell, write W(h)=∫e(hx)dμ and Pμ(h)=∫P(hx)dμ. On bounded sequences indexed by all nonzero integers define

    (T v)(h)=Σ_{k≡1,k≠1} v(kh)/k².

Then Pμ/a=(I+T)W and the exact operator norm of T is ρ (take a constant sequence). Therefore

    W = a⁻¹ Σ_{r≥0} (−T)ʳ Pμ,             ||W||∞≤||Pμ||∞/(2a−1).

The term at r is a signed sum over products of r alias indices, each individual one at least 14 in absolute value. Truncating after r=R−1 leaves at most ρᴿ||W||∞. This bound follows directly by multiplying the finite geometric series by I+T. Negative aliases retain the orientation of the observable. The full uniformly convergent inverse recovers both quadratures of the Fourier moment.

## Subtract one actual future reading to remove causal copies

At the very next genuine clock, h yₙ₊₁=16h yₙ modulo one. The two-clock score

    P⋆(x)=(256P(x)−P(16x))/255

has the exact expansion a⋆ Σ e(kx)/k² over k≡1 mod 15 with 16∤k, where a⋆=256a/255. The term P(16x) has exactly the Fourier frequencies divisible by 16 in the original expansion, since 16≡1 mod 15; their coefficients cancel identically. The alias norm drops to 1/a⋆−1<0.011. A shell mean of P⋆ differs from the original mean of P by at most 2/(255L₀) on an interval of L₀ clocks, because the shifted terms telescope and |P|≤1. Thus an actual one-tick observation removes every forward radix copy while changing the interval mean only by a boundary term. The remaining aliases include the reflected frequency −14h, which has a separate signed effect. All the finite inversion formulas below also apply with P⋆, a⋆ and its restricted alias sum. If the two observed scores have error at most ε each, their filtered combination has error at most 257ε/255.

## A finite arithmetic instrument at every requested accuracy

Let M≥1 be an integer; let T_M retain |k|≤M in T, and put ρ_M=Σ_{retained}1/k², τ_M=ρ−ρ_M. The exact tail mass τ_M is finite to compute from a and the finite rational sum. Suppose the polygon scores at the finitely many needed frequencies have absolute error at most ε. To recover W(h) form

    W̃(h)=a⁻¹ Σ_{r=0}^{R−1}(−T_M)ʳ P̃μ(h).

Only frequencies |h′|≤|h| Mᴿ⁻¹ are needed. A uniform error certificate is

    |W̃(h)−W(h)| ≤ ρ_Mᴿ + (1−ρ_Mᴿ)/(1−ρ_M) · (τ_M+ε/a).

Indeed P̃μ/a differs from (I+T_M)W by at most τ_M+ε/a at those frequencies. The finite geometric sum bounds its propagated error; its exact truncation error on (I+T_M)W is at most ρ_Mᴿ. The frequency cutoffs, alias masses, omitted winding precision and endpoint conventions are all explicit.

For actual sufficiently late BBP clocks replace x=yₙ by the rational centered prefix Sₙ from [the winding expansion](HARMONIC_ESCAPES.md). At h′ use m=ceil(log₁₆(|h′|16ᵘ)) windings with u≥1. Evaluation of the same fifteen linear weights at h′Sₙ gives ε≤L16⁻ᵘ, including phases on bin seams. The true orbit and π digits are unnecessary as inputs. The normalization a enters the optional inverse and its error calibration; the observed weights themselves need only integer arithmetic.

**Full normality criterion.** π is hexadecimal normal exactly when the following holds on every [B,2B) family of shells. For every fixed positive integer h, the limsup as B→∞ of the magnitude of the observed polygon score tends to zero as the extra packet precision u tends to infinity. Negative h follow by conjugation. Normality gives Haar limits and zero polygon means by the displayed Fourier series. Conversely apply the finite certificate, choosing R to make ρᴿ small, M to make τ_M small and then u to make the finite observation errors small. Only finitely many fixed harmonic scores are used at each accuracy, so no assertion uniform in h is required. This gives W_B(h)→0 for each h. The Weyl criterion and dyadic-shell to prefix summation give hexadecimal normality. [Source and shell convention](../../../docs/PI_NORMALITY_FRONTIER.md)

Equivalently, a persistent true moment of size η>0 forces a persistent *measured* score in a finite bank. Choose the certificate parameters so its total error is ≤η/2. On each violating shell some required frequency has |P̃μ(h′)|≥(2a−1)η/2, by bounding the finite sum by its operator norm. One choice of frequency and a signed real or imaginary component recurs along a subsequence. A nonnormal source can keep every single binary escape test well away from saturation. The signed interpolation supplies a discriminator for its partial bias as well. The missing source estimate is decay of these actual rational-weighted sums on every sufficiently large shell at each fixed harmonic and increasing precision.

**Calibration.** The [independent finite inverse](polygon_inverse.py) encloses true π moments using BBP and Machin, evaluates the measured fifteen rational weights using interval arithmetic, and checks the displayed truncation bound. An exact sine-density control isolates the negative alias k=−14. In that finite-law calibration W(1)=0 but the uncorrected polygon score is nonzero; the inverse cancels it. [Receipt](polygon_inverse_receipt.json)
