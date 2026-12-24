# PRINCIPIA CONSENSUS TOMOGRAPHIAE
## Source-verifiable agreement, carrier-relative epistemic debt, and scalar signed Mellin–Gamma tomography

Research-only continuation of PRINCIPIA RECIPROCITATIS GEOMETRICAE (RG), INTERSTITII GAMMA (IG), NEXUS GEOMETRICI (NG), VACUI COFINALIS (VC), FORMARUM MOBILIUM (FM) and the original Duck BBP spine. Pinned main: `08c107e1c8d963841d947a23213c4764640798c1`. No existing source or claim registry modified. Nothing here claims normality of pi, a new consensus security proof, a physical clock unit, a gravitational coupling, or experimental measurement of an EHHS generator.

**Question.** Can independent observers agree about a new source distinction, without replacing the source with random bits or identifying agreement with mathematical truth? Can the exact scalar calibrated Gamma response of one prepared observer resolve the signed spectral distribution of its residual history without direct access to the entire generator?

**Outcome.** CT-01 through CT-08 below give source receipt semantics, an exact observer-information budget with two orthogonal notions of debt, a normality-equivalent coincidence energy, a finite audit of the authentic transverse Green term, a scalar identifiability theorem for the native Mellin response with no spectral cutoff, an exact jet decoder on finite atomic models, and limitations on finite observations and noise. CT-09 is the remaining conjectural *joining* problem. The ledger authenticates disclosures relative to its agreed source; it is not the source of a proof.

### Native objects and provenance

- [Duck BBP](../../../observational_succ/duck_bbp.py) (blob `34cb7b64f6975e05586ec220a4655961a8e7b636`): exact forcing, lifted orbit, strictly positive tail bound.
- [RG](../../2026-12-23/principia_reciprocitatis_geometricae/probe.py): rectangle distribution, exact rate moments, calibrated Mellin response, canonical lift. [IG](../../2026-12-23/principia_interstitii_gamma/probe.py) supplies native four-pole block geometry; [NG](../../2026-12-23/principia_nexus_geometrici/probe.py) supplies the Aphex geometric work and unfolded spectral rails.
- [VC](../../2026-12-23/principia_vacui_cofinalis/probe.py): cofinal native charts, complete strata, signed transverse Green budget. [BE](../../2026-12-23/principia_bernoulli_euler/probe.py) and [EC](../../2026-12-23/principia_euleri_cyclotomica/probe.py) supply the folded energy and actual source endpoint chart. [FM](../../2026-12-23/principia_formarum_mobilium/probe.py) retains moving-frame differential ledgers.

All formulas are derived on these objects, not replacement digit generators. Source normalization matters: the chronological spine below starts from zero at n=0 and has forcing r(n), whereas the RG/IG and VC chart conventions use the one-radix-scaled forcing r(n)/16. Their completed phase at chart index n>=1 is the spine at n-1; the initial bootstrap and source-address map are not to be conflated. Lag lengths remain the same under this translation. For actual VC use select only full chart rows in its valid birth/coverage domain, with actual marked m and original order.

## CT-01 — The source proof lives below the chainwork

Bitcoin's literal header is 80 bytes: version (4), parent digest (32), Merkle root (32), time (4), compact target (4), nonce (4). Integers use little endian. Write H = SHA256(SHA256(header)), with the raw digest interpreted as a little-endian uint256. A positive target T accepts H<=T. The work score of this header is floor(2^256/(T+1)); the idealized independent uniform-hash expected number of trials would be 2^256/(T+1), not a source theorem or an exact energy measurement. Valid chainwork is additive; it is compared only among valid chains. A chain of headers alone does not prove that an application payload is valid.

Primary references: [Bitcoin whitepaper §§3–5, 7–8, 11](https://bitcoin.org/bitcoin.pdf); [Bitcoin developer block-chain reference](https://developer.bitcoin.org/reference/block_chain.html); [Bitcoin Core](https://github.com/bitcoin/bitcoin) (genesis and chainwork implementations). `bitcoin_genesis()` checks the public mainnet genesis header, displayed hash 000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f and score 4295032833, without consulting network state. No actual transaction formats, Bitcoin Merkle tree, network, signatures, fork-choice security, or cryptocurrency are implemented.

For the SUCC application let s=8j-7 and preserve the literal four-pole source:

    r(j)=4/s-2/(s+3)-1/(s+4)-1/(s+5)
        =6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)].
    U_0=0; U_n=16 U_{n-1}+r(n).

