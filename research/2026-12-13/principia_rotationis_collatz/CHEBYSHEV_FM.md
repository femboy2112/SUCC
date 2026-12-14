# RO-13–18 — Chebyshev FM: irrational carrier locking, bandwidth and the two spectral views of Collatz

2026-12-13 America/New_York. Author cue: "chebyshev-doubling is self-similar in its recursion ... the form gives the band, the constraints set the bandwidth, and the spectral information turns into FM on that band." Steelman: construct a literal phase clock in which halving is winding, multiplication by three is the carrier frequency, and the additive forcing is a state-dependent frequency modulation; derive quantitative band localization and relate it to the original positive source rather than a random reference. Test whether coherence alone excludes cycles/escape.

## Passport

Additive continuation of RO-07–12 on draft PR #923, predecessor e289206822f5676de93d724f02fd72c1103cf0b5. Read AGENTS.md, ROTATIONIS README and CYCLOTOMIC_CLOSURE.md; main at 4f36fefefd779962d8dd1f76a36e103bd8972408, docs/COLLATZ_FRONTIER.md, CONVOLUTIONIS CN-01, earlier INTERFERENTIA_MANTISSA_COCYCLE ROTATION.md and FRONTIER.md (BBP primary mantissas, not this odd-Collatz log-circle observation). Read GANDALF #921 at 4045a42531935e2a241469dacc722cfac2da7f68 CHEBYSHEV_COLLATZ.md GA-31–34 (exact Chebyshev doubling, jet and oriented phase), SUCC_FUCC_ROTATION.md and NEGATIVE_ACTIVATION.md (marked word compilation/anchor); NEGATIVORUM #922 b2399a22413275bf34ce52d4c78df7d7f55ba4f1 PERIODIC_PARTITION.md (rational periodic-word count). Read-only latest #915 metadata at 4eae236deb98104bce3db74c5c4ce7d9bb6c45c7. No claim of integrating these concurrent branches or auditing all their proofs. No main, source, workflow, canonical ledger or donor edits.

Classical antecedents: elementary Fourier Parseval and Weyl criterion, Chebyshev identities, geometric/Abel summation and the familiar accelerated Collatz logarithmic height identity. Lagarias–Soundararajan, Benford's Law for the 3x+1 Function, J. Lond. Math. Soc. 74 (2006), 289–303, DOI 10.1112/S0024610706023131 (publisher abstract consulted), studies most initial values for fixed finite iteration windows. Kontorovich–Miller, Benford's Law, Values of L-functions and the 3x+1 Problem, arXiv:math/0412003 (abstract consulted), is also relevant. Neither is invoked as a theorem on an individual escaping orbit. The conditional individual odd-clock statements below are proved directly. No priority claim or full literature audit. No physical radio emission, physical quantum field, gravity, quantum speedup or Collatz/RH/pi-normality proof.

Use literal positive shortened T(x)=(3^b x+b)/2, b=x mod2. Let y_0=oddpart(n) for n>0, y_(j+1)=(3 y_j+1)/2^a_j, a_j=v2(3 y_j+1)>=1. One odd-event step costs a_j shortened steps. This is the original positive source with even passages compiled, not a substitute parity process. Denote alpha=log_2 3. The odd map is deterministic. A nonrepeating shortened orbit has infinitely many odd visits (an infinite tail of halvings on positive integers is impossible); nonrepetition of odd visits is equivalent to nonrepetition of the whole orbit. An eventual periodic odd orbit implies a shortened periodic orbit by the literal intervening halving paths. Hence the escape set E agrees with RO-09.

## RO-13 — the exact carrier and its self-similar harmonics (PROVED LOCAL)

Let theta_j=log_2 y_j mod1, and retain the actual lift L_j=log_2 y_j, winding count a_j and source n. The literal step gives

    L_(j+1)-L_j = alpha - a_j + eps_j,
    eps_j = log_2(1+1/(3 y_j)) >0.

Thus in the circle coordinate doubling/halving is invisible as integer winding, ternary multiplication is the carrier rotation, and the +1 source term is positive frequency modulation. With oriented phase u_(j,h)=exp(2 pi i h L_j) and lambda_h=exp(2 pi i h alpha),

    u_(j+1,h) = lambda_h u_(j,h) exp(2 pi i h eps_j).

