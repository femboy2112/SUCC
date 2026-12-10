# When two spectral orders give the same experiment

There are three labels in this question. The signed momentum h labels a rotor eigenvector. The real spectral order s specifies how an observer weights energies. The heat scale t is the outcome in the probability experiment below. Each has its own reversal. This note constructs the observer and an explicit test in each encoding.

## The completed zeta laws at orders −1 and 2 are reciprocals in distribution

Put ψ(t)=Σ_{n≥1} exp(−πn²t), D=t d/dt, and Φ=(2D²+D)ψ. This is the positive kernel underlying the complete Riemann zeta distribution of Nakamura, written in the heat scale of the dimensionless rotor. We give the construction to fix the observer's normalization. [Nakamura, *A complete Riemann zeta distribution and the Riemann hypothesis*, Theorem 1.1](https://arxiv.org/abs/1504.03438) · [Jacobi transformation](https://dlmf.nist.gov/20.7.E32) · [Zeta reflection](https://dlmf.nist.gov/25.4)

For t≥1 each summand of Φ is a(2a−3)exp(−a)>0, where a=πn²t. The Jacobi identity 1+2ψ(t)=t⁻¹ᐟ²(1+2ψ(1/t)) intertwines D with −D−1/2. The polynomial 2D²+D is invariant under this change and kills both 1 and t⁻¹ᐟ². Hence Φ(t)=t⁻¹ᐟ²Φ(1/t). Positivity extends to all t>0, with exponential decay at infinity and exponential decay in 1/t times a power at zero.

The Mellin integral of Φ against t^{s/2}dt/t is entire in s. Two integrations by parts for Re(s)>1 multiply the Mellin integral of ψ by s(s−1)/2. The latter integral is π^(−s/2)Γ(s/2)ζ(s). Analytic continuation now gives

    ∫ Φ(t)t^(s/2) dt/t = ξ(s) = [s(s−1)/2] π^(−s/2) Γ(s/2) ζ(s).

For every real s this integral is strictly positive. Take the probability law P_s(dt)=Φ(t)t^(s/2)dt/[t ξ(s)]. Substitution t↦1/t yields ξ(s)=ξ(1−s) and, for every bounded measurable f,

    E_s[f(T)] = E_(1−s)[f(1/T)].

There is an actual common sample. Draw T from P₂ and report T in the first chart or 1/T in the second. Equivalently the square roots of their densities with respect to dt/t are unit vectors exchanged by the unitary g(t)↦g(1/t). In the logarithmic coordinate the change is a sign flip. The two normalization integrals coincide, ξ(2)=ξ(−1)=π/6. Here −1 and 2 label observers; neither is a signed momentum outcome.

An observer measuring |log T| gets identical laws. A fixed oriented detector T>1 gives different probabilities because dP₂/dP₋₁=t^{3/2}. In fact P₂(T>1)>1/2 and P₋₁(T>1)=1−P₂(T>1). The expectation identity E_s[T^u]=ξ(s+2u)/ξ(s) gives an independent calibration,

    E₂[T] = E₋₁[1/T] = 2π/5,       E₂[1/T] = E₋₁[T] = 3/π.

Thus even the unbounded thermometer has the same reading after its units are inverted. No assumption about zeta zeros enters the proof. Its probability density is the classical completed zeta density. The observer comparisons and BBP instrument below specify how to use it in this project.

## A momentum observer can actually realize the shuffle score as a probability

Prepare the fixed diagonal state with probability 1/[ζ(2)n²] on n=1,2,… in the positive momentum sector of K, where K|n⟩=n²|n⟩. This has trace one because Tr₊ K⁻¹=ζ(2). For a real signed difference σ of two circle probabilities, convolution C_σ on this sector has norm at most two. Use the success operator C_σ/2 and the complementary operator (I−C_σ* C_σ/4)^(1/2). They define a normalized two-outcome experiment. Conditional on n, the success chance is |σ̂(n)|²/4, so

    p(σ) = Σ_(n≥1) |σ̂(n)|²/[4ζ(2)n²] = (3/2) J(σ).

