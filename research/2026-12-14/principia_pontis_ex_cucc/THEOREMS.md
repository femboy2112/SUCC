# PRINCIPIA PONTIS EX CUCC — a relational bridge with a separately marked causal clock

2026-12-14. Base Main XXX 4830c1eecf1cbe99955fafebd6b47a60b9930053. Source proposal: user's exchange with Fable, especially "rail, forward-returning loops, transverse room to stand". Donors: UNITATIS [RE-01–04](../principia_unitatis_cucc/RELATIONAL_ER_EPR.md), [FW-01–02](../principia_unitatis_cucc/GRAVITATIONAL_FLYWHEEL.md), [QI](../principia_unitatis_cucc/QUANTUM_NOISE_INFLUENCE.md), REDITUS XP, [PO-03–04](../../2026-12-09/principia_pontis/GEOMETRY.md), [PO-07–09](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md); NUMMI NM-01 and MEMORIAE MM-01–02 on separate donor head [7a851088](https://github.com/femboy2112/SUCC/tree/7a8510882ac040249ce7d2f66dd638e09ebc31ff/research/2026-12-14). No donor edits or implied merge. All entropy in nats, clock and phase units declared, no physical G or area fitted. No priority claim for standard quantum-information theorems.

## PX-01 — dependency cut: state, histories, and geometry (PROVED boundary)

Input I is a finite bipartite state rho on marked local observable algebras B(H_L), B(H_R), or a specified countable type-I extension below. The partition is required: an unmarked density operator up to arbitrary global basis change cannot determine entanglement (a global unitary sends any pure vector to a product vector). RE-02, ONLY with its trusted calibrated code, is an instrument for recovering I; the native bridge is moved to an independent comparator. No prior spatial positions, length, throat area or edge identification will be used to construct the resource cut. Pairing is extracted from Schmidt data or the explicitly marked paired-support code, not a proposed spacetime identification.

Distinguish three output types:
* R: resource network, describing independently usable entanglement across marked factors, without signaling.
* T: ordered history/quantum instrument, describing reachable operations after a recorded injection, with delays.
* G: a physical metric satisfying gravity, with independently calibrated geometry and relational transport.

State I alone cannot determine T. For the same pure stationary Bell state, identity dynamics, arbitrary diagonal matched generators H_L tensor I-I tensor H_R^T, and their negatives all preserve the state. They yield different responses to an intervention off the fixed ray. For the zeta state the same example works with any real function of the address. Time direction, rates, reachability and causal propagation are not determined by equal-time joint probabilities or full equal-time density. One must include the marked interventions, time order, channel or equivalent process data. The local modular generator -log rho_L (faithful marginal) provides a natural dimensionless reference, but does not select the sign or scale of physical time, nor propagation. Thus the literal demand that the density alone produce a directed physical bridge has an identifiability obstruction, not merely a missing fit.

No-signaling: for all trace-preserving local operations Lambda_L, Tr_L[(Lambda_L tensor id)rho]=rho_R, using Lambda_L^*(I)=I. An entanglement "edge" does not carry a directed communication signal. Never equate resource capacity to channel capacity in the absence of an allowed message. A finite DAG can have many parallel paths and classical delayed loops; their presence does not certify entanglement.

Comparison program: (A) ordinary correlation edge (fails dephased twin); (B) entanglement resource edge (passes controls); (C) marked causal realization (extra temporal data); (D) native metric (independent physical comparison). Only B/C are constructed here. Tests: zero under product and separable paired state; state changes at equal marginals; finite exact Choi teleportation with and without message; equal native area across these changes; distinct phase-clock curves with same one-state data. A graph whose capacities are defined from an entropy number by fiat is not a physical area theorem; require independent resource/probe calibration in PX-03, PX-07.

## PX-02 — exact paired-sector entanglement cut (CLASSICAL + local derivation)

For any finite positive trace-one d-by-d matrix A define rho_A=sum_ij A_ij |ii><jj| on the marked code. The reduced state is diag(p), p_i=A_ii. Let Delta A=diag(p_i). Its partial transpose has diagonal p_i and each off-diagonal pair gives eigenvalues +/-|A_ij|. Thus rho_A is separable iff A=Delta A (PPT iff separable IN THIS FAMILY); negativity N=sum_(i<j)|A_ij|. The dephased state has classical covariance and rank d, but zero entanglement. The product with the same marginals generally lies outside the paired code (except a deterministic p) and is also separable. Do not use the paired formula on this product.