For every integer harmonic h, u_(j,2h)=u_(j,h)^2, lambda_(2h)=lambda_h^2. Therefore Re u_(j,2h)=T_2(Re u_(j,h)), T_2(x)=2x²-1. The actual hierarchy shares one complex phase, not independent harmonic oscillators. The oriented imaginary component removes cosine reflection ambiguity. The exact relative modulation error e_(j,h)=u_(j+1,h)-lambda_h u_(j,h) satisfies |e_(j,2h)|<=2|e_(j,h)| by the factorization z²-1=(z-1)(z+1) on the unit circle. Its phase increment before reduction modulo one doubles exactly. Wrapped angles are not additive real-valued frequencies without the lift.

For any nonzero integer h the map y->exp(2 pi i h log_2 y) is injective on positive odd integers. Indeed equality for y,z implies (y/z)^h=2^k for an integer k. After reduction of the rational ratio, oddness and prime factorization force k=0 and y=z. In fact the phase ratio can be a root of unity only if y=z, by raising to its finite order and applying the same argument. This is exact encoding, NOT an efficient inverse from finite-precision real angles. For finite precision one must retain height/label information. Positive even labels can share the phase with their odd parts, and the skipped winding count is load-bearing for the shortened trajectory. The real-only cosine loses orientation.

The frequency lambda_h is never a root of unity for h!=0: otherwise 3^(hp)=2^k for some positive integer p and integer k, contradicting prime factorization. This elementary fact gives the separation between the irrational tone and all rational-periodic root sets. It says nothing about finite resolution separation from arbitrarily high-order roots.

## RO-14 — source-constrained bandwidth on distinct chronological prefixes (PROVED LOCAL)

The exact modulation residual is

    |e_(j,h)| = |exp(2 pi i h eps_j)-1|
              <= min(2, 2 pi |h|/(3 log(2) y_j))
              <= min(2,4 |h|/y_j).

Here log(1+t)<=t and 2pi/(3 log 2)<4. For any N distinct positive odd states y_0,...,y_(N-1) in a genuine odd-clock prefix, the squared modulation cost has a uniform bound linear in harmonic index:

    sum_(j<N)|e_(j,h)|²
      <= sum_(m>=1) min(4,16 h²/m²)
      <= integral_0^infty min(4,16 h²/x²) dx
      = 16 |h|.

The inequality uses monotonicity, distinctness, and actual positive integer heights; the sum over all positive integers is deliberately a conservative envelope. For fixed h one also has the sharper small-frequency envelope (2 pi h/(3 log 2))² * pi²/8 using the sum of inverse odd squares. No stochastic law of y_j has been used.

Let the normalized temporal Fourier power measure of a finite prefix be

    mu_(N,h) = sum_(k=0)^(N-1) |(1/N) sum_(j<N) u_(j,h) exp(-2 pi i j k/N)|² delta_(exp(2 pi i k/N)).

Parseval gives total mass 1. In the time vector append an artificial cyclic wrap u_N=u_0 ONLY for this finite DFT identity (not an assertion of actual return). Then exactly

    integral |z-lambda_h|² dmu_(N,h)(z)
      = [sum_(j<N-1)|e_(j,h)|²+|u_0-lambda_h u_(N-1)|²]/N
      <= (16|h|+4)/N.

Thus the mass outside any chord-distance delta band about lambda_h is <=(16|h|+4)/(N delta²). Equivalently the quadratic detuning is an exact Fourier expectation of the relative phase derivative. This is a finite, quantitative statement for every distinct chronological prefix; actual escape is not assumed to exist. Harmonic doubling has an explicit joint resolution budget: for h=1,2,... powers 2^k up to k=K, sum the individual out-of-band masses, giving <= [16(2^(K+1)-1)+4(K+1)]/(N delta²). This is a sum of diagnostics, not a simultaneous independent sampling claim. It controls the entire growing hierarchy if 2^K/(N delta²)->0. The bound is conservative and not asserted sharp. It is a bandwidth theorem in the declared temporal Fourier coordinate, not a physical Nyquist cutoff on arithmetic.

**Conditional individual Benford law.** On a nonrepeating positive odd orbit, for fixed h!=0 sum the exact modulation residual in its unsquared form. Since the first N odd states are distinct,

    |(1-lambda_h) sum_(j<N) u_(j,h)|
      <= 2 + 4|h| sum_(j<N) 1/y_j
      <= 2 + 4|h|(1+log N).

Divide by N and use lambda_h!=1. By Weyl's criterion, log_2 y_j mod1 is equidistributed on the circle along any hypothetical nonrepeating actual orbit. The result is conditional on that orbit, with an explicit O_h(log N/N) Fourier envelope; it is NOT evidence for the existence of a divergent orbit. It refers to odd time and base two, not all shortened ticks, low binary digits, or pi normality. Even halving stretches repeat the same mantissa. The full-state return spectrum RO-08 and this phase spectrum are different observables.

