# NO-01–04. Native Noether/Ward calculus and three-sector interaction diagrams

## Scope

Classical background: Emmy Noether, Invariant Variation Problems (1918), Tavel translation, https://arxiv.org/abs/physics/0503066; Lew, Marsden, Ortiz, West, Asynchronous Variational Integrators, Arch. Rational Mech. Anal. 167 (2003), 85–146 (discrete variational setting). No claim of novelty for Noether's classical theorems, finite Fourier orthogonality, Wilson covariance or the affine group. The new work is their explicit, source-authenticated use with the primordial boundary and native filtration. Parent #806 GY-01/02, ancestor #792 OR-02/03, #783 HO-05/06, #790 NU-02; read-only #800 CX-01, #804 PO-01/05, #788 protected-readout action. Actual R_n=16R_(n-1)+g(n), R_0=0, original four signed lanes retained.

## NO-01. First and second variational identities for three actual sectors (paper proof)

Let a finite connected directed graph have oriented incidence D with (Dx)_e=x_v-x_u on e:u->v. For i in {O,T,R} take real local lifts x_i at vertices, real link calibrations a_i, C^1 link Lagrangians L_(i,e), and relative C^1 vertex interactions V_v(x_O-x_T,x_T-x_R). Consider

    S=sum_(i,e) L_(i,e)((D x_i)_e-a_(i,e))
        -sum_v V_v(x_O-x_T,x_T-x_R).
    p_(i,e)=L'_(i,e)((D x_i)_e-a_(i,e)).

This is a DECLARED discrete variational model, not an inferred physical matter action. The canonical first-order version uses independent p and L=p(Dx-a), with stationarity in p enforcing the link constraint. O/T/R name actual sectors, not three independent statistical laws. A global simultaneous x_i->x_i+c leaves the bulk invariant. For unconstrained vertices the variational equations are E_(x_i)=D^T p_i-partial_(x_i)V=0. The three partial derivatives of V sum to zero, hence the total dual flux obeys

    D^T(p_O+p_T+p_R)=0

at such vertices. Summing over a set of vertices gives total oriented boundary flux balance, by cancellation of internal edges. Individual sector divergence is the signed transfer partial_i V, not independently zero. This is the discrete global Noether conservation calculation, including the boundary flux if a root or observation is fixed.

A simultaneous LOCAL frame change x_i->x_i+epsilon, a_i->a_i+D epsilon leaves every link difference and relative interaction unchanged. Differentiating for arbitrary epsilon gives the off-shell identity

    sum_i E_(x_i)+D^T sum_i E_(a_i)=0,   E_(a_i)=-p_i.

It is the discrete counterpart of Noether II's variational dependency. In particular, when the links are prescribed source/background fields this is covariance under their transformation, not independent dynamical gauge symmetry of the fixed-source equations. If one actually varies the links, one must specify their action and source coupling: for example gauge-invariant functions of oriented cycle sums can be added, but cannot supply arbitrary source links on a tree. Do not vary the calibrated BBP links as free multipliers and silently change the source. A hard anchor x_R,0=0 restricts admissible frame changes at that boundary; alternatively transform the anchor and reference consistently. Global seed changes with the *same* fixed link data are physical comparisons in the arithmetic model, not mere gauge relabelings of the selected calibrated history.

## NO-02. Exact finite three-sector Ward compilation (paper proof)

Now use a common finite cyclic group Z/M, e_M(z)=exp(2 pi i z/M), all coordinates integer residues. Use unnormalized sums over the states except for fixed root values x_(i,0). Choose arbitrary link kernels K_(i,e)(Dx_i-a_i) and vertex weights F_v(x_O-x_T,x_T-x_R). Each K has its exact Fourier expansion with coefficients (1/M) sum_y K(y)e_M(-ell y); each F has its two-variable expansion with coefficients normalized by M^2. Include external character insertion e_M(sum_(i,v) j_(i,v) x_(i,v)). The partition/amplitude is the finite sum of the product of those factors.

