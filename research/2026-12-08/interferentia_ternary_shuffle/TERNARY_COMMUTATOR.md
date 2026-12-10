# TS-01–03 — A binary/ternary order-shuffle criterion with no entropy hypothesis

Pinned parent #758 at 54341a59a9de6c85453c936c9d4425e6b32cd351, DIAGONAL_DRIFT, OBSERVER_INFORMATION, CLOCK_CONDITIONING and BERNOULLI_GAPS. #757 and #756 are read-only donors. The author conjectures that the interaction of 2 and 3 maximally shuffles order and is responsible for pi normality. This packet constructs a precise conditional mechanism on an actual source-derived pair of coordinates. It does NOT prove that the required shuffle is realized by the original source.

Use the genuine #758 rational moment approximants P_k, Y_k=16^k P_k, I_k=Y_(k+1)-16Y_k, and their circle readings y_k,i_k. Inherit the proved all-shell equidistribution of i_k, and the slow variation ||i_(k+1)-i_k||=O(k^-1/4) from DIAGONAL_DRIFT. The actual projected coordinate x_k={15Y_k+I_k} equals {Y_(k+1)-Y_k} and tracks {(16-1)16^k pi/16} up to o(1). Inherit the proof that equidistribution of this projected coordinate is equivalent to base16 normality of pi. No new approximation scheme or modified seed is introduced.

Every limiting shell law mu of (y_k,i_k) on T² is invariant under S(y,i)=(16y+i,i) and has Haar second marginal. The #758 proof is by exact skew recurrence, slow innovation variation and shell endpoints. Let A(y,i)=(3y,i), a DECLARED ternary action in this chart. This is NOT multiplication by three on the projected coordinate x, nor does existence of a 3-adic clock establish that A preserves mu.

## TS-01. Noncommuting actions generate a uniform translation

The exact compositions are
    S A(y,i)=(48y+i,i),
    A S(y,i)=(48y+3i,i)=tau S A(y,i),
    tau(y,i)=(y+2i,i).
If mu is invariant under both S and A, its pushforwards under both compositions equal mu, and hence tau_*mu=mu. Since i has Haar law, disintegrate over i. For almost every i, the conditional law of y is invariant under translation by 2i. This follows by applying the invariance to a countable collection of Fourier tests times arbitrary continuous tests of i. For every nonzero integer h, (1-e(2hi)) times its conditional Fourier coefficient is zero. Haar assigns zero mass to the finite zero set of this factor; take the countable intersection. Thus all conditional laws are Haar almost everywhere, and mu is product Haar. No ergodicity or positive-entropy hypothesis is needed. Compare Rudolph's classical rigidity theorem for jointly invariant ergodic ×2 ×3 measures with positive entropy, https://doi.org/10.1017/S0143385700005629. The new mechanism is the noncommuting affine chart and the independently established continuous uniform innovation, not merely two commuting multipliers.

In fact the weaker premise (SA)_*mu=(AS)_*mu suffices. The common law lambda is tau-invariant with Haar second marginal, so it is Haar² by the same argument. The map SA is a finite torus covering, Lipschitz and sending null sets to null sets. Thus (SA)_*mu=Haar² implies mu absolutely continuous (use compact subsets of null sets and regularity). Its projection x=15y+i is absolutely continuous, invariant under ×16 by S invariance, and therefore Haar by Riemann–Lebesgue along ×16 ladders. Equivalently mu itself is Haar², by the absolutely continuous conditional law and S invariance, or #758 OBSERVER_INFORMATION. Conversely normality implies mu=Haar² by that cited theorem, so the two compositions have equal laws.

The action A must be justified in the *chosen chart*. Multiplication by 3 on x with i fixed is not A: A sends x to 3x−2i. It is the discrepancy of these distinct actions that creates the translation. A locked law with i Haar and x=0 can be invariant under tripling x while failing the skew order-shuffle. Do not claim that ordinary ×2 ×3 invariance alone implies Haar. Nor infer an additional natural symmetry from the factorization of a Bernoulli denominator.

## TS-02. A smaller finite-frequency sufficient test and explicit witness budget

Let c_B(a,l)=B^-1 sum_(B<=k<2B) e(aY_k+lI_k), e(t)=exp(2pi i t). Define the actual order commutator difference
    D_B(q,l)=B^-1 sum_k [e(q(48Y_k+I_k)+lI_k)
                          -e(q(48Y_k+3I_k)+lI_k)]
            =c_B(48q,l+q)-c_B(48q,l+3q).
All inputs are literal source rational observations. This definition does not assume ternary invariance. For h≠0 and j>=0 put
    d_j=c_B(240h,(16+10j)h).
Then
    d_j-d_(j+1)=D_B(5h,(11+10j)h).
The genuine output character average is c_B(15h,h). Exact skew recurrence and a shift of the sampled shell pay
    |c_B(15h,h)-d_0|
        <= a_B(h):=2/B+2pi |h| B^-1 sum_k ||i_(k+1)-i_k||
        =o(1) for fixed h.
Indeed 240h Y_k+16h I_k=15h Y_(k+1)+h I_k. Replace I_k by I_(k+1) and reindex, retaining both costs.

For integer L>=2 let eta_B=max_(1<=r<L) |B^-1 sum_k e(10rh I_k)|. For fixed L,h, eta_B->0 by the genuine innovation theorem, not by normality. On the uniform finite shell, apply the Gram matrix bound to the L unit vectors e(-(16+10j)h I_k), whose off-diagonal inner products have magnitude at most eta_B. The operator norm of their Gram matrix is at most 1+(L-1)eta_B (row sums, or Cauchy–Schwarz). Testing against e(240hY_k), a unit vector, yields
    sum_(j<L) |d_j|² <= 1+(L-1)eta_B.
There is an index j with |d_j|<=sqrt((1+(L-1)eta_B)/L). Telescope the order differences back to d_0. Hence the fully finite inequality
    |c_B(15h,h)| <= a_B(h) + sqrt((1+(L-1)eta_B)/L)
                     + sum_(j=0)^(L-2)|D_B(5h,(11+10j)h)|.   (TS)
This is the paid selected-frequency reduction. Its finite Gram bound holds without any assumed independence of the original phases.

Thus pi is base16 normal iff for every fixed nonzero integer h and j>=0,
    D_B(5h,(11+10j)h) -> 0 on all integer shells.
Sufficiency: fix L, let B->infinity, then L->infinity in TS and use the inherited Weyl equivalence. Necessity: normality gives product Haar joint limits by #758, so every fixed difference tends to zero. No uniform growing-frequency hypothesis or new entropy condition is needed. If |c_B(15h,h)|>=epsilon on witnessing shells, choose a fixed L>16/epsilon². For all sufficiently large witnessing shells the first two paid terms total <=epsilon/2. At least one of the L-1 specified order differences then has magnitude >=epsilon/[2(L-1)], and a fixed one does so on a further subsequence. This is a quantitative inverse: persistent nonnormality forces a persistent ternary-order discrepancy in a finite bank, with size of order epsilon³ for this choice of L.

The full equality of the composition laws is stronger than necessary for this argument; the displayed frequency family suffices. Bessel summability in the innovation coordinate is a genuine finite spectral budget, unlike assuming an L² density of an unknown nonnormal circle law. The arithmetic debt is to show D_B tends to zero on the SELECTED source. This is an equivalent criterion with a source-derived uniform auxiliary coordinate, not yet an upper bound and not automatically easier than TARGET PS.

## TS-03. Hostile tests and next probe

On the continuum the locked comparison x=0, i Haar, can be realized by y Haar and i=−15y. It satisfies S invariance, has uniform individual readings, but the two ternary order paths differ, e.g. for h≠0 their harmonic coefficients at q=5h,l=11h are 1 and 0. It fails the required gate. On a finite coprime grid, uniform i has positive mass at i=0. The law uniform in y at every i≠0 but concentrated at y=0 when i=0 is invariant under both actions on a grid where 16 and 3 are units. It is not uniform on the joint grid. This calibrates the load-bearing atomless innovation condition and prevents inference from finite grid uniformity alone.

Next arithmetic offensive: use #758's explicit rational lane convergents and exact innovation clock-conditioned uniformity to control these two signed mixed moments on the same physical shell. In particular (TS) reduces the target to a specific polynomial-size fixed harmonic bank rather than imposing invariance of all charts as an axiom. The auxiliary uniformity alone is insufficient; the old phase and the innovation can remain coupled. No upper bound on the selected D_B, no TARGET PS, normality, R0/R1 or RH proof.

