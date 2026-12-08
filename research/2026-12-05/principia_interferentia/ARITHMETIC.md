# Source-selected cross-pair budget — arithmetic attack and hostile controls

Parent is #700, exact c9e3f988e7661bc90ce43af398dc6fa8acea8ab2. See THEOREMS.md for TARGET PI. Preserve d=16,p=4,a=0 as target; p=1,a=0 is a calibration. Preserve the literal zero seed; no changed seed or averaged cyclotomic ensemble can certify the selected source.

## PI-06 — Full-block extension of BC-07, at a growing dyadic resolution

Keep BC-02's eligible prime birth construction: choose a fresh odd prime ell_j for each noninitial block j at its sampled first birth. For every sampled n in that block and i in any earlier block, the chosen prime's primary component of D_i is zero and the component of D_n is nonzero. This follows from BC-02's first-occurrence formula and the nonzero subsequent multiplication by 16, with ell_j not dividing 16^d-1; it holds throughout the block, not merely at first arrival.

Let alpha=ell_j D_n mod ell_j (the residue of the ell-integral product, with nonzero alpha). Let tau_ni be the centered representative of D_n-D_i modulo integers. For K=H_B dyadic, set

    c_n^+ = # earlier-block i with 0<tau_ni<1/K,
    c_n^- = # earlier-block i with 0<-tau_ni<1/K,
    m_n^+ = sum over those plus pairs of (1-K*tau_ni),
    m_n^- = sum over those minus pairs of (1+K*tau_ni).

Multiplying by ell_j annihilates integer contributions mod ell_j, including the nearest-integer carry. Thus

    ell_j m_n^+ = -K alpha c_n^+ (mod ell_j),
    ell_j m_n^- = +K alpha c_n^- (mod ell_j).                (PI-6)

Both factors K and alpha are units modulo ell_j. Each count is strictly below ell_j since there are at most N<=B earlier indices and ell_j>8(B+d). Recover it as the unique representative in [0,ell_j). Cross-block exact coincidence is excluded by the nonzero primary residue; the dyadic nonzero radius boundary is also impossible because D_n-D_i has odd reduced denominator. Therefore

    C_cross(B,K)=2 sum_(n outside initial block) (c_n^+ + c_n^-).

This extends the one-sided tent/count residue identity of BC-07 from first arrivals to every sampled n in each birth block, including a resolution K that grows with B. It provides an exact arithmetic reading of TARGET PI, not an upper bound: the one-sided mass already depends on the real carry and membership. Inverting the congruence does not make its least representative small.

Useful next lemma, OPEN: a zero-seed upper bound on the sum of these representatives (or on a faithfully transported majorant) of order o(N^2 log_b K/K). A bounded normalized cross count suffices, but is stronger than required. It must hold on all sufficiently large shells. Compare the selected residue against its complementary quotient/carry data; do not replace it with an average over primary phases. Test finite source certificates before attempting asymptotics.

## PI-07 — Hostile controls: strength and exact limitation

(a) Same forcing, locked completed orbit. Allow the non-authentic real seed s=-x (x=pi/16). Then all completed returns vanish, and raw V_n=H_n. For K=H_B<=N, every pair is strictly close for large B, since delta_B=o(1/K). Thus C_cross=N^2-sum L_j^2 and A_B=K(1-o(1)). TARGET PI fails decisively. The prime partition is the one defined by the forcing, not evidence that a real irrational counterseed preserves its primary residues. BC-09's stronger horizon-dependent rational shadows are the relevant controls for primary congruences and finite carry prefixes: these also produce near locking, while not retaining the literal zero seed. Neither control proves anything against that authenticated seed.

(b) A normal orbit may fail the moving-scale bound. The bound is sufficient, not necessary. Keep the deterministic forcing-defined mesh H_B->infinity, H_B<=N, and choose any base-16 normal y_0 in [0,1). Along sufficiently sparse B_j divisible by p put

    eta_j=(log_b(H_(B_j))/H_(B_j))^(1/4).

Change digits in a contiguous block beginning at position B_j+1 to zero, of length floor(eta_j B_j)+d+ceil(log_16(16 H_(B_j)))+4. Choose the B_j recursively so preceding edited length is o(B_j), blocks disjoint, eta_j->0 and log(H_(B_j))/B_j->0. The edited set has density zero: within an edited block the fractional cumulative edit count is bounded by preceding length/B_j plus the new block length/B_j, and outside the blocks the ratio decreases. Every fixed word frequency changes by at most its length times the edited density (up to endpoint terms); the resulting y remains normal.

On the first floor(eta_j B_j) chronological indices of the shell, both {16^n y} and {16^(n+d)y} are within 1/(16 H_(B_j)) of zero by the added zero digits. For the same forcing with real seed s=y-x, the completed return is their difference mod 1, so raw points cluster within 1/(16H)+delta_B of zero; all those pairs are strictly close. There are M_j asymptotic to eta_j N such sampled indices: eta_j B_j->infinity because H_B<=N and H_B->infinity. Removing same-block pairs costs at most sum L_j^2<=N^2/H_B. Therefore along the chosen shells,

    A_B >= H_B (M_j/N)^2 - 1
        = (1+o(1)) sqrt(H_B log_b H_B) - 1,

and A_B/log_b H_B diverges. This is a rigorous hostile normal control for necessity, not a claim about the literal BBP zero seed. A failure of TARGET PI alone cannot certify nonnormality.

(c) Uniform finite grid and locked finite grid are elementary probe controls, not substitutes for infinite normal and nonnormal source histories. The exact collision boundary must use strict < and must count both orders. Parent rational shadow controls cannot be discarded merely because finite selected counts look Haar-like.

## Priority for the next research round

1. Derive a certified upper bound on the full-block sum of least representatives, with the actual zero-seed chronological carry law retained. The strongest desirable outcome is a source-uniform O(1) bound on A_B, but any sublogarithmic bound suffices.
2. Test candidate bounds on the canonical p=4 stratum and p=1 calibration; use BC-09 rational shadows and sparse-edit normal control to reject invalid seed-independent or necessity claims. Use new holdout shells and independent exact algorithms.
3. If the pair count is too strong to bound, work directly with the smoother positive energy E_B(H_B) or with the exact signed cross-gate G_B, without treating failure of the stronger condition as a refutation of normality.
4. Keep the complex ray poles as an obstruction certificate. A zero-free or pole-free region inferred solely by Carlson-type uniqueness is insufficient: the source-selection and quantitative energy bound must be separately proved. No zeta-zero connection has been established.
