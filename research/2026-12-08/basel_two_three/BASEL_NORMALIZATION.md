# Which reciprocal-square normalization actually singles out 2 and 3?

Let the observer follow the ordinary successor sequence 1,2,… . Its natural-number partial sums equal N(N+1)/2 and grow without bound. To ask for a finite residual one must specify which clock, which subtraction, and which regroupings the observer respects.

## Coherence that fixes the residual

Use the continuous additive cutoff t and K(t)=Σ_{n≥1} n exp(−nt)=exp(−t)/(1−exp(−t))². The undamped sum still diverges. The unit-clock expansion K(t)=t⁻²−1/12+O(t²) has a constant term, the special value ζ(−1). An alternative characterization is helpful for the proposed choice of observer. Suppose an assignment is linear on K(t) and its rescalings, takes the ordinary limit of bounded combinations with a limit at zero, and assigns the same finite part to K(t) and K(pt) for an integer p≥2. The combination K(t)−p² K(pt) has a finite ordinary limit (p²−1)/12. Therefore its assigned value is (1−p²) times the value of K, forcing −1/12. Already p=2 fixes it by the ordinary Abel value 1/4 of the alternating weighted sum; p=3 gives 2/3 as an independent scale check of the same prescription.

This residual also survives a broad change of *cutoff profile in the same additive clock*. For a smooth compactly supported function f on [0,∞) with f(0)=1, put g(x)=xf(x). Euler–Maclaurin on t⁻¹Σ_{n≥1}g(nt) gives t⁻²∫x f(x)dx−1/12+O_f(t²), since g(0)=0 and g′(0)=1. A sharp cutoff to N with its polynomial N(N+1)/2 has different endpoint terms. At the level of a *second cumulative sum*, Σ_{r=1}^N Σ_{n=1}^r n=N(N+1)(N+2)/6. These choices specify different observables of the successor history. [Bernoulli polynomials and Euler–Maclaurin](https://dlmf.nist.gov/2.10) · [Zeta values at integers](https://dlmf.nist.gov/25.6)

The actual shift from the BBP germ to the unweighted continuation is given by [RG-04/05 in #757](https://github.com/femboy2112/SUCC/blob/91e1b3c703deeb0063978cbd335c5774f132c393/research/2026-12-08/interferentia_reflected_adelic_germ/SKELETON_KEY.md). At grade −2 the four-pole expression includes −240ζ(−1)=20. Riemann reflection gives ζ(−1)=−ζ(2)/(2π²), so the convergent reciprocal-square sum equals π²/6. The real Gamma and trigonometric factor supplies the minus sign. This real-place normalization uses the period π. The [successor pair count](SUCCESSOR_BASEL.md) and the [finite spectral identity](SPECTRAL_SEAM.md) apply this relation to selected BBP data. [Reflection formula](https://dlmf.nist.gov/25.4)

## Exact classification of the deleted primes

For any finite or infinite set S of ordinary primes define its surviving reciprocal-square mass

    V(S)= Σ_{n≥1, p∤n for every p in S} n⁻²
        = (π²/6) ∏_{p∈S}(1−p⁻²).

All sums and products here are absolutely convergent. For infinite S the assertion follows by a limit of finite deletions.

**Theorem.** V(S)=(π/m)² for some positive integer m if and only if S={2,3} and m=3. In particular

    Σ_{gcd(n,6)=1} 1/n² = π²/9.

Indeed 1≤V(S)≤π²/6 forces √6≤m≤π, so m=3. We need product 2/3. If 2 is absent the product is at least 8/π²>2/3. If 3 is absent the product is at least 27/(4π²)>2/3 (π<22/7 suffices). Including both gives (3/4)(8/9)=2/3 exactly; every additional prime decreases the product. Thus the pair is singled out even if arbitrary infinite sets of deleted primes are allowed.

The stated choice of scale is essential. If a rational multiplier of π may be squared, deleting 2 and 17 gives (6π/17)². More generally deleting 2 and an odd prime p gives a rational square multiplier whenever (p²−1)/8 is an integer square, i.e. p solves the corresponding Pell condition. This provides a competing choice with the same formal appearance. Under the normalized law P(n)=n⁻²/ζ(2), v₂(n),v₃(n) are independent geometric variables and their common zero has probability 2/3. The observer is sampling positive integer addresses. The distribution of the individual orbit {16ⁿπ} is a further question.

At negative order the same deletions have factors (1−2)(1−3)=2. Their continued value is −1/6, the negative of the Bernoulli normalization in the actual pair-energy test. At positive order the result is π²/9. Consequently for Z₆(s)=(1−2⁻ˢ)(1−3⁻ˢ)ζ(s) one has Z₆(2)=−(2π²/3) Z₆(−1); this modified reflection constant retains both removed local factors.
