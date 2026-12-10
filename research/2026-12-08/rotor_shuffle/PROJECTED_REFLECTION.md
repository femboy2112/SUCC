# Arithmetic projection and negative spectral evaluation

Use the positive-momentum sector of K=N² from [the rotor normalization](ROTOR_TRACE.md). Its levels are n² for n≥1; write z=2s for the Dirichlet exponent in Tr K^(−s). Consequently the reflection from s=1 to s=−1/2 on this rotor is the reflection from z=2 to z=−1. For a finite set of distinct primes S let Q=∏_(p∈S)p (empty product 1), P_Q project onto indices coprime to Q, and D_Q(z)=∏_(p|Q)(1−p^(−z)). Write

    A_Q(z)=Tr(P_Q K^(−z/2))=Σ_(n≥1,(n,Q)=1) n^(−z)=ζ(z)D_Q(z),    Re z>1.

The trace first defines the convergent germ; the last expression supplies its unique meromorphic continuation. On the positive trace side Euler projection and exhaustion are ordinary linear measurements. Indeed P_Q K⁻¹ converges in trace norm to the single n=1 eigenprojection as S exhausts all primes. The error in that norm is A_Q(2)−1. More generally A_Q(z)→1 locally uniformly on Re z>1 by dominated convergence against n^(−σ) on each compact subset with real part ≥σ>1.

## A counterexample on the same spectral family

At the continued inverse exponent the *same* projected trace is

    A_Q(−1)=−(−1)^|S| φ(Q)/12.

Its modulus diverges along every exhaustion, and adjoining the primes one by one alternates its sign. Continuing the limit function 1 first gives 1 at −1. Even a zero-mass rotor charge admits this discrepancy: for σ=δ₀−δ_(1/2) the squared Fourier weights are four on odd modes and zero on even modes. Once 2 divides Q its selected Dirichlet series is exactly 4A_Q(z). This already rules out a general interchange of projection limit and continued trace at −1, including in the signed observation model. The excluded zero Fourier mode of the rotor plays no part in this example.

## The finite paired completion

Let c_Q(k)=Σ_(u mod Q,(u,Q)=1)exp(2πiku/Q), the unnormalized finite Fourier transform of the coprimality projector. Inclusion–exclusion gives c_Q(k)=Σ_(d|gcd(k,Q))d μ(Q/d). Thus the Dirichlet spectrum of the dual arithmetic observation is

    B_Q(z)=Σ_(k≥1)c_Q(k)k^(−z)=ζ(z)∏_(p|Q)(p^(1−z)−1).

It has an exact, cutoff-by-cutoff relation to the forward observation:

    Q^(−z)B_Q(1−z)=ζ(1−z)D_Q(z)
                   =2 Γ(z)(2π)^(−z)cos(πz/2) A_Q(z).

Each equality is between meromorphic functions, and the second uses the Riemann functional equation. In particular

    A_Q(2)=−2π² Q⁻² B_Q(−1).

