# A positive density in the moving tube has a non-cancellable cost on the wider tent

Use the original Main XXVII zero-seeded orbit, or an explicitly identified different seed. Write P_B for the number of ordered PS far pairs in the SP2 narrow moving tube, divided by B². Orient each pair by increasing clock when testing the center. L_B is the signed far sum of the full width-1/16 tent, also divided by B². Then

    L_B ≥ [(16²−1) sin²(π/16)/3] P_B² − o(1).

The error is uniform in the initial seed when the source and grids are kept fixed. In particular the rest of the signed tent cannot cancel a positive density of recurrent tracking. This implication prices the *entire* shoulder, permits arbitrary signs there, and uses no independence of the arithmetic clocks. The actual value or limiting density of P_B is unknown. The power two is sharp for this type of uniform inequality. The numerical constant is a lower bound.

### A collision inequality on the circle

For a circle probability ν write V for the mean square of its centered periodic distribution-function discrepancy, namely the variance under uniform t of F(t)−t, where F(t)=ν([0,t]). If X,X' are independently drawn *indices from this empirical law*, and 0≤e<w=1/J≤1/2 with J an integer, then

    (1−e/w) Pr(‖X−X'‖≤e) ≤ 2w + sqrt(12V).                  (1)

The independent draws in this formula just enumerate the double sum over all ordered pairs including the diagonal.

Proof. Cut the circle into J cells of length w with any common rotated origin. Denote their masses by p_i. Subtracting the mean of the primitive makes V invariant under rotations. Let Q(u) be the quantile in the chosen coordinate, and c the mean of Q(u)−u. The elementary one-dimensional identity

    V = ∫₀¹ (Q(u)−u−c)² du

also holds for atoms. Indeed ∫F²=1−2∫uQ(u)du by layer integration, and 2∫tF(t)dt=1−∫Q². The two uncentered squares therefore have equal integrals, and their means before squaring have opposite signs. On the successive quantile interval of length p_i, Q(u) lies in a fixed interval of length w. The squared distance of u to any translated interval of length w integrates to at least (p_i−w)₊³/12 there: center the shorter interval in the longer to minimize the cost. Summing gives Σ(p_i−w)₊³≤12V. Put q_i=(p_i−w)₊. We have p_i²≤q_i²+2wp_i and Σq_i²≤sqrt(Σq_i³ Σq_i)≤sqrt(12V). Thus Σp_i²≤2w+sqrt(12V) at every origin. A random origin puts a pair at distance at most e in the same cell with probability at least 1−e/w. This proves (1).

### Price on the genuine chronology

Apply (1) to the full shell of completed phases z_n. Every tracked pair has completed distance at most e_B=1/(B²W)+1/(10B³)+1/H_B, by SP2 and h<B. Thus its probability with the B² denominator is bounded by the left-side collision probability. Take, for instance, J=floor(sqrt B), so w→0 and e_B/w→0. Let A_* be the full signed tent energy of z_n, and W_B(k) its Fourier means. The Fourier series of the centered primitive gives 4π²V=Σ_{k≠0}|W_B(k)|²/k². The [every-tick shift bound](../../2026-12-07/persistent_mode_boundaries/ARC_DISCREPANCY.md) applies at b=16. For completeness, on b∤s the squared sinc weight in A_* is at least b²sin²(π/b)/(π²s²). On k=b^j s multiply the inequality |W_B(k)−W_B(s)|≤2j/B by 1/|k| and take the Euclidean triangle inequality. Since Σ_j b^(-2j)=(1−b⁻²)^(-1) and Σ_j j²b^(-2j) is finite,

    sqrt(12V) ≤ sqrt[3/((b²−1)sin²(π/b))] sqrt(A_*) + O(1/B).

On the same prime-birth mask PS3 gives |L_B−A_*|≤15(2 floor(B^(1/5))+1)M_B/B + 512(H_B⁻¹+(8B+1)⁻²), with M_B the maximal prime-birth block length. This tends to zero by the inherited prime-gap estimate. Combining with (1) and squaring the positive part proves the claim. This also supplies a finite inequality by retaining J,B,M_B,H_B and the explicit shift constant from the linked theorem.

### Positive tracking, diffuse bias and the optimal power

For each odd d=16j+1, take the uniform measure on the d equispaced phases. Multiplication by 16 permutes them. Its diagonal collision mass is 1/d, and its full one-digit energy is exactly 15/d². Indeed a translated window contains j or j+1 grid points with probabilities 15/16 and 1/16. This invariant law is realized as a shell limit with the same small forcing and a changed seed: concatenate increasingly long digit segments from the rational radix orbits in this finite set with the time fractions 1/d per starting phase. For the sharpness statement *at the shrinking tube scale*, in cycle m give each of the d starting phases m² consecutive digits of its own expansion, using complete periods or discarding a bounded endpoint per run. Up to a shell index B, digits within O_d(log B) of a change of run have density O_d(log B/B^(2/3)); an incomplete cycle has relative length O_d(B^(-1/3)). Elsewhere the completed phase is within B⁻⁵ of its target grid point. Its distribution over the d targets tends to uniform, since each grid point was used at every starting phase with equal run length and the radix map permutes the grid. Equal-target pairs are in the SP2 band eventually, even for h=1; different-target pairs eventually miss it. Rounding and the far mask cost o(1). The asymptotic tracking mass is 1/d and the signed energy is 15/d². Fix each d before letting B tend to infinity. Varying d then rules out replacing the quadratic power by any smaller exponent with a uniform positive coefficient. This construction changes the seed by choosing the completed starting phase; it does not supply a different zero-seeded BBP history.

Conversely there is an atomless example with vanishing tracking density and a substantial signed shoulder. Take any generic point for the stationary law of independent equally likely digits 0 and 1 in radix 16 and use its phase as the completed initial condition of the same forcing. Such points exist by the ergodic theorem, and full prefix convergence gives the same law on doubling shells. Its limiting measure μ is atomless and supported on [0,1/15]. By weak convergence of product measures and shrinking of the band, the normalized number of tracked pairs tends to zero: for every fixed ε>0 it is eventually bounded in upper limit by (μ×μ){‖x−y‖≤ε}, which decreases to zero. On the other hand a window of length 1/16 can see this support for at most 31/240 of its possible origins. The normalized occupancy has mean one. Cauchy–Schwarz forces its squared mean integral minus one to be at least 240/31−1=209/31. Thus even a complete upper bound on tube occupation would leave a separate signed-shoulder obligation. These are classical orbit controls for the specified instruments.

[Selected carry and far mask](../../2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md) · [Finite checks](signed_occupation.py)