Define the resource cut

    C(A) = D(A || Delta A) = H(p)-S(A).

Here D is quantum relative entropy; zero diagonal p_i forces the corresponding row/column zero by positivity, so support inclusion holds. Klein inequality gives C>=0, equality iff A=Delta A. Local phases on paired labels change A by diagonal unitary and leave C fixed. More generally relative entropy of entanglement E_R is defined by infimum over separable states; C=E_R(rho_A). Proof: for every separable sigma, sigma<=I_L tensor sigma_R by termwise bound on the local density. Operator monotonicity of log, using a full-rank approximation if needed, implies

    D(rho_A || sigma) >= -S(rho_A)-Tr(rho_R log sigma_R)
                     >= S(rho_R)-S(rho_A)=C(A).

Choosing sigma=sum p_i|ii><ii| attains equality. Tensor products of maximally correlated states are of this same kind and entropy adds, so this upper bound is additive on the family. The classical Devetak–Winter hashing inequality gives a one-way entanglement distillation rate at least [S(rho_R)-S(rho_A)]/log 2 ebits per input copy. The relative entropy entanglement bound on distillation, or its regularization, supplies the reverse inequality (standard monotonicity, normalization on Bell pairs and asymptotic continuity). Thus in this finite family the operational LOCC distillable entanglement is exactly C/log 2. This is an established quantum information result, not a new general entanglement measure; the derivation pays the exact cut in our code. For arbitrary mixed states the entropy of the marginal is NOT entanglement; a PPT test cannot exclude all entanglement in higher dimensions, and E_R need not equal distillable entanglement.

