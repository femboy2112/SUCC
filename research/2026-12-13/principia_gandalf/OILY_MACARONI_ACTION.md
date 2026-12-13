# PRINCIPIA GANDALF II — the oily-macaroni action ledger

2026-12-13. Additive continuation of [GA-01–07](README.md), parent head e5b2a950eb55b1a5c144816805cc562402feb1c5, PR #921 (open draft at discovery). Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md and METHOD.md govern. Source: author's request to make the inverse Hamiltonian operational and playful suggestion of oily-macaroni. Read GA, TE-01–03 in TEMPESTIVITATIS, and the CUCC source contract. No imported files modified, no main merge, no claimed academic priority. Minimum-energy flow, Dirichlet duality, heat semigroups and orthogonal projection are classical ingredients. The source-conditioned combination is our research proposal.

Steelman: Gandalf should quantify the paid work and/or time required to resolve an accessible distinction while accounting for the distinction that leaves the observation aperture. Do NOT conflate the cost of modifying a report, the cost of reading a difference, the actual arithmetic source, and physical energy. The earlier phrase "costly to resolve diminishing spectral distinctions" needs a declared instrument.

## GA-08 — exact signed-flow action [PROVED LOCAL / DISCLOSED]

Use the counting-inner-product real space R^m, m>=2, of GA-03 (complexification is harmless). Let S|k>=|k+1 mod m>, D=I-S, Delta=DD*=D*D and H_m=Delta/2. H_m^+=2 Delta^+ is exactly the previous susceptibility chi_m. For any signed source-bound discrepancy sigma of sum zero, define J_m(sigma)=<sigma|H_m^+|sigma>. No nonzero-total discrepancy is feasible under a conservative edge instrument, even though its constant part is annihilated by H^+; check total explicitly.

Admissible signed edge flows j satisfy D j=sigma (divergence in the chosen orientation). Declare quadratic work 2||j||^2. Then

$$
J_m(\sigma)=\min_{Dj=\sigma}2\|j\|^2,\qquad
j_G=\tfrac12 D^*H_m^+\sigma.
$$

Proof: D j_G=sigma and j_G is orthogonal to ker D. Every feasible current is j_G+k, k in ker D. Its work is J_m(sigma)+2||k||^2, proving the unique minimum. Equivalently on the cycle take the partial sums of sigma and subtract their mean; this removes circulation. This is a signed, unrestricted mathematical correction of reports, not a change to a fixed BBP/Collatz source. Nonnegative-mass path constraints, edge capacities, asymmetric causal directions, finite registers and acquisition costs require additional analysis.

For sigma=delta_0-delta_r, 1<=r<m, the current on the two arcs has magnitudes (m-r)/m and r/m, in opposite orientations, so J_m=2r(m-r)/m. For fixed r this remains bounded as m grows, although the operator norm grows as m^2/(2pi^2). The normalized first Fourier mode has J_m=1/(1-cos(2pi/m)), of order m^2. This falsifies the assertion that every increasingly fine distinction must incur diverging repair work.

Continuum: on R/Z let H=-(1/2)partial_x^2. For a finite signed real measure sigma of mass zero, its unique mean-zero distributional primitive j with partial_x j=sigma lies in L^2: a bounded cumulative distribution is a primitive up to a constant. Fourier coefficients give

$$
J(\sigma)=\sum_{h\ne0}\frac{|\widehat\sigma(h)|^2}{2\pi^2h^2}
=2\int_0^1 |j(x)|^2dx
=\min_{\partial_x k=\sigma}2\|k\|_2^2.
$$

No claim that signed currents are positive probability transport. This is the negative Sobolev / quadratic flow cost, not Wasserstein transport with density-dependent mobilities. A dipole at circular separation x in [0,1] has J=2x(1-x), by the two-arc primitive. The integral is finite for all finite signed measures of zero mass.

## GA-09 — paid correction clock and latest safe start [PROVED LOCAL]

Fix sigma and T>0. Allow measurable square-integrable signed currents j(t) and require D integral_0^T j(t)dt=sigma. Define total action A=2 integral ||j(t)||^2 dt. Hilbert space Cauchy-Schwarz gives A>=2||integral j||^2/T>=J_m/T. Equality holds for j(t)=j_G/T, the unique minimum a.e. The same proof holds for the continuum primitive or K discrete equal-duration unit ticks, with A_min(K)=J_m/K for integer K>=1.

For fixed total budget B>0 and sigma!=0, T_G=J_m/B is the exact minimum time in this model; for integer ticks use ceil(J_m/B). For sigma=0 no correction is required. If B=0 and sigma!=0 the target is infeasible. With deadline t_* and fixed accessible residual, known budget and no other constraints, latest feasible start is t_*-T_G. If already past that instant, report NOT_VIABLE in this model. If residual evolves, budget is a rate rather than total action, or actions have other constraints, recalculate the actual robust game of TE-01; do not apply the frozen formula. With a fixed power cap P and unrestricted current, the least time would instead be sqrt(J_m/P), since 2||j_G/T||^2=J_m/T^2. Distinguish the two cost conventions.