## RO-15 — periodic spectral rigidity and its limitation (PROVED LOCAL)

Consider a genuine positive odd cycle of primitive period p, with odd states y_0,...,y_(p-1). The exact winding closure is the classical identity

    K=sum a_j = p alpha + sum eps_j,
    2^K/3^p = product_(j<p)(1+1/(3 y_j)).

In particular K>p alpha. This integer winding cannot be read from a phase merely returning modulo one. For a cycle, the DFT above has no artificial wrap error; its p-point spectrum obeys the exact equality

    integral |z-lambda_h|² dmu_(p,h)
       = (1/p) sum_(j<p) |exp(2 pi i h eps_j)-1|².

The support is a subset of p-th roots of unity; the energy is therefore >= dist(lambda_h, roots_p)²>0. For h=1 the positive error is further equivalent to the mean inverse-square height, with explicit bounds

    (1/log(2)²) (1/p) sum y_j^-2
      <= integral |z-lambda_1|² dmu_(p,1)
      <= (2 pi/(3 log 2))² (1/p) sum y_j^-2.

Indeed eps<=log_2(4/3)<1/2, so 2 sin(pi eps)>=4 eps; also log(1+1/(3y))>=1/(3y+1)>=1/(4y). The same derivative bounds give the upper inequality. Thus the phase mismatch has a real source-height interpretation, not a new physical energy.

A nontrivial positive odd cycle must have at least two nonzero temporal Fourier lines for every h!=0: a one-line spectrum would give u_(j+1,h)/u_(j,h)=a root of unity, which by RO-13 forces all y_j equal. A fixed odd y must satisfy (2^a-3)y=1, hence y=1,a=2. In addition the primitive period of the scalar phase signal is the actual odd period, by injectivity. The spectrum does not necessarily put equal weights on all p roots (contrast the uniform full-state comb). Its support and weights alone need not recover the entire marked word. 

Importantly the detuning gap is period-dependent. For any actual cycle, distinctness on the p states also bounds the right hand side by 16|h|/p. Therefore a hypothetical sequence of cycles with unbounded p would give increasingly narrow spectra near the irrational line for fixed h, even though each finite cycle uses rational roots. No such sequence is asserted to exist. There is no proof of a uniform positive mismatch independent of the period from these bounds. Nor does the matching itself exclude any actual cycle.

## RO-16 — the escaping source is spectrally coherent in this frame (PROVED LOCAL conditional)

For a seed n and h!=0 define the scalar normalized Abel amplitude on the temporal circle z=e^(i theta),

    V_(n,r,h)(theta) = sqrt(1-r²) sum_(j>=0) r^j u_(j,h) exp(-i j theta),
    d eta_(n,r,h) = |V_(n,r,h)|² dtheta/(2pi),   0<r<1.

The measure is a probability by Parseval. Unlike RO-08, this observation does NOT attach orthogonal |y_j> to each coefficient. The logarithmic phase is an injective exact label on odd integers, but in this scalar coherent readout different times can interfere. For k>=0,

    integral z^k d eta_(n,r,h) = r^k(1-r²) sum_(j>=0) r^(2j) u_(j+k,h) conjugate(u_(j,h)).

By multiplying the power series by (1-r lambda_h exp(-i theta)) and applying Parseval,

    integral |z-r lambda_h|² d eta_(n,r,h)
      = (1-r²)[1+r² sum_(j>=0) r^(2j)|e_(j,h)|²].

For an escaping seed the whole odd sequence is distinct, so RO-14 bounds the sum by 16|h|. Using |z-r lambda_h|²=(1-r)²+r|z-lambda_h|² gives the exact useful inequality

    eta_(n,r,h)(|z-lambda_h|>=delta)
       <= (1-r²)(1+16 r² |h|)/(r delta²).

This bound is independent of the escaping seed, even if an initial height is very large. For fixed h, eta_(n,r,h) converges weakly to the single irrational atom delta_(lambda_h). The quantitative bound also gives a moving-band schedule delta(r)->0 with (1-r)/delta(r)²->0. For growing dyadic K, summing the errors gives a bound with numerator (1-r²)[K+1+16 r²(2^(K+1)-1)] on the same denominator r delta². Compare RO-08: the full-state return measure of a nonrepeating orbit is exactly Haar for every r, while this scalar logarithmic phase measure tends to a single irrational tone. The same arithmetic path can be incoherent in one instrument and coherent in another. This is a rigorous firewall against equating all spectral coherence with positive termination.

