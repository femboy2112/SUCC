# CAUSALIS II — variable-conductor causal path integrals and birth vertices

Read-only donors: [Operation Feynman](https://github.com/femboy2112/SUCC/blob/5f02a4eb69fbef51e788fdaea178c21b1dc80593/research/2026-11-01/feynman_source_paths/PROOFS.md), [finite path projector](https://github.com/femboy2112/SUCC/blob/5f02a4eb69fbef51e788fdaea178c21b1dc80593/research/2026-10-24/PI_PATH_PROJECTOR.md), #778 RV-07–10. Fixed-modulus interference selection and the continuous real affine/Fresnel kernel are PRIOR results. Here we extend the path calculus across actual changing denominator groups; no physical quantization, new interaction Hamiltonian, or hidden quantum probability assigned to pi.

## CA-05. Native conductor births as exact isometries

Literal source g(n)=15r(n), R_0=0, R_n=16R_(n-1)+g(n). The combined even-address lanes are -(3n-1)/[(2n-1)(4n-1)], hence all reduced source denominators are odd. Set
    D_0=1, D_n=lcm_(j<=n) den g(j), m_n=D_n/D_(n-1),
    G_n=Z/D_n Z, c_n=D_n g(n) in Z, x_n=[D_n R_n]_(D_n).
The variable-modulus recurrence is exactly
    x_n=[16 m_n x_(n-1)+c_n]_(D_n).
Define V_n: ell^2(G_(n-1))->ell^2(G_n) by sending |x> to |16 m_n x+c_n>. It is an isometry because 16 is a unit on the old odd group. Its range is the affine coset c_n+m_n Z/D_n, and V_n V_n^* is the position projection onto that coset. At a conductor birth m_n>1, gcd(c_n,m_n)=1: every prime p dividing m_n has newly raised denominator exponent in g(n), equal to its exponent in D_n, so D_n g(n) is a p-unit. No primitivity at unrelated old primes is asserted.

Use Fourier basis |k>_D=D^-1/2 sum_x e(kx/D)|x>. Exact character orthogonality gives the born-fiber propagator
    <k_n|V_n|k_(n-1)> =
       m_n^-1/2 e(-k_n c_n/D_n)
       1_[k_(n-1)=16 k_n mod D_(n-1)].                       (CA-VERTEX)
For any fixed incoming momentum k_(n-1), there are m_n lifts k_n=k_*+ell D_(n-1), ell=0,...,m_n-1, with k_* the inverse-16 residue in the old group. Their amplitudes have equal magnitude, and relative phase e(-ell c_n/m_n). This character is primitive at each actual birth. Its full phase gradient recovers c_n mod m_n; intensities alone recover no such charge. This is a coherent instrument, not an assumed new physical excitation. For any normalized input, the Fourier measurement probability of each output lift is the probability of its unique parent divided by m_n; Shannon measurement entropy increases exactly log m_n. The output state remains pure. The entropy log D_N for the literal position seed and telescoped births is a representation-specific capacity, not thermodynamic entropy or normality.

## CA-06. Exact causal path action and the backward charge line

With fixed endpoint positions, the composition of V_n kernels is the finite ordered path sum
    K(x_N,x_0)=sum_(x_1 in G_1,...,x_(N-1) in G_(N-1))
       prod_(n=1)^N [D_n^-1 sum_(k_n in G_n)
         e(k_n(x_n-16m_n x_(n-1)-c_n)/D_n)].
These are finite oscillatory sums with exact counting normalization, not infinite Fresnel integrals, a positive path probability, or unspecified action scale. Summing the multipliers first enforces every source constraint. Subdivision of a path at a clock gives the exact composition law by matrix multiplication. An arbitrary observation inserted at a vertex has its declared matrix elements; off-diagonal insertions can produce multiple coherent paths, but such an intervention is not the unaltered recurrence. Discarding the initial selector changes the model. The fixed-q version and real tempered-distribution version were proved in the earlier donors; CA-VERTEX pays the genuine variable-dimensional seam.

In momentum basis a terminal k_N determines a unique backward charge history k_(n-1)=[16k_n]_(D_(n-1)). The product of amplitudes is D_N^-1/2 times e(-sum_n k_n c_n/D_n) (D_0=1). With literal x_0=0,
    psi_N(k)=D_N^-1/2 e(-k x_N/D_N).
The phase identity follows either by composition or telescoping
    k_n x_n/D_n = k_(n-1) x_(n-1)/D_(n-1)+k_n c_n/D_n mod 1.
These paths are forward causal source propagation with backward adjoint charge transport, not reverse-time changes of the actual source. There are many outgoing Fourier lifts at births, but a given terminal Fourier label has a unique backward parent path in the unaltered instrument. Claims of additional independent interacting histories would need an explicit insertion and source transport theorem.

For an observable insertion M_h|x>=e(hx/D_n)|x>, the exact Ward-type transport (a finite conjugation identity, not a claim about QCD) is
    V_n^* M_h^(D_n) V_n = e(h c_n/D_n) M_(16h)^(D_(n-1)).
In the Fourier basis M_h shifts k->k+h. Hence the actual completed-character target has a precise TWO-PATH readout:
    W_B^raw(h)=B^-1 sum_(B<=n<2B) sum_(k in G_n) conj(psi_n(k+h))*psi_n(k).
The inner sum is e(hR_n); raw-to-completed transport is O_h(B^-2) on a late shell. |W|^2 is obtained by a further conjugate pair on the same fixed initial boundary and independent clock sum. This is the finite closed-time-path observable with no invented stochastic weights. At every n the single-branch intensities are exactly 1/D_n; the real observable is entirely in the coherent relative phases of path pairs. Integrating out phases by substituting uniform intensities kills the load-bearing information.

At any fixed common odd denominator, CRT makes the unaltered positional propagator a product across its primary factors. At a fixed clock the actual basis state also factors; tracing the shared clock in B^-1/2 sum_n |n>|x_n> gives a separable classical mixture of product states. It is not a proof of quantum entanglement among primes. Correlations arise from the same chronological source and its coupled observation; no independent prime sampling is admissible.

## CA-07. Exact observation horizons and entropy balance

On a fixed finite rational phase grid G=Z/(2^e Q) with Q odd, a trajectory difference is multiplied by 16^n under identical forcing. The map from initial grid states to the n-th circle phase has constant fiber size 2^min(4n,e), with image size |G| divided by that fiber size, independent of affine forcing. Uniform initial grid sampling therefore gives H(X_0|X_n)=min(4n,e) log 2 and H(X_n)=log|G|-H(X_0|X_n). For arbitrary initial distributions use the exact chain rule H(X_0)=H(X_n)+H(X_0|X_n), not a uniform entropy claim. Store the index within each preimage as an environment record and the map to (X_n,record) is injective; this is a loss of observability, not erased unwrapped information. These are elementary finite cardinality/entropy theorems in a declared comparison ensemble, not a claim that pi samples that ensemble.

For odd D and unitary divisor F|D, observation modulo F leaves D/F possible seed residues in the fixed grid per observed value. Same forcing preserves this indistinguishability at all subsequent clocks on the fixed grid, while the full affine map is bijective. Equivalently, on rational trajectories differing initially by delta, all odd valuations v_p(16^n delta)=v_p(delta) persist; binary v_2 advances by 4n until a fractional binary component becomes integral and disappears from the circle observation. Additional unwrapped/adic measurements can distinguish beyond that apparent horizon. The boundary depends on the declared observable toolkit. On the native increasing odd grids, V_n is injective, so increased conductor capacity is not a claim of increased uncertainty in the literal deterministic state.

For a nonzero rational, the multiplicative product formula prod_v |x|_v=1 is exact; at x=0 the logarithmic formula is undefined. Zero is a distinguished origin, NOT a separate place of Q. The real place and Q_p are distinct completions. Each finite p-resolution has a residue refinement tree of branching p with uniform fiber entropy log p per added digit; the ultrametric tree is not a differentiable Lorentz spacetime. No Einstein equations, causal event horizon of a spacetime, Bekenstein–Hawking area law, or physical charges follow from these definitions.

A discrete affine transport comparison is exact on unwrapped rationals: time T_n(x)=16x+g(n) and frame A_a(x)=a x give A_a T_n(x)-T_n A_a(x)=(a-1)g(n). If the forcing is transformed covariantly to a*g(n) on the second frame, the square closes. A general coordinate translation eta_n changes g(n) to g(n)+eta_n-16eta_(n-1); endpoints and observations must transform too. This is an affine source holonomy/connection discrepancy, not a Riemann tensor. It is seed-blind. Noninvertible frame maps on some residue groups are not silently promoted to closed reversible Wilson loops.

## CA-08. Selected phase influence, not new physical dynamics

CRT for R_N=a/q reduced gives local charge c_p=[a(q/Q_p)^-1]_(Q_p). Then a/q=sum_p c_p/Q_p mod 1, so e(a/q) prod_p e(-c_p/Q_p)=1. This is exact charge/phase gluing, not a physical Gauss law. Integrating a finite residue character at an internal vertex enforces sum of incoming signed charges=0 mod its modulus by finite character orthogonality. CA-VERTEX supplies the actual source injection phase at a changing conductor.

The author's gluon/quark/Higgs intuition is interpreted here as a demand for the missing interaction-to-scalar readout. In physical particle theory, gluon-fusion Higgs production is mediated by massive-particle loops, not a direct massless-gluon Yukawa coupling; see ATLAS https://atlas.cern/updates/briefing/higgs-boson-finds-strength-unity and CERN https://home.cern/science/physics/higgs-boson/how . No arithmetic quarks, physical bosons, energy transfer, or Yang-Mills mass gap asserted. The source-native analogue is the exact source-phase vertex and pair-of-path interference readout, with the literal binary winding and actual odd charges. The finite path calculus alone is deterministic and factorized; an extra interacting Hamiltonian would alter it unless a transport theorem is proved.

For a bank split the observed scalar is W_B=<conj(A),F>+paid error. In the clock Fourier basis this is sum_k conj(ahat(k)) fhat(k), a signed joint response. Magnitudes and separate measurement entropies do not determine the response. CA-02–04 bound a growing family of primary/frame contributions, but the actual remainder still needs source-specific signed cancellation. The selected vs same-envelope alias diagnostics in INTERACTION.md are the operational test of this distinction. Do not infer that a positive Green energy, diagonal spectrum, curved endpoint metric or birth amplitude proves that coupling vanishes.

Validation: causal_oracle.py replays actual conductor births, backward charge paths, pair readouts and finite Fourier matrices, and exact binary/odd horizon counts. The source phase-space and finite constraint-projector donors already established their respective fixed-modulus/real path identities; only the moving conductor vertex, its phase-gradient/readout and the new selected-bank estimate are asserted as contributions of this packet.