A Fourier term at a vertex with labels (k,l) inserts charges

    q_O=k, q_T=l-k, q_R=-l, sum_i q_i=0.

After Fourier expansion, integrating/summing each free x_(i,v) gives exactly M if

    (D^T ell_i)_v + q_(i,v)+j_(i,v)=0 mod M,

and zero otherwise. The remaining amplitude is M^(3(|V|-1)) times the sum of products of the Fourier coefficients over all such charge diagrams, with phase

    e_M(sum_i ((D^T ell_i)_0+q_(i,0)+j_(i,0)) x_(i,0)
          -sum_(i,e) ell_(i,e) a_(i,e)).

Thus every internal vertex obeys the three-sector Ward constraint, and summing over sectors gives conservation of total charge with precisely the external insertions paid. The root is NOT integrated as though translation invariance held there. Local simultaneous frame changes multiply the partition with insertions by e_M(sum_(i,v) j_(i,v) epsilon_v) when anchors are transformed consistently. A charge-neutral relational insertion or compensating reference removes that phase. No probability assumption about signed Fourier weights is required.

For an authenticated reality leg choose its link kernel to be the exact delta on the actual chronological source and fix its zero anchor. The O/T kernels and relative couplings must be declared; they are not derived by the identity. With delta constraints on every sector, the sums merely reweight deterministic paths; they do not create independent dynamical backreaction. For nontrivial kernels this is an exact interacting finite model. This gives SUCC-shaped Feynman rules (propagator coefficients, exchange vertices, external/reference insertions, origin boundary factor), not a derived physical scattering amplitude or continuum gauge field.

Calibration: in the independent oracle, three-sector coordinate sums over a prime cyclic group are compared against the diagram compilation in the exact cyclotomic polynomial ring. Equality modulo 1+z+...+z^(p-1) is an exact character equality. Varying external charges includes both neutral and nonneutral cases; local frame shifts checked separately.

A simpler single-sector graph with delta constraints on each edge has a particularly sharp control. In a connected graph, fix x_0. If all oriented cycle sums of a vanish, the edge equations define exactly one history, propagated on a spanning tree. Every Fourier flow satisfying D^T ell+j=0 at non-root vertices has the same phase e_M(sum j x); there are M^(|E|-|V|+1) such flows, since the chord currents are free and the tree currents are then uniquely determined. The normalization M^(|V|-1-|E|) cancels their count. If a chord's holonomy is inconsistent with the tree, summing its independent cycle current yields a nontrivial complete root sum, hence zero. This holds also for composite M and nonunit holonomy. A unit mutation of one chord, while all other data are fixed, is the exact negative control in the JS replay. Closed cycle compatibility is not a selected signed-decay result; it is a source/authentication test.

## NO-03. Native conductor births and the restricted Ward identity (paper proof)

Use the fixed ambient grid of NU-02. D_n denotes the lcm of reduced literal forcing denominators (distinct from the graph incidence D). K_n=b^n D_n, M=K_N, b=16, H_n=(M/K_n) Z/M. In ambient integer coordinates the calibrated translation at clock n is a_n=M g(n)/b^n mod M in H_n. With fixed x_0=0 (or a declared member of H_0), the state is x_n=x_(n-1)+a_n and lies in H_n. The literal BBP phase is an insertion with its b^n character transported into these scaled coordinates. Do not confuse an insertion frequency in alpha_n=R_n/b^n with one in R_n.

Expand every edge delta as (1/M) sum_(ell_n mod M)e_M(ell_n(x_n-x_(n-1)-a_n)). Restrict the position sum at clock n to H_n. The exact character integral is

    sum_(x_n in H_n) e_M((ell_n-ell_(n+1)+j_n)x_n)
      = K_n 1_(ell_n-ell_(n+1)+j_n=0 mod K_n),

