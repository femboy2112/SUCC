# CI-08 — Native arithmetic EPR-style channel, exact energy and success ledgers

**Finite Hilbert-space theorem (PROVED LOCAL / classical identities).** Use CI-04's actual late-shell distinct labels α_n in A and the uniform group Hilbert space. V|n>=|χ_{α_n}> is an isometry, with normalized coordinate amplitudes |A|^{-1/2}χ. The paired state
    |Φ_V>=s^{-1/2}Σ_n |n>⊗V|n>
has reduced density I_s/s on the clock and VV*/s on its image; Schmidt entropy log s. Apply an arbitrary diagonal phase e^{iθ_n} to the clock: same reduced spectra and entropy, arbitrary coherent phase sum. In particular raw phases of π and all-aligned phases give the same entanglement and all norm/diagonal energy tests in this encoding, but different potential selected Weyl sums. This is a native finite arithmetic EPR-like isometry, NOT physical preparation or wormhole geometry. CI-05 prices selected real readout.

**Operator through the link.** For an input dimension d and nonzero linear map A:C^d→C^k, normalized Choi ket |A>=(Σ_i |i>⊗A|i>)/||A||_HS. Bell bra <Φ|=(Σ_i <i|⊗<i|)/sqrt(d). For unit input ψ,
    (<Φ|⊗I)(|ψ>⊗|A>) = A|ψ>/(sqrt(d)||A||_HS).
Proof: expand and contract equal basis indices. Probability of this particular Bell outcome is ||Aψ||²/(d ||A||_HS²). For an isometry, ||A||_HS²=d and probability 1/d². Along a chain of independent fresh isometric links with specified Bell outcomes, branch probability multiplies; unnormalized contraction must retain it. For all outcomes on a d-dimensional unitary, standard Weyl correction conditional on classical communication restores ψ transformed by A; without the message the receiver marginal is independent of ψ (local trace-preserving operations leave other marginal unchanged). No deterministic superluminal channel or free postselection. A nonunitary map has state-dependent success and cannot silently be corrected by unitary gates.

**Matched energy.** For declared Hermitian H_in,H_out, 
    (I⊗H_out-H_in^T⊗I)|A> = |vec(H_out A-A H_in)>/||A||_HS.
Exact vanishing iff H_out A=A H_in. Proof coefficient comparison; transpose in the declared input basis. Thus a state link can transport an energy observable precisely under the explicit intertwiner condition. A matched identity pair has zero difference but this is not a physical gravitational action. CI-01 shows ordinary Laplacian energy of the dilation shifts is not conserved without resource bookkeeping. Tensor-norm conservation alone supplies no physical stress tensor, Lorentzian locality, Einstein equation or ER=EPR proof. Construct a physical model with authenticated preparation, causal spacetime metric, energy/stress and independently measured transport before making any such claim. The finite tensor identities supply a precise gate semantics for the user's proposed architecture.

Independent exact integer contraction and energy defect checks in probe.py; derivation supplies all finite d. No physical experiments or quantum advantage claimed.

