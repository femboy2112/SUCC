# The inverse trace visible to a finite circle observer

Let x₁,…,x_N be the distinct observed points in cyclic order, including ties only once, with positive successive gaps g_i (for N=1 use g₁=1). For the unit-circle Green operator C and kernel b from [the trace normalization](ROTOR_TRACE.md), form the real Gram matrix G_ij=b(x_i−x_j). Define T=Σ g_i³/6. The following identities hold for every such sample, including rational BBP readings. Chronological labels retain their own original masses when discussing an observation law.

## Optimal reweighting and an exact split

There is a unique choice of real weights summing to one that minimizes the squared rotor amplitude relative to Haar. Its weights and energy are

    v_i=(g_(i−1)+g_i)/2,      vᵀGv=T.

These are positive Voronoi cell lengths. For every probability vector w on the same support,

    wᵀGw = T + (w−v)ᵀG(w−v).

To prove this solve for the potential on each interval of length g with local coordinate t. The function u(t)=T−t(g−t) is continuous and has zero integral over the circle by the definition of T. On interval interiors −u″/2=−1 and the jump of its first derivative at node i is −2v_i. Thus u=C(Σv_iδ_(x_i)−Haar), and all nodal values equal T. Consequently Gv=T·1. The matrix G is positive definite: zero energy would annihilate every nonconstant Fourier coefficient of the signed atomic measure, so that measure would equal its mass times Haar. A finite atomic measure can only achieve this with all weights zero. Expanding around v proves the split and uniqueness. In particular T≥1/(6N²) by Jensen, with equality on the regular grid.

The determinant and update cost are also explicit:

    det G = 2^(N−1) (∏g_i) T,
    T_old − T_new = uv(u+v)/2

when a new node splits a gap g=u+v into u,v>0. For the determinant use the first N−1 consecutive signed point differences and any one base point as a determinant-one basis of the charge vectors (up to sign). The difference Gram matrix is 2(diag(g₁,…,g_(N−1))−ggᵀ) for g the column of these N−1 gaps: this follows by differencing the quadratic kernel on disjoint intervals, including self-differences. Its determinant is 2^(N−1)∏_(i=1)^N g_i by the rank-one determinant lemma. The final scalar Schur complement is the minimum energy in the mass-one affine space, namely T. At N=1 the difference block is empty. The update follows from g³−u³−v³=3uvg.

## The unresolved spectral trace

Regard each point reading as an evaluation of a mean-zero H¹ circle test f. The inner product of tests is ½∫f′g′; b(·−x) represents evaluation at x. The unresolved subspace consists of mean-zero tests vanishing at every node. Its Green operator on L² is the positive residual after linearly interpolating the observations in this energy norm:

    C_miss = C − Σ_(i,j) b(·−x_i) (G⁻¹)_ij ⟨b(·−x_j), ·⟩_(L²).
    Tr C_miss = (1/3)Σg_i² − (Σg_i⁵)/(5Σg_i³).

In particular the *resolved* trace is 1/6−Tr C_miss. One proof minimizes the energy on the null subspace. The tests there are Dirichlet tests on each gap, subject to one common mean-zero constraint. The free Dirichlet inverse D on a gap of length g has kernel 2[min(s,t)−st/g] and spectrum 2g²/(π²k²), k≥1. Its trace is (2ζ(2)/π²)g² = g²/3. Across all gaps the representer of the integral is a=D1, a(t)=t(g−t). Enforcing the single constraint subtracts the rank-one operator |a⟩⟨a|/⟨1,a⟩ from D. Its trace cost is ∫a²/∫a = (Σg_i⁵)/(5Σg_i³), as claimed. This is the same residual as the displayed Schur formula by uniqueness of the weak variational solution on the constrained space. In particular raw Dirichlet traces alone would overcount. The denominator ⟨1,a⟩=T is precisely the minimum energy carried by all admissible weightings of this support.

At a new node distance u from the left end and v from the right end, the squared norm of its amplitude component orthogonal to the previous point amplitudes is

    C_miss(x,x) = 2uv/(u+v) − u²v²/T = det G_new / det G_old.

The second term imposes the global missing mode even on this local measurement. Every statement is deterministic; the same Schur complement would describe optimal linear prediction with this covariance model.

## Consequence for the two actual scalar paths

Apply these formulas to the union of the two #761 path supports, carrying signed weights z equal to their count differences divided by B. The observer knows the finite rotor discrepancy exactly as zᵀGz. If the bank is refined by successive samples, the trace revealed by its geometry is distinct from the signed path imbalance. In fact

    (2/15) Σg_i² ≤ Tr C_miss ≤ (1/3) Σg_i².

For the lower bound use (Σg_i⁵)/(Σg_i³) ≤ max g_i² ≤ Σg_i². Consequently vanishing unresolved trace is exactly vanishing maximum gap, since (max g_i)²≤Σg_i²≤max g_i. This measures whether the observation *locations* cover the circle. Even coverage by both scalar samples leaves their weights consequential. On the joint q-grid let one law put mass 1/2 at zero plus half the uniform q-grid law and the other be uniform on that grid. Then Tr C_miss→0 while their rotor discrepancy tends to 1/24. The #761 locked comparison X=0 with Haar innovation likewise has discrepancy 1/6, although the second path alone fills the circle. For the actual rational paths, the [exact probe](rotor_sample_trace.py) reports the visible trace and signed energy separately. The open task is an upper bound on the true occupation difference; dense support gives no such bound.
