# What an energy observer identifies, and how the BBP path resolves orientation

Use e_h(x)=exp(2πihx), P=−i∂, H=P²/2, and the Fourier coefficient ∫exp(−2πihx)dλ(x). Reversal Rf(x)=f(−x) interchanges the orthogonal basis vectors e_1 and e_(−1). Every bounded f(H) gives them identical measurement statistics. More generally the restriction of either vector state to all reversal-invariant observables is the same. Free evolution preserves their degeneracy and an instantaneous position measurement is uniform in both states. In the full observable algebra the spectral projector onto positive momentum distinguishes them with certainty.

The two encodings can be exhibited explicitly. Let W₊ and W₋ carry ℓ² of the positive integers unitarily onto the positive and negative momentum subspaces, with W₊|n⟩=e_n and W₋|n⟩=e_(−n). The same abstract excitation |1⟩ then has the realized representatives e_1 and e_(−1) in two opposite coordinate conventions. Transporting instruments with R gives identical predictions on the whole algebra: ⟨Rf,(RAR*)Rf⟩=⟨f,Af⟩. Holding a directed instrument fixed instead produces a different experiment. The quotient of integer labels by h∼−h keeps the length of a step and cannot retain its signed addition law: the same two input classes [1],[1] could produce [2] or [0]. This is precisely where a third operation can read the hidden choice.

A concrete experiment uses only a named unit modulation M₁f(x)=exp(2πix)f(x) followed by energy. The initial states e_1 and e_(−1) then yield energies 8π² and 0, respectively. Algebraically on smooth periodic functions,

    M₋₁ H M₁ − M₁ H M₋₁ = 4πP.

A directed source or reference must specify which kick is positive. The projection onto |h|=1 itself has rank two. A detector reading that outcome has discarded the direction information. A comparison between ±1 *spectral exponents* is another experiment entirely. On each of the h>0 and h<0 subspaces the angular family Tr |P/(2π)|^(−s) equals ζ(s) in its convergent range; the shared value at −1 is a continuation, and at +1 it has a pole. The functional-equation reflection sends −1 to +2. [Rotor trace normalization](ROTOR_TRACE.md) · [Riemann reflection](https://dlmf.nist.gov/25.4)

## Exact quarter-turn on the selected chronological edges

Take the order-zero ordinary register a_k=16X_k, u_k=16a_k, v_k=a_(k+1), d_k=u_k−v_k on the unwrapped rational tape. Write ⟨·⟩_B for the uniform mean over B≤k<2B, M=⟨d_k⟩_B and σ=⟨δ_(u_k)−δ_(v_k)⟩_B on the circle. Let j be the signed density obtained by integrating uniformly in *length* along the oriented edges,

    ∫f j = ⟨ ∫₀^{d_k} f(v_k+t) dt ⟩_B.

Integer windings are counted. For sufficiently late clocks all d_k are strictly negative and tend to zero, by the [first response](CRITICAL_SCALAR_RESPONSE.md). Then j=Mρ with ρ a probability density. This weights edges by their realized lengths; the [equal-clock swept law](SWEPT_ARCS.md) normalizes each edge separately. The two densities differ when lengths differ. Every finite j belongs to L². For smooth f, ∫ f dσ=∫ f′j, so σ=−∂j in distributions.

Let f=H^(−1/2)(ρ−1) and g=H^(−1)σ/(√2|M|). For h≠0 the exact multipliers give

    σ̂(h)=−2π i h M ρ̂(h),
    ĝ(h)=−i sgn(M) sgn(h) f̂(h).

Thus g is sgn(M) times the periodic Hilbert transform of f. In particular (f+i sgn(M)g)/2 and (f−i sgn(M)g)/2 are its exact positive- and negative-frequency projections. They are orthogonal and have equal norm. For either real input the positive and negative populations are necessarily equal. The ordered pair has, at every nonzero observed mode, a quarter-turn of opposite sign on the two halves. If endpoint orientation is reversed with the same circle coordinate, M and σ change sign while the positive density ρ stays fixed, so the uncorrected cross reading changes sign. This is a phase reference supplied by the measured edge. It persists even on an edge whose endpoints approach the same circle point. An edge of exactly zero length has zero contribution to this length-weighted current.

Equivalently, σ and ρ have signed cross-power Im[σ̂(h) overline{ρ̂(h)}]=−2πhM|ρ̂(h)|². The sign at positive h records the chronological arrow when a nonconstant mode is present. At Haar this readout vanishes with the modes. The identity also recovers ⟨σ,H⁻²σ⟩=2M²⟨ρ−1,H⁻¹(ρ−1)⟩ and ⟨σ,H⁻¹σ⟩=2M²(∫ρ²−1).

## Two orders of one actual signed spectral function

At any rational-endpoint finite shell with M≠0 define ρ=j/M, allowing signed ρ before the eventual one-sign regime. The following identities still apply. Put

    A(s)=Σ_(h≥1) Im[σ̂(h) overline{ρ̂(h)}] h^(−s)
        = −(1/(2πM)) Σ_(h≥1)|σ̂(h)|² h^(−s−1).

This first equality uses the full ordered pair; a real single-input power spectrum erases the sign. The displayed Dirichlet series converges absolutely for Re s>0, since the endpoint measure is finite. At +1, Parseval identifies the genuine value and the finite occupation defect:

    A(1)=−π M (∫ρ²−1).

Let Q be a common denominator of the endpoint phases; write w_r=|σ̂(r)|². They are Q-periodic, w_(Q−r)=w_r and w_Q=0 because σ has zero total mass. Meromorphic extension follows from the finite sum

    A(s)=−Q^(−s−1)/(2πM) Σ_(r=1)^Q w_r ζ(s+1,r/Q).

Its sole possible pole is at zero with residue −Σ_x σ({x})²/(2πM), by finite Parseval. At s=−1, ζ(0,r/Q)=1/2−r/Q, whose complementary terms cancel. More generally ζ(−2n,u)=−B_(2n+1)(u)/(2n+1), giving A(−1−2n)=0 for all n≥0. These zeros coexist with a nonzero positive-order reading whenever ρ is nonuniform. The values at +1 and −1 are different moments of one oriented rational-endpoint observable. The symmetry in the Hurwitz sum is what forces the negative-order zero. A meromorphic evaluation alone does not control how the actual arc density behaves over increasing shells. [Hurwitz special values](https://dlmf.nist.gov/25.11.E14) · [Bernoulli parity](https://dlmf.nist.gov/24.4) · [Winding and sign controls](oriented_source.py)