This is an intrinsic variational clock *given* the declared graph instrument and cost, independent of the cycloid parametrization. It does not derive those assumptions from the arithmetic carrier. It is not a physical brachistochrone; the Lagrangians differ.

## GA-10 — dual observational price, and correction to the verbal conjecture [PROVED LOCAL]

If the actual instrument can read any real test f of mean zero with Dirichlet budget E(f)=<f|H_m|f><=B, then

$$
\sup_{E(f)\le B}|\langle f|\sigma\rangle|^2=B J_m(\sigma).
$$

Proof: write the pairing as <H_m^(1/2)f|(H_m^+)^(1/2)sigma> and use Cauchy-Schwarz. Equality for nonzero sigma occurs at f=+/-sqrt(B/J_m) H_m^+ sigma. The same proof works for finite measures on the circle with H^1 tests, as the Green potential lies in H^1 and the Fourier series pairings agree with measure integration.

The least E(f) for a prescribed absolute signal a>0 is a^2/J_m for J_m>0; impossible if J_m=0. With two source hypotheses whose difference is sigma and a scalar observation perturbed by unknown additive error in [-epsilon,epsilon], guaranteed discrimination requires a strict gap >2epsilon. Under the declared class this is possible iff B J_m>4epsilon^2. Equality is not sufficient (uncertainty intervals touch). This statement is pairwise, with known candidate differences and access to the optimal probe; no universal multi-world simultaneous separating measurement follows. If the available probe class is smaller, compute its actual support function, not this supremum. If equal phase reports alias the source (sigma=0 in the observed space), no amount of this budget can help.

IMPORTANT: large J means expensive signed correction but *easier* discrimination at fixed Dirichlet budget under this instrument. A small H eigenvalue alone is not a generic costly-readout law. Duality diagnoses precisely which cost model is needed; it does not authenticate a source. An amplitude budget or direct lookup is a different measurement model. This resolves the ambiguity in the earlier verbal statement, and yields a genuine falsifiable prediction about the native instrument.

## GA-11 — oily-macaroni heat ledger [PROVED LOCAL]

Fix H_m or H on the circle; remove the constant sector. For sigma_t=exp(-tH)sigma_0, finite signed sigma_0 of mass zero (or finite vector), the Green discrepancy obeys

$$
J(\sigma_0)=J(\sigma_T)+2\int_0^T\|\sigma_t\|_2^2dt,\qquad
J(\sigma_0)=2\int_0^\infty\|\sigma_t\|_2^2dt.
$$

For each eigenmode lambda>0, integrate 2 exp(-2lambda t) over [0,T]; the result is (1-exp(-2lambda T))/lambda. Nonnegative summation justifies the identity even for finite measures (the L^2 norm at t=0 need not be finite). This is an exact accounting identity: as the present observable becomes locally white, the Green discrepancy moves into an integrated trajectory record. In bra-ket form, the linear map W:sigma -> sqrt(2) exp(-tH)sigma, t>0, is isometric from the Green norm completion into L^2(dt;L^2). The paired residual plus record through T has the same norm as the initial vector. W is injective on the zero-mean space. This is an information-preserving mathematical encoding if the entire record is retained; heat on the observed state alone is smoothing and its inverse is unbounded in the infinite-dimensional model. No physical heat unit, thermodynamic entropy or proof that the native arithmetic carrier actually follows this heat flow. Even a constant nonnormal source can be whitened by a synthetic heat instrument.

## GA-12 — exact separation of coarse and hidden rails [PROVED LOCAL]

For M=q m with integer q>=2, let C:R^M->R^m push mass along k -> k mod m (sum over fibers); L=C*/q is the equal-mass lift, CL=I, P=LC is orthogonal projection. Successors intertwine C S_M=S_m C and L S_m=S_M L, as do their adjoints and Laplacians. Decompose any fine zero-total sigma as L C sigma + tau with C tau=0. Both subspaces reduce H_M and H_M^+, and ||Lx||^2=||x||^2/q. Therefore

$$
J_M(\sigma)=q^{-1}J_m(C\sigma)+J_M(\tau).
$$

Proof: orthogonality kills the mixed term and H_M^+ L=L H_m^+ on the zero-total sector. Both summands nonnegative. Using the continuum-mass normalization E_m=J_m/m (not the unit-vector operator rescaling of GA-04) gives

$$
E_M(\sigma)=q^{-2}E_m(C\sigma)+E_M(\tau).
$$