Each summand of the positive split decreases strictly for j>=1, and r(j)>0. Using the BBP identity,

    X_n=U_n+T_n=16^n pi/16,
    T_n=sum_{j>n}16^{n-j} r(j).

For J>=n and t_{n,J}=sum_{n<j<=J}16^{n-j}r(j), positivity and decreasing r give the strict bounds

    0 < T_n-t_{n,J} < R_{n,J}=16^{n-J}r(J+1)/15.

The upper bound uses a geometric sum; strictness follows from all later r being smaller. Define a length-L word W_L(n) as floor(16^L X_n) mod 16^L. (This starts with the entire first hexadecimal digit of pi at n=0; the finite shift does not affect normality.) When floors of both scaled rational endpoints agree, the word and completed integer floor are certified. The algorithm terminates for each fixed n,L because the endpoints converge and X_n is irrational; this uses the known irrationality of pi, not normality. Raw U, floor(U), partial tail, omitted upper bound, address n,L,J, completed floor, word, spelling and source blob are retained. The winding is not silently discarded. A finite bound is not an enumeration of all unknowns.

Two different implementations replay: producer uses recurrence + literal lane difference; verifier uses positive split + direct scaled sum, recomputes every field. They are independent algorithms over a common source identity, not independent arithmetic or empirical sources.

Canonical source receipt semantics is equality of (source,n,L,word) *after* validation. Witness horizons J can differ, hence byte identity is not required for semantic equality. Prototype header encloses a custom domain-separated count/index-bound Merkle commitment to metadata and all raw rows; parent hash, contiguous n, fixed source and L validate chronology. Fixed synthetic nBits 0x207fffff deliberately makes local proofs of work trivial. A count/index-bound Merkle opening validates commitment only, conditionally on cryptographic binding (not absolute hash injectivity). Acceptance of the source proposition requires the arithmetic verifier as well. The chain starts from a declared zero parent and fixed start/width, not an authenticated world state.

**Countermodel**: change a single word, omit an interior chronological tick, or alter the integer deck. Recompute the root and local nonce. Each chain has valid header work; every corresponding source chain is rejected. Thus even perfectly valid PoW cannot certify a false arithmetic statement. Valid work is a provenance ordering mechanism, not a source truth oracle.

## CT-02 — Disclosure outside the observer, not outside the full carrier

Fix L, M=16^L, N, and choose n uniformly on {0,...,N-1}. Let W=W_L(n), R=R_N(n) be the actually realized finite report of the observer (including all visible ledger state and any allowed address information). It may represent the SUCC/FUCC report in CUCC, but the following theorem applies to any declared report map. A causal forecast additionally restricts R to available pre-disclosure information. All probabilities here are under this finite address measure; pi itself is not stochastic.

If R has at most K realized values, the exact best deterministic (and randomized) guessing probability is

    g_N = sum_r max_w P_N(W=w,R=r)
        <= min(1, K max_w P_N(W=w)).

A randomized decoder cannot improve the maximum on a given fiber. If pi is normal in base 16, for each fixed L and uniform K bound,

    limsup_N g_N <= min(1,K/M),
    liminf_N H_N(W|R) >= max(0,log2(M)-log2(K)).

Proof: normality gives P_N(W=w)->1/M for each of the finite M cells. H(W|R)=H(W)-I(W;R), I(W;R)<=H(R)<=log2 K. Hence K<M forces recurring ambiguity, regardless of the report algorithm. A same-report pair with distinct verified words is a finite certificate that no map R->W decodes that fiber. The receipt reveals a distinction from **outside the report's sigma algebra**, not an additional random bit from outside the deterministic source. For variable K_N the exact finite inequality remains; no nontrivial asymptotic bound if K_N is too large. Full source plus n computes W exactly, so H(W|source,n)=0. A source ledger containing W itself resolves that word, and a ledger of unrestricted receipts need not have a bounded aperture.

The normality implication does NOT reverse: a nonnormal measure may still exceed the report's capacity. Normality for this deterministic pi has not been shown. A computable normal number exists (e.g. concatenate the base-16 representations of the positive integers, by the classical Champernowne construction); no implication to algorithmic randomness or input from outside the complete carrier. An independent challenge S can select a new permitted source query, but deterministic transcript T=F(source,n,S) obeys H(T|source,n,S)=0. The challenge is external to the observer's previous view, not a cause introducing entropy into pi. If R'=(R,T), the reduction of unresolved history is exactly H(W|R)-H(W|R,T)=I(W;T|R). This is the operational value of verified dialogue. Conditional independence of shared receipts is not assumed.

### CT-03 — The two debts: exact entropic and signed quadratic formulations

For each finite empirical law P, the reference U is uniform on M cells. All logs base 2, 0 log 0=0. CT-02 yields the exact allocation

    log2 M = H(W|R) + I(W;R) + D_KL(P_W || U).
    E_R D_KL(P_{W|R} || U) = D_KL(P_W || U) + I(W;R).

Proof: expand D(P||U)=log2 M-H(P) and use the entropy chain rule. D>=0 by Gibbs' inequality, zero iff P=U. The second identity is also the relative-entropy chain rule under reference P_R times U. This distinguishes *unresolved observer history*, *recovered observer information*, and *marginal uniform-reference defect*. No physical thermodynamic claim is made.

Define signed vector d_w=P_W(w)-1/M and v_{r,w}=P_{W|r}(w)-P_W(w). E_R v_r=0. Then

    E_R ||P_{W|R}-U||_2^2
      = ||P_W-U||_2^2 + E_R ||v_R||_2^2.

The cross term vanishes exactly by the zero mean. This is an actual transported common word basis: no invented phase. A proof-of-work nonce, source label or report bit is no substitute for the signed defect. The quadratic quantities, implemented by `debt`, are nonnegative exact rationals. The complete raw joint counts suffice for both mathematical decompositions; these two forms are related but not interchangeable scalars.

If pi is normal, marginal uniform-reference defect tends to zero for every fixed L in both forms; report variation and unresolved history may persist. Conversely, if pi is not base-16 normal, some fixed L has a subsequence where a word frequency differs from uniform by >=epsilon>0. Then the marginal square debt is >=epsilon^2 and, by Pinsker (or compactness and strict Gibbs), KL debt is bounded below by a positive constant. No claim that it must be nonzero on *every* future prefix. This is persistent **model-reference** debt relative to prescribed Haar. It does NOT establish unknown external arithmetic input, and is not additional Shannon uncertainty: a locked zero word has maximum marginal defect and no unresolved entropy. Normality does not mean zero deficit for every subobserver's conditional law.

Controls: a uniform independent word/report law has both square debts zero; a uniform fully revealed word law has zero marginal and positive report variation; a locked word independent of reports has positive marginal and zero report variation; a nonuniform correlated 2-cell law has both positive. These distinguish the rivals exactly; neither finite nonuniformity nor finite small KL proves a limiting statement.

## CT-04 — Exact coincidence energy is an equivalent normality target

For ordered pairs of chronological addresses with replacement,

    E_{N,L} = N^{-2} sum_{i,j<N} 1[W_L(i)=W_L(j)] - 16^{-L}
            = sum_w (P_N(w)-16^{-L})^2.

Expansion using sum P=1 proves the identity. It is nonnegative. For fixed L it tends to zero iff every frequency tends to uniform. Therefore pi is base-16 normal iff E_{N,L}->0 for every fixed L. Exact verified source records recover counts and all-pair energy without quadratic work. This is an equivalent proof target, not a proof. For increasing checkpoints N_j with N_{j+1}/N_j->1, the prefix empirical law differs by TV <=(N-N_j)/N for N_j<=N<N_{j+1}; hence convergence on the checkpoints for every fixed L implies full convergence. The hypothesis is an *infinite* assertion; even an arbitrarily long finite blockchain cannot discharge it. Prefer a source-specific uniform estimate over fitting finite frequency charts.

**Native signed bridge to the global Bernoulli energy.** On the finite word group Z/MZ let hat P(h)=sum_w P(w) exp(-2 pi i hw/M). Parseval gives E_{N,L}=M^{-1} sum_{h=1}^{M-1}|hat P(h)|^2, retaining the full signed complex character vector before taking the norm. On the actual completed circle let mu_N=N^{-1}sum_{n<N} delta_{{X_n}} and J_N=int B_2(x-y)d mu_N(x)d mu_N(y). Its absolutely summable Fourier series gives J_N=sum_{h!=0}|hat mu_N(h)|^2/(2 pi^2 h^2). For any real piecewise linear continuous circle test f, Cauchy–Schwarz on this Fourier basis gives
     
    |int f d(mu_N-Haar)| <= sqrt(J_N/2) ||f'||_{L^2(Haar)}.

(The test has absolutely summable Fourier coefficients, or use uniform smoothing.) For each digit interval I_w=[w/M,(w+1)/M), sandwich its indicator with continuous piecewise linear majorant/minorant, having boundary ramps of width delta<=min(1/M,1-1/M)/2. The integrals differ from |I_w| by delta and derivative squared norms equal 2/delta. Values at the half-open endpoints are correctly bracketed even in the presence of atoms. Thus

    |P_N(w)-1/M| <= delta + sqrt(J_N/delta),
    E_{N,L} <= M (delta+sqrt(J_N/delta))^2.

For fixed L, J_N->0 forces the marginal debt to vanish (choose delta tending to zero, e.g. J_N^{1/3} when small); conversely base-16 normality gives mu_N weakly Haar by approximation on digit partitions, then J_N->0 by the absolutely summable Fourier series. This is an explicit quantitative source-domain bridge, not a conversion of an arbitrary spectral law rho to mu_N. A proof of the global Bernoulli energy limit is still missing; a small/zero folded *local lag* term cannot simply be substituted for J_N. The exact signed transverse theorem must separately control the retained coherent and uncovered contributions on its actual chart coverage.

## CT-05 — An auditor for the actual cofinal transverse energy

For B_2(x)= {x}^2-{x}+1/6 and m>=1, set
K_m(x)=B_2(x)-m^{-2}B_2(mx). Its Fourier series retains exactly modes h!=0 with m not dividing h, each coefficient 1/(2 pi^2 h^2), nonnegative. Consequently its absolute maximum is bounded by (1-m^{-2})/6, and the signed pair sum of any row phases Z_i is nonnegative. On cells cut by multiples of 1/m its slope is (2 floor(m{x})+1-m)/m, so the global circle Lipschitz constant is 1-1/m including the continuous boundaries. Here the signed pair term is not rounded to a modulus.

For each completed chronological lag row Z_i=X_{t+jM}-X_{t+iM}, use certified phase intervals for the original two endpoints. To evaluate K_m(Z_i-Z_j), propagate the four raw endpoint errors: center evaluation +/- (1-1/m) times their sum, intersect with the absolute cap. All arithmetic is exact. Averaging the intervals for all ordered pairs, then intersecting with nonnegative energies, encloses the true chart term.

Fix the full VC chart schedule (cohorts and lag pairs with their marked fold order m and all allowed row indices; preserve the uncovered fraction and actual birth). Choose cohort and lag pair uniformly, then two rows independently and uniformly with replacement. The expected signed pair kernel is exactly VC's chart average transverse energy (the BE Green difference), not the mean of its unsigned residuals and not an independent-orbit approximation. This is a finite expectation under a declared auditor sampling law, conditional on the immutable source chart. A small exact-source four-lag chart at orders 3,5,15 is implemented, not the enormous cofinal VC schedule.

If an *independent* auditor samples R such pairs IID after a fixed chart commitment, each exact kernel lies in [-1/6,1/6]. Hoeffding gives

    P(|mean_sample - chart_average| >= epsilon) <= 2 exp(-18 R epsilon^2).

Both exact and interval sample values are allowed: enclose the unknown mean_sample by averaging outward bounds, then expand by epsilon and intersect with the global chart bounds. The randomness is for the index audit, not a random digit hypothesis. A PoW hash is not presumed an unbiased public randomness beacon. Commit the full schedule and declared stopping/error allocation beforehand; do not discard failed samples. If at an infinite predeclared sequence of checkpoints the error probabilities are summable, Borel–Cantelli gives eventual correctness almost surely over auditor randomness. If shrinking upper bounds at all sufficiently large checkpoints were available, they would give a corresponding probabilistic certificate along that schedule. This does not establish those bounds, or a deterministic normality theorem, nor replace VC's required coverage and source-specific cancellation proof. Exhaustive exact pair evaluation needs no random sampling. Real multi-observer commitments, audit randomness and adversarial consensus are not implemented.

## CT-06 — Scalar signed spectral tomography of the authentic Gamma response

**Theorem.** Fix positive k,g and a prepared normalized state psi in a Hilbert space with self-adjoint generator D. The normalization is A=D/log 16 (so the integer strobe is e^{iD}). Let rho be the spectral probability measure of A in psi: rho(B)=<psi,E_A(B)psi>. The state and generator normalization, k,g and all source conventions must be held fixed. For the exact RG multiplier below, the complete complex scalar response at any unbounded set of chronological indices n uniquely determines rho on R, including its positive/negative frequency distinctions. No finite moments of rho, compact support, pure point spectrum, or observability of the whole operator are assumed.

**Native multiplier.** Write a=8n+1, z=1/a, c=8j+u+v, j=0,...,g-1. On rectangles u in [0,d], v in [0,8k], take weights w*16^{g-1-j} for (d,w)=(3,2),(4,1),(5,1). Push the normalized rectangle law to c, obtaining nu, with normalizing mass 120k sum_j 16^{g-1-j}; support in [0,C], C=8(g-1)+5+8k. Moments m_r=E_nu c^r are finite, m_0=1, all m_r>0; in particular m_1=4k+59/30+8 sum(j16^{g-1-j})/sum(16^{g-1-j}). This is RG's exact rectangle law, not a fitted Gamma distribution.

The original Laplace pole differences integrate to the density proportional to x^2 exp(-a x) E_nu exp(-c x). For real z=1/a the calibrated response M_n(omega)=E[(a x)^{i omega}] is

    G(omega) = Gamma(3+i omega)/2,
    L(z) = E_nu (1+c z)^(-3),
    M_n(omega) = G(omega) E_nu (1+c z)^(-3-i omega) / L(z).

Derive by integrating x^{2+i omega}exp(-(a+c)x) and x^2 exp(-(a+c)x) and canceling the shared a and normalization, using Gamma(3)=2. This is the complex Mellin multiplier used by RG, with the sign convention e^{itD}; reverse sign convention conjugates it and must be recorded. It is bounded by one on real positive z because it is a characteristic function of log(a x).

The scalar observer response is

    R_n = <psi,M_n(A) psi> = integral M_n(omega) d rho(omega).

One can also construct M_n(A) as the strong probability average of the unitary group (spectral calculus); no operator-norm Bochner measurability or physical realization assumed.

**Analytic lift.** Define F(z)=L(z)R(z) by the integral of the numerator. Gamma's Euler product, using Gamma recursion and the classical product for sinh, gives

    |G(omega)|^2 = product_{j=3}^infty (1+omega^2/j^2)^(-1).

For |omega|>=3, each factor up to floor(|omega|) is <=1/2, hence |G|<=2^{-(floor(|omega|)-2)/2}. The weighted finite complex measure d eta=G d rho thus has an exponential moment for every alpha<log(2)/2. Gamma has no zeros. On |z|<1/(8C) the principal Log(1+c z) is analytic and |Log|<=-log(1-1/8)=log(8/7)<log(2)/2. The integrand is bounded absolutely by (8/7)^3 |G(omega)| exp(log(8/7)|omega|). This bound is uniformly integrable against *every* spectral probability rho including unbounded spectra. Dominated contour integration (Morera) or Cauchy estimates gives holomorphic F on the disk. L is known, L(0)=1, positive on positive real z; no division near other zeros needed.

