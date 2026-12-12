# VG-04–05 — Distributional vacuum fluctuations with exact lattice-phase retention

## VG-04. A recurring Gaussian-scale fluctuation theorem on the actual BBP rails (PROVED LOCAL; classical Berry–Esseen imported)

Use the unresolved probabilities of VG-02 at each fixed k. Introduce INDEPENDENT continuation draws X_{n,k}∼Bernoulli(p_{n,k}), n=0,...,k. Each can be sampled by a fresh uniform coordinate in its corresponding unresolved cell; independence is a property of this declared replica experiment, not a claim about actual BBP chronology or the one original Y conditioned on different cells. The all-zero branch has conditional acceptance T_k and can be sampled by the same first-exit rule with the first k zeros fixed. Put

    C_k=sum_{n=0}^k X_{n,k},    m_k=sum_{n=0}^k p_{n,k},
    Z_k=C_k−m_k,               σ_k²=Var(Z_k)=V_k.

C_k is a Poisson-binomial integer-valued sum. Its exact pgf is product_n(1−p_{n,k}+p_{n,k}w). The following two statements hold simultaneously.

**Actual variance witness.** For B≥1 set L_B=1+ceil(log_b((8B)^4)). For every n≤B and every clock j≥B the nonzero rail p_{n,j} has distance d from the nearest integer at least 1/d_n≥(8B)^−4. If d<1/(2b), then the next distance is exactly b d (no wrap across 1/2). Thus if every distance in the L_B consecutive clocks [B,B+L_B) were <1/(2b), its last distance would be at least b^{L_B−1}(8B)^−4≥1, impossible. Each old rail hits distance at least 1/(2b) somewhere in the window, giving p(1−p)=d(1−d)≥1/(4b). Sum these witnesses over n=1,...,B and all the window's clocks. The nonnegative remaining rails and T only increase the variance. Hence

    sum_{k=B}^{B+L_B−1} σ_k² ≥ B/(4b),
    max_{B≤k<B+L_B} σ_k² ≥ B/(4b L_B).                       (VG4a)

This is unconditional on the literal source; no PNT, order conjecture or iid-clock assumption. As B→∞ choose a witness clock k(B); it tends to infinity, with σ²→∞. One may build a strictly increasing witness subsequence by choosing each next B one past the preceding witness, with gaps O(log B). The bound also applies to every length-L_B window beginning at any k≥B for the first B rails. Summing full such windows inside [B,2B) shows mean σ²≥B/(8b L_B) when B≥2L_B, and since σ_k²≤(k+1)/4≤B/2, at least B/(8b L_B) shell clocks have variance ≥B/(16b L_B). This yields a lower bound on the number of high-variance clocks, not all-clock divergence.

**Normal approximation at those clocks.** Each centered independent summand has absolute value ≤1, so its third absolute moment is at most its variance. The independent-summand Berry–Esseen theorem (an absolute universal constant C suffices) bounds the Kolmogorov distance of Z_k/σ_k to standard Gaussian by C/σ_k. On the witness clocks VG4a gives O(sqrt(log B/B)), with constants independent of B. Equivalently the Lindeberg condition holds since the maximum summand normalized by σ_k tends to zero. This is actual BBP-dependent macroscopic distributional Gaussian noise in the explicitly replicated sampling model. There is no result here that the fixed selected tape is Gaussian, the physical vacuum is independent, or the variance diverges on every clock. Finite tests verify the variance witness only; the Gaussian limit follows from the stated proof.

**Exact microscopic phase.** For every integer h, since C_k∈Z,

    E exp(2π i h Z_k)=exp(−2π i h m_k)=exp(−2π i h z_k),
    Z_k mod1=−z_k mod1 almost surely.                           (VG4b)

The last equality uses VG-02, not a fit. In particular every integer-frequency characteristic amplitude of the centered UNNORMALIZED sum has modulus one, although Z_k/σ_k approaches Gaussian at the witness clocks. The normal approximation tests a frequency t/σ_k, not the fixed frequency 2π h; the two scales are inequivalent. A Gaussian smooth weak limit cannot decide the distribution of the fractional lattice offset. If a clock N is sampled uniformly in an actual shell I_B, the circle law of Z_N is exactly the reflected empirical law of the completed selected phases; its limiting Haar property is equivalent to normality. It is not proved by the CLT.

**Hostile control.** Take any deterministic fractional phase a_k∈[0,1), and let C_k consist of 2k fair independent Bernoullis and one independent Bernoulli(a_k). Its mean is k+a_k and its variance is k/2+a_k(1−a_k). It obeys the same Gaussian convergence at all clocks, but its centered fractional phase is −a_k, arbitrary, including a constant lock. No generic CLT, boundedness, variance growth, weak convergence or macroscopic white-noise argument can force the fine lattice offset to equidistribute. The genuine four-pole conditional probabilities are therefore the remaining load-bearing arithmetic input.

## VG-05. Calibration against arithmetic spectral and coprime vacuum (CLASSICAL + PROVED LOCAL)

The author's Gemini input proposed a quarter-circle probability and coprime probability. The area experiment gives π/4 and the strong law gives almost-sure convergence. For finite uniform integer pairs in [1,N], coprime probability tends to 1/ζ(2)=6/π² as N→∞: by Möbius inversion it is sum_{d≤N} μ(d)(floor(N/d)/N)^2, and dominated convergence applies using d^-2. A repeated trial estimator must account for the finite-box bias, or use a growing-box law with a justified limit; the exact finite-N probability is not 6/π². Haar on two independent copies of the profinite integers instead gives exact event C of no common prime divisor, with probability product_p(1−p^-2)=1/ζ(2) by independent prime components and continuity of decreasing events.

On the counting spectral space, D|n>=n|n> for n≥1. If ξ_n are independent centered real unit-variance coordinates, the nonnegative random sum sum ξ_n²/n² has expectation ζ(2) and is finite a.s. (monotone convergence, finite expectation). For Gaussian white noise the unfiltered infinite sequence is not an ℓ² ket; this weighted quadratic functional is well-defined, and generally random. For Rademacher coordinates squares are one and the sum is deterministically the known spectral trace. The interaction D^-2, not the noise law alone, fixes the normalization. Classical Basel gives π²=6 Tr(D^-2). Removing multiples of 2 or 3 yields sum_{gcd(n,6)=1}1/n²=π²/9, inherited from the Basel 2/3 dossier. No physical field regularization or negative-energy claim.

For the exact E of VG-01 and two independent replicas E_1,E_2,

    256 P(E_1∩E_2)=π²=9 sum_{gcd(n,6)=1}n^-2.
    P(E_1∩E_2∩C)=6/256=3/128

when the profinite pair is independently sampled. These are cross-calibration identities linking the literal BBP first-exit observable, a spectral trace and an Euler prime product, not mutual information of a random variable with a deterministic constant. They inherit classical BBP/Basel; they do not yield a law for the successive digits of π. No claimed gain over deterministic series computation for obtaining high precision, and no dependence on Gemini's unverified bit-complexity claim.