The period scale Q and the Fourier-dual observation are determined by the same finite projector. For example Q=6 gives A_6(−1)=−1/6, B_6(−1)=−2, and A_6(2)=π²/9. At −1 the ratio between Q⁻²B_Q(−1) and A_Q(−1) is ∏_(p|Q)[−(p+1)/p²], the inverse of [#759's reflection multiplicity](https://github.com/femboy2112/SUCC/blob/fbd789f2f304a63a48b999a92e6991bf0cec1c5f/research/2026-12-08/basel_two_three/REFLECTION_SELECTOR.md). The finite-dual calculation thus derives the local grade normalization from Fourier transport.

Along arbitrary prime exhaustions Q^(−z)B_Q(1−z) converges locally uniformly on Re z>1 to 2Γ(z)(2π)^(−z)cos(πz/2). At z=2 the transported negative evaluations tend to −1/(2π²); multiplying by the Archimedean reflection coefficient −2π² recovers the unit eigenvalue. At every even 2m≥2 the corresponding limit is 2(−1)^m(2m−1)!/(2π)^(2m). These conclusions use convergence on the original right half-plane. No Euler product is multiplied at a negative real argument. [Riemann reflection](https://dlmf.nist.gov/25.4) · [Finite Fourier arithmetic and Ramanujan sums](https://dlmf.nist.gov/27.10) · [The BBP germ route to ζ(−1) in #757](https://github.com/femboy2112/SUCC/blob/91e1b3c703deeb0063978cbd335c5774f132c393/research/2026-12-08/interferentia_reflected_adelic_germ/SKELETON_KEY.md)

## Finite Fourier duality recovers the actual signed harmonic

For any real even L-periodic profile a, write a*(k)=Σ_(0≤r<L)a(r)e(kr/L) and A_a(z)=Σ_(n≥1)a(n)n^(−z), continued via the L Hurwitz zetas at shifts r/L, 1≤r≤L. The profile at residue zero is included at all positive multiples of L. It does not add a physical n=0 eigenstate. Then, identically,

    L^(−z) A_(a*)(1−z)=2Γ(z)(2π)^(−z)cos(πz/2) A_a(z).

Indeed expand A_(a*)(1−z)=L^(z−1)Σ_(r=1)^L a*(r)ζ(1−z,r/L). In the Hurwitz Fourier series the sine terms cancel by evenness, and Σ_r a*(r)cos(2πnr/L)=L a(n) by finite Fourier inversion. For residue zero, use the Riemann functional equation. Absolute convergence on Re z>1 and continuation give the result. Equivalently the normalized dual is a*/√L and the completed pair is (L/π)^(z/2)Γ(z/2)A_a(z) at z and the same expression for a*/√L at 1−z. Changing to a larger common period only compensates the changed Fourier transform by its conductor. [Hurwitz Fourier series and integer values](https://dlmf.nist.gov/25.11)

For the authentic empirical signed shuffle law σ_B (total variation ≤2), let q_B be any common denominator of its support, h≥1, and put

    L=lcm(q_B,Q),  a(n)=|σ̂_B(hn)|² 1_((n,Q)=1).
    R_(B,h,Q)=−2π² L⁻² A_(a*)(−1)=Σ_{n≥1, gcd(n,Q)=1} |σ̂_B(hn)|²/n²,

where the last sum runs over positive n. The equality uses the actual ordered-pair gap profile; it requires neither multiplicativity of its coefficients nor primality independence. If S contains every prime at most y for integer y≥1, then

    0 ≤ R_(B,h,Q)−|σ̂_B(h)|² ≤ 4/y.

Indeed n=1 is retained, every other surviving n exceeds y and |σ̂_B|≤2. This error bound is uniform in h, B, and the arithmetic size of q_B. In particular, for any exhausting y(B), the selected signed harmonic is recovered by the arithmetic projection limit of a finite, transported negative spectral evaluation. The same projection on the untransformed negative series failed already on the signed two-point control above.

For a single nonnegative scalar use the first H positive harmonics. Since π²J_B=Σ_(h≥1)|σ̂_B(h)|²/h², the following bound holds at every B:

    | Σ_(h≤H) R_(B,h,Q)/h² − π² J_B | ≤ 4ζ(2)/y + 4/H.

Thus each simultaneous choice y(B),H(B)→∞ yields an equivalent criterion for the actual signed shuffle. In particular one can take y(B)=H(B)=⌊log(2+B)⌋. This is a uniform transport theorem between two finite observations of the same selected arithmetic. The application to base-16 normality still needs an upper bound on their values on the four-lane source. Neither the Euler projector nor its dual supplies the upper bound just by changing representation.

## Exact recovery with a fixed finite pair of primes

There is a sharper way to combine the measured channels. For any finite S, every positive integer is uniquely du with d supported on S and (u,Q)=1. Positive summation gives the exact reconstruction

    π²J_B = Σ_(d supported on S) R_(B,d,Q)/d².

The partial sum over these d≤H includes every original harmonic index n≤H once. Its nonnegative omission is therefore at most 4/H, uniformly in S, B and q_B. In particular either a fixed finite S or a shell-dependent prime exhaustion works. The decomposition follows from unique factorization of the harmonic *indices* and requires no factorization of the source's squared Fourier weights.

For S={2,3}, take a rectangle of depths 0≤a<A, 0≤b<C and sum 4^(−a)9^(−b) R_(B,2^a 3^b,6). In units divided by π², its exact nonnegative remainder is

    4^(−A) E((T_(2^A))_*σ_B) + 9^(−C) E((T_(3^C))_*σ_B)
       − 4^(−A)9^(−C) E((T_(2^A 3^C))_*σ_B),

where E(σ)=Σ_(h≥1)|σ̂(h)|²/(π²h²). The omitted harmonic indices are divisible by 2^A or by 3^C. This proves the formula by inclusion–exclusion. The remainder is at most (4^(−A)+9^(−C))/2: for any difference of probabilities, E≤1/2 by averaging Hilbert-space differences of point amplitudes whose squared separation is 2t(1−t)≤1/2, t the fractional difference. There are only A·C signed, negative-order trace evaluations in the retained rectangle. It attains exponentially small error in each depth even when the native rational period is much larger. The topology of the spectrum and the harmonic occupation of the two paths enter in separate parts of this estimate.

**Exact evaluation and controls.** A rational way to compute R/π² uses Möbius deletion as Σ_(d|Q) μ(d)d⁻² E((T_(hd))_*σ_B), where E is the Bernoulli quadratic measurement. On the reflected side use A_(a*)(−1)=−L/2 Σ_(r mod L)a*(r)B₂({r/L}) and finite Fourier inversion. When L is enormous, each signed gap contributes only d lifts to the r-sum for each d|Q: for x−y the condition is r+Lh(x−y)=0 modulo L/d. Keeping the period instead of allocating all L cells permits exact checks on genuine rational registers. The [probe](projected_reflection.py) compares these two computations, the raw projected divergent sequence and its normalized Ramanujan dual. It also tests a deliberately omitted period factor and the distinct cutoff profiles. The analytic statements follow from the identities and bounds above.