**Uniqueness and recovery.** Two exact scalar sequences agreeing along any unbounded n_j yield analytic F's agreeing at z_j=1/(8n_j+1) accumulating at the interior point 0. By the identity theorem all Taylor coefficients b_r agree. Differentiation inside the integral is justified by the holomorphic domination on smaller circles. With (y)_r the rising factorial,

    b_r = (-1)^r m_r/r! integral (3+i omega)_r G(omega) d rho(omega).

Every m_r is nonzero by native positive rectangle geometry. Put q_r=int (i omega)^r d eta. Since (3+x)_r is monic of degree r, recover recursively:

    q_r = (-1)^r r! b_r/m_r
          - sum_{ell<r} [x^ell](3+x)_r q_ell.

If two measures have the same q_r, the Fourier-Laplace transform of their weighted difference is holomorphic on a nonempty strip about the real Fourier axis, and its Taylor series at zero vanishes. By the identity theorem the transform vanishes on the whole real axis. Fourier uniqueness for finite complex measures (equivalently Gaussian convolution followed by an approximate identity) gives equality of eta. On each bounded band G is continuous and nonvanishing, so divide by G to recover equality of rho there. Exhaust R by bounded bands. This proves the theorem. There is no symmetry identification of omega with -omega, no fold-away of the winding, and no arbitrary reconstruction functions granted as observations: the sequence is entirely the fixed source multiplier family at chronological n.

**Operational meaning.** Every autocorrelation <psi,e^{itD}psi>=int exp(it log(16) omega)d rho is then determined for all real t. The cyclic representation of A generated by psi is equivalent to multiplication by omega on L^2(rho) with marked cyclic vector 1 (spectral theorem). Equality of one fixed state's measure does not identify off-cyclic subspaces or even a generator on an entire externally fixed space. A positive normalized mixed-state spectral law satisfies the same measure proof. Full complex amplitude matters; replacing it by a modulus or only its real part loses the sign (M_n(-omega)=conj M_n(omega)). This is a mathematical identifiability result from an exact infinite sequence, not a practical inversion from noisy finite records, nor a physical measurement or clock calibration.

## CT-07 — Exact finite spectral-jet algebra and CT-08 — hostile limits

If rho has exactly s distinct atoms omega_j with p_j>0, let x_j=i omega_j, w_j=G(omega_j)p_j (nonzero). Then q_r=sum_j w_j x_j^r. H=(q_{i+j})_{0<=i,j<s}=V diag(w_j) V^T, det(H)=(det V)^2 product w_j !=0 by the Vandermonde formula. Positivity of w_j is NOT required. Solve H c=-(q_s,...,q_{2s-1})^T; the monic polynomial X^s+sum c_i X^i vanishes at all nodes (multiply by inverse Vandermonde and nonzero weights). Its roots recover x_j and a second Vandermonde solve recovers w_j, then p_j=w_j/G(omega_j). Extra moments test consistency; enforce real omega and positive normalized p for an actual spectral law. Thus 2s *exact Taylor jets at the analytic accumulation point* suffice under this finite-atomic hypothesis. Not 2s finite chronological samples. The exact synthetic Gaussian-rational weighted algebra is verified for 2,3,4 support sizes; these controls are not approximations to actual Gamma weights, and do not assert the actual unfolded translation has atoms.

**Finite indistinguishability, even with the strobe.** For m selected indices, include mass and the real and imaginary parts of m response constraints. On 2m+2 distinct frequencies in a common alias class omega_j=alpha+2 pi j/log 16, this is a real matrix with at most 2m+1 rows and a nonzero null vector h. The mass row forces both signs. Split h into positive and negative parts and normalize by their equal total mass to get disjoint probability measures with identical finite scalar responses and identical integer strobes. This is an exact existence proof, independent of the numerical example. To adapt it to the actual continuous unfolded translation representation, take 2m+2 disjoint translated small intervals spaced by 2 pi/log 16, with each normalized density the translate of the same compactly supported probability density. Their strobe pushforwards coincide; build matrix columns by integrating the fixed multiplier on each translated interval. The same real null-space argument gives two disjoint absolutely continuous spectral laws, each realized by a normalized L^2 square-root density in one translation spectral channel (assuming that channel has Lebesgue spectral type as in the unfolded regular representation). Adding finitely many extra jets just adds finitely many real rows. Thus no universal finite response certificate can reconstruct all spectra. The numeric alias diagnostic uses abstract atomic nodes, two indices 17,103, with a third held probe at 503; numerical equality is not the theorem.

