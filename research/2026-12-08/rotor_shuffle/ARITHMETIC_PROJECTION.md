# What commutes between arithmetic projection and negative spectral evaluation?

A residue observer of the positive successor n records n mod q. Specify the order separately: the zeta order is s for weights n⁻ˢ; in the angular rotor K=N² it is s/2 for K^(−s/2) on positive momenta. For r=0,…,q−1 put

    U_q(r;s) = Σ_(n≥1, n≡r mod q) n⁻ˢ = q^(−s) ζ(s,a_r),
    a_r=r/q for r>0,       a₀=1.

The sum converges absolutely for Re s>1 and the Hurwitz expression defines its continuation. Finite grouping is exact there and extends meromorphically. In particular, if Q=dq, summing over the d finer residues above r takes U_Q(s) to U_q(s), including s=−1. It matters here that the projection acts on the full meromorphic family reconstructed on a common open domain. The individual divergent sums at −1 have not been taken as ordinary limits. This is the residue-projection version of the [finite successor primitive](../../2026-12-06/interferentia_zeta_successor/SUCCESSOR.md). [Hurwitz recurrence and special values](https://dlmf.nist.gov/25.11)

## A finite Fourier intertwiner with a retained zero mode

Put v_q(r)=U_q(r;−1)=−q B₂(r/q)/2, including r=0 by B₂(0)=B₂(1). Define the positive *bilateral* residue weight T_q(k)=Σ_(h≠0, h≡k mod q)h⁻². The unnormalized cyclic Fourier transform gives exactly

    Σ_r v_q(r)e(−kr/q) = −q² T_q(k)/(4π²)
                         = −1/[4 sin²(πk/q)]   if k≠0,
                         = −1/12                if k=0.

Insert the absolutely convergent Fourier series B₂(x)=Σ_(h≠0)e(hx)/(2π²h²). The residue filter selects precisely h≡k. At k=0 these are the nonzero multiples of q, and at k≠0 the cotangent partial-fraction identity gives the stated csc² formula. The Fourier picture includes both orientations of momentum, hence U_q(k;2)+U_q(−k;2)=T_q(k) even at k=0. [Bernoulli series](https://dlmf.nist.gov/24.8) · [Trigonometric partial fractions](https://dlmf.nist.gov/4.22)

Arithmetic projection v_Q↦v_q commutes with this transform. Its dual operation restricts frequency k to dk upstairs, and T_Q(dk)=d⁻²T_q(k). This is an exact finite compatibility even between different moduli. For example at q=2 the negative residues are −1/6 and +1/12; their sum is −1/12 and their difference is −1/4. A single residue at the negative order generally combines several positive-order frequencies.

There is a specific obstruction in the real signed-measure category. The total variation of the compatible v_q grows as

    Σ_r |v_q(r)| ∼ (q²/2)∫₀¹ |B₂(t)|dt = q²/(18√3).

The coefficient follows by integrating between the two zeros (1±1/√3)/2. Thus the total variation diverges along any modulus chain q→∞, although the total mass stays −1/12. No finite real signed Borel measure on the profinite limit can have these cylinder masses, since a measurable pushforward never increases its total variation. By contrast the positive-order finite signed projection has the ordinary measure Σ n⁻²δ_n on the profinite integers, of mass ζ(2). Negative evaluation and finite arithmetic projections therefore have an exact compatible family and a definite obstruction to taking their limit as a finite real measure. Different topologies require their own existence results.

## When the actual BBP register represents the same field on both grids

Let σ be any neutral signed law supported on points r/q of the circle, with masses m_r and q≥2. In particular this includes the exact difference of the two scalar BBP samples on each finite shell by taking a common denominator. Define f_r=qm_r on the cycle equipped with normalized counting. Let D_q u(r)=2u(r)−u(r+1)−u(r−1), H_q=q²D_q/2 and remove its constant mode. Its inverse kernel for normalized counting is

    G_q(r)=B₂(r/q)−1/(6q²).

Indeed averaging B₂ over the grid gives 1/(6q²). Direct local differencing gives H_qG_q=q1_{r=0}−1. Alternatively the nonconstant eigenvalues of the inverse kernel are T_q(k)/(2π²)=1/[2q² sin²(πk/q)] from the previous transform. Consequently, with µ_r=m_r,

    J(σ)=∬B₂(x−y) dσ(x)dσ(y)
         = ⟨f,H_q⁺ f⟩_(uniform q-cycle)
         = −(2/q) Σ_(r,t) m_r m_t v_q(r−t).

The missing k=0 coset in the inverse graph kernel is a real choice. It includes the aliased nonzero continuum frequencies qt, t≠0, which all have coefficient σ̂(qt)=Σ m_r=0 for the neutral grid law. Retaining a law with mass M instead would introduce the explicit correction M²/(6q²) between the uncentered Bernoulli energy and finite pseudoinverse energy. The trace of H_q⁺ is (1−q⁻²)/6; the continuum trace is 1/6.

There is even equality of **potentials** in this neutral case. The continuum Green potential u(x)=Σ m_t B₂({x−t/q}) restricts at the nodes to (H_q⁺f)_r. It is continuous, with derivative jump −2m_r and second derivative zero between nodes, since Σm_r=0. Hence the grid solution recovers the whole continuum potential by linear interpolation. Refining q to Q=dq embeds m_r at dr and puts zero charge at all additional nodes. The new solution is the same interpolated field. On the arithmetic side the residue projection *sums* cylinder charges. On this geometric side the refinement *embeds* circle support. Specify which observer operation is being applied.

Thus the negative residue vector, its Fourier alias sectors and the neutral BBP charge represent one exact quadratic measurement after the indicated transform and scaling. Their underlying operators retain different spectra: the kth finite rotor eigenvalue is 2q²sin²(πk/q), while a continuum Fourier mode of index h has eigenvalue 2π²h². Arbitrary continuum potentials or measures cannot be identified from their q-bin histogram. For instance Haar and the density 1+cos(2πq x) give the same uniform q-bin masses, and their nonconstant rotor energies differ. The field reconstruction theorem uses the actual point charges at the recorded nodes, not just bin totals. Equality of the fields on a finite shell still leaves open the decay of J for the selected chronology.

[Exact tests](arithmetic_projection.py) · [Receipt](arithmetic_projection_receipt.json)

## Which two states can share one underlying object?

For a *hard cutoff* in positive successors, the often stated failure of interchange has a direct witness. First take the limit of Σ_(n≤N)n⁻ˢ on Re s>1, then continue the resulting function to −1: it gives −1/12. Instead set s=−1 in each finite list and take its ordinary real limit: N(N+1)/2 diverges. The continuation in the first operation is essential. A finite residue projection of the meromorphic germ satisfies the commuting identity proved above. A real finite-measure limit of all the continued residue projections is obstructed by their growing variation. These are distinct choices of operation behind the phrase “arithmetic projection limit.”

If the branch labels |1⟩,|−1⟩ denote *angular momentum states*, parity x↦−x exchanges them and the kinetic energy K=N² is one on their two-dimensional span. On that span K and K⁻¹ act identically; for any s>0 their difference Kˢ−K⁻ˢ is strictly positive on every |h|≥2 mode. Consequently the maximal nonconstant spectral subspace on which these opposite exponents are identical is exactly span{|1⟩,|−1⟩} in first-level energy units. Measurements through functions of K cannot read the orientation bit. Momentum N can. On a q-grid the sampled orientation waves coincide precisely when q divides 2, and are orthogonal for q>2; their position probabilities alone are uniform at every q. If the labels instead denote *instructions* to evaluate a common zeta germ at spectral order ±1, they share that germ as input and produce distinct evaluation maps; at order +1 the Riemann zeta germ has a pole. Keeping an instruction or orientation register specifies which equality of observables is intended. An equality of one energy level does not identify the two evaluation maps on the whole spectrum.