Primary shoulders: [Peres PPT](https://arxiv.org/abs/quant-ph/9604005); [Devetak–Winter hashing](https://arxiv.org/abs/quant-ph/0306078); Rains [bounds on distillable entanglement](https://arxiv.org/abs/quant-ph/9809082); [Bennett et al. concentration](https://arxiv.org/abs/quant-ph/9511030). Pure cut = Schmidt entropy, operational asymptotic ebits. The resources here can be compared to physical area only after independent calibration. [Freedman–Headrick bit threads](https://arxiv.org/abs/1604.00354) recast the holographic area formula given a bulk metric and capacity bound; that theorem does not construct a bulk from arbitrary rho.

## PX-03 — positive multiscale Haar entropy ledger; operational versus graphical cut (PROVED LOCAL)

Choose nested binary partitions of the marked paired basis, e.g. the integer-address prefix hierarchy. A_v is the subnormalized block at parent v, children l,r; w_v=Tr A_v. Define E_j(A)=sum over level-j block projections P_b A P_b, from whole root to singleton partition (zero-padded leaf if needed).

    c_v = w_v [ S((A_l direct sum A_r)/w_v)-S(A_v/w_v) ]
        = D(A_v || A_l direct sum A_r) >= 0.

Relative entropy for equal-trace subnormalized matrices uses the same trace formula; zero-mass node has c_v=0. Pinching makes the logarithm of the target block diagonal, so replacing A_v by the pinched block in that trace is exact. A support problem cannot arise because a vector in the kernel of the block-diagonal matrix is annihilated by A_v using positivity. Telescoping gives

    C(A)=sum_internal v c_v = sum_j [S(E_(j+1) A)-S(E_j A)].

For pure A=|psi><psi| with address weights p, normalized nonzero blocks are pure; c_v=w_v h(w_l/w_v), h binary entropy. Orthogonal normalized child labels admit the symmetric/antisymmetric Haar packet transform; the weights here are entropy differences, not squared Haar amplitudes. In a nonfactorized mixed state these node increments are not generally independent usable ebits. They are a source-driven, positive resolution ledger, dependent on partition; total independent of partition. Dephased A has ZERO every increment even with large classical Shannon H(p). This is a strict discriminator of ordinary joint occurrence versus quantum coherence. Trace equality, not heat, is used.

A representation graph can connect two marked terminals by independent parallel paths, each with capacity c_v, with no physical spatial lengths assigned. Every separating cut must remove at least one edge on each path; one edge per path attains sum c_v. Max-flow saturates the same cut. For general A this is a scalar representation of a distillation budget, not evidence that each c_v can be distilled separately. The non-tautological independent check is the distillation theorem PX-02. In PX-06 the source itself factorizes into literal independent prime-bit bonds, eliminating that ambiguity. If paths have terminal attachments relabeled by isometries, capacities are unchanged; adding arbitrarily many subdivisions changes graph metric and loop lengths without changing any two-terminal cut. The cut specifies no unique interior geometry.

## PX-04 — balanced finite PONTIS code: independently measured phase stiffness versus cut (PROVED LOCAL; universal exchange REFUTED)

Use the prior PO-03 family

    rho_C=(|00><00|+|11><11|+C|00><11|+C|11><00|)/2, 0<=C<=1,

after calibrated local phase alignment (negative or complex coefficient use its modulus). Same local marginals all C; C=0 is separable, not product. Its spectrum in paired support is (1+C)/2,(1-C)/2. Independently compute two quantities:

    resource C_ent(C)=log 2-h((1+C)/2)
                    =[(1+C)log(1+C)+(1-C)log(1-C)]/2,
    phase stiffness g(C)=lim_(delta->0) (1-F(rho_C,U_delta rho_C U_delta*))/delta²=C²,

with squared Uhlmann fidelity and U_delta=e^(-i delta Z) on the code, exactly PO-03. C_ent'(C)=atanh C>0 for C>0, so cut opens monotonically. Integration of the atanh series gives

    C_ent(C)=sum_(k>=1) C^(2k)/[2k(2k-1)],
    g/2 <= C_ent <= (log 2) g,  0<=g<=1,
    C_ent = g/2 + g²/12 + O(g³).

Thus at the dephased off-switch the independently computed information neck has a precise *second-order* exchange coefficient 1/2 with finite differential phase geometry; no globally constant conversion fits both C->0 and C=1. Resource cut and old PO operational graph both collapse but are distinct functions. The word "second-order" here concerns coherence parameter, not perturbation theory of the Einstein metric.

For unbalanced fixed p, off-diagonal a=C/2, C<=2 sqrt(p(1-p)), delta phase stiffness still C² for the same calibrated Z, and

    C_ent = h(p)-h((1+sqrt((2p-1)²+C²))/2).

It strictly increases in C; for C->0 and 0<p<1 the small-C coefficient is atanh(|2p-1|)/(2|2p-1|), with continuous balanced limit 1/2. Even that coefficient depends on p. For the pure dial p->0, C²=4p(1-p), h(p)/C² diverges logarithmically: this supplies a product-off-switch counterexample to a universal constant.

Classical look-alike crucible: rho_0 retains <ZZ>=1 even while C_ent=0; product |++> has local transverse phase response without interwing entanglement. A classical time-expanded delay line has transverse internal memory with no quantum nonlocality. Therefore "room to stand" alone does NOT distinguish the mechanism. In this code the paired curvature inversion supplies phase-sensitive off-diagonal A entries; one must trust its sector and calibration. An independent CHSH test is possible (PX-05) only with actual dichotomic local observables, not by relabeling continuous curvature readouts as Bell outcomes.

## PX-05 — crossing test: actual channel, classical marks and witnesses (PROVED LOCAL)

For the two-qubit paired rho with diag(p,1-p) and offdiag a real>=0 after a local phase correction, feed an arbitrary qubit M (possibly entangled with a reference R). Alice makes a Bell measurement on M,L; sends the two-bit outcome m to Bob; Bob applies the corresponding Pauli correction. Standard Bell-basis contraction (also tested directly on a maximally entangled reference in the exact script) gives the channel

    T(rho_in) = (1/2+a) rho_in + (1/2-a) Z rho_in Z.

Its normalized Choi state has diagonal (1/2,1/2) and offdiag a in paired support. It preserves a nonzero reference entanglement iff a>0 (negativity a). The average fidelity on Haar-distributed input pure qubits is (2+2a)/3: average |<psi|Z|psi>|²=1/3. At a=1/2 perfect teleportation; a=0 the channel is dephasing and hence entanglement breaking. At any a>0 exceeds 2/3, the classical measure/prepare bound. This is a single-copy quantitative crossing, separate from asymptotic cut capacity. Without message or correction conditioned on it, Bob's reduced state is exactly diag(p,1-p) for EVERY input, by trace preservation. On the reference the Choi is I_R/2 tensor rho_B. No hidden signal. A separable resource with arbitrary LOCC and only classical communication cannot preserve reference entanglement across the laboratories, by separability preservation. Accounting records: input, initial resource bond, Bell outcomes, both classical bits, output and destroyed pair; the channel does not generate an ebit for free.

For a>=0 the code has <ZZ>=1 and <XX>=2a=C, <ZX>=<XZ>=0. Take settings A0=Z,A1=X; B0=cZ+sX,B1=cZ-sX, c²+s²=1, c,s>=0. CHSH S=2(c+Cs), maximal over these settings 2 sqrt(1+C²). LHV bound 2 follows from deterministic signs and convexity. Even rational settings via t=C/2, c=(1-t²)/(1+t²), s=2t/(1+t²) violate 2 for every C>0 since c+Cs-1=2t(C-t)/(1+t²)>0. This is a different observable from single covariance and requires an actual Bell experiment with its independence, locality and outcome conditions. The code's numerical/density reconstruction is not a loophole-free Bell experiment. The explicit channel is a finite algebraic realization of entanglement-assisted transmission, not a signal through a gravitational wormhole.

## PX-06 — arithmetic thermofield double is a literal prime/bit bond network (PROVED LOCAL)

Use MEMORIAE's matched copy of l²(N), L|n>=log(n)|n>, positive Gibbs parameter beta>1. No critical zeros. The source-normalized state is

    |TFD_beta> = zeta(beta)^(-1/2) sum_(n>=1) n^(-beta/2)|n,n>.
    rho_L = rho_R = exp(-beta L)/zeta(beta).
    (L tensor I-I tensor L)|TFD_beta>=0.

This is a declared type-I thermofield double, not the continuum algebraic HHI state. If one used the paired total E=2L of MM-02, the Gibbs parameter for that E is beta/2. Zeta pole at beta=1 is a normalizability boundary, not evidence of a geometric singularity. Model locally has actual prime factorization via each party's reversible address basis n <-> finitely supported exponent vector (a_p), then a_p <-> binary digits b_(p,j), j>=0. Let x_p=p^(-beta). The identity

    product_(j=0)^(J-1) (1+x_p^(2^j))=(1-x_p^(2^J))/(1-x_p)

follows by repeated difference of squares. Hence the independent prime exponent Gibbs state has a literal qubit factorization into **both parties using the same finite-support digit labels**:

    |TFD_beta> = tensor_(p,j>=0) |B_(p,j)(beta)>,
    |B_(p,j)> = (|0,0>+p^(-beta 2^j/2)|1,1>)/sqrt(1+p^(-beta 2^j)).

Define g_(p,j)=2^j log p, x=p^(-beta 2^j), r=x/(1+x). The product is in the incomplete infinite tensor product with reference |00> each slot: sum r <= sum_(p,j) p^(-beta 2^j) < infinity. Indeed sum_(j>=0)x_p^(2^j) <= x_p/(1-x_p), and sum over primes bounded by convergent sum over integers. The finite products with unprepared slots in vacuum converge in Hilbert norm (their mutual squared overlaps are products 1-r). Unique integer factorization and the product identity fix every coefficient, including normalization. Each activated bit adds energy g to each local logarithmic clock; paired signed phase cancels, and the absolute sum cost is 2g. No independently activated composite 6 is permitted. This is the exact Chebyshev-doubling parameter x->x² in the Gibbs odds, not an asserted spacetime transformation.

Every slot is an independently usable pure entangled pair, with capacity h(r) nats (concentration theorem). Build a two-terminal resource graph with one parallel strand per (p,j), capacity h(r), using only arithmetic labels and measured local marginal of that bond. Its finite cut equals sum h(r); monotone infinite limit equals

    A_info(beta)=sum_(p,j) h(r_(p,j))
                = log zeta(beta)-beta zeta'(beta)/zeta(beta).

The equality follows also independently from the trace of -rho_L log rho_L, absolutely convergent since beta>1. Entropy tail bounded by sum x(1+beta g); converges via integer sums, e.g. for j>=1 weights p^(-beta 2^j) and 2^j log p, bounded by an exponentially decaying function of 2^j times a summable p^-beta envelope. Truncating any finite slot set loses exactly its omitted entropy sum, and squared fidelity to the full state is product_omitted(1-r)>=1-sum_omitted r. For a finite set of primes and depths, local entanglement concentration gives the cut as an achievable asymptotic ebit rate per fully prepared resource. The infinite rate is the supremum of finite achievable rates, upper bounded by total pure-state entanglement (finite conditional entropy). No assertion of infinitely many operational acts in finite time.

It is meaningful to call these prime-bit bonds the transverse directions of a *resource* cross-section: arbitrary independent local phase probes act on distinct digit slots. Their causal delays and physical transverse positions are NOT encoded by the TFD alone. In particular equal-time measurements cannot justify a solenoid identification; see PX-08.

Limits: analytic termwise differentiation, justified uniformly on beta>=1+epsilon, gives

    d A_info/d beta = -beta Var_beta(log n) < 0.
    A_info(beta) = 1/(beta-1)-log(beta-1)+1-gamma+O(beta-1) as beta downarrow 1;
    A_info(beta) -> 0 as beta -> infinity.

The first asymptotic follows from the classical simple zeta pole/residue one and Laurent expansion. At beta infinity the state converges to |1,1>, a genuine product/off-switch. At beta=1 no normalized TFD exists. This is an exact arithmetic family whose neck-capacity decreases all the way to zero without changing any external geometry. It has no implication for RH or for native HHI entropy.

## PX-07 — a source-derived exchange integral and no constant-conversion theorem (PROVED LOCAL)

For the same independently specified TFD, phase-interrogate one copy using U_t=exp(itL). The elastic return is precisely NUMMI NM-03,

    a_beta(t)=<TFD_beta|U_t tensor I|TFD_beta>=zeta(beta-it)/zeta(beta).

A sign change is just clock orientation. All moments of log n exist. Define phase susceptibility

    chi(beta)=lim_(t->0) (1-|a_beta(t)|²)/t²
             =Var_beta(log n)=partial_beta² log zeta(beta)
             =sum_(p,j) g_(p,j)² r_(p,j)(1-r_(p,j)).

Independent phase measurement and Gibbs preparation calibrate the information neck without inserting a throat:

    A_info(beta)=integral_beta^infinity b chi(b) db.

Proof: PX-06 derivative and vanishing at infinity. Bondwise same identity with g fixed, r=(1+exp(beta g))^-1. The integrand has a physical-looking susceptibility but units are nats per chosen dimensionless parameter; not stress or area. This is stronger than assigning a capacity equal to entropy because a distinct phase observable yields the identical capacity via a family integral. A single chi at one beta does not determine the entropy without the family/boundary. Signed clock L_L-L_R gives identically zero stiffness and cannot replace one-wing phase; this explicitly tracks the observer's phase orientation.

PO-03-style sum of unweighted binary local phase stiffnesses is

    G_bits(beta)=sum_(p,j) 4 r_(p,j)(1-r_(p,j)).

The entropy cut cannot equal a constant times this quantity. As beta downarrow 1, j=0 terms =4p^-beta+O(p^-2beta), j>=1 contribution uniformly O(1), and log zeta(beta)=sum_p p^-beta+O(1) by Euler log. Thus G_bits=4 log(1/(beta-1))+O(1), while A_info ~1/(beta-1). The clock-weighted chi diverges as 1/(beta-1)². Three inequivalent scales. This is a rigorous arithmetic refutation of universal fixed conversion between fidelity conductance and entropy, and the integrated phase susceptibility is an exact repair. No use of zeta zeros.

## PX-08 — formal forward railway: unitary delayed diamonds and identifiability (PROVED LOCAL, additional process input)

Resource edges and directed signal edges are DIFFERENT typed edges. After acquiring a joint time-indexed marked record, use the NUMMI passive colligation as a local railway on either wing:

    output y_t=a u_t+b x_d(t),
    x_1(t+1)=b u_t-a x_d(t),
    x_(k+1)(t+1)=x_k(t), k=1..d-1,
    a,b real, a²+b²=1, d>=1.

For a=b=1/sqrt 2 this scattering block is the Haar packet transform. More general a,b form a weighted orthogonal two-output split. The stored x_k are orthogonal memory coordinates on the same Hilbert carrier; returns recombine coherently downstream. Every directed edge goes from time t to t+1 (the output at t is read after inputs at t; order substeps). A spatial schematic may look like a loop, but its time-expanded graph is acyclic. No zero-delay feedback or directed cycle is allowed. The local energy ledger is

    |u_t|²+sum_k |x_k(t)|²=|y_t|²+sum_k|x_k(t+1)|².

For zero initial storage the generating transfer is

    S_d(z)= (a+z^d)/(1+a z^d)
          =a+(1-a²)sum_(m>=1)(-a)^(m-1)z^(dm), |z|<1, |a|<1.

This follows by shift delay and solving the return equation. It is all-pass on |z|=1. At 0<|a|<1 the earliest nonconstant impulse coefficient has lag d and mass 1-a². At a=0 it is pure delay; at |a|=1 the memory decouples. Orthogonal local memory modes provide the requested transverse room and hidden coherent re-emission, but the same passive circuit on classical amplitudes also works. A possible prime-bit timing convention d=2^j is additional operational choice, not inferred from the equal-time TFD. Test it by the impulse timing, reject it if measured delays are different. No entanglement channel is inserted between wings: local instruments operate on resource pairs; a classical message is an independently marked future-directed connection (PX-05). No demand for spacelike geometry from a graph clock.

A stronger identification lemma for general finite-dimensional unitary colligations U=[A B; C D] on H_memory direct sum H_port, with A strictly stable (spectral radius<1) and reachable span{A^k B u}=H. The zero-preparation impulse transcript D,C B,C A B,... determines the memory realization up to unitary. Proof: unitarity gives ||A x||²+||C x||²=||x||², so telescoping and A^k->0 give

    <x,y>=sum_(j>=0)<C A^j x,C A^j y>.

For each finite linear combination x=sum A^k B u_k, the RHS is computed entirely from transcript. Thus two realizations with identical transcript have identical Gram on the reachable generators, giving a well-defined onto isometry sending each A^k B u to its counterpart. It intertwines A,B and, by the first output, C; D already agrees. Hidden directions have no preferred basis beyond marked probes; stable/reachable assumptions exclude dark decoupled sectors. This pays a causal reconstruction theorem from **joint histories**, not from static density. It complements NM-01's hidden-unitary ambiguity. It applies to finite delay and stable minimal networks, not the exact native continuum FW-02 nonrational transfer. Recovering a full local continuum generator remains open.

## PX-09 — comparison with actual PONTIS area: a hard negative result and a sharp perturbative target (PROVED boundary)

The old native bridge is independently fixed by PO-07: r_H²=alpha h and A_H=4pi alpha h>0 (alpha is PO-07's parameter called beta, renamed to avoid Gibbs beta above). No dependence on the finite code C or its local density. RE-01 proves identical global two-point/mean stress and retarded stress polarization for common same-marginal finite code preparations. Our paired C dial changes entropy, phase stiffness and teleportation while preserving these inputs. Therefore **fixed-background total throat area is not the CUCC resource cut times any fixed conversion**; the dephased code still has A_H, and even the same-marginal product code in the trusted sector leaves first-order mean geometry unchanged. Background HHI entanglement also remains in the complement; dephasing a finite code does not turn off all quantum links between the two exteriors. We compare the controlled excess code, not a purported full-horizon entropy.

More generally if a regular fixed-manifold perturbation family has continuous throat area A(lambda,epsilon), with A(lambda,0)=A_H>0 on compact dial lambda in [0,1], then uniform continuity leaves A>A_H/2 for sufficiently small epsilon; e.g. explicit uniform O(epsilon) perturbation proves it. No perturbative second-order correction can pinch the total neck at zero while this regular expansion holds. If a proposed pinch involves a changing topology or a degenerate metric, this proof does not apply, and a genuinely nonperturbative problem is necessary. Comparing an excess area A(C)-A(0) is legitimate but not an off-switch for the entire bridge.

A second obstruction: a fixed single-copy observable expectation is affine in density. For rho_C (C real signed), E(C) above is even, strictly convex and nonconstant, so no single fixed observable represents C_ent on this interval. A phase-gauge invariant linear response also cannot distinguish C from -C and would be constant along their affine line. State-dependent nonlinear gravity, multiple-copy nonlinear processing, or conditional records with explicit normalization are ways around this obstruction; none can be silently assumed. For finite detector output with quadratic estimator, expectation is still affine in rho if protocol and operator fixed and single-copy; squaring averaged covariance is instead multi-copy nonlinear processing. Our phase fidelity and entropy are state functionals, not a claim of a simple stress observable.

Precise uncomputed gravitational target: fix smooth regulator, gauge/relational throat functional F, common constraints and initial data. Write symbolic perturbative equation E[g0+eps h1+eps² h2] around the same native Einstein–material system with gauge-fixed retarded linear solver R. If added source expands S1+eps S2 including material/contact terms, then h1=R S1 and (under actual differentiability/solvability)

    h2=R(S2-1/2 D²E[g0](h1,h1)),
    F[g]=F[g0]+eps DF h1+eps²(DF h2+1/2 D²F(h1,h1))+...

with consistent convention for eps, constraints and all coupled fields in E. Equal means kill the first-order contrast. At finite regulated dimension with h1=R S1, quadratic-coefficient difference is a linear contraction of Delta Cov(S1) with the known Hessian/retarded kernel PLUS Delta E[S2] and any changed initial/boundary data. This can be derived by finite bilinear expansion; it does not prove the regulator-independent continuum equations exist. No sign/monotonicity follows from PSD noise because the **difference** of covariance matrices need not be PSD and the gravitational Hessian need not be positive. RE-02 measures enough covariance coordinates within the selected code but not the independent second-order response kernel. Must compute that kernel with native field equations, conservation, absolute common HHI noise, contact terms and resource-limited detectors; no ad hoc stochastic products of distributions. This is the next physical lamp. The analytic comparison in PX-04 only computes the information-geometry second-order term and is NOT a second-order native Einstein solution.

Finally [Maldacena–Susskind](https://arxiv.org/abs/1306.0533) motivate an ER=EPR conjecture; [Gao–Jafferis–Wall](https://arxiv.org/abs/1608.05687) obtain traversability in a particular holographic setup with a boundary interaction/negative averaged null energy. Our classical message plus quantum teleportation is not that physical coupling, nor is the PONTIS geometry assumed holographic. A smooth spacetime emergence, off-switch for the full geometry, and independently calibrated area law remain OPEN.

## PX-10 — an actual causal solenoid, with its unavoidable clock cover (PROVED LOCAL)

The rail/helix idea can be formalized without choosing a spacetime metric. For integer b>=2 let Z_b=lim<- Z/(b^k) be the b-adic address fiber, x_k its consistent residue (0<=x_k<b^k). Form the suspension

    M_b=([0,1] x Z_b)/((1,x)~(0,x+1)).

With lifted time t in R the map into the inverse-limit circles is

    z_k(t,x)=exp(2pi i (t+x_k)/b^k), k>=0,
    z_(k+1)^b=z_k, z_k(t+1,x)=z_k(t,x+1).

Here x_0=0. This gives the standard b-solenoid: injectivity modulo the seam follows by reading z_0 for t mod 1, then each z_k for the residue x_k. Conversely lift t mod 1 and read compatible residues from the inverse-limit phases. Compact Hausdorff continuous bijection is a homeomorphism. A flow advancing t by s>0 returns to the section t=0 modulo 1 every integer tick while advancing the address x->x+1. At level k the section returns to its same finite residue after b^k ticks; no complete infinite address returns at a positive integer because b^k cannot divide a fixed nonzero integer for all k. Thus the finer loops wrap in the genuinely forward direction while the observer has transversal degrees of freedom along the address fiber. There is a canonical **topological** flow on the arithmetic suspension once this odometer and time orientation are declared.

Haar transverse measure on Z_b plus the uniform suspension clock is invariant. For b=2, normalized cylinder indicators on the section support exact Haar splitting into parent and difference between its two children. These are orthogonal degrees of freedom at every finite depth; the section itself is totally disconnected, NOT a demonstrated spatial manifold with a Riemannian metric. The full flow has no continuous global real time strictly increasing along its trajectories (compactness gives a maximum). In fact at each starting point it returns arbitrarily close after b^k positive ticks: all finite residues stabilize. To label every causal event rather than identify recurrent states, **keep the lifted clock/crossing count**. The graph of histories indexed by that count is acyclic. The compact quotient alone is not a globally hyperbolic spacetime nor a certificate that repeating local states are the same event.

There is a discriminating source check: the Haar reference section is NOT the Gibbs digit memory of PX-06. For a fixed prime, Gibbs geometric exponents are in N with probability one (binary expansion has finite support); Haar on Z_2 gives every singleton measure zero and hence the countable subset N measure zero. These address measures are mutually singular. The independent biased bit factors in PX-06 are not uniform Haar coin flips. A correct Hilbert packet transformation uses normalized amplitudes and the proper measure, or a declared isometry into an auxiliary counting/Haar representation when it exists, not an identification of those physical measures. The odometer translation is Haar preserving but changes the Gibbs weights and even shifts the support N to N+1. The forward prime write on the Gibbs carrier is the marked isometry with address cost log p from MEMORIAE, not an equilibrium time evolution of the same invariant Gibbs measure. An actual map from the PONTIS continuum or from the temporal impulse family of PX-08 to this solenoid, preserving observations and causal direction, remains OPEN. This is the missing intertwiner rather than a free identification of the two geometries.

## PX-11 — same-marginal arithmetic off-switch and joint pole/coherence scaling (PROVED LOCAL)

PX-06 varies Gibbs beta and hence the marginals. To address RE-01's sharper same-marginal test, at each genuine prime-bit bond (p,j) of PX-06 let

    rho_(r,lambda)=(1-lambda) diag(|B><B|)+lambda |B><B|,
    0<=lambda<=1, |B>=sqrt(1-r)|00>+sqrt(r)|11>.

All local marginals identical to the original beta-Gibbs state for every lambda. On finite slot sets this is precisely a tensor of paired-code dephasing dials, not a global dephasing channel with one correlated coin. The infinite state can be defined in the same type-I incomplete tensor-product sector: finite products with all omitted slots in |00> form a trace-norm Cauchy family because squared fidelity to vacuum in the tail is product(1-r) and sum_omitted r->0. Incomplete coordinate labels agree with the finite-support basis; the trace-norm state and marginals exist. At lambda=0 the resulting diagonal mixture is separable (countable mixture of matched integer basis products); at lambda>0 each reduced bond is NPT. The product of the Gibbs marginals is another separable state with identical one-wing statistics, though generally not paired; convex mixing in the separable sector can go from the dephased state to the product without recreating resource capacity. At lambda=1, recover PX-06.

Define by the monotone finite resource cuts (not an unproved general infinite-dimensional E_D formula)

    A_info(beta,lambda)=sum_(p,j) f_r(lambda²),
    f_r(x)=h(r)-h((1+sqrt((1-2r)²+4r(1-r)x))/2).

Dominated by sum h(r)<infinity, this is continuous in lambda including endpoints and strictly increasing for lambda in [0,1]. It has values 0 and A_info(beta) at endpoints. For each finite set its ebit interpretation is exact by PX-02; the infinite quantity is the supremum of those finite independently accessible budgets. The full type-I state construction uses no spatial input or added prime. It is not a statement about the HHI complement.

Here is a useful rigorous **uniform scaling theorem**. Put s=1-2r>0 (all beta>1), D(x)=sqrt(s²+4r(1-r)x). For x<1,

    f_r'(x)=2r(1-r) atanh(D(x))/D(x).

Because atanh(D)/D=sum_(k>=0) D^(2k)/(2k+1) increases, f_r is convex, f_r(0)=0, and f_r(1)=h(r). Thus the tangent and chord bound give

    x f_r'(0) <= f_r(x) <= x h(r).
    f_r'(0)=beta g r(1-r)/(1-2r) >= beta g r

where atanh(1-2r)=beta g/2. Sum using E_beta=sum g r=-zeta'/zeta:

    lambda² beta E_beta <= A_info(beta,lambda)
                       <= lambda² (beta E_beta + log zeta(beta)).

This is uniform even with lambda depending arbitrarily on beta. In particular the second-order neck response at fixed beta exists:

    lim_(lambda->0) A_info(beta,lambda)/lambda²
        = K(beta)=sum_(p,j) beta g r(1-r)/(1-2r),

by dominated convergence (f_r(x)/x<=h(r)). Moreover (beta-1) K(beta)->1, and with epsilon=beta-1,

    epsilon A_info(beta,lambda)/lambda² -> 1 uniformly for 0<lambda<=1.
    If lambda(beta)²/epsilon -> L in [0,infinity], then A_info(beta,lambda(beta)) -> L.

The second assertion includes L=0 and divergence for L=infinity, by the same positive sandwich; lambda=0 gives zero directly. This supplies an exact phase/coherence versus normalization exchange at the prime-source pole, including a finite-neck double-scaling path lambda~sqrt(L*(beta-1)). It does not extend the state to beta=1 (unbounded marginal resource) or produce a metric singularity. In the fixed beta dephasing path no thermal marginal changes, hence an actual state-sensitive nonlocal information neck has been constructed. The mean native gravitational response for RE-01's finite code is blind to precisely this kind of coherence change; extending the preparation/isometry to the native HHI field and solving its second-order feedback remain open. We have paid the finite informational off-switch, not the geometric one.
