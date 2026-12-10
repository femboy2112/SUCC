# The real innovation stays uniform after revealing almost all the clock digits

Use the rational moment readouts Y_k and I_k=Y_(k+1)−16Y_k of the [diagonal theorem](DIAGONAL_DRIFT.md). In a doubling shell [B,2B), reveal k modulo a chosen integer M. This may simultaneously reveal any collection of CRT coordinates whose least common multiple divides M.

**Uniform conditional theorem.** For every fixed ε>0 with ε<1, and every fixed nonzero integer h,

    sup_{1≤M≤B^(1−ε)} max_{0≤r<M}
      | average_{B≤k<2B, k≡r mod M} exp(2πi h I_k) | → 0.

Consequently even a shell-dependent, residue-dependent choice of bounded complex weights cannot maintain a correlation with that harmonic of the rational innovation. For a binary observer the theorem permits reading any fixed fraction less than one of the log₂ B low-order clock bits. It concerns residues of the actual approximation order, with no averaging over seeds, over their numerators, or over translated trajectories.

**Proof.** The absolute expansion gives I_k=a k^(3/4)+b+O(B^(−1/4)) with a=15C>0 and b=−15π/64. Drop the uniform error and constant phase. Restrict k to one progression and write f(x)=ha(k₀+Mx)^(3/4) on its summation interval of length L asymptotic to B/M. Each derivative of order d has constant sign, is monotone in magnitude, and has magnitude between positive constants (depending on h,d) times T/L^d with T=B^(3/4).

We give the qualitative derivative estimate used here. Suppose L→∞, λ→0, L^d λ→∞, and a real phase has d-th derivative of constant sign and magnitude between cλ and Cλ throughout the interval, with that derivative monotone. Then its normalized exponential sum tends to zero. For d=1, the successive increments have magnitude comparable to λ and are monotone. Summation by parts with the cotangent expression from the diagonal theorem bounds the sum by O(1/λ). For d≥2 choose an integer H strictly between the two scales

    max(1, 1/(L^(d−1)λ)) ≪ H ≪ min(L,1/λ),

where here the ratios tend to infinity on the left and to zero on the right. Such a choice exists by the hypotheses (the ratio of the right scale to the left scale tends to infinity). For a fixed η>0 and ηH≤u≤H, the (d−1)-st derivative of f(x+u)−f(x) is the integral over u of the d-th derivative. It is monotone with unchanged sign and magnitude comparable to uλ, with uλ→0 and L^(d−1)uλ→∞ uniformly. The induction hypothesis gives o(1) normalized sums uniformly on those shifts: any sequence violating uniformity would satisfy the very same induction hypotheses. For the smaller shifts use the trivial bound one. The elementary van der Corput inequality, obtained by averaging H translates of the sum and applying Cauchy–Schwarz, bounds the square of the normalized sum by O(1/H+H/L+η)+o(1). Let η decrease to zero. This proves the estimate.

Choose a fixed integer d>3/(4ε). Then L≥(1−o(1))B^ε, λ=T/L^d→0 and L^dλ=T→∞ for every allowed progression. Applying the lemma along any putative violating sequence gives the uniform theorem. The length requirement matters: if M exceeds B then a nonempty class can identify the individual sample and the absolute conditional character mean is one.

**A lower bound on what a clock-only observer misses.** Put z_k=exp(2πihY_k). Let φ_B be any unit-valued prediction for z_k depending only on k mod M in the stated budget. Then

    liminf_{B→∞} ( B⁻¹ Σ_{B≤k<2B}|z_k−φ_B(k mod M)|² )^(1/2) ≥ √2/17.

Indeed the induced prediction for exp(2πihI_k) is φ_B(r+1) overline(φ_B(r))^16. Conditional equidistribution makes its squared error 2+o(1). Multiplying the two unit phases, the observed discrepancy has modulus at most the next prediction error plus 16 times the current one. The two RMS norms differ by o(1) under the shift of a single endpoint. Minkowski's inequality proves the claim. This is a lower bound on predicting the actual rational coordinates from clock residues, independent of the unknown normality outcome.

**Consequence for the selected mode.** At a fixed h let F_k=exp(2πi·15hY_k). Subtract any bounded function of k mod M from F_k before correlating it with exp(2πihI_k). The change in the shell mean tends to zero uniformly over functions of norm at most one. This applies in particular to the within-shell conditional mean of F. Hence any persistent projected mode must come from the residual correlation *inside* the clock classes. The new uniform theorem proves that the predicted part vanishes. The [observer information theorem](OBSERVER_INFORMATION.md) gives the rate consequence if a residual survives.

The calibrated probe in [diagonal_drift.py](diagonal_drift.py) verifies the underlying rational drift and its valuations; the asymptotic estimates here are paper deductions. No finite collection of sampled residue classes is claimed to certify this uniform limit.