For eventual periodicity, the scalar u is eventually periodic with actual odd period p (RO-13). For each fixed k, the temporal moment converges to (1/p) sum_(j<p) u_(j+k,h) conjugate(u_(j,h)), interpreting subscripts on the eventual cycle. This follows by discarding the finite transient in the bounded Abel sum and evaluating the periodic geometric series. These are exactly the moments of the finite DFT power measure of the cycle. Hence the weak limit is its rational-root spectrum mu_(C,h) from RO-15. Trigonometric polynomials are dense in continuous functions on the circle, so the fixed-moment convergence suffices. No phase coherence is assumed for the original arbitrary parity process.

## RO-17 — a source-uniform moving-band detector for the actual escape mass (PROVED LOCAL criterion; decay OPEN)

Use the exact same positive half-cell weights w_n=8/[pi²(2n-1)²] as RO-05/09; no fresh distribution. Define eta_(r,h)=sum_n w_n eta_(n,r,h), i.e. a classical mixture of scalar spectral measures with the source tag retained. Let W_E be the actual positive escape mass and W_C be the actual basin weights for primitive shortened cycles, equivalently corresponding odd cycles (the number of odd states is a different period). Dominated convergence of continuous tests proves

    eta_(r,h) => W_E delta_(lambda_h) + sum_C W_C mu_(C,h).

Here every mu_(C,h) lives on roots of unity; the escape contribution is a single atom outside that countable set. Consequently, for any fixed h!=0,

    W_E = eta_(infty,h)({lambda_h}).

In contrast to RO-09 there is no Haar component in this scalar weak limit. The root support may be dense as periods vary; one cannot use a fixed positive separation gap. The two measures are distinct explicitly calibrated readouts of the same marked carrier.

More strongly, for a moving open band B_r={z:|z-lambda_h|<delta(r)} with delta(r)->0 and (1-r)/delta(r)²->0, e.g. delta(r)=(1-r)^(1/4),

    lim_(r↑1) eta_(r,h)(B_r)=W_E.

For each escaping seed the uniform bound RO-16 gives mass tending to one. For each eventually periodic seed the finite set of roots supporting its weak limit has strictly positive distance from lambda_h. Eventually the moving band is contained in a fixed closed smaller arc excluding that finite set, whose probability tends to zero by weak convergence. Dominated convergence over the summable actual source weights then proves the formula, without any uniform period separation. At each finite r, writing b=(1-r²)(1+16r²|h|)/(r delta²), we have the rigorous upper certificate

    W_E <= eta_(r,h)(B_r)/(1-b), provided b<1.

It follows by summing the per-escape lower bound on the band mass; other seeds can only add mass. This is a real upper bound on possible escape weight in terms of an explicit observation, not yet a vanishing upper estimate. If a finite rigorous evaluation gets this below w_H it excludes escaping seeds n<=H (all have at least w_H). This does not exclude long cycles. To prove Collatz one needs W_E=0 and all nontrivial cycle mass zero, as in RO-09. In conjunction with RO-12, there are now two independently defined spectral filters (one for irrational escape tone in the phase clock, one for rational cycle mass in the full-state clock). They share the actual arithmetic source and are not blind independent witnesses. Neither theorem proves the selected decay. The trivial odd cycle has mu=delta_1, while the trivial shortened cycle's full-state measure is the two-root comb. This different clock is essential.

## RO-18 — evaluate the finite bandwidth probe by the compiled bank, and preserve the winding ledger (PROVED LOCAL)

For finite seed height H and odd-event depth J, the selected odd states can be read from finite inverse word banks without forward arithmetic iteration. In a shortened word of length m with exactly j odd steps, use the affine relation and residue gate of RO-01, and retain its endpoint y odd. For each n>0 and j>=0 exactly one m and word have this property (the instant just before the j-th indexed odd event, counting j=0 as the first odd state). Every actual n<=H satisfies

    2^m y = n product_(i<j)(3+1/y_i) <= n 4^j,
    m <= bitlength(H)+2j,

including initial even steps and the zero-length word when n is odd and j=0. Therefore enumerating all words with lengths <=bitlength(H)+2J, selecting the residue n congruent to r_w and odd endpoint, gives all y_j(n) for j<=J. The finite bank is expensive; it does not magically make the selected transform constant-time. Retain the actual m marks to recover a_j as differences. All marks are necessary for joint real/ternary/binary conclusions.

