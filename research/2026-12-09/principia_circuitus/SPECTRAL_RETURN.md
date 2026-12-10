# CR-01–04. Categorical return, joint tomography and signed arithmetic gates

## CR-01 — Exact rotation on the marked carrier

Let H_S=ell²(N_{>0}), and let alpha(n)=(v_p(n))_p range over finitely supported nonnegative occupation vectors indexed by genuine primes. Unique factorization defines a bijection and hence a unitary R|n>=|alpha(n)>. On the countable product torus with product Haar, chi_n(z)=prod_p z_p^v_p(n) are orthonormal. Their closed span H² is the analytic Bohr subspace. Fourier synthesis F is a unitary from the occupation space onto H², and B=F R satisfies

\[
B|n\rangle=\chi_n,\qquad (B^{-1}f)_n=\int f\overline{\chi_n}\,dm,\qquad
B V_p B^{-1}=M_{z_p}.
\]

For finite-support vectors this is direct integration; density extends it in L². The adjoint of multiplication is the corresponding compressed backward shift, not unrestricted multiplication by z_p^-1. Additive S is transported as BSB^-1, not as a coordinatewise shift. Conjugate *every* marked source arrow, report operator and admissible state: for any bounded A, B(A v)=(BAB^-1)Bv. Composition, adjoints, and all finite report-vector Gram matrices are preserved. Thus a linear knowledge volume defined as the span of lawful transported report vectors has the same rank and relations in either chart. This is a functorial equivalence of marked Hilbert representations; it does not assert that actual finite SUCC and FUCC observer toolkits already have the same closure. Source origin, phase reference, time labels and lawful access are part of the marking.

There is a corresponding complexity distinction, inherited from BF-01: V_p requires (p-1)n forward-only S steps on address n, whereas it is one occupation shift in the FUCC gate model. This is a gate-model statement, not a universal circuit lower bound.

A prime-log line gives a continuous reference sweep on every finite torus: z_p(t)=exp(i t log p). Each nontrivial character has frequency sum k_p log p !=0 by unique factorization, so its time mean over [0,T] tends to zero. Fourier approximation proves Haar equidistribution of this continuous reference flow on the finite torus. It is not the BBP orbit. For a finite Dirichlet polynomial sum a_n n^(it), n<=M, the normalized finite-time Gram of these frequencies has diagonal 1 and off-diagonal modulus <=2/(T |log(n/m)|). Since |log(n/m)|>=|n-m|/M, row sums of the Gram error are <=4M(1+log M)/T. In particular, taking T much larger than M log M gives a stable approximate linear inversion from coherent time-sweep measurements. Continuous time is specified; sampling at integers could introduce extra aliasing and is not asserted here.

## CR-02 — Core-preserving, adaptive finite tomography

Fix distinct genuine primes p,q and cutoff M. Every address is uniquely n=c p^j q^k with gcd(c,pq)=1. The marked rotation into the core bank gives polynomials

\[
f_c(z,w)=\sum_{c p^j q^k\le M} a_{cp^jq^k} z^j w^k.
\]

The residual core label is indispensable: simply setting all other prime coordinates to 1 sums coefficients with identical (j,k). Let J_c=floor(log_p(M/c)), K_c=floor(log_q(M/c)), and L_c the smallest dyadic integer strictly exceeding max(J_c,K_c). On the L_c × L_c grid with omega=exp(2pi i/L_c), both exponents are unaliased, and

\[
a_{cp^jq^k}=L_c^{-2}\sum_{u,v<L_c} f_c(\omega^u,\omega^v)\omega^{-uj-vk}.
\]

Exact discrete character orthogonality proves this; padded coefficients outside the support are zero. Finite Hilbert traversal is an ordering of the same grid, not an extra assumption about the arithmetic. The standard four rotated/reflected recursive quadrant construction visits every cell center once, connects consecutive centers by a single grid edge, and each four-child block collapses to a parent cell. Inductively the four subpaths have disjoint cells, and their entry/exit corners are chosen adjacent across quadrant boundaries. The executed integer address recursion is in probe.js. This gives a deterministic progressive schedule with exact inversion at every completed level. Partial coverage alone has no inverse guarantee.

The adaptive count is **linear in M**, not M log² M: L_c² <= C_(p,q)(1+log(M/c))². Group c by M/2^(t+1)<c<=M/2^t. Each group contains at most M/2^t integer addresses and its per-core cost is O((t+2)²). Summing the convergent geometric series gives sum_c L_c²=O_(p,q)(M). There are at least M scalar complex samples because each core grid has enough positions to represent all supported coefficients. Thus this is order-optimal in the number of *complex sample values* for arbitrary input, not a time or query complexity speedup: constructing the core bank, addressing, factoring and evaluating samples must be paid.

Complex amplitudes must be retained. Given a calibrated unit reference in a prepared field, the three intensities |f|², |f+1|² and |f+i|² determine Re f=(|f+1|²-|f|²-1)/2 and Im f=(|f+i|²-|f|²-1)/2. This is an algebraic phase-sensitive measurement contract, not an ability to read an unknown quantum wavefunction from one copy. For each core, discrete Parseval gives the exact squared coefficient error equal to the average squared grid-sample error (include zero-padded coordinates). If the sample error is <=epsilon_c, global squared reconstruction error is <=sum_c epsilon_c². Uniform absolute precision independent of core count is not a uniform global error guarantee.

Coarse amplitude spectra alone fail: deleting c aliases c and c' with equal p,q occupations; intensity only loses phases. A reference flow or Hilbert ordering cannot repair a deficient observation algebra by visiting more points.

## CR-03 — Additive × multiplicative joint density tomography

