# How a surviving digit bias reappears across amplified scalar comparisons

Set b=16, c=10, P_k=16X_k, Z_k=P_k+cI_k. The two shell laws ν_B,ρ_B are respectively laws of these P_k,Z_k modulo one. Put E(μ)=J(μ−m) for Haar m, and D_r(B)=J((T_b^r)_*(ν_B−ρ_B)), where T_b(x)={bx}. Thus D₀(B) is the literal TS-07 scalar energy. There are two distinct operators: T_b acts on circle points; H⁻¹ weights each nonzero harmonic h by w_h=1/(2π²h²). On amplitudes T_b pushforward becomes b times the adjoint of the composition isometry f↦f(bx), as is seen on Fourier coefficients. In particular J((T_b^r)_*σ)≤b^(2r)J(σ). These maps amplify weak discrepancies at the cost of resolution.

## Recovering unshuffled energy in a limiting law

For a limiting pair (X,I) of [#758](../opposed_green_reflection/OBSERVER_INFORMATION.md), let ν be the law of X, and ρ the law of X+cI. Invariance under (X,I)↦(bX,I) preserves ν and identifies these marginals with the two path laws. I has Haar distribution. Disintegrate g_h(i)=E[e(hX)|I=i], where e(t)=exp(2πit). The constant and the exponentials at cb^r h, r≥0, are orthogonal in L²(di) for each h≠0. Their coefficients against g_h are ν̂(h) and ρ̂(b^rh); conditional invariance is used here. Summing Bessel's inequality with weights w_h gives the budget

    E(ν) + Σ_(r≥0) E((T_b^r)_*ρ) ≤ Σ_(h≠0) w_h = 1/6.

Thus D_r→E(ν) as r→∞: the squared energy of the invariant digit bias survives amplification, while the alternate path's energy tends to zero. The direction of this implication does not assume equality at rung zero. The same bound gives |(R⁻¹Σ_(r<R)D_r)¹ᐟ²−E(ν)¹ᐟ²|≤[(1/6−E(ν))/R]¹ᐟ² by the triangle inequality in the direct sum of R amplitude spaces. In particular every admissible pair satisfies the finite nonlinear separation law

    Σ_(r≥0) ( √E(ν)−b^r √D₀ )_+² ≤ 1/6−E(ν).

For instance, whenever √D₀≤√E(ν)/(2 b^(R−1)) for R≥1, one must have (1+R/4)E(ν)≤1/6. This gives an explicit inverse bound on zero-rung path agreement. The locked X=0, I Haar attains the full 1/6 budget at the invariant term alone. Exact norm-preserving Schrödinger evolution cannot by itself produce these estimates; they involve a frequency-reindexing operator and the measured invariant law.

## Quantitative recovery on the original finite clocks

Here the amplification depth may increase with the physical shell. For any fixed 0<κ<1/4 take R=⌊κ log_b B⌋. As B grows, on the literal rational paths,

    | (R⁻¹Σ_(r<R)D_r(B))¹ᐟ² − E(ν_B)¹ᐟ² | = O_κ(R^(−1/2)).

Hence π is base-16 normal iff this average of amplified discrepancies goes to zero. In the nonnormal case the same formula recovers the size of the selected digit energy along witnessing shells. This improves on taking the clock limit before the amplification depth increases. It estimates the accuracy of the recovery, not the size of the recovered quantity.

Here are uniform estimates justifying the clock and frequency cutoffs. Put 0<δ<(1/4−κ)/3 and K=⌊B^δ⌋. In the range |h|≤K, r<R, let F=C K b^R for a sufficiently large fixed C depending on b,c. The genuine drift I_k=a k^(3/4)+d+O(B^(−1/4)), a≠0, gives v=max |I_(k+1)−I_k|≪B^(−1/4) on the enlarged shell. For all nonzero integer |l|≤F the normalized mean of e(lI_k) has magnitude

    η ≪ F B^(−1/4)+B^(−3/4).

The first term is the uniform cost of replacing the drift by its power phase. For the latter the monotone derivative has size comparable to |l| B^(−1/4)=o(1). The elementary first derivative estimate costs O(B^(1/4)/|l|) before normalizing, by telescoping the phases as in [the drift proof](../opposed_green_reflection/DIAGONAL_DRIFT.md). All constants here are independent of h,l,r in this range.

Write C_B(h,l)=mean e(hP_k+lI_k). Since P_(k+1)−bP_k=b(I_(k+1)−I_k), replacing b^r P_k by P_(k+r), shifting I by r clocks and reindexing the endpoints costs at most

    u ≪ R/B + RF B^(−1/4)

on these character means. Consequently ν̂_B(b^rh) differs from ν̂_B(h) by O(u), and ρ̂_B(b^rh) differs from C_B(h,cb^rh) by O(u). For each fixed h the R vectors e(−cb^rhI_k) have Gram diagonal one and off-diagonal magnitude ≤η. Thus Σ_(r<R)|C_B(h,cb^rh)|²≤1+(R−1)η, even on this growing bank. For |h|>K the total inverse-rotor weight is O(1/K) and every probability coefficient is bounded by one. Summing and taking the direct-sum norm gives, in the averaged norm, a difference O(u+K^(−1/2)) between the amplified ν_B and R copies of ν_B, and an amplified ρ_B norm O(R^(−1/2)+√η+u+K^(−1/2)). The chosen exponents make all terms except R^(−1/2) vanish at a power rate up to logs. This proves the claimed recovery.

The same estimates give a useful frequency count without asserting convergence on every diagonally chosen rung. For example the mean over r<R of E((T_b^r)_*ρ_B) is O_κ(1/R). At a fixed threshold t>0, at most O_κ(t⁻¹) rungs can exceed t on any sufficiently large shell. This places a genuine finite trace budget on amplified arithmetic observations.
