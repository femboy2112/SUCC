# A fixed observer pays dimension across genuine prime strands and harmonics

**Theorem in the common stationary joining.** Use the nested prime-address strands of [GO-04/05, #737](https://github.com/femboy2112/SUCC/blob/a43bfa0a/research/2026-12-07/interferentia_global_observer/OBJECTIVE_CLOCK.md). In a common subsequential limit let G be the macrotime and binary clock, S the selected completed return phase, and X₁,X₂,… the nested atom phases at the same tick. The source inputs used here are that every finite atom vector has product Haar law on the torus and is independent of G. S can depend on all of them. This is a stationary-limit statement: no rate of finite-shell convergence uniform in the strand count enters.

Define e(x)=exp(2πix), F₀=σ(G), Fₘ=σ(G,X₁,…,Xₘ), Pₘ=Σᵢ₌₁ᵐ Xᵢ mod 1. The recorded remainder is S−Pₘ. For a nonzero integer h write

    fₘ,ₕ = E[e(hS) | Fₘ],      aₘ,ₕ = e(−hPₘ) fₘ,ₕ,
    ηₕ = E|f₀,ₕ|,                uₕ(G) = phase(f₀,ₕ), with phase(0)=1.

Thus aₘ,ₕ is exactly the conditional mean of the residual character. Three statements quantify the price of reporting it in a fixed basis.

1. For m≥1, h≠0 the marked directions vₘ,ₕ=uₕ(G)e(−hPₘ) are orthonormal over all pairs (m,h). For unequal ranks integrate out the last fresh Haar phase; for equal ranks and unequal frequencies one remaining atom character has nonzero frequency. Conditioning on G makes these calculations valid even for the adaptive marks. With inner product E[a conjugate(v)], every residual has a persistent projection ⟨aₘ,ₕ,vₘ,ₕ⟩=ηₕ. The tower property gives this identity for every m, including if the unconditioned Fourier mean cancels.
2. Suppose for each pair in a finite bank an observer produces gₘ,ₕ in the **same** D-dimensional subspace of the joining's L², with norm ≤C, and scalar error |⟨gₘ,ₕ−aₘ,ₕ,vₘ,ₕ⟩|≤δₘ,ₕ. Then

       Σ_(m,h) (ηₕ−δₘ,ₕ)₊² ≤ C² D.

   Indeed (ηₕ−δ)₊≤C‖proj_E vₘ,ₕ‖. Sum squares and use Bessel on each element of an orthonormal basis for E. In particular if an unconditioned witness has size η at h, stationarity under multiplication by β=16⁴ gives the same mean on the entire ray hβʲ. On M ranks and K frequencies of that ray a norm-one library with uniform error δ<η requires D≥MK(η−δ)². The same bound holds for a witness visible only on conditioning on G. Indeed the stationary update takes (G,S) to (τG,βS) with τ(u,c)=(u,c+1) invertible. Testing against bounded functions of G gives f₀,βh(G)=f₀,ₕ(τG) almost surely, so η is constant along the ray. Only distinct, genuine source strands count towards M.
3. Undo the explicit transport at each rank and the bookkeeping changes. For each fixed h the fₘ,ₕ are a bounded martingale. Orthogonal projection increments give

       Σₘ₌₁ᴹ ‖fₘ,ₕ−fₘ₋₁,ₕ‖² = ‖f_M,h‖²−‖f₀,ₕ‖² ≤ 1−‖f₀,ₕ‖².

   Equivalently the left-hand terms are ‖aₘ,ₕ−e(−hXₘ)aₘ₋₁,ₕ‖². Bounded innovation energy is compatible with unbounded dimension in a fixed library. In the hostile control S=0, this energy is identically zero and aₘ,ₕ=e(−hPₘ). A single multiplicative update implements every rank at a fixed frequency even though a fixed linear library reproducing all marked coefficient ones exactly must have dimension at least the number of pairs. The resource counted by the bound is static dimension, independent of how succinctly a state update can be programmed.

**Scope.** The calculation supplies an exact version of the proposed recurrent observer boundary whenever the specified bias exists. It transfers to the original conditional clock field, and even to the zero-bias unconditioned case if the clock-conditioned field has a nonzero mean magnitude. Disproving a bias for π would require a source-specific upper bound on its marked residual components. A different space, a moving reference, a nonlinear program, or a separate library at every rung changes the question. No thermodynamic energy appears in this argument.

The finite control uses exact roots of unity on a product of 3-cycles, a hidden two-state clock, a fully canceled unconditional phase, and a hostile observer that reuses the same strand in place of independent ones. [Probe](moving_residual.py) · [Receipt](moving_residual_receipt.json)
