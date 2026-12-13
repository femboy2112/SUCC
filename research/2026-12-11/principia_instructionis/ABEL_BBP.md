# IN-08 — Positive primitive Green resolvent on the actual BBP source

**PROVED LOCAL:** quantitative transport and equivalence, not a selected cancellation estimate.

## 1. A single positive analytic energy

For integer b>=2, let z_n={b^n α}, e_h(x)=exp(2πihx), T_b x=bx mod1. Keep the actual same source trajectory, not a Haar preparation. Put

    μ_r=(1−r) sum_{n>=0} r^n δ_{z_n},      0<r<1,
    a_r(h)=∫ e_h dμ_r,
    E_b(r)=sum_{h∈Z, b∤h} |a_r(h)|²/h².

Here h=0 is excluded by b∤h, including for composite b. Use H^{-1} seminorm of a signed measure σ, ||σ||_{−1}²=sum_{h≠0}|σhat(h)|²/h² (zero mode omitted). The primitive restriction is a contraction. Absolute convergence holds for finite measures. E_b is a fixed positive inverse-Laplacian energy, in the convention without 2π factors. Its relation to the standard Green kernel is exact:
B_2(t)=t²−t+1/6, extended periodically. Twice integrating its Fourier coefficients yields sum_{h≠0} e_h(t)/h²=2π² B_2({t}); the Fourier series is absolutely convergent and equals the continuous periodic function, including at integers. Removing divisible frequencies gives

    E_b(r)/(2π²) =
    ∫∫ [B_2({x−y})−b^{-2} B_2({b(x−y)})] dμ_r(x)dμ_r(y).

The code evaluates this kernel exactly for finite rational subprobabilities or probabilities. A second route: for measure μ of mass m, a periodic primitive f(t)=μ([0,t])−m t has distributional derivative μ−m Haar (the endpoint jump is included), and the nonzero Fourier coefficients obey |fhat(h)|=|μhat(h)|/(2π|h|). Consequently the full normalized kernel equals 2∫|f−∫f|²; primitive energy subtracts b^{-2} times the full normalized energy of (T_b)_*μ. This is the independent piecewise-polynomial integration oracle in the tests.

For the canonical width-1/b interval variance (integrated over all interval origins), the weights are sin²(πh/b)/(π² h²) at h≠0 by Fourier integration of the interval. On b∤h the sine squared lies between sin²(π/b)>0 and 1. Thus the inverse-Laplacian primitive norm and the width-one digit norm are uniformly comparable. Do not replace the proof spine's actual selected chronological aperture without accounting for the new weighting. A single unweighted finite primitive energy can vanish on the uniform grid of denominator b, despite nonuniformity on the circle (all its nonzero Fourier coefficients have b|h). Approximate invariance below supplies the missing constraint.

## 2. Quantitative Abel to ordinary chronological shell transport

The exact orbit law gives μ_r=(1−r)δ_{z_0}+r (T_b)_*μ_r, hence the signed total-variation norm (full mass norm, not half-distance) satisfies ||(T_b)_*μ_r−μ_r||_TV<=2(1−r). Iterating by contraction,

    |a_r(b^i k)−a_r(k)|<=2i(1−r).

In particular every fixed nonzero mode is controlled from its primitive rail. A stronger norm estimate follows by writing h=b^i k with b∤k and applying Minkowski in the weighted sequence space:

    ||μ_r−Haar||_{−1}
    <= (1−b^{-2})^{-1/2} sqrt(E_b(r))
       + [2π/sqrt(3)] sqrt(x(1+x))/(1−x) (1−r), x=b^{-2}.

Here sum_{b∤k}1/k²=(π²/3)(1−x), sum_i i² x^i=x(1+x)/(1−x)^3. The same first inequality for a_r(b^i k) supplies the quantitative error term. This is an Abel measure property, not true of arbitrary single snapshots.

Set I_B=[B,2B), B positive integer, ν_B uniform on the B actual clock states there, W_B(h)=∫ e_h dν_B, and r_B=B/(B+1). Direct domination of the actual measures gives ν_B<=C_B μ_{r_B}, where C_B=[B(1−r_B)r_B^{2B−1}]^{-1}<=2e². Proof: compare the weights of each actual clock in I_B, then sum even if phase labels repeat. Since (1+1/B)^{2B−1}<e² and (B+1)/B<=2, the constant is uniform.