Let rho be any M×M density matrix on marked addresses 1,...,M. All primes <=M suffice. Define the nonnegative joint spectral intensity

\[
I_\rho(z,t)=\sum_{n,m\le M}\rho_{nm}\chi_n(z)\overline{\chi_m(z)}e^{2\pi i(n-m)t}.
\]

Indeed I=v* rho v with v_n=overline(chi_n)e^(-2pi i n t), and its integral is tr rho=1. For a pure state it is the squared modulus of the Bohr amplitude with the added SUCC clock modulation. The Fourier label of an entry is (r,d)=(n/m,n-m). For n!=m, write r=a/b in lowest positive terms. Then n=a k,m=b k, d=(a-b)k, so k=d/(a-b) is uniquely determined. Consequently every off-diagonal matrix entry is individually recovered:

\[
\rho_{nm}=\int I_\rho(z,t)\overline{\chi_n(z)}\chi_m(z)e^{-2\pi i(n-m)t}\,dm(z)\,dt,\quad n\ne m.
\]

All diagonal entries share the trivial label and only their trace is recovered. Add the individually marked populations rho_nn. This completes tomography and gives a precise stability equality: for any two trace-one densities, Parseval yields

\[
\|\rho-\sigma\|_{HS}^2
=\|I_\rho-I_\sigma\|_{L²}^2+\sum_n|\rho_{nn}-\sigma_{nn}|^2 .
\]

This is an isometry of differences in the declared measurement norm, not a single-copy quantum measurement or a statement about optimal physical sample complexity. The finite joint intensity polynomial can be integrated exactly on product root-of-unity grids with additive grid length >2(M-1) and per-prime lengths >2 floor(log_p M), since all labels then lie in unaliased difference ranges. That full grid can be expensive. CR-02's linear sample count applies to coherent core amplitudes, not this general mixed-state intensity grid.

A stringent countermodel to using separate marginals: at M>=8 let Hermitian Delta have off-diagonal entries +1 at (4,2) and (6,2), actually assign signs by the following rectangle:
(r=2,d=2):(4,2) +1; (r=2,d=4):(8,4) -1;
(r=3,d=2):(3,1) -1; (r=3,d=4):(6,2) +1.
Give their transpose entries the same signs and all other entries zero. Both ratio sums and difference sums vanish, as does the diagonal. Then rho±=I_M/M ± epsilon Delta for 0<epsilon<1/(M||Delta||) are positive trace-one states with equal additive-only spectra, equal multiplicative-only spectra and equal populations, but different joint spectra. Thus both separate marginal observation banks, even if complete in their own coordinates, need not determine the original state. The joint causal marking does.

## CR-04 — The BBP spectral coefficients, and an exact normality gate

Use b=16, U_0=0, U_n=b U_(n-1)+r(n) with the literal four-pole forcing. Write a_h(n)=e(h U_n), e(x)=exp(2pi i x), h nonzero integer. For M=qN, psi=M^-1/2 sum_{n<=M} a_h(n)|n>, dmu=|B psi|² dm. For p<q distinct primes,

\[
\int\overline{z_p}z_q\,d\mu
=(qN)^{-1}\sum_{n=1}^N a_h(pn)\overline{a_h(qn)}
=q^{-1}C_{p,q,h}(N).
\]

This is exact since ratio p/q specifies the pairs (pn,qn). More generally any reduced positive ratio a/b gives its corresponding finite cross-scale coefficient. The phases, not just moduli, are retained. Full prime-pair decay suffices for normality by BF-04 but is not generally necessary. The same probability spectral measure can have nonzero fixed-ratio moments for a normal orbit.

There is a different, *equivalent* gate: at M=N+1 the adjacent seam entries rho_(n+1,n) are singled out by joint label ((n+1)/n,1). Define

\[
J_h(N)=\frac{M}{N}\sum_{n=1}^N\rho_{n+1,n}
=N^{-1}\sum_{n=1}^N e(h(U_{n+1}-U_n)).
\]

It is also M/N times the d=1 coefficient of the additive-only marginal; the joint atlas resolves the individual seams contributing to it. Claim: pi is base-16 normal iff J_h(N)->0 for every fixed h!=0. Proof: by the certified BBP tail x_n=b^n pi/16=U_n+T_n with T_n=O((n+1)^-2). Thus U_(n+1)-U_n=(b-1)x_n+O((n+1)^-2). Summed phasor error divided by N is O_h(1/N). Necessity follows by Weyl. Conversely every weak subsequential limit nu of the empirical circle orbit x_n is invariant under multiplication by b (endpoint error O(1/N)). J_h decay for every h says its pushforward by multiplication by b-1 is Haar. For a compact Haar-null set K, its image under this finite Lipschitz covering is null, and nu(K)<=pushforward_nu((b-1)K)=0. By regularity nu is absolutely continuous. Then Riemann-Lebesgue and invariance give hat nu(h)=hat nu(b^k h)->0 for h!=0. Hence every subsequential limit is Haar; Weyl proves base-16 normality. This is a classical rational-multiple normality argument specialized to the exact selected source, not a proof of J_h decay.

The joint spectrum retains every entry, but the adjacent-sum observable grows with N. Distinct adjacent ratio characters form a kernel of L² norm sqrt N (before normalization of the density entries). Fixed-character weak convergence alone therefore does not justify interchanging the moving seam bank and the large-N limit. Retain the selected signed sum or a valid uniform bound. Countercontrols: constant phase tape gives every normalized J_h=1, missing phase reference can hide it, and a moving same-forcing lock can preserve all odd principal parts (BF-07).

CR-01–04 are paper deductions with exact finite arithmetic checks. No assertion of source-selected decay or physical ability to perform all probes.