This is an exact separation, not energy annihilation. In particular sigma=delta_0-delta_m has C sigma=0, J_M=2m(M-m)/M>0. The coarse report is perfectly white while a finite positive discrepancy survives in the covering space. Equal lift alone saturates the lower bound. A signed current decomposition is orthogonal too, because the optimal-current operator intertwines C,L and preserves the reducing subspaces.

Continuum companion: for T_b:x->b x mod 1, b>=2, pushforward obeys hat(T_b*sigma)(h)=hat(sigma)(bh). Hence

$$
J(\sigma)=b^{-2}J(T_{b*}\sigma)+J_{\not\mid b}(\sigma),
\quad
J_{\not\mid b}(\sigma)=\sum_{b\nmid h}\frac{|\widehat\sigma(h)|^2}{2\pi^2h^2}.
$$

Here the notation b not-dividing h excludes h=0. The equal inverse-branch lift has only frequencies divisible by b and saturates the bound; arbitrary inverse branches need not. This recovers the earlier equal-lift Green scaling with explicit hidden spectral residual. In a tower, telescope at each level with its correct weights. No claim of independent source evidence from two compatible coverings.

## GA-13 — selected radix orbit application and its hard boundary [PROVED LOCAL]

For any x, let mu_N=N^-1 sum_{n=0}^{N-1} delta_{T_b^n x}, sigma_N=mu_N-Haar. Exactly T_b*sigma_N-sigma_N=(delta_{T_b^N x}-delta_x)/N. By the dipole formula and the triangle inequality in Green norm,

$$
|\sqrt{J(T_{b*}\sigma_N)}-\sqrt{J(\sigma_N)}|
\le 1/(\sqrt{2}N).
$$

Combining GA-12 yields J_notdiv(sigma_N)=(1-b^-2)J(sigma_N)+O(1/N), with a uniform explicit bound: ||sigma_N||_G<=1/sqrt(6) because each delta_x-Haar has J=1/6, and the same bound for its pushforward. Thus the error is at most 1/(sqrt(3) b^2 N). No independence or stationarity assumption; boundary alone pays this error. For fixed radix b, selected Green whitening is equivalent to vanishing selected nondivisible-mode Green energy. Dominated convergence by sum 1/h^2 shows that J->0 is equivalent to all nonzero Fourier averages tending to zero (Weyl criterion, hence base-b normality of x for the radix orbit). This is a reduction, not a proof for pi/16. The actual source bound on J_notdiv remains OPEN.

Countermodel: x=0, fixed orbit, mu_N=delta_0; J=1/6, J_notdiv=(1-b^-2)/6, boundary exactly zero. Perfect source-shift coherence and a perfect oil ledger coexist with complete failure of normality. Likewise a phase-shifted BBP seed can alias the later fractional reports without authenticating the origin. Keep literal source clocks, unwrapped seed and tail.

## Crucible, validation and next probe

PROVED LOCAL GA-08–13 under their explicit domains. Native identification of the signed-current or Dirichlet instrument with actual arithmetic cost is HYPOTHESIS/UNVERIFIED. No open-problem status changed. Explicit refutations: universal costly observation from large chi (GA-10); all discrepancies inherit operator divergence (GA-08 dipole); zero coarse defect entails zero fine defect (GA-12 alias); heat or invariant-clock whitening entails selected normality (GA-11/13).

Actual exact checks executed locally (Python Fraction / SymPy 1.14.0): reconstructed previous verify_aperture.py equations, all primitive orders 2..128 and rational cycle matrices 2..16 passed. New companion verify_action.py ran 620 signed-flow/dual/deadline cases at m=2..32 (all dipoles + fixed rational patterns), 1210 covering decompositions (m=2..12, q=2..5), 44 explicit hidden aliases, null/nonzero-total and circulation mutation controls. No float tolerances. These finite checks do not independently certify universal theorems; GA-11/13 are analytic derivations, no selected BBP run. No local repository checkout or full AGENTS-required validation; standalone script only. CI status not asserted.

Next discriminator: instrument the actual source-bound probe interface, with fixed source identity, candidate pair, transport, independently calibrated edge current costs and noise budget. Predeclare pass iff a reachable signed correction follows the predicted minimum action (within declared calibrated uncertainty) and a separately available optimal Dirichlet test follows the predicted strict discrimination threshold. Include blind source aliases, fixed r dipole vs normalized low-frequency mode, nonconservative residual, direct predicate lookup, bounded-current and wrong-metric controls, and holdout moduli. Distinguish cost disagreement (model falsified), unavailable optimal probe (access/probe gap), and source mismatch (sigma/source-map issue). For pi target use actual zero-seeded BBP nondivisible harmonics, not synthetic heat or chosen lifts. For Collatz require legal selected word and authenticated interval; local flow does not force descent. Need independent evidence of native cost before claiming the arithmetic brachistochrone. Keep actual heat/clock, Green cost, discrimination and provenance separate in TLICA.