For b∤h and integer J>=1 define g=J^{-1}sum_{i=0}^{J−1} e_{hb^i}. Each of its orbit evaluations is a shifted copy of e_h; endpoint accounting gives |W_B(h)−∫g dν_B|<=(J−1)/B. Cauchy–Schwarz and domination give |∫g dν_B|²<=C_B∫|g|² dμ. Expand the latter as 1/J plus cross terms of frequencies h(b^j−b^i), i<j. For k=h(b^{j−i}−1), b∤k since gcd(b,b^{j−i}−1)=1. Therefore
|a_r(b^i k)|<=|k| sqrt(E_b(r))+2i(1−r)
<=|h| b^J sqrt(E_b(r))+2J(1−r).
The total cross-term coefficient is (J−1)/J<=1. Thus the explicit deterministic estimate is

    |W_B(h)| <= (J−1)/B
       + sqrt{ C_B [ 1/J + |h| b^J sqrt(E_b(r_B)) + 2J(1−r_B) ] }.       (IN8a)

No assumption of independence, normality or random phase. A large J incurs the exponential frequency cost b^J; no uniform rate is claimed from the mere existence of a limit. If E_b(r_B)→0, first fix J then send B→∞, then send J→∞. All primitive shell modes vanish. Every fixed divisible mode is a fixed chronological shift of its primitive mode, with boundary discrepancy <=2i/B. Hence all fixed nonzero shell modes vanish, and ordinary prefix averages vanish by decomposing [0,N) into shells of recursively halved sizes, up to O(log N) endpoints and a negligible initial portion. Weyl criterion proves base-b normality. Conversely ordinary prefix Weyl cancellation implies Abel cancellation: for S_N=sum_{n<N} e_h(z_n), a_r(h)=(1−r)^2 sum_{N>=1} r^{N−1} S_N, a weighted average of S_N/N with normalized nonnegative weights. Finite initial weights vanish and tail is small when S_N/N→0. Dominated convergence in summable h^{-2} gives E_b(r)→0.

Thus normality iff E_b(r_B)→0, a one-positive-energy resolvent criterion with explicit chronological conversion. A rational constant tape gives a countercontrol to claiming it automatically; primitive-blind finite grids without the dynamical approximate invariance do not satisfy the argument.

## 3. Authentic BBP forcing and finite receipt

Use the exact canonical mainline proof-spine source, b=16, r_P(n)=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2), U_0=0, U_n=bU_{n−1}+r_P(n). Write x_n={U_n}. The inherited BBP completion z_n={b^n π/16}={U_n+T_n}, with 0<T_n<=(8n+1)^{-2}; see docs/principia/PROOF_SPINE.md. Define the raw Abel measure μ_r^raw using x_n rather than z_n. The raw orbit is FORCED and is not invariant under T_b. Do not apply the unforced estimate to it directly.

For two point masses a,b at circular distance d, the Bernoulli formula gives ||δ_a−δ_b||_{−1}²=4π² d(1−d)<=4π² d. Thus, by summation in the norm and the genuine tail bound,

    ||μ_r^raw−μ_r||_{−1}
      <=2π(1−r)sum_{n>=0} r^n sqrt(T_n)
      <=2π(1−r)[−log(1−r)]/r.                                  (IN8b)

The second bound uses 8n+1>=n+1. Consequently the difference of the square roots of the raw and completed primitive energies is bounded by the right-hand side of IN8b. It tends to zero, even at r_B=B/(B+1). Substituting sqrt(E_b^raw)+this error in IN8a is legitimate. Normality of pi in base16 is equivalent to vanishing of this raw source-derived positive Abel energy at r_B, and not to the same result for an arbitrary changed seed or a source-averaged model. The initial pi/16 shift has no effect on base16 normality.

For an exact N-term rational subprobability μ_{r,N}^raw=(1−r)sum_{0<=n<N} r^n δ_{x_n}, the omitted mass is r^N. With E normalized by 2π², the difference of square-root primitive energies from the infinite raw law is <=r^N sqrt((1−b^{-2})/6), directly from the sum of primitive h^{-2}. Therefore the finite kernel gives a rigorous interval for the infinite weighted energy norm, with explicit truncation and completion errors. At r_B, choose N/B→∞ to send the truncation bound to zero; finite N∼B does not do so. The test uses only finite raw source through 64 clocks and compares exact rational kernel and CDF integration; it does not estimate the infinite energy or assert normality.

**Open arithmetic target:** prove E_b^raw(r_B)→0 for the actual zero-seeded BBP source. IN8a/b give a different route to the same canonical normality debt (TARGET PS), not a proof of that debt. In particular the positive energy, exact reciprocity, arithmetic instruction universality and source-correct finite computation do not imply its asymptotic cancellation. Next decisive probe: derive a source-dependent upper bound on the integrated marked primitive kernel using the literal forcing / prime-birth arithmetic, not only an equivalent criterion or a clock norm. No priority claim for classical Abel/Fourier identities.
