# ST-04 — Bra-ket survivor geometry and the exact source projection

## Isometric valuation journal and killed amplitude

Under normalized Haar on odd 2-adic integers, each exact valuation word has measure 2^{-K}; this follows directly from its unique class mod 2^{K+1}, relative to the odd measure. Equivalently the reference valuation letters have the independent geometric law p(a)=2^-a. The classical full parity conjugacy is Bernstein–Lagarias (1996). Here we use only exact finite cylinders.

Let H_j=l²(all j-letter positive integer words) with marked basis |w>, and V_j:H_j->H_(j+1) given by
    V_j|w>=sum_(a>=1) 2^{-a/2}|w a>.
Distinct prefixes have disjoint children and sum 2^-a=1, so V_j^* V_j=I. This is a declared coherent reference extension, NOT a unitary Collatz evolution on an individual integer; on the full marked register it has an isometric dilation. Let Pi_j project onto D_j, i.e. all prefix inequalities satisfied. Starting at the empty ket,
    |chi_m>=Pi_m V_(m-1) ... Pi_1 V_0 |empty>
           =sum_(w in D_m) 2^{-K(w)/2}|w>,
    ||chi_m||²=Z_m(1).
Normalize it to the survivor ket |D_m>=chi_m/sqrt(Z_m(1)). Full unconditioned journal |Omega_m>=sum_(w)2^{-K/2}|w>. Then
    |<Omega_m|D_m>|²=Z_m(1),
    -log_2 |<Omega_m|D_m>|²=delta m+(3/2)log_2 m+O(1).
The overlap gives the entropy cost of conditioning a fixed reference preparation. It is not a survival probability bound for every input vector. Killing is a filter; rejected norm can be retained in an orthogonal marked sink, not destroyed.

## Common finite source aperture

Fix m and q_m=floor(theta m), R=2^{q_m+1}. Use Hilbert space of d=2^{q_m} odd residue kets. Each deficient word w defines a cylinder subspace of dimension 2^{q_m-K(w)}. Its normalized uniform ket is |w;source>=2^{-(q_m-K(w))/2} sum_(x in cylinder)|x>. These kets orthonormal by disjointness; the equal odd-residue state |+> has coefficient 2^{-K(w)/2} in them. Let P_m be the projector onto ALL deficient residue basis vectors. Then
    rank P_m/d=<+|P_m|+>=Z_m(1),
    ||P_m||=1
because D_m contains the all-one word. For an actual finite interval of distinct odd representatives I contained in this common aperture, the equal source ket |I> has
    <I|P_m|I>=#(I intersect D_m)/|I|.
This is a fully source-attached finite observable. Its mean on |+> decays with m, its operator norm does not. Replacing a given |x> by |+> without paying source conditioning repeats SUCC's old selected-versus-ensemble mistake. For intervals larger than aperture retain lift multiplicity or use the exact arithmetic progression counts; do not identify all lifts as one equal-weight ket.

Write p_m=Z_m(1), ℓ_m(I)=Pr(I|D_m)/Pr(I), probabilities under uniform odd residues. Bayes gives <I|P_m|I>=p_m ℓ_m(I). If one integer in I survives coefficient-wise, then
    log_2 ℓ_m(I)>=delta m+(3/2)log_2 m-log_2 |I|+O(1).
Thus to exclude indefinite coefficient survival of fixed bounded integer sources via this pressure, an actual short-aperture likelihood bound ℓ_m(I)<=C 2^{(delta-eps)m} with eps>0 would suffice; this bound is the source-specific debt, not supplied by symbolic pressure. Any such uniform proof must separately handle the capped actual-survival sector. A projector rank estimate, absolute Haar mixing, or an entropy theorem on the tilted ensemble does not provide it. For a fixed source x that remains in the cylinder, projection probability is exactly one, irrespective of the Haar norm. Entropic cost of the rare event and large source likelihood cancel each other. No identification with physical mass or gravity.

## Negative shadow hostile control and terminal boundary

The infinite all-one valuation word has exact 2-adic realization -1 (T(-1)=-1). Every finite prefix length m has positive odd canonical realizer h_m=2^{m+1}-1. Direct T iteration gives n_j=3^j 2^{m+1-j}-1, j<=m, increasing through this prefix. This is a moving real positive source, not a fixed positive infinite counterexample. Its height grows and its limit in Z_2 is -1. Even arbitrarily deep coefficient survival and exact legal finite arithmetic do not force positive integer limit realization. Other negative cycles and nonintegral rational shadows are important controls in C_PROOF; this all-one example suffices to refute the implication from cofinal language alone.

On the true odd integer dynamics use basis |n> n>=3 and a marked forward isometry into |T(n)>|n> (or retain the valuation a with the next state, which also reconstructs n). Given a starting record |x>, the absorbing descent filter is n_j<x. Exact count of full surviving words uses the cap in SOURCE.md; the coefficient projector alone is insufficient. If one proves every positive integer >1 eventually strictly descends, strong induction gives all reach 1. Conversely all reach 1 implies descent. Nontrivial cycles and positive divergence remain distinct doors. A unitary or conservative dilation of the graph preserves records but does not prove that the absorbing projector kills every positive integer ket.