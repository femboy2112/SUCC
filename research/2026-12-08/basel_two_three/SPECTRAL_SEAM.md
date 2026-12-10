# Reflecting one *selected* gap distribution between −1 and 2

Let μ be the empirical law of any finite shell of the zero-seeded rational readings in [#758](../opposed_green_reflection/OBSERVER_INFORMATION.md). The projected register {Y_(k+1)−Y_k}, or its raw comparison {15U_k}, has the same weak limits as {15·16^kπ/16}, since the respective circle errors tend to zero. The following identities also apply to any finite **real signed** measure τ on a rational circle grid (real weights may have either sign). Write e(x)=exp(2πix) and

    A_τ(s)= Σ_{h≥1} |∫ e(hx)dτ(x)|² h^(−s),     Re s>1.
    G_τ(z)= ∬ [ζ(z,u)+ζ(z,1−u)] dτ(x)dτ(y),    u={x−y}.

At u=0 the bracket means 2ζ(z), with zero spatial distance omitted from the periodic sum of inverse powers. For denominator q, the first series continues as q^(−s)Σ_{j=1}^q |τ̂(j)|² ζ(s,j/q). Its only possible singularity is a simple pole at one. The residue there is Σ_x τ({x})² by character orthogonality at q. The second function is a finite combination of Hurwitz zetas.

**Selected reflection formula.** The ordinary Hurwitz reflection for the symmetric pair of offsets gives

    G_τ(1−s)=4 Γ(s)(2π)^(−s) cos(πs/2) A_τ(s).

First prove it for Re s>1 by absolute convergence of the harmonic sum. The interior shifts contribute cos(2πhu), and the offset zero gives the ordinary zeta functional equation. Then continue meromorphically. In particular

    A_τ(2) = −π² G_τ(−1)
           = π² ∬ B₂({x−y}) dτ(x)dτ(y),   B₂(u)=u²−u+1/6.

This is the −1 to 2 reflection applied to the actual signed pair observations. The Basel result is the single-point calibration τ=δ₀. A uniform q-point grid has A=q^(−s)ζ(s), so its finite energy is π²/(6q²). For probability μ the paired real gap residue includes the selection-dependent term −‖x−y‖(1−‖x−y‖). At s=2 the Bernoulli formula also holds for arbitrary finite real measures by absolute convergence of its Fourier series. [Hurwitz reflection](https://dlmf.nist.gov/25.11.E9) · [Riemann reflection](https://dlmf.nist.gov/25.4) · [Bernoulli Fourier series](https://dlmf.nist.gov/24.8)

## An analytic test with a weaker tripling requirement

Write T_j for multiplication by j modulo one. For any genuine subsequential shell limit ν of the projected register, form the four binary substeps

    λ=(ν + (T₂)_*ν + (T₄)_*ν + (T₈)_*ν)/4.

Since ν is T₁₆-invariant, λ is T₂-invariant. If λ is Haar, ν≤4λ is absolutely continuous; iterating its Fourier coefficients under T₁₆ and using Riemann–Lebesgue gives ν Haar. Conversely Haar ν gives Haar λ. For testing the following criterion it therefore suffices to establish ternary invariance *after* averaging these four substeps. For example ν=δ_(1/5) is T₁₆-invariant, its substep average is uniform on the four nonzero fifths and T₃-invariant, and ν itself changes under T₃. This is a genuine weakening of the symmetry test.

**Critical-point criterion.** Base-16 normality of π holds if and only if on every such limiting λ both of the following hold:

1. A_(λ−(T₃)_*λ)(2)=0.
2. A_λ(s), initially defined for Re s>1, extends holomorphically to a neighborhood of s=1.

The first is a nonnegative signed gap measurement, vanishing exactly when λ=(T₃)_*λ by Fourier uniqueness (the signed mass is zero). Given it, the second is a regularity test at a *single real point*. It needs no functional equation for a limiting Dirichlet series. At the Haar law the series vanishes identically. The genuine arithmetic verification of these two conditions is open; the proof below shows why a singularity at this point is forced by any surviving invariant defect.

If a probability is invariant under T₂,T₃, Rudolph's positive-entropy rigidity theorem and ergodic decomposition split it as θ Haar+(1−θ)λ₀ with binary entropy rate of λ₀ equal to zero, whenever θ<1. Entropy is affine on invariant decompositions. The [collision-dimension argument](TWO_THREE_OBSERVER.md) shows that any non-Haar such λ has collision probabilities c_N=Σ_j λ([j/N,(j+1)/N))² satisfying c_N≥N^(−o(1)) along N=2^L. Indeed λ₀ places at least exp(−o(L)) repeat probability on the cells by Shannon's bound. The law may contain both an atomic or atomless low-entropy component and a Haar component. This step uses precisely the proved positive-entropy theorem. [Rudolph, 1990](https://doi.org/10.1017/S0143385700005629)

To connect this to ordinary Dirichlet convergence, use the Fejér kernel F_N(x)=N⁻¹|Σ_{j=0}^{N−1} e(jx)|². It is ≥4N/π² when ‖x‖≤1/(2N), by the elementary sine bounds. Same-cell pairs on the 2N-grid and c_(2N)≥c_N/2 give

    1+2Σ_{h≤N}|λ̂(h)|² ≥ ∬F_N(x−y)dλ(x)dλ(y) ≥ (2N/π²)c_N.

The resulting lower bound N^(1−o(1)) makes A_λ(σ) diverge at every real σ<1 (for σ<0 one can already compare with σ=0). All σ>1 converge. Nonnegative coefficients then force a genuine real singularity at the abscissa 1. For completeness, holomorphic extension across 1 would give a point t=1+δ in its original domain whose Taylor disk reaches some t−r<1. Its derivatives at t are (−1)^j Σ |λ̂(h)|²(log h)^j h^(−t), by absolute convergence. Summing the Taylor series at t−r exchanges nonnegative sums and gives convergence of the original series there, a contradiction. This is Landau's argument. The converse and normality now follow from the substep observation. [Landau's lemma](https://bpb-us-w2.wpmucdn.com/faculty.umaine.edu/dist/1/19/files/2022/08/analyticnumbertheory.pdf)

**A finite version of the missing analytic bound.** Use the raw rational finite shells of {15U_n} and form λ_B by the four substeps. The [prime separation theorem](SELECTED_POLE_RESIDUE.md) proves that d_B=Σ_x λ_B({x})² is exactly 1/(4B) on all sufficiently large shells. Two estimates suffice: A_(λ_B−(T₃)_*λ_B)(2)→0 and local boundedness of A_(λ_B)(s)−1/[4B(s−1)], uniformly for large B throughout some fixed disk centered at 1. Re s>1 convergence passes to any limiting λ by absolute domination, whereas normal families on the disk extend its same series through 1. A further subsequence is enough for this argument on each weakly convergent sequence. Pointwise finite meromorphic continuation and small pole residues alone do not give the local bound. For a hostile rational example, the uniform B distinct atoms j/B², 0≤j<B, have residues 1/B but converge to δ₀, for which A=ζ and the pole survives. This example also passes the limiting tripling symmetry. Conversely a biased independent binary digit law has positive collision exponent and lacks ternary invariance, as the companion theorem explains. Either part alone leaves a real obstruction.

For an *integer-lane* observer who wants to see only frequencies coprime to six, when λ satisfies the first condition let A_λ^(6)(s) restrict its sum to gcd(h,6)=1. Then A_λ^(6)(s)=(1−2^(−s))(1−3^(−s)) A_λ(s) on Re s>1 by exact dilation invariance of the Fourier coefficients. Both multipliers are nonzero near one. The second test is equivalent with this restricted positive series. This ties the specially normalized coprime Basel observer to the actual point where an invariant digit defect must obstruct analytic continuation.


## What the finite observer sees after subtracting the pole

For a rational shell or signed test with distinct atoms x_i of real masses w_i, set d=Σw_i². Its finite part at one has the exact form

    FP A_τ(1) = γ d − Σ_(i≠j) w_i w_j log(2|sin π(x_i−x_j)|).

Indeed the diagonal term is d ζ(s); every off-diagonal pair contributes a cosine series which at s=1 converges to the displayed log-sine by Abel summation of −log(1−z). The off-diagonal series is holomorphic there by its periodic coefficients of mean zero. The same constant follows by differentiating the selected reflection: G_τ(0)=−d and G′_τ(0)=FP A_τ(1)−(γ+log(2π))d. The two signs follow by expanding the Gamma/cosine prefactor at s=1. Thus on the selected four-substep sample **the Euler–Mascheroni term is exactly γ/(4B)** for every sufficiently large B. The rest measures logarithmic distances between actual register values. For a uniform q-grid the finite part is (γ−log q)/q by the explicit series q^(−s)ζ(s), which also checks the sign. A single finite part is a weaker observation than the neighborhood bound above. [Gamma and zeta special values](https://dlmf.nist.gov/25.6) · [Signed grid and dilation checks](reflection_shuffle.py)

There is a real-space alternative to the neighborhood bound. Suppose that for each limiting λ, possibly with constants depending on that limit, the independent pair probability satisfies (λ×λ){‖x−y‖≤2^(−L)}≤C 2^(−δL) along some unbounded sequence of L for one δ>0. Same-cell collision is bounded by this probability. This estimate alone excludes the zero-entropy component whenever the tripling defect vanishes, by the preceding collision argument. It allows oscillation in resolution and avoids analytically continuing a measured finite Dirichlet series. What is needed is an upper bound before two *distinct* clocks can repeatedly approach each other at observationally fixed angular resolution. Exact pole residues and exact denominators count different finite events.