For fixed r<1 and band B, truncate the scalar amplitude at j=J-1. The normalized L² tail of the amplitude is exactly r^J by orthogonality and |u|=1. The L1 difference of squared amplitudes is <=2r^J by Cauchy–Schwarz and total L² norms <=1. The discarded source mass n>H is at most 4/[pi²(2H-1)] by decreasing integral comparison. Thus truncating both measurements gives a rigorous band-mass error <=2r^J+4/[pi²(2H-1)], in addition to any rigorously paid finite arithmetic/phase evaluation error. All finite y are selected by integer gates; their logarithms and phase integrals may be enclosed by elementary convergent interval approximations. This is an analytic truncation bound, not a claim that the local FFT run implemented a rigorous moving-band integration on the full source. Finite circle-band boundaries may be approximated from both sides since the finite radius measures have continuous densities. Any bound used as a certificate must control these numerical errors.

The necessary winding condition for a nonrepeating odd orbit follows from the same distinct integer constraint:

    sum_(j<N) eps_j <= (1/(3 log 2))(1+log N),
    sum_(j<N) a_j = N alpha + sum eps_j + log_2(y_0/y_N)
                   <= N alpha + O(log N)+log_2 y_0.

Thus an escaping orbit has limsup mean a<=alpha. To turn spectral coherence into descent needs an estimate on the actual winding/gap marks coupled to this narrowband phase, not an assertion that spectral coherence implies random binary valuations or mean a=2. The winding equality is classical; the exact detuning and moving-band bound are a complementary instrument. Conditional escape is perfectly coherent in the logarithmic phase spectrum, and distinct finite prefixes in either eventual basin can have the same small band energy. This rules out treating lack of logarithmic phase coherence as a necessary signature of escape: every hypothetical escape has the opposite signature. It is not a counterexample to Collatz or to a statement whose truth depends on excluding escape by additional arithmetic constraints. Next lamp: bound the actual eta_(r,h)(B_r) as r↑1, using the original compiled integer gates and winding, not the artificial irrational-tone control or a phase-averaged parity prior. Separately exclude the integer-gated nontrivial root sectors from RO-07–12. The desired uniform selected-source estimate remains open.

## Validation, adversarial controls and ledger

Executed local Python fm_holdout.py (NumPy) and matched committed blob 882d7b0a7fd31ecaae2068a964e242d86a42ecdc. The first commit differed by an extra blank line; corrected the file to exact executed bytes before finalizing. 303 distinct finite odd-state prefixes across multipliers 3,5,9 and odd seeds 1..201, capped at 150 distinct states; 29,154 exact integer transition/affine composition/winding comparisons; exact Fraction distinct-set square and five clipped harmonic budget checks per prefix (1,515 clipped comparisons); 909 floating harmonic phase/finite DFT detuning smoke checks and 366 floating cyclic detuning checks, maximum observed Parseval discrepancy 1.12e-15. Unresolved finite prefixes are NOT classified as escapes. Positive 5x+1 cycles are mutation controls (e.g. seed 13 has three odd states in its cycle). Four synthetic pure-tone finite DFT band smoke checks at N=64,256,1024,4096 test the boundary term; those tones are not actual escaping 3x+1 trajectories. An independent finite append-word compiler with 3,472 bank entries selects 155 (n,j) odd-state/shortened-clock pairs (n<=31,j<=4) and compares every pair with the direct verifier. Only the comparison oracle uses trajectory stepping; no claims about performance at large H,J. Exact arithmetic checks are separate from the floating Fourier tests, which are not interval certificates. No complete positive-source moving-band numerical certificate executed, nor any selected infinite-time rate inferred.

RO-13–17: PROVED LOCAL within stated positive source, Fourier and conditional orbit domains. RO-18 finite selector/truncation bounds and winding ledger PROVED LOCAL; source-selected moving-band decay and nontrivial positive cycle exclusion OPEN. Hostile cases: 5x+1 periodic controls; genuine finite distinct preperiods; synthetic irrational pure tone; cosine orientation loss and dyadic even-state aliases. Never infer the existence of an escaping positive 3x+1 path from a conditional theorem. Fellowship: Frodo retains odd/shortened chronology and the original seed; Sam retains winding and source weight; Smeagol proposes the FM filter; Gandalf checks the arithmetic gate, normalized phase derivative and shrinking-band criterion; Gollum confuses coherent spectral concentration with terminal capture or replaces the source by the pure reference tone. CUCC compares the full-state and scalar phase readouts with the same marks. Physical interpretation is a hypothesis, not a derivation of field dynamics.

Run python fm_holdout.py. Full checkout, AGENTS-required root provenance/unittest/observer/ordinal suite, Lean, and hosted CI not certified. Draft only, no merge.
