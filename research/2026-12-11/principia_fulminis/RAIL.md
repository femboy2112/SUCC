# FL-03–05 — Minimal causal rails, selective throughput and the wormhole boundary

## FL-03. Branching node as a marked multiport scatterer

On a finite star of semi-infinite edges s>=0 let fields w_j(t,s) have equal speed 1 and positive tension and density T_j. The conservative action is sum_j T_j int[(w_j,t)^2-(w_j,s)^2]/2, common junction value, Kirchhoff sum of outward tension derivatives zero. (Complex fields or a fixed d-component internal channel are direct sums.) This is the local TP-04 metric-graph transport model at a junction. It has no source-defined edge lengths or embedding in four-dimensional spacetime.

At frequency omega>0, w_j=e^(-i omega t)(a_j e^(-i omega s)+b_j e^(i omega s)). Continuity a_j+b_j=c; force balance sum T_j(b_j-a_j)=0. Thus c=2 sum T_j a_j/S, S=sum T_j. Flux amplitudes are alpha_j=sqrt(T_j)a_j, gamma_j=sqrt(T_j)b_j. The scattering matrix is the real involution

    gamma=U alpha, U=2 |w><w|/S-I, w_j=sqrt(T_j), <w|w>=S.

U is orthogonal. This is independent of frequency for the ideal nondispersive node; pulse energy uses the same ratios after integrating over frequency. The common bright direction has eigenvalue +1; its orthogonal complement has eigenvalue -1. A rank-one bright direction does not make the whole unitary rank one and is not a proof of an information-loss process. A genuinely invertible one-dimensional geometric rail can carry many internal channels.

Inject at A, select B, write a=T_A>0,b=T_B>0,W=sum of all other tensions>=0. The reflected, selected and lateral energy fractions are

    R=(2a/S-1)^2, eta=4ab/S², L=4aW/S², S=a+b+W,
    R+eta+L=1.

Perfect transport eta=1 iff W=0 and b=a. Even zero reflection at a branching node, a=b+W, does not imply zero correlated radiation into other ports. With fixed source tension a and fixed lateral load W, the sharp upper bound over all receiver tensions b>0 is

    eta <= a/(a+W), with equality iff b=a+W.

Proof: a S²-4ab(a+W)=a[b-(a+W)]². Thus the possible optimum improves strictly as side load shrinks; no matter what receiver impedance is chosen, nonzero lateral load gives a definite loss in selected throughput. This is a precise ideal-node expression of the author's minimal rail: matched two-port line, no activated side ports. It does not claim a global optimum over all multiport filters, coherent recombination, active networks, or time-dependent systems. The bound is for one Kirchhoff junction. One may encode an arbitrary collective bright direction across several outgoing branches; its existence does not localize the path. For series of independent loss stages with no recoherence and vacuum inputs, multiply selected probabilities; coherent returns invalidate a naive product. A dynamically born path may preserve its past preferred coupling, and repetition alone does not make it efficient.

## FL-04. Quantum purity means faithful transfer, not dimension one

Let H_A be a finite d-dimensional quantum code, d>=2, with receiver B, environment E (including discarded outputs and reflection). Consider an isometric global realization V:H_A->H_B tensor H_E. If the receiver implements an exact unitary code transfer U, i.e. for all density operators Tr_E V rho V^dagger=U rho U^dagger, then V|psi>=U|psi> tensor |e> for a single fixed normalized environment vector e. Proof: for each orthonormal basis vector, the pure B marginal forces a product U|j> tensor |e_j>; applying to (|i>+|j>)/sqrt(2) forces <e_j|e_i>=1, hence all e_j equal. Conversely factorization gives perfect transfer and constant complementary channel. This is the elementary perfect-isometry form of the no-information-to-environment property; does not prohibit classical copying of mutually orthogonal inputs or radiation independent of the code. A one-dimensional geometric line can carry a d-dimensional code; a truly one-dimensional Hilbert code cannot encode a nontrivial unknown state.

For the ideal passive star, quantize the normalized single-excitation modes and take identical scattering for each internal label. Fix a common incident wavepacket and compensate known propagation phases. The scattering isometry is

    V|psi>=sqrt(eta) U|psi>_B|vac>_E
            +sqrt(1-eta)|vac>_B W_E|psi>,

where W_E is an isometry into the other ports when eta<1 (include reflection), and code and vacuum spaces are orthogonal. Its receiver is an erasure channel, not arbitrary unknown noise:

    N_B(rho)=eta U rho U^dagger +(1-eta)|vac><vac|.

The complementary channel has the opposite erasure probabilities. With maximally entangled reference R and input (1/sqrt(d)) sum_j |j>_R|j>_A, the pure output has

    I(R:B)=2 eta log d,
    I(R:E)=2(1-eta) log d.

Indeed S(R)=log d, S(B)=h_2(eta)+eta log d, S(E)=h_2(eta)+(1-eta) log d, S(RB)=S(E); entropy is natural logarithm. For one excitation of common gap E0 the mean receiver energy is eta E0; total other-port energy is (1-eta)E0. These equalities give a quantitative minimum-correlated-radiation model with FL-03's optimum. For broadband pulses with nondegenerate energies, the energy fraction still equals eta in this ideal frequency-independent scattering if the pulse is identical across code labels. An independent heat flux can carry energy without code correlation; generic channels need not satisfy these erasure formulas.

Entanglement supplies an operational rail witness: transmitting half an EPR pair preserves reference–receiver entanglement when eta=1, whereas the environment then receives no code information. Entanglement alone is not transmission: a local trace-preserving operation on A leaves an initially separate B's marginal unchanged (partial trace of Kraus completeness). Even an ER=EPR-motivated teleportation needs a communication/interaction protocol. See Maldacena–Susskind https://arxiv.org/abs/1306.0533 and Susskind–Zhao https://doi.org/10.1103/PhysRevD.98.046016. We use an ordinary causal interaction, not a superluminal shortcut or identification of spacetime connectivity with Hilbert entanglement.

## FL-05. A positive-energy tube is not a traversable gravitational throat

In a plane- or sphere-symmetric warped metric, along an affinely parametrized radial null generator with r>0, the null Einstein equation gives

    r''=-(kappa/2) r T_kk.

For the positive wave-map matter in BIRTH.md, T_kk=(k chi)^2+Z(k q)^2>=0. At a putative strict flare-out null throat, r'=0 and r''>0, so T_kk<0 is necessary, impossible for this matter. Even a degenerate strict local minimum along the null generator is incompatible with concavity. This is a scoped classical null flare-out obstruction, not a prohibition of nontraversable Einstein–Rosen bridges, apparent horizons, spatial minimum surfaces with other causal properties, or ordinary waveguides. Compare Hochberg–Visser https://arxiv.org/abs/gr-qc/9802046 for more general dynamical throats. Quantum stress can violate pointwise NEC but needs a consistent renormalized state and backreaction; CALORIS is relevant, not a demonstrated escape. The word "throat" in the graph or information theorem is a channel analogy only.

For a candidate selected arithmetic rail, measure energy flux, marked coherent transfer, reference correlations and geometry independently. A dark environment with an absent signal is not high throughput; a bright receiver with arbitrary label scrambling is not faithful. The next physical test is to derive the matching impedances from an activated local field configuration, solve both directions of its backreaction, and hold the lateral coupling and relative phases to a quantitative calibration. FL-01 is a local formation law, not yet a junction or a stable tube.