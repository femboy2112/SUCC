# PRINCIPIA CURVATURAE SPECTRALIS — binary logarithmic curvature, hidden CUCC cumulants and completed-source passivity

**Research continuation, 2026-12-13.** Author cues: compensated prime ladder as possible energy sinks/ruts; whether the ability to physically compute arithmetic forces RH; SCOREBOARD: V_n = -partial_theta^2 log[sin(2^n theta)/(2^n sin theta)] at theta=0, the exact arithmetic rail as the logarithmic curvature of an analytic binary doubling cascade. Steelman: derive the actual source-marked binary curvature, identify its relation to the prior arithmetic Green geometry and the entire family of reflected couplings, and formulate the precise passive response theorem that would entail RH. Do not infer that a signed cross-correlation is negative physical energy or that computability supplies the needed global response. Parent f947cdbc0e965ed33fbe82ed227c0b2c1dd2485f on active draft PR #915; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read; additive files only.

## Passport

Direct branch donors: TRIGONOMETRIC_CUCC.md TG-01–06 (conductor sine frame, hyperbolic prime filter and its inverse, exact ladder boundary, full archimedean terms); REFLECTED_CUCC.md RF-04/08 (signed conservation and cyclic inverse); COUPLING_BAND.md VB-01–07 and COUPLING_CONTRAST.md VC-01/02 (completed Weil source and genuine band criteria); CAUSAL_MASS_SHELL.md CM-01–06 and ARITHMETIC_HORIZONS.md AH-01–07 (separate physical claims from a declared Hilbert/Gram model).
Read-only donors: [CONVOLUTIONIS #879](https://github.com/femboy2112/SUCC/blob/c4c3efe097f2517ab7e2dd1dd51975fd1c7eedfe/research/2026-12-11/principia_convolutionis/README.md), CN-01–04, blob 2eb9280230b61c548ee91b412a803f4336b6ffd9: actual signed clock covariance V_++V_-=V_n for arbitrary joint uniform marginals, inverse rail and trivial cycle journal, exact ternary odometer. [ACTIVATIONIS FOLIORUM #904](https://github.com/femboy2112/SUCC/blob/9fa969be2145c3eb1f7350403654d9f68ca9686e/research/2026-12-12/principia_activationis_foliorum/README.md), AF-01/02, blob 103f54d826b99c383afbbc7a74a5296b299d4359, zero-origin variance construction and actual arithmetic cylinder guards. [RECIPROCA #880](https://github.com/femboy2112/SUCC/blob/9944b5bb396dfef93661979e68b57800a9ef9b15/research/2026-12-11/principia_reciproca_collatz/README.md), RCX-05, blob 587948b165007beb6dadaba1c285736d028f7638, actual reciprocal graph/no-gap and variance-rail susceptibility. GANDALF GA-03/04 as pinned in RF. The native variance is for centered signed coordinates 2d-(N-1), not raw clock d. No original source or historical attribution rewritten.

Classical literature boundary: Alain Connes, Trace formula in noncommutative geometry and the zeros of the Riemann zeta function, Selecta Math. 5 (1999), 29–106, arXiv:math/9811068, https://arxiv.org/abs/math/9811068 , author abstract inspected: critical zeros as an absorption spectrum, hypothetical noncritical zeros as resonances. Our negative boundary reaction is a different mathematical object, not an identification with Connes's absorption spectrum. Jeffrey C. Lagarias, On a positivity property of the Riemann xi-function, Acta Arith. 89 (1999), 217–234, https://websites.umich.edu/~lagarias/doc/positivity.pdf (author preprint, first page visually checked), records the classical criterion Re(xi'/xi)>0 on Re s>1/2 iff RH and attributes related known criteria to Hinkkanen. We recover that criterion in passive-response coordinates and provide a source-only rational certificate and explicit binary analogy, not a priority claim for it or for classical Hadamard, Euler sine product, Caratheodory, Toeplitz, cumulant, or finite Green identities. Use standard zero counting/order-one factorization only as proof inputs; NO nontrivial zero positions supplied to evaluation. The prior external machine-verified proof status is preserved in VB, not independently replayed here. Independent SUCC RH proof: NO. Physical realization of the exact infinite response, actual quantum gravity, ER=EPR, universal Collatz termination and selected BBP normality not established.

## CS-01 — SCOREBOARD: the exact binary analytic curvature (PROVED LOCAL)

For integer n>=0 put N=2^n and let D_n=2d-(N-1), d uniform on the N actual clock labels 0,...,N-1. Equivalently D_n=sum_(j=0..n-1) 2^j epsilon_j for independent fair signs epsilon_j. This equivalence is the unique binary address expansion of the uniform ensemble, not an independence assumption for a selected infinite arithmetic orbit.

The exact characteristic function is
    Phi_n(theta)=E exp(i theta D_n)
                =prod_(j<n) cos(2^j theta)
                =sin(N theta)/(N sin theta),
with continuous values at removable points. The product telescopes by sin(2x)=2 sin(x) cos(x). The local real logarithm near theta=0 has Phi_n(0)=1. Differentiating,
    -partial_theta² log Phi_n(0)=sum_(j<n)4^j=(4^n-1)/3=V_n.
For n=0 this is zero. Raw uniform d has variance V_n/4; the normalization is load-bearing. The independent appended signed bit gives D_(n+1)=2D_n+epsilon, hence V_(n+1)=4V_n+1. This is the AF-01 native square increment and CN-03 integer rail. For n>=1, 3V_n+1=4^n, so the actual shortened Collatz trajectory T^(2n)(V_n)=1 and accelerated odd return C(V_n)=1. The n=0 reference is not a positive cycle state. None of this asserts coverage of every integer by these particular inverse sources.

The matched and reflected CN-02 two-clock experiments have D_n as their nonzero signed centered sum or difference coordinate. General uniform-marginal joint laws preserve V_++V_-=V_n in that donor's unnormalized raw-clock sum/difference convention. They need not have the same joint characteristic function. CS-03 makes that limitation exact.

## CS-02 — all-order cumulants, continuum and finite-cycle inverse trace (PROVED LOCAL)

For |theta|<pi/N (N>1), Euler's sine product and absolute convergence give
    log Phi_n(theta)=-sum_(r>=1) [zeta(2r)/(r pi^(2r))](N^(2r)-1) theta^(2r).
For N=1 the characteristic is identically one. With the standard cumulant convention log E exp(i theta D)=sum_r kappa_r(i theta)^r/r!, all odd cumulants vanish and
    kappa_(2r)=(-1)^(r+1) (2r)! zeta(2r) (N^(2r)-1)/(r pi^(2r)).
In particular kappa_2=V_n, kappa_4=-2(N^4-1)/15, kappa_6=16(N^6-1)/63, kappa_8=-16(N^8-1)/15. The zeta values in this local expansion lie at even positive integers, where the Euler product converges absolutely. Their appearance does not imply information about nontrivial zeta zeros. They are an exact all-order arithmetic curvature ledger, not a Gaussian law: Phi_n(theta/N)->sin(theta)/theta and kappa_4/kappa_2²->-6/5. The scaled signed clock tends to the uniform law on [-1,1], rather than a normal random variable. No asymptotic randomness claimed for a selected Collatz or BBP orbit.

For general finite independent fair sign weights a_j>0, log Phi=sum log cos(a_j theta), so the even cumulants are a fixed nonzero universal coefficient times sum a_j^(2r). The first m even cumulants for m marked weights therefore recover their multiset of squared magnitudes by Newton's identities. This does not recover chronology/order (the product commutes), orientation signs, or dependence between the signs. Reordering marked weights changes possible chronological probes while preserving all scalar cumulants. Unknown length or zero weights require a declared convention.

There is a second exact spectral realization. Put
    B_N(z)=sinh(N z)/(N sinh z)
          =exp((N-1)z) prod_(k=1..N-1)(1-exp(-2z) exp(2pi i k/N))/N .
The equality is finite geometric summation, with removable singularities filled in. On imaginary z=i theta it is Phi_n for N=2^n. Its nonremoved zeros are exactly z=i pi k/N, k integer not divisible by N; they are simple. Its logarithmic derivative is
    H_N(z)=N coth(N z)-coth z
          =sum_(k=1..N-1) coth(z-i pi k/N).
For Re z>0 every summand has strictly positive real part since Re coth(x+i y)=sinh(2x)/(cosh(2x)-cos(2y)); for N=1 the empty sum is zero. This is a genuine positive-real periodic response of the binary generating polynomial, not just positivity of its value at zero. The derivative at the removable origin is
    H_N'(0)=(N²-1)/3=sum_(k=1..N-1) csc²(pi k/N).
For the marked N-cycle shift U, Delta=2I-U-U^dagger has eigenvalues 4 sin²(pi k/N). Hence the EXACT Green trace bridge is
    V_n=4 Tr Delta^+=2 Tr (Delta/2)^+ .
This is GA-04's finite cycle susceptibility in the normalization of the actual signed binary coordinate; it is not the integer full-angle doubled-clock sine inverse on even N (that has an extra Nyquist null, RF-08). The identity uses the half-angle spectrum, or simply the original cycle Laplacian. Equivalently the arithmetic rail is a trace of a positive reciprocal Green operator whose characteristic curvature is emitted by the native binary register. It is a scalar trace equality, not identification of all cycle and clock observables.

## CS-03 — the coupling can hide beyond every prescribed cumulant order (PROVED LOCAL)

Fix n>=1. Use the actual positive sources x in [2^(2n),2^(2n+1)), and the unique first 2n shortened Collatz parity word of each source. The finite parity-cylinder theorem gives a bijection with all 2n-bit words; every bit pattern is realized by exactly one positive source in this shell. Split the marked word into its two consecutive n-bit blocks, decode each as centered signed register D_S=sum 2^j epsilon_j and D_F=sum 2^j eta_j (choose epsilon=2b-1, with the same orientation for both). Divide the uniform word law into two ensembles by P=prod_j epsilon_j eta_j=+1 or -1. Since the total number of bits is even, this is exactly the parity of the total odd-event count. They are disjoint actual source families of size 2^(2n-1) each.

Every proper subset of the 2n sign coordinates is uniform in either ensemble (the last unobserved bit supplies the required parity). Each marginal register is exactly uniform on its N signed positions. The full joint characteristic functions are
    Phi_±(u,v)=Phi_n(u) Phi_n(v)
          ± i^(2n) prod_(j<n) sin(2^j u) prod_(j<n) sin(2^j v).
Proof: expectation under a parity condition equals unconditioned E[(1±P) exp(i(u D_S+v D_F))], and each individual sign average is cos or i sin. The difference has first nonzero Taylor term of total degree 2n, proportional to u^n v^n. Thus all joint polynomial moments and cumulants of total degree <2n agree exactly, while
    E_+[D_S^n D_F^n]-E_-[D_S^n D_F^n]
       =2(n!)² 2^(n(n-1)).
For n>=2 they have identical marginal variance rails AND identical covariance matrices, yet they are perfectly distinguished by the full parity contrast. Each has joint Shannon entropy (2n-1) log2 and mutual information log2 (two uniform n-bit marginals); neither scalar entropy nor quadratic CUCC detects WHICH coupling was chosen. For any fixed tested moment order, choose 2n greater than it. This is a constructive hostile control on genuine positive-integer source sets, not a claim that the forward dynamics of the two entire ensembles are indistinguishable. The selected histories are finite, the clocks and original parity decoding retained; no IID hypothesis on a single infinite trajectory. It gives a literal high-order sine–sine version of the author's "information is in the band", and an explicit limit of the variance scoreboard.

## CS-04 — the compensated negative bump is a boundary reaction of a positive load (PROVED LOCAL)

Take any real q>1, r=q^-1/2, unit integer translation S on ell²(Z). The TG-04 operator
    F=(q+1)I-sqrt(q)(S+S^*)
     =(I-sqrt(q)S)^*(I-sqrt(q)S)
has spectrum bounded below by (sqrt(q)-1)²>0, by the reverse triangle inequality. Consider the half-line ladder x_k=r^k for k>=1 and zero for k<=0. Its exact image has coefficients -1 at k=0, sqrt(q) at k=1, and zero elsewhere. For prime q, translating the tent shape with the weight log q reproduces precisely TG-06's negative and positive boundary bumps. This is not a spectral zero or negative stored energy: the quadratic load is <x,Fx>=1.

In fact this ladder is the unique minimum-energy extension with x_k=0 for k<=0 and x_1=r. For any ell² candidate in that class,
    <x,Fx>=q|x_1|²+sum_(k>=1)|sqrt(q)x_(k+1)-x_k|²>=1.
The exact geometric ladder attains equality; its negative k=0 entry is the reaction at a clamped boundary. The two boundary values can have opposite signs while the whole operator is positive. This construction applies even to composite q: it therefore does not authenticate a prime by itself. Authentic prime membership and its half-density come separately from TG-06.

If only L>=1 rungs can be supported and x_(L+1)=0, write x_k=q^(-k/2)z_k with z_1=1,z_(L+1)=0. The energy is
    1+sum_(k=1..L) q^-k |z_(k+1)-z_k|².
Cauchy-Schwarz gives the exact minimum 1+1/sum_(k=1..L)q^k, attained by differences -q^k/sum q^j. The limiting correction cost is geometric and the finite variational gap is precisely the same quadratic energy on the clamped perturbation. This is an operational finite recovery budget, not evidence of a physical sink at an actual zeta zero. A signed negative coupling can coexist with a strictly positive total quadratic energy, even in this authentic ladder coefficient calculation.

## CS-05 — what a source-faithful passive response would actually prove (CLASSICAL criterion; PROVED LOCAL reformulation)

Let xi(s)=(1/2)s(s-1)pi^(-s/2)Gamma(s/2)zeta(s), Xi(z)=xi(1/2+z), M(z)=Xi'(z)/Xi(z). Define a mathematical passive scalar response to mean holomorphic on Re z>0 and nonnegative real part there, with the exact specified transfer function. Do not substitute a finite simulator that can calculate its Taylor coefficients. The classical Lagarias/Hinkkanen criterion gives
    RH iff M is positive-real on the right half-plane.
For clarity, if RH holds, the even order-one Hadamard product and standard zero count give
    M(z)=sum_(gamma>0) 2 m_gamma z/(z²+gamma²)
         =sum_(gamma>0) m_gamma[1/(z-i gamma)+1/(z+i gamma)].
The possible centered zero is absent for zeta (eta-series argument at real s=1/2). Paired sums converge normally on compact subsets away from poles, because sum m_gamma/gamma²<infinity. Each inverse first-order term has positive real part when Re z>0. Conversely any off-critical zero gives a nonremovable positive-integer-residue pole of the logarithmic derivative in the right half-plane by reflection. Such a pole is incompatible with holomorphic passivity. Even requiring nonnegative real part at every regular point there forbids a pole, since approaching a simple pole with positive residue from the left gives negative real part. No zero location supplied to construct M.

There is a precise conservative response model conditional on RH: use independent real oscillators q_gamma obeying q_gamma''+gamma² q_gamma=sqrt(2 m_gamma) u, initially zero, output y=sum sqrt(2 m_gamma) q_gamma'. Each finite bank satisfies d/dt [sum (|q_gamma'|²+gamma²|q_gamma|²)/2]=u y and has the finite truncated transfer above. For smooth real drives supported away from the initial time, integration by parts twice gives q_gamma=O(sqrt(m_gamma)/gamma²), q_gamma'=O(sqrt(m_gamma)/gamma²) uniformly on any fixed compact clock interval (constants depend on the drive and time interval). Consequently the output and energy sums converge uniformly on that interval by sum m_gamma/gamma²<infinity, and integrating the finite work identity gives the infinite model's nonnegative supplied work. This is a classical normalized Hilbert oscillator realization of the specified function, conditional on the spectral criterion. Frequencies are not given as numerical construction input to our tests. It is not a constructed physical device with finite resources or a proof that physical matter realizes the completed arithmetic source. The binary H_N of CS-02 has a related positive-real form with explicitly known imaginary-axis roots and periodic poles; the two transfer functions are not identified.

Counterexample to "we can physically do the math => RH": the even polynomial P(z)=[(z-1/4)^2+1][(z+1/4)^2+1] is exactly computable by elementary rational operations and has the same even/conjugate reflection symmetry, yet its logarithmic derivative has right-half-plane poles. For Re z>1/4 its four elementary inverse-pole terms all have positive real part, so it also passes every strong-damping positivity test there. At z=249/1000+i the exact rational real part is negative (receipt). Its finite symbolic evaluation is straightforward and does not require a negative physical energy supply. This is a deliberately non-Euler polynomial model, NOT a matched actual zeta or Davenport-Heilbronn L-function. It refutes the logical implication from computability plus symmetry and local positivity; it does not refute RH. Connes's absorption spectrum is a distinct global trace interpretation, and the boundary reaction of CS-04 is a distinct real-space mechanism. The missing premise is a passive realization of the COMPLETE source response, not physical computability of its finite approximants.

## CS-06 — a zero-independent countable Cayley coefficient scoreboard (PROVED LOCAL from classical criterion)

Choose a>1/2 (for computation use a=15/2, s0=a+1/2=8). Map the disk into the right half-plane by z=a(1+u)/(1-u), and expand the known analytic germ
    f_a(u)=M(a(1+u)/(1-u))=sum_(j>=0) b_j u^j .
Coefficients are real by conjugation. At the chosen a the source series is absolutely convergent and b_0>0 (certified below; also classical positivity in Re s>1).

The following conditions are equivalent for this actual completed function:
    RH;
    f_a is holomorphic on |u|<1 and Re f_a>=0;
    |b_j|<=2 b_0 for EVERY j>=1;
    all nested Hermitian Toeplitz matrices T_d, diagonal b_0 and entry b_|i-j|/2 off diagonal, are PSD.
For necessity, a positive real part on the disk is a nonnegative harmonic function. Its circle Fourier coefficients at radius r<1 are b_0 at zero and b_j r^j/2 at j>=1. Integrating against the squared modulus of any finite Fourier polynomial proves T_d(r)>=0; let r increase to1 to get T_d. Its two-index minors give the coefficient bound. For sufficiency the bound implies radius of convergence at least1, so the analytic germ extends holomorphically throughout the disk. By the identity theorem for meromorphic functions it equals the actual composed logarithmic derivative and cannot have any interior poles. The half-plane map and reflection then exclude off-critical zeros; no independent sign argument is assumed. More generally limsup |b_j|^(1/j)<=1 suffices, and is necessary under RH. This argument is specific to the pole obstruction of the completed function; arbitrary bounded coefficient sequences need not define a positive-real function. The all-depth two-index checks suffice here, not arbitrary finite Toeplitz positivity. No scholarly novelty claimed for this Cayley/Caratheodory form of the classical criterion.

There is a direct discrete curvature relation. Let L(u)=log[Xi(a(1+u)/(1-u))/Xi(a)]=sum_(n>=1) l_n u^n locally at zero. Then f_a=(1-u)^2 L'(u)/(2a), so
    2a b_0=l_1,
    2a b_n=(n+1)l_(n+1)-2n l_n+(n-1)l_(n-1), n>=1.
This is the exact second-difference relation of the logarithmic analytic germ. It is not the same coefficients as standard Li at s0=1 unless the corresponding coordinate is chosen and transported.

## CS-07 — actual prime/Gamma/pole coefficient evaluator (PROVED finite interval results)

At s0=8 write M(a+x)=sum_(k>=0)c_k x^k. The completed source, with original conductor-one real Gamma and pole terms, is
    M(z)=1/s+1/(s-1)-(log pi)/2+psi(s/2)/2
         -sum_(n>=2) Lambda(n) n^-s, s=z+1/2.
This is evaluated ONLY near s0>1, so no unjustified Euler product across the critical line. The coefficient formulas are
    c_0=1/8+1/7+(H_3-gamma-log pi)/2-sum Lambda(n)n^-8;
    c_k=(-1)^k(8^(-k-1)+7^(-k-1))
       +(-1)^(k+1) 2^(-k-1) sum_(j>=4) j^(-k-1)
       +(-1)^(k+1)/k! sum Lambda(n)n^-8(log n)^k, k>=1.
The disk transport gives b_0=c_0 and
    b_n=sum_(k=1..n) binom(n-1,k-1) (2a)^k c_k .
This follows by expanding [2a u/(1-u)]^k. For a general integer n coefficient, the prime contribution to b_n can also be written sum_(m>=2) Lambda(m)m^-s0 [x/n L_(n-1)^(1)(x)], x=2a log m, with the standard generalized Laguerre polynomial, by its finite binomial expansion. This is a concrete all-order signed prime statistic, not a bound on it.

The executed standalone passivity_probe.py computes k<=6 with actual prime-power cutoff4096, sieve, Lambda(n)=log p on p^j and zero elsewhere, outward rational arithmetic grid10^-36, exact rational exp/log series bounds for the elementary constants, digamma derivatives by an Euler-Maclaurin enclosure of the Hurwitz tail at M=64. Gamma constant uses the next alternating remainder at N=64. The prime derivative tail is bounded by the positive integral of (log x)^(k+1) x^-8 from cutoff to infinity, monotone there. Explicitly it equals N^-7 sum_(j=0..k+1) (k+1)!/(k+1-j)! (log N)^(k+1-j)/7^(j+1). No zero ordinates supplied. The source evaluator includes both rational pole terms and the full Gamma/log pi contribution. It is not a finite approximant asserted to have the sign of every global Weil test.

All six nonconstant coefficients satisfied strict |b_j|<2 b_0 by outward interval comparison; all six nested Toeplitz matrices of dimensions2..7 had strictly positive certified LDL pivots. Raw rational endpoints in passivity_receipt.json. For example b_0 about .32066086584 and b_1 about .55508149181 (display only). The smallest last-pivot lower bound at dimension7 is positive, about 3.2138e-6. Two explicit source mutations—add fake atom6 of weight log6 and apply additional n^-1/2 (wrong half-density)—produce certified different b_0 intervals; this is source discrimination, NOT a claim those finite mutated Toeplitz matrices are indefinite. VB-07 retains actual full-band counterfeit failure tests. The off-line polynomial control of CS-05 has the first two-index coefficient violation at j=10 for the same Cayley center, exact rational replay; 248 strong-damping grid values positive and 32 even-clock indefinite correlation controls. This is not a true non-Euler L-function with matched conductor; that comparison remains unperformed. No cross-L-function theorem or external RH handoff.

## CS-08 — execution, claim ledger and next discriminator

Actual connector JS variance_cascade_probe.mjs: 13 exact variance arrays (n=0..12), 104 moment-to-cumulant checks, 12 literal inverse rail trajectories, 5460 actual positive integer parity-word replays (n=1..6), 203 equal low-order mixed moment checks and6 first distinguishing mixed moment tests, 8191 finite Green-column identities, 144 exact finite boundary minimizers and864 exact variational-gap checks. Actual independent local Python variance_cascade_independent.py: formal cosine-product versus sinc-log series coefficients (13 polynomial cases,169 series coefficients),24 original cyclic matrix Gauss-Jordan inverse trace cases,251 joint parity moment comparisons using independent sign enumeration. Executed blob 4d0b1e4bd3183d42c63fd5f502fce31b5bb77d34 matched committed readback. The two implementations are authored by the same model, not independent human review.

Actual local Python passivity_probe.py executed source coefficient intervals, Toeplitz and hostile controls described in CS-07; local code hash bfc81ff5cfd1323ada75d7220ee6c26682ff6db9 matched remote readback. The local output was inspected and copied into passivity_receipt.json. An attempted second launch using an unsupported streaming-container option did not execute; no second passivity run claimed. No nontrivial zeros used. Finite runs corroborate scoped results; the analytic proofs above supply unbounded quantifiers.

**Disclosed:** CS-01 binary variance/logarithmic curvature and inverse rail; CS-02 exact all-order cumulants, finite Green trace and binary positive-real response; CS-03 actual positive-source high-order coupling ambiguity; CS-04 positive boundary load and exact finite minimal correction; CS-05 classical positive-real criterion, conditional oscillator representation and computability countercontrol; CS-06 Cayley all-coefficient equivalence and logarithmic second difference; CS-07 rigorous finite source intervals. **Refuted:** variance/covariance or any fixed finite moment order universally determines the coupling; a signed negative bump requires negative stored energy; exact computability, even reflection and strong-damping positivity imply global passive realization; any finite coefficient bank proves the all-depth criterion. **Open:** independent direct proof of the all-n coefficient bound or subexponential coefficient growth from the actual prime/Gamma/pole expressions; the corresponding global compensated band inequality of TG-06; a source-derived physical passive system satisfying the entire transfer and acquisition-budget contract. The original Collatz selected-source transport is still not supplied by the exact variance rail or parity-ensemble countermodel.

Next discriminator: exploit the explicit Laguerre weights and second-difference form in CS-06/07 to bound actual arithmetic coefficients, keeping all source terms and controlled tails; compare to TG's positive Green inverse and the classical positive-real criterion without importing a zero list. For the binary CUCC program, use mixed reflected probes at the first distinguishing order to charge hidden dependence rather than substitute a scalar curvature. Retain actual anchor, parity guards, phase and support; no uniform carrier mixing inferred. Full repository checkout, required provenance/root unit/observer/ordinal/Lean suites not run in this turn; hosted CI checked separately. No main/core/archive/canonical-ledger edits, merges, releases, tags or manual CI dispatch.