where ell_(N+1)=0. This is the native Ward constraint, with conservation modulo the ACTUAL available depth, not artificially modulo M at every earlier clock. Work backward: for each ell_(n+1), the constraint gives M/K_n allowed lifts of ell_n, so the number of complete lifts is prod_(n=1)^N M/K_n. Every permitted lift has the same selected phase

    e_M(-ell_1 x_0 -sum_n ell_n a_n)
      = e_M(sum_n j_n x_n)

(with an additional j_0 x_0 if present), by telescoping and membership x_n in H_n. The factor prod_n(K_n/M) exactly cancels this multiplicity. No stochastic birth of independent hidden phases is needed. Birth changes the *modulus of the constraint*, not a violation of exact finite conservation. Allowed frame changes epsilon_n in H_n preserve the local aperture and shift a_n by epsilon_n-epsilon_(n-1). In particular a nonzero p-primary prebirth defect is not a legal native frame change before that p's first activation. OR-03's origin projector has real discriminatory content.

The independent oracle enumerates all dual lifts on two nested chains including a nonzero root control and verifies their phases and exact multiplicities. The full literal source is the chain with its actual D_n and g(n); the finite toy enumeration is a check of the universal finite identity, not a simulation of physical gauge fields.

## NO-04. Noncommuting native affine transport and exact retarded charge (paper proof)

On a fixed odd bank M (so b is invertible), the unscaled primary coordinate can be taken as x_n=[M R_n]_M when all its primary depths divide M, evaluated by unit-denominator modular inverses. Let c_n=[M g(n)]_M for the actual source. Then U_n=T_(c_n) U_b with U_b|x>=|b x>, T_c|x>=|x+c>. Diagonal character D_h|x>=e_M(hx)|x> obeys

    D_h U_n = e_M(h c_n) U_n D_(b h),
    U_b T_c U_b^-1 T_c^-1 = T_((b-1)c).

These are exact propagator/intertwiner and oriented commutator rules. For any bank of primes >5, gcd(15,M)=1, hence commutators generate the translation subgroup. The group generated by translations and b is a finite semidirect product of a cyclic additive group and a cyclic dilation subgroup; its derived group is the translation subgroup (the quotient is Abelian), and that subgroup is itself Abelian. It is non-Abelian/metabelian, NOT SU(3), a Yang-Mills theory, or proof of a three-color force. On the binary part use the changing native isometry instead of falsely inverting 16. More general affine frame changes act on links by endpoint conjugation; closed conjugacy/trace data need not distinguish open initial states. This is why keeping the root factor in NO-02/03 is essential.

For arbitrary integer insertions h_t in the original rational recurrence, including signed multi-time diagrams, define J_(N+1)=0, J_n=h_n+b J_(n+1). Unrolling gives the exact signed open-line phase

    sum_(n=1)^N h_n R_n = b J_1 R_0+sum_(n=1)^N J_n g(n).

The initial boundary is explicitly retained. Replacing a single pulse g(m) by g(m)+delta multiplies the insertion by e(J_m delta), with e(z)=exp(2 pi i z); later-than-all-insertions pulses have zero response. For a real differentiable lift the derivative is 2 pi i J_m times the amplitude, the exact retarded source-response identity. On a finite odd bank apply the modular intertwiner instead. In the unscaled frame the local shift x_n->x_n+epsilon_n changes c_n by epsilon_n-b epsilon_(n-1); in the scaled frame the difference is ordinary incidence. A constant seed shift in the scaled frame corresponds to b^n times that shift in the unscaled frame. This is transport of a charge, not a loss of charge at expansion.

All-order retarded formulas inherit HO-06/OR-04; the contribution here is their common local Ward/primordial-boundary and three-sector diagram compilation. A source mutation is a discriminator, not a legal operation on the literal authenticated path. Ward identities alone do not bound the signed sum of different allowed insertion diagrams. The next two dossiers prove which interaction order and cross-correlations remain after a strong reference averaging experiment.