Here J(σ)=Σ_(n≠0)|σ̂(n)|²/(2π²n²). The bound J≤1/2 follows by convexity of squared norm in the rotor embedding: draw an independent point from each law and average the embedded point differences. Their individual squared distance is 2d(1−d)≤1/2, where d∈[0,1] is the difference modulo one. Thus p≤3/4, with equality at a difference of opposite point masses. If σ vanishes the success probability is zero and the conditional success state is undefined.

For the real source σ_B=law_B(16X_k)−law_B(16X_k+10I_k), p_B=(3/2)J_B is therefore an honest probability from a specified preparation and readout. By the parent scalar theorem, p_B→0 is equivalent to base-16 normality of π. The scale reflection above constructs a second encoding of the universal normalization. It supplies no independent upper bound on this selected probability. [Source-filtered trace](SELECTED_TRACE.md) · [Prime-projected version](PROJECTED_REFLECTION.md)

For a single finite q-grid source one can run exactly the same experiment on a finite register. Start with an unbiased sign for n, and report signed n modulo q. The prior on residues is

    w₀=q⁻²,         w_r=3/[q² sin²(πr/q)]   (0<r<q).

This follows by summing 1/[2ζ(2)n²] over signed representatives using the cotangent partial fraction expansion. These real algebraic probabilities add to one and push forward consistently under reduction to a divisor of q. Since σ is real and on the grid, |σ̂|² is even and q-periodic. Its expectation against w, divided by four, is the same p(σ). The aliased residue zero has positive prior mass and zero success probability for every neutral grid source. At q=2 the prior is (1/4,3/4); an antipodal point difference passes exactly on the odd residue, realizing the upper bound 3/4. [Finite residue transform and fields](ARITHMETIC_PROJECTION.md)

## Which prime-cutoff observer produces the first energy level?

Write P_y for the set of positive integers with no prime divisor at most y, including 1. Use a finite upper cutoff N≥1 and give each surviving n≤N weight n^(−s), divided by the sum of the surviving weights. These are ordinary probabilities at either s=2 or s=−1. For s=2 the mass outside 1 is at most Σ_(n>y)n⁻² for every N. All joint limits y,N→∞ give the point mass at 1. With the initially unbiased momentum sign they give the mixture of |+1⟩ and |−1⟩, with a definite energy and an unresolved sign.

At s=−1 the order of operations matters even for these finite positive states. Write p for the least prime greater than y. For N<p only 1 survives. For N≥p the weight of 1 is at most 1/(1+p). Every other survivor exceeds y. Along increasing cutoffs y,N→∞ this gives an exact dichotomy on bounded energy events. If p>N eventually the limit is the ground level of the positive sector. If p≤N eventually the probability of every finite set goes to zero; if the two cases recur there is no limiting ground-level probability. For fixed y and N→∞, arbitrarily many integers in the residue 1 modulo the product of the excluded primes survive, again giving escape. Sending y→∞ first at fixed N gives probability one on 1. No probability on positive integer momentum can assign probability zero to every finite set.

A third operation is meromorphic evaluation of the uncut negative-order residue weights. On the even and odd outcomes the normalized evaluations are (2,−1), since the even Dirichlet sum is 2^(−s)ζ(s). A positive probability transition from the prior at order 2 cannot produce this vector. Equivalence of all outcomes requires declaring the underlying experiment and transporting its sensors. Parity exchanges |+1⟩ and |−1⟩ while preserving their energy. A measurement of signed momentum distinguishes them perfectly. The heat-scale probability and the prime-cutoff limit give two concrete ways to specify what it means to realize one underlying excitation. [Chirality on actual BBP edges](ORIENTED_SOURCE.md) · [Executable calibrations](reflected_states.py) · [Receipt](reflected_states_receipt.json)
