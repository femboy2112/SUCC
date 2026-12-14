# PRINCIPIA VACUI — the affine modular obstruction and CUCC residue interface
2026-12-14. Additive continuation of INTERFACIEI at f96e9d3aff2b45c94b9368352a935251cedae225, PR #929. Steelman: arithmetic stretch/successor provides a causal affine skeleton; CUCC coherently resolves quotient/remainder, transmits a selected packet and accounts for its complementary virtual support; a real-place activating wavefront might supply a genuine continuous horizon clock. Distinguish an exact arithmetic change of representation, an information channel, an algebraic null-line model, and physical ER=EPR. None implies the next automatically.

Sources: [PX-01–11](../principia_pontis_ex_cucc/THEOREMS.md), [IF-01–10](../principia_interfaciei/THEOREMS.md); Laca–Raeburn [arXiv:0907.3760](https://arxiv.org/abs/0907.3760), Theorem 7.1, §9, Remark 7.2; Borchers/Wiesbrock via [Modular operator for null plane algebras](https://doi.org/10.1007/s00220-022-04432-8), §2, Theorem 2.3; standard real subspaces and second quantization via [Correa da Silva–Lechner](https://doi.org/10.1007/s00220-023-04773-y), ordinary (untwisted) CCR case. Classical imports identified below; no imported files modified.

## VA-01. Affine skeleton and the exact one-sided inclusion (PROVED LOCAL)

On H=ell²(N), N={1,2,...}, S e_n=e_(n+1), V_p e_n=e_(pn), Hlog e_n=(log n)e_n. For integer p>=2:

    V_p S=S^p V_p, [Hlog,S]e_n=log(1+1/n)e_(n+1),
    [Hlog,V_p]=log(p)V_p.

Thus conjugating by exp(it Hlog) changes V_p by a phase; S gets the n-dependent phase exp(it log(1+1/n)). It does not stretch S. Let P_N be projection onto n>=N and A_N=P_N B(H) P_N. These are corner algebras with unit P_N, nested as N increases. V_p A_N V_p* is supported on pN,pN+p,..., a proper subcorner of A_(pN). V_p is an isometry and has range projection onto multiples of p. It is not a unitary, hence this compression is not a modular automorphism of B(H).

To close every missing residue, use the zero-based coordinate m=n-1. Define W_(p,r)e_(m+1)=e_(pm+r+1), r=0,...,p-1. W_(p,p-1)=V_p on the positive labels. W_r*W_s=delta_rs I and sum W_r W_r*=I. All W_r S=S^p W_r. The **unital normal endomorphism**

    alpha_p(X)=sum_r W_r X W_r*

has alpha_p(S)=S^p, alpha_p(P_N)=P_(p(N-1)+1), alpha_p(A_N) subset A_(p(N-1)+1). Equality of the corner supports does not imply equality of their algebras: alpha_p has range unitarily equivalent to B(H) tensor I_p and commutant M_p(C). alpha_p alpha_q=alpha_(pq) by residue bijection r+p s. A positive unital recovery E_p(X)= (1/p)sum W_r* X W_r satisfies E_p alpha_p=id. Neither map is generally invertible on the whole algebra. Residue phases/conditional expectations, not erasure, explain the multiplicity.

Caution: this concrete representation and the universal Nica-Toeplitz algebra below are not identified. The arithmetic affine semigroup N_0 rtimes N^times has the exact composition (m,p)(n,q)=(m+pn,pq); W words give its concrete affine action, with a consistent origin shift. Tail corner algebras are not standard half-sided modular inclusions, since the smaller corner does not share the identity or a cyclic separating vector for the same full space.

## VA-02. Faithful-state obstruction to literal stretching modular time (PROVED LOCAL; REFUTED literal claim)

For any proper isometry S in a von Neumann algebra M, suppose a faithful normal state omega has a state-preserving automorphism theta satisfying theta(S)=S^p, p>1. Write e=I-SS*. Then

    theta(e)=I-S^p S*^p=sum_(k=0)^(p-1) S^k e S*^k.

Each term is a nonzero projection, mutually orthogonal. Faithfulness gives omega(theta(e))>omega(e), contradiction. Every modular automorphism preserves its defining faithful normal state. Hence no such state on the original proper-shift algebra can have that stretch as a modular time, even at a single discrete time. Generalization: a normal faithful state-preserving endomorphism with this action also impossible. In B(ell²N), a separate state-free obstruction is rank: 1-SS* rank 1 versus 1-S^pS*^p rank p; automorphisms preserve minimal projections.

Concrete Gibbs omega_beta(X)=Tr(rho_beta X), rho_beta=diag(n^-beta)/zeta(beta), beta>1. The extra defect weight is (sum_(n=2)^p n^-beta)/zeta(beta)>0. Indeed omega_beta(P_N) strictly decreases; its actual modular automorphism sigma_t(X)=rho_beta^(it) X rho_beta^(-it) fixes every P_N. Passing to a quotient or representation where S is unitary kills the defect proof; it does NOT establish a new continuous modular dilation.

Strong countermodel: a nonfaithful state can erase the defect ideal. In the affine Toeplitz natural KMS states S is represented unitarily, since S is fixed by the dynamics and KMS implies omega(SS*)=omega(S*S)=1; the primary paper shows the entire defect ideal vanishes in the KMS GNS rep. This is a genuine caveat, not a bypass on the original faithful Gibbs algebra.

## VA-03. Pure-point modular no-go, independent of proper-shift defect (PROVED LOCAL)

Let D_t strongly continuous unitary with complete eigenbasis, U(a)=exp(iaP) any strongly continuous unitary group, P self-adjoint, and suppose D_t U(a) D_t*=U(exp(-ct)a) for all real a,t with c nonzero. By uniqueness of Stone generator, D_t P D_t*=exp(-ct)P. For a D-eigenvector v the spectral probability of P in v is invariant under every positive rescaling. The only finite such measure is supported at zero: disjoint dilates of each half-open fixed-ratio annulus away from zero have identical mass, which must vanish by finiteness. Countably many cover R minus {0}. Thus U(a)v=v. Complete eigenbasis implies P=0. In fact each individual D-eigenvector is annihilated by P even inside a larger continuous dilation representation; a mere enlargement preserving the old spectral eigenvectors cannot activate them with U.

Apply to MEMORIAE doubled Gibbs modular operator Delta=rho_beta tensor rho_beta^-1, pure point with eigenbasis |n,m>, -log Delta=beta(log n-log m), and to any faithful normal state on B(ell²N) in its standard representation (trace-class density has a complete eigenbasis). No nontrivial Borchers dilation-translation covariance there, for any beta. This does NOT rule out a different von Neumann algebra with a continuous modular spectrum. On the other side, a positive generator P with a nonzero eigenvalue cannot satisfy pure dilation covariance on a separable Hilbert space because its orbit generates uncountably many distinct eigenvalues. This also blocks a nontrivial purely periodic/profinite translation spectrum as a positive affine horizon group.
The kinematic equality u=log n, dn/du=n, is analogous to an exponential horizon coordinate; it does not turn the Gibbs phase flow into boosts. A proof needs a different representation or observables/state, not just a variable name.

## VA-04. The actual affine equilibrium bank (CLASSICAL + explicit derived degeneracy bridge)

Laca–Raeburn's *universal* Nica-covariant Toeplitz affine algebra has generators s,v_p obeying additional relations and dynamics sigma_t(s)=s, sigma_t(v_p)=p^(it)v_p. Their Thm 7.1: no KMS_beta for 0<=beta<1, unique for 1<=beta<=2, circle probability measures parameterize KMS states at beta>2, with distinctions at infinity; beta=1 factors through the full boundary quotient. Natural dynamics is phase flow, not multiplication as modular time. Their §9 representation for beta>2 uses a residue label r mod n; fixed character z in T yields basis e_(r,n), H_aff e=log(n)e and a unitary cyclic successor on r (twisted by z at wrap). v_p acts e_(r,n)->e_(pr,pn); v_p s=s^p v_p with the wrap phase correctly carried. This is not the concrete successor along n in VA-01.

    Tr exp(-beta H_aff)=sum_n n*n^-beta=zeta(beta-1), beta>2.

The extra factor n is the number of affine phase positions at fixed scale n. Erasing r yields exact law Pr(n)=n^(-(beta-1))/zeta(beta-1), **the original MEMORIAE at inverse temperature beta-1**, and r|n uniform. Thus its second threshold has an explicit arithmetic multiplicity mechanism, not a coincidence of decimal constants. Compare IF-10: exchange trace threshold beta>2 in the original one-label Gibbs state, because sqrt(xi_i) loses half the inverse temperature in prime sums. This shares an abscissa but is *not* an equivalence of transitions; no KMS classification inferred from IF-10. No normal Gibbs ensemble on this Hilbert space for beta<=2 despite abstract KMS states.

A direct doubled affine TFD exists only for beta>2 in this normal construction, using both labels; its modular spectrum is still pure point. So adding residue multiplicity alone cannot fix VA-03.

## VA-05. SUCC -> CUCC -> FUCC via exact residue packet routing (PROVED LOCAL)

Use the residue maps W of VA-01. Define a unitary C_p:H -> H tensor C^p by

    C_p psi=sum_r (W_r* psi) tensor |r>,
    C_p* (phi tensor |r>)=W_r phi.

The inverse is exact: no information lost. Let F_p be any declared unitary on the residue register whose first row is (1,...,1)/sqrt(p); p=2 uses the actual Haar sum/difference matrix. For arbitrary basis completion define K_a=sum_r (F_p)_(a,r) W_r*. Then

    C_(p,F) psi=sum_a K_a psi tensor |a>,
    K_a K_b*=delta_ab I, sum_a K_a* K_a=I,
    psi=sum_a K_a* K_a psi,
    ||psi||²=||K_0 psi||²+sum_(a>0)||K_a psi||².

For p=2, amplitude K_0=(W_0*+W_1*)/sqrt 2, K_1=(W_0*-W_1*)/sqrt 2. In a given phase convention, the bright packet retains the in-phase component; opposite packet receives the exact complement. The quotient register and packet tag are CUCC's joint record; take FUCC to be the readout of the complete inverse or selected port, explicitly distinguished. This is a unitary coordinate transformation, not a dynamical wormhole. A physical channel transmitting only K_0 is a trace-nonincreasing instrument, probability q=||K_0 psi||². A controllable phase unitary on the residue register before F changes q without changing total norm. If averaged without recording the tag, rho->sum_a K_a rho K_a* is CPTP, not generally reversible; full coherent register restores all. No cloning, and no gain.

The **marked quarter** also needs the actual log-energy: C_p Hlog C_p* is diagonal with values log(p(k-1)+r+1) on |k,r>. In the Haar basis its p=2 block is

    H'_k = (log(2k-1)+log(2k))/2 I
           + (log(2k-1)-log(2k))/2 X.

So arithmetic energy in a Haar basis has an off-diagonal cross term. A norm ledger is not an energy ledger: deleting the complement or its coherence loses this term. For block amplitudes B,D the energy equals hbar_k(|B|²+|D|²)+2 delta_k Re(conj(B)D). The coefficient delta_k<0, asymptotically -1/(4k). For coherent control at fixed input, include work W=<psi|G*Hlog G-Hlog|psi> if G is the actual active control; a passive change of basis has W=0. No heat production in the unitary routing itself. This is a quantitative affine correction to the prior IF-01 phase-flux ledger, not an imported physical stress tensor.

Yoneda consistency in a limited precise sense: refinement p then q relabels r+p s, matching pq; restriction to the quotient/packet register and retention of the full inverse commute via this canonical permutation before each basis transform. Arbitrary independent Haar basis choices need not compose as a single flat Haar matrix; retain the tensor comb/tree. This is a compatible arithmetic labelling, not a proved general Yoneda geometric reconstruction.

## VA-06. Arithmetic activating Haar wavefront and vacuum correlations (PROVED LOCAL)

On positive integer labels n, P_m^b is the orthogonal averaging projection onto constant amplitudes on every consecutive aligned block of length b^m (start n=1), m>=0. P_0=I, P_(m+1)<=P_m; P_m->0 strongly: for finitely supported f, ||P_m f||² <= ||f||_1²/b^m, then density and contraction. Define Q_m=P_m-P_(m+1). They are orthogonal projections, sum strongly to I. This is an exact radix-specific arithmetic Haar bank, not the generic arbitrary nested filtration. For any trace-class density and vector it resolves positive probabilities; in particular diag(P_m)=b^-m, so for the normal MEMORIAE marginal,

    Tr(rho_beta P_m)=b^-m,
    Tr(rho_beta Q_m)=(b-1)b^(-m-1).

These weights hold for ANY site-diagonal normalized state: hostile fake-Gibbs control. The scalar weights cannot by themselves identify authentic arithmetic or RH. Coherent input constant on each block of length b^m passes entirely at that scale. For b=2 the finite cascade retains every binary detail, with full strong-limit forest; wavefront order is information-resolution, not yet physical time.

A genuinely arithmetic weighting enters the joint TFD: set w_n=n^-beta/zeta(beta), W_k=sum_r w_(p(k-1)+r+1), q_(k,r)=w_n/W_k. After C_p on both wings,

    |Omega> = sum_k sqrt(W_k) |k,k> tensor sum_r sqrt(q_(k,r)) |r,r>.

Conditional on common k, dephase the residue pair to rho_k(lambda) with diagonals q and off-diagonals lambda sqrt(q_r q_s), 0<=lambda<=1. This is convex combination of pure pair and dephased pair; both marginals fixed. Apply real Haar basis to each residue pair, for p=2.

    P(++|k)=P(--|k)=1/4+(lambda/2)sqrt(q_0 q_1),
    P(+-|k)=P(-+|k)=1/4-(lambda/2)sqrt(q_0 q_1).

The row marginals remain 1/2: exact paired complementary routing. The mismatch at lambda=1 is (sqrt(q0)-sqrt(q1))²/4 per opposite outcome. Here lambda is coherence of the single residue pair, not the independent prime-bit exchange of IF-06–08; response is linear in this stipulated dial. Identical normal Gibbs marginals hide the joint response. At lambda=0 classical diagonal histories reproduce the marginals; nonzero coherence changes conjugate-basis correlators, not causal transport. As k->infinity q0,q1->1/2 and mismatch O(k^-2) by Taylor of (1+1/(2k-1))^-beta. Entropy chain H(n)=H(k)+H(r|k) holds exactly (beta>1 ensures finiteness); missing residue entropy is explicit, not automatically thermodynamic heat.

## VA-07. Two completions distinguish the real-place lamp (PROVED LOCAL)

Arithmetic affine group G_Q=Q rtimes Q_+^times contains all rational translations/dilations; one-sided multiplication completion by inverses still only a countable group. In its discrete regular representation on ell²(Q), U(a)e_x=e_(x+a), ||U(a)e_0-e_0||=sqrt 2 for every nonzero rational a. Thus for 1/n->0 the real continuity test fails. No strongly continuous real translation extension, despite exactly correct affine relations at all rational values. Same failure for basis dilation of e_1 along rational r->1. Profinite Zhat admits reversible successor (odometer), but p multiplication not surjective; if a continuous affine positive-energy extension retained a nontrivial pure-point unitary translation group, VA-03 rules it out.

Conversely any rational affine unitary representation strongly continuous at identity in the *real* topology (both rational factors) extends uniquely to R rtimes R_+^times: for approximating rational sequences, vectors U(g_n)v Cauchy by continuity of U(g_m^-1 g_n); inverse sequences give unitary limits, multiplication law follows from strong convergence of uniformly bounded operators. This is a conditional extension theorem, not arithmetic alone deriving real continuity.

Construct a real-place arithmetic-wavefront representation from rational interval flags. Span normalized indicators of half-open rational intervals [a,b), a<b; Gram integral is length of their intersection divided by sqrt((b-a)(d-c)). Refine all rational endpoints into common cells; each parent interval is a unit-norm combination of its children with weights sqrt(child length/parent length). For equal b-child bins this is the Haar packet average with differences providing exact complementary norm. Completion is L²(R,dx) by density of rational step functions. Translation T(a)f(x)=f(x-a), dilation D(r)f(x)=r^-1/2 f(x/r) send interval flags exactly to arithmetic-transformed flags, preserve norm and satisfy D(r)T(a)D(r)*=T(ra); strong continuity follows first on intervals from symmetric differences and then density. Rationals dense, no ad hoc interpolation of discrete shifts. The new choice is the normalized real additive length / real topology instead of counting measure. With Fourier convention exp(+ipx), project onto positive p; this is reducing for both operations and dense projected rational flags span H_+. Identifying g(p)=sqrt(p) fhat(p) gives H_+=L²(R_+,dp/p).

This completion does NOT intertwine the original normal Gibbs representation and arithmetic basis eigenvectors. VA-03 forbids that if the old vectors also must be nontrivially translated. It supplies a real coordinate and positive translation generator; neither the original Gibbs state on type I nor a four-dimensional dynamical metric has been reconstructed.

## VA-08. A genuine continuous half-sided modular null-line model (PROVED LOCAL + CLASSICAL CCR lift)

On H_+ of VA-07 set U(a)g(p)=exp(iap)g(p), D(r)g(p)=g(rp), Jg(p)=conj(g(p)). Both groups unitary and strongly continuous, P multiplication by p positive. Set Delta^(it)=D(exp(-2pi t)). Then

    Delta^(it) U(a) Delta^(-it)=U(exp(-2pi t)a), J U(a) J=U(-a).
    J Delta J=Delta^-1.

Let K={g in dom Delta^(1/2): J Delta^(1/2)g=g}. The antilinear closed involution S_T=J Delta^1/2 implies K closed real, K+iK=dom S_T dense (decompose g using g +/- S_T g), K cap iK=0. Thus K standard and has modular data J,Delta. In log frequency x=log p, Delta^it translates x by -2pi t; Fourier in x with inverse exp(ikx) gives Delta multiplier exp(-2pi k). dom Delta^1/2 is precisely the L² analytic strip 0<Im x<pi with L² boundary values (Fourier/L² strip characterization); K condition is upper boundary = complex conjugate of lower. For a>=0, exp(ia exp(z)) is analytic bounded by 1 throughout the strip and has upper boundary complex conjugate of lower. Multiplication preserves K: U(a)K subset K. Equivalently this is the usual positive affine standard subspace. Strict for a>0: if U(a)K=K, U(a) would preserve its modular operator by uniqueness of polar decomposition, contrary to nontrivial rescaling of U(a). Hence K_a=U(a)K is standard, strictly included, and Delta^(-it) K_a=K_(exp(2pi t)a) subset K_a for t>=0. The two modular clocks have relation Delta_a^it=U(a)Delta^it U(-a); Delta_a^it Delta^-it=U(a(1-exp(-2pi t))). This is the actual half-sided relation, unlike VA-01 corners.

Classical bosonic second quantization: M(K)={Weyl(h):h in K}'' on symmetric Fock, vacuum cyclic/separating by standardness, modular data second-quantize; Gamma(U(a)) M(K) Gamma(U(a))* subset M(K), vacuum invariant, positive total translation generator dGamma(P). This is a genuine HSMI of von Neumann algebras with one common identity and vacuum. It uses the added real-length inner product and positive-frequency projection, not the discrete Gibbs state. No assertion that its relative commutant gives the native SUCC bridge or a four-dimensional wormhole, nor that the CCR lift is the physical Fermi gas of IF-06. No claim standardness of the relative commutant here (not required for the stated half-sided inclusion). The Fock vacuum is invariant because the one-particle construction provides translations, not because there exists an invariant normalizable one-particle vector.

## VA-09. Remaining interface problem (HYPOTHESIS / criterion)

A native SUCC -> CUCC -> FUCC bridge could combine the residue instrument C_(p,F) with coherent wavefront transport in the real-place algebra, and complementary tag storage as in IF-01–04. The proof obligation is a map of observables and states (not merely Hilbert spaces) that (i) preserves the arithmetic affine covariance, (ii) provides real-place regularity and a nontrivial half-sided inclusion, (iii) matches the original finite Haar/curvature probes without coherence-dependent calibration, (iv) accounts for injected energy, local reaction, and all complement paths, and (v) supplies local covariant stress and self-consistent geometric response. VA-03 rules out demanding exact intertwining of the old pure-point modular flow on active modes: the map must change algebra/state or replace it by a limiting/multiscale effective description. VA-07/08 exhibit an available lamp and VA-05/06 a lossless logical interface, but neither identifies the two. A nonlocal affine heat rail, physical transistor or ER throat is UNVERIFIED. No-signalling: if local algebras commute and operations remain local, entanglement alone changes no remote marginal. The prior two-bit-assisted PX teleportation requires real classical communication.

Next discriminating probe: choose rational interval wavefront embeddings of the residue block histories (finite cutoff), compare two rival completions: normalized counting/regular vs real length/positive frequency. The counting sequence has a fixed norm discontinuity; the real flag sequence has overlap approaching one. Then compare retained bright/dark packet covariance with real-place smeared stress/curvature using *one fixed transported normalization*. A failure of modular covariance or loss of cross-energy term rejects the map; an agreement of correlations without causal commutators is ambiguous, not an ER verdict. Require common vacuum, transported state, commutator, Ward identity, and countermodels before geometric claim.