**Noise instability even with all n.** For every real positive z, |M_n(omega)|<=|G(omega)|, since the numerator relative to L is an expectation of a unit modulus under the tilted rate law. On pairs of disjoint interval supports translated toward arbitrarily high |omega| by integer alias shifts, this makes the sup over *all* n of the scalar-response difference tend to zero. Both laws can have identical strobe pushforward and remain mutually singular (TV distance 1, using sup_B). Thus no uniform global TV recovery bound from uniformly noisy sequences on unbounded spectral support. On a fixed compact spectral band, positive probabilities form a weakly compact space and each M_n is continuous; the continuous injective map into a countable product is a homeomorphism onto its image. For each weak-metric tolerance finitely many coordinates with some positive error tolerance distinguish all pairs separated by that tolerance (compactness of the separated pair set). This gives qualitative weak stability, not a rate or a TV bound. Quantitative band-limited stability and admissible experimental response uncertainty remain open.

## CT-09 — Joining the two constructions instead of asserting a common dynamics

A proposed ledger response record must declare fixed preparation identity, the full complex response (with rigorous numerical uncertainty or exact symbolic certificate), the native k,g,n and source normalization/sign, order and provenance, and all retained state-history information. Unverified exact responses are not admissible evidence simply because a hash is correct. For any finite prefix the admissible spectral equivalence class remains; CT-08 gives explicit rival measurements with the same finite records and strobe. New validated observations shrink this class, and CT-06 establishes injectivity of the infinite exact scalar response on the prepared-state measure. This is the spectral analogue of splitting a report fiber. Do not confuse the Gamma spectral law rho with the empirical BBP word distribution P. Proof of an identifying map for one does not establish a law for the other.

The current dynamical obstruction is not one of compatible notation; it is the absence of a *source-derived joining*: identify a common state preparation / observer report map from the full retained CUCC source and prove a bound that transfers a native spectral-history estimate to the global J_N, the signed VC transverse chart mean (with a justified VC-to-global implication), or E_{N,L} for every fixed L with complete chronology. In particular:

1. State how the full signed residual history and canonical reciprocal action prepare psi, not merely choose a fitted state.
2. Prove a transport identity or inequality between its measured spectral law and the actual completed source lag/word distribution (including all cross-cohort, winding, uncovered and boundary terms). Avoid using normality as an input.
3. Construct a source-specific coercive bound along the cofinal chart schedule that forces the marginal square debt to vanish, with external peer audits supplying valid finite receipts, not a random replacement source.
4. Falsify via a nonnormal but perfectly source-verifiable computable carrier, a normal computable carrier with bounded/huge report, a strobe-identical spectral alias pair, compact/high-frequency regimes, malicious re-mined word/omission/deck, and independent audit sampling versus adversarial selection. A purported transport theorem must rule out its true rivals, not merely show these fixtures often differ.

If the signed VC defect is not controlled by the spectral observable of CT-06, the exact tomography still stands, but the joining conjecture fails for that map. Other physical questions (physical clock normalization, stress tensor, Einstein–Hilbert recovery) remain separate truth debt. No external "unknown unknown" is assumed absent: all unreconstructed source tails, spectral equivalence classes, and unproved couplings are recorded as such. One exact scalar sequence is only complete for a specified fixed state's spectral law, not all of CUCC.

See [CLAIMS.md](CLAIMS.md), [VALIDATION.md](VALIDATION.md), [receipt.json](receipt.json), [agreement.py](agreement.py), [tomography.py](tomography.py) and [probe.py](probe.py).
