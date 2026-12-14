# PRINCIPIA ROTATIONIS COLLATZ — a continuum signal transform, analytic type gap and positive-source aperture

2026-12-13 America/New_York. Author asks to backdoor a map from a natural number to its Collatz signal, by dilations and rotations through SUCC × FUCC ~ CUCC rather than merely accelerating the direct trajectory. Steelman: compile the inverse signal bank independently of the seed; select its literal signal by a finite Fourier rotation and extend that readout compatibly to real/complex coordinates. Derive a source-sensitive analytic certificate, and distinguish the certificate from a proof of its universal validity.

## Passport and scope

Additive branch from observed Main XXIX 4f36fefefd779962d8dd1f76a36e103bd8972408. Read AGENTS.md, main research/2026-12-11/principia_instructionis/RESOLVENT.md IN-04–06. Concurrent read-only cuts: GANDALF #921 at 4045a42531935e2a241469dacc722cfac2da7f68, ANALYTIC_COLLATZ_ENGINE.md GA-35–39, SUCC_FUCC_ROTATION.md GA-40–44, OBJECTIVE_CUCC_LIMIT.md GA-45–49, TOTAL_CUCC_CENTER.md GA-50–55, NEGATIVE_ACTIVATION.md GA-56–61; QUADRATURAE #915 at 8787bad7c5475aab8edcf367541c77fea0be61da, CUCC_DESCENT.md (same-future/source-ray descent); NEGATIVORUM #922 at b2399a22413275bf34ce52d4c78df7d7f55ba4f1, README.md NV-01–03 (signed periodic anchors and exact finite shadow support). No full sibling proof audit. No main, canonical ledger, archives, workflows, or donor edits. Distinct from the earlier general killed resolvent: here the readout is a local equal-parity defect of the unmodified literal trajectory, and the analytic estimate below gives a quantitative positive gap for every positive nonhitting seed.

Classical antecedents: Bernstein–Lagarias, The 3x+1 conjugacy map, Canad. J. Math. 48 (1996), 1154–1169, DOI 10.4153/CJM-1996-060-x (publisher abstract inspected); classical Fejer kernel, Fourier orthogonality, cardinal interpolation, elementary Abel summation and Polya–Carlson theorem (integer coefficient power series of radius 1 is rational or has the unit circle as a natural boundary; e.g. Bell et al., arXiv:2206.00862 and MPIM Preprint 2021-40, theorem statement inspected). No priority claim for these ingredients, the inverse-word compiler, ordinary Collatz conjugacy or Borel transform. This packet gives the positive minimum-bandwidth continuum extension of the marked bank, its exact signed-source mixture and positivity firewall, a sharp analytic growth/singularity classification, and a rational uniform Abel lower bound for an actual positive survivor. The author’s continuum interpretation is a proposed meaning of the declared mathematical readout, not physical time evolution. No speedup, Collatz proof, pi normality, RH, physical Lorentz or quantum-gravity theorem.

## RO-01 — Direct inverse compilation and the finite Fourier rotation (PROVED LOCAL; bank inherited)

Use shortened T(x)=(3^b x+b)/2 with b=x mod 2, on signed integers Z; positive seeds remain positive, and zero is fixed. A word w=(b_0,...,b_(m-1)) of length m has s=sum b_j and

    c_w=sum_(j<m) b_j 2^j 3^(sum_(l>j)b_l).

Set M=2^m. On its actual parity cylinder, M T^m(x)=3^s x+c_w. Its source residue is

    r_w=-3^(-s)c_w mod M.

Equivalently if i_0<...<i_(s-1) are its one positions, r_w=-sum_(k<s) 2^i_k 3^(-k-1) mod M. Necessity is affine composition. Sufficiency follows by reducing the affine congruence modulo 2 and successively removing the first bit: the parity must be b_0, and the shortened image satisfies the tail congruence modulo 2^(m-1). Induct. Thus every w has exactly one residue and the word/residue bank is a bijection. This is GA-35–42 and the classical finite conjugacy, not new. It holds on actual signed integer lifts and does not require assigning a positive integer to every infinite parity word.

For real x define the normalized phase ket on C^M,

    |Phi_M(x)>=M^-1/2 sum_(k=0)^(M-1) exp(2 pi i k x/M)|k>.

Let F_M be the unitary normalized negative-exponent DFT and V_m the permutation |r_w>->|w>. Then the exact signal preparation/readout is

    |S_m(x)>=V_m F_M |Phi_M(x)>.

For integer n this is exactly the marked actual parity word ket, because F_M |Phi_M(n)>=|n mod M>. Once the inverse bank is compiled, this evaluation has no call to forward T. The word marks give s,c_w and actual endpoint (3^s n+c_w)/M. The bank grows exponentially in m; the construction is not an efficient selected-signal algorithm or evidence of a quantum speedup. The phase encoding, permutation and readout are explicitly stipulated operations. The entire input integer must be retained with the bank if the endpoint, rather than only the word, is wanted. No independent new carrier state is created.

## RO-02 — Unique positive minimum-degree continuum readout and compatible horizons (PROVED LOCAL)

Write D_M(y)=M^-1 sum_(k=0)^(M-1) e(ky/M), e(t)=exp(2 pi i t). The squared real-input amplitude for residue r is

    K_(M,r)(x)=D_M(x-r)D_M(r-x)
             =sin²(pi(x-r))/(M² sin²(pi(x-r)/M)),

with removable values at the zeros of the denominator. The expression as a product gives its holomorphic extension in x (do not use a conjugate for complex x). On the real line it is nonnegative, M-periodic, and sums to one over r mod M by DFT unitarity. For integer n it is exactly 1_(n=r mod M). These are normalized Fejer cardinal kernels.

**Least-bandwidth theorem.** For a nonnegative real trigonometric polynomial of period M with K(r)=1 and K(j)=0 at all other M-1 residue points, its degree in e(x/M) must be at least M-1. Each zero of a nonnegative real analytic function has even multiplicity. Multiplication by e(dx/M) converts a trigonometric polynomial of degree d to a polynomial of degree at most 2d in e(x/M). The M-1 distinct zeros therefore require 2d>=2(M-1). Equality fixes the polynomial up to a scalar, since all 2(M-1) zeros are prescribed with multiplicity two, and the unit value fixes that scalar. The displayed K is the unique nonnegative cardinal kernel at the minimum degree. M=1 has the constant kernel. This is a precise minimum-bandwidth statement within a declared trigonometric instrument, NOT a universal physical least-action theorem.

The exact Fourier expansion is

    K_(M,r)(x)=M^-1 sum_(|k|<M) (1-|k|/M)e(k(x-r)/M).

If M'=l M, summing K_(M',r+jM) over j=0,...,l-1 cancels every Fourier mode except k divisible by l; the surviving triangular coefficients give K_(M,r) exactly. In particular, the depth m+1 word probabilities marginalize to the depth m word probabilities under truncation of the last chronological bit. This is a source-compatible projective family of probabilities, not a claim that tracing one qubit of the coherent ket preserves every amplitude.

For complex x=X+iY, Cauchy–Schwarz on the two Dirichlet-sum factors and finite Fourier orthogonality give

    sum_(r mod M) |K_(M,r)(x)| <= exp(2 pi |Y|).

Indeed sum_r |D_M(x-r)|²=M^-1 sum_k exp(-4 pi kY/M), with the opposite sign for D_M(r-x). One factor sum is at most 1 and the other at most exp(4 pi |Y|(M-1)/M). This bound is uniform in aperture. For any finite word observable f with |f|<=1 the continuum interpolation sum_w f(w) K_(M,r_w)(x) is entire of exponential type at most 2 pi in the seed coordinate, with absolute value <=1 on the real axis. The minimal-bandwidth probability kernel is a declared choice of observation; signed or complex interpolations have other bandwidth tradeoffs.

**Actual integer-mixture theorem.** For each real x,

    K_(M,r)(x)=sum_(n in Z, n=r mod M) sinc²(x-n),
    sinc(t)=sin(pi t)/(pi t), sinc(0)=1.

Proof without a probability on a profinite completion: use compatibility to sum K_(M',n)(x) over representatives n congruent to r mod M in an interval of M' consecutive integers centered around x, taking M'=l M->infinity. For each fixed n, K_(M',n)(x)->sinc²(x-n). For representatives with |x-n|<=M'/2 (choose centered representatives), sin(pi |x-n|/M')>=2 |x-n|/M', so the summands are bounded by 1/(4 |x-n|²) off n=x; use dominated convergence, treating a possible integer x separately. Summing over r yields sum_(n in Z) sinc²(x-n)=1. Thus the full projective family is induced by a single explicit distribution on ordinary signed integer labels, not necessarily positive. At x=n the mixture collapses to a point mass at n. At noninteger x, every signed integer has positive weight. This matters: a positive minimum-degree continuum interpolation cannot be interpreted as a deterministic new Collatz trajectory at arbitrary real x.

## RO-03 — Entire signal of the marked defect, exact finite-degree readout (PROVED LOCAL)

For actual n define b_j(n)=T^j(n) mod2 and d_j(n)=1_(b_j(n)=b_(j+1)(n)). It is zero exactly when the two consecutive parities alternate. Define the continuum coefficient from the precompiled depth m=j+2 bank,

    E_j(x)=sum_(|w|=j+2) 1_(b_j=b_(j+1)) K_(2^(j+2),r_w)(x).

This directly selects the literal defect at an integer: E_j(n)=d_j(n). Retaining b_0 and every d_j recovers the parity signal (if d_j=1 keep b_j; else flip it); hence the map does not destroy the word information. The affine forcing c is recovered from that signal. At each finite depth no forward-path execution is needed to evaluate the formula on a compiled bank; precompilation cost and coefficient-extraction cost remain.

Define

    D(x,z)=sum_(j>=0) E_j(x) z^j, |z|<1,
    B(x,z)=sum_(j>=0) E_j(x) z^j/j!, z in C.

The uniform complex-seed estimate of RO-02 proves locally uniform convergence on C × unit disk for D and on C² for B. In particular B is entire jointly in both variables, with |B(x,z)|<=exp(2 pi |Im x|+|z|). This is an analytic continuation in the time-generating coordinate via factorial damping (Borel/exponential generating transform), not an analytic continuation of D through its unit circle and not an infinite elapsed computation. Cauchy coefficient extraction or derivatives at 0 give d_j(n) exactly.

At a positive seed n, eventual perfect alternation of b_j is equivalent to reaching {1,2}. The parity cylinder theorem shows that equality of every parity bit for two actual integer states implies equality of their residues modulo every 2^m, hence equality of the integers. The two alternating infinite words are exactly those of 1 and 2. Thus if the first hit of {1,2} occurs at time tau, d_j=0 for j>=tau; for tau>0, d_(tau-1)=1 since otherwise the preceding state has the same entire parity tape as the cycle state of its parity. Consequently B(n,z) and D(n,z) are polynomials of degree tau-1, unless tau=0 in which case they vanish. The first hit of 1 differs by at most one tick; recover it from b_tau. Example n=3 has parity word 11000101... and d=1011000...; B(3,z)=1+z²/2+z³/6, degree 3 and tau=4 (arrival at 2). This illustrates the transform, not an independent proof of its finite values.

For every positive nonhitting seed, infinitely many d_j are one. Thus D(n,z) has radius exactly 1 and B(n,z) has exact exponential type 1, even along the positive real ray in the limsup sense: B(n,t)<=e^t, while for infinitely many j with d_j=1, B(n,j)>=j^j/j!, whose log divided by j tends to 1 by Stirling. Every terminating seed instead has polynomial B, exponential type 0 (the zero case separately). For positive t, e^-t B(n,t) is the Poisson-weighted defect expectation at mean clock t. The exact growth gap is a criterion for termination; it does not supply a proof of subexponential growth for every positive n.

**Analytic trichotomy.** The ordinary series D(n,z) is rational iff d_j is eventually periodic: one direction is the geometric tail sum, the other follows from a rational series' eventual fixed linear recurrence and the finiteness of the possible coefficient histories (a deterministic finite-state evolution). Eventual periodicity of d_j implies eventual periodicity of b_j, with period p or 2p if d has period p, by iterating the keep/flip rule. Equal infinite parity tapes at two clock positions force the actual integer states to coincide, so the orbit is eventually periodic. For n>0, exactly three possibilities:
1. Hit the trivial cycle: D polynomial, B polynomial.
2. Enter another cycle: D nonpolynomial rational, all its poles at roots of unity, B exact type 1.
3. Nonrepeating escape: D nonrational with radius 1, hence the entire unit circle is a natural boundary by the classical Polya–Carlson theorem; B is entire of exact type 1.
Nonrepeating positive orbits escape every finite height by injectivity of their list of visited integers. No unproved boundedness assumption is used. This gives a rigorous obstruction to merely analytically continuing the ordinary selected signal through a convenient arc. The Borel transform removes that analytic boundary, but a growth obstruction remains. The negative -1, -5, -17 and positive 5x+1 cycle are explicit controls of nontrivial periodicity; no claim that every nontrivial positive 3x+1 cycle exists or is excluded.

## RO-04 — A uniform positive-survivor defect gap and finite Abel certificate (PROVED LOCAL; universal estimate OPEN)

For positive n let L=bitlength(n), so log_2 n<=L. Suppose x_j=T^j(n) avoids {1,2} for all j through m. Every odd pre-step x_j is >=3, so

    x_m <= n 2^-m (10/3)^s <= n 2^(7s/4-m)

where s is the count of odd steps; (10/3)^4<2^7 by integer arithmetic. Since x_m>=1, s >= (4/7)(m-L). For m=N+1, use the exact signed defect relation

    sum_(j=0)^(N-1) d_j >= sum_(j=0)^(N-1)(b_j+b_(j+1)-1)
                        = 2s-b_0-b_N-N.

Thus every survivor through N+1 ticks, or through N ticks with the necessary final parity specified and all odd presteps >=3, satisfies the conservative bound

    D_N=sum_(j<N)d_j >= (N-8L-6)/7.

For any infinite positive nonhitting orbit this holds at every N. In particular its lower defect density is at least 1/7. A stronger asymptotic bound for an actual nonrepeating positive orbit is 2 log(2)/log(3)-1: since x_j->infinity, the average of the extra terms log(1+1/(3x_j)) on odd steps tends to zero in the exact log-height identity, giving liminf s/m>=log2/log3. This uses the actual positivity and height ledger and cannot be deduced from arbitrary parity tapes. Sparse nonperiodic defect tapes, e.g. ones at powers of two, are therefore not legitimate infinite nonhitting positive Collatz signals. The 1/7 bound is deliberately simple, not a sharp cycle constraint.

For a real Abel aperture 0<rho<1 define the analytic measurement

    A_n(rho)=(1-rho) D(n,rho)
            =(1-rho)/rho * integral_0^infty exp(-t/rho) B(n,t) dt.

The integral identity follows by integrating each nonnegative term; the exponential tail is integrable since rho<1. Summation by parts gives A_n(rho)=(1-rho)^2 sum_(N>=1) D_N rho^(N-1). The lower bound therefore gives

    A_n(rho) >= [1-(8L+6)(1-rho)]/7

for every nonhitting positive seed. In particular at 1-rho<=1/[2(8L+6)], its value must be >=1/14. Every terminating seed has A_n(rho)->0, since its defect series is polynomial. Thus the liminf vanishes iff the seed reaches the trivial cycle, and all nonhitting seeds have liminf >=1/7. The Abel probe does not require proving that the full limit exists on a survivor.

**Finite sufficient certificate:** for such rho, if a rigorous analytic evaluation upper-bounds A_n(rho)<1/14, then n terminates. With exactly decoded first M defect coefficients, the universal tail bound yields the rigorous certificate

    (1-rho) sum_(j<M) d_j(n) rho^j + rho^M < 1/14.

This is sufficient without an explicit terminal-state observation, and can use the compiled Fourier readout RO-01/03 instead of direct orbit stepping. The finite certificate is complete in the semidecision sense: for a terminating seed, first choose rho sufficiently near one that the true A_n is small, then M sufficiently large. It is NOT an efficient algorithm or a computable universal aperture bound. The absence of a certified upper bound is not evidence of a counterexample. In particular a finite prefix with d_j=0 for some consecutive interval does not prove polynomiality. Known finite terminating lifts of arbitrary legal words in NV-03 and GA-60 prevent generic finite-cylinder exclusion.

## RO-05 — The continuum firewall and a native positive-only trigamma rotation (PROVED LOCAL; global decay OPEN)

The signed cardinal interpolation has an exact trap. By RO-02 and absolute convergence for fixed z,

    B(x,z)=sum_(n in Z) sinc²(x-n) B(n,z), x real.

For n=-1 the parity word is all ones, so B(-1,t)=e^t. For every real noninteger x, positivity gives e^-t B(x,t)>=sinc²(x+1)>0. Thus its type is one regardless of the actual positive-integer termination problem. At an integer known to terminate, the type is zero. Consequently analyticity in x at finite z does not justify interchanging the large-t limit and an arbitrarily small rotation in seed space. This is a real source-map obstruction to using the unmarked continuum as if it consisted exclusively of positive integers. It is NOT a no-go against every alternative continuum construction.

Repair the source support explicitly. At x=1/2 condition the sinc² mixture on positive labels n>=1. By symmetry the positive half has total mass 1/2. The resulting source weights are

    w_n=8/[pi² (2n-1)²], sum w_n=1.

Use the same inverse bank, but fold these weights modulo M with representative r in {1,...,M}. The positive-only residue law is

    W_(M,r)=2/(pi² M²) psi_1((r-1/2)/M),

where psi_1(a)=sum_(k>=0)(a+k)^-2 is the trigamma function for a>0. This is an exact Gamma-family readout of the actual positive integer weights, not a probabilistic law on all positive seeds inferred from ignorance. The distribution differs from VACUI's zeta residue model: it is a specified positive restriction of the minimum-degree continuum aperture, not a free source substitution. The exact positive-source coefficient

    e_j^+ = sum_(|w|=j+2, last bits equal) W_(M,r_w^+),
    M=2^(j+2),

equals sum_(n>=1) w_n d_j(n) by the bank. No trajectory is executed in the formula. The positive normalized Borel and Abel readouts are

    B_+(z)=sum_(j>=0) e_j^+ z^j/j!,
    A_+(rho)=(1-rho) sum_(j>=0) e_j^+ rho^j
            = sum_(n>=1) w_n A_n(rho).

They are computable at each rho<1 with certified truncations (not at the infinite endpoint). For example the source tail of the unnormalized (2n-1)^-2 weights past H is <=1/[2(2H-1)] by decreasing integral comparison, and the Abel coefficient tail past M is <=rho^M; all finite word-bank residue operations are exact. The trigamma sum is a different representation of the same source, not an assumption of independent labels orbits.

**Single-scalar global criterion:**

    Collatz on N_{>0} iff liminf_(rho↑1) A_+(rho)=0.

If all terminate, boundedness 0<=A_n<=1 and summability of the declared weights imply A_+->0 by dominated convergence. If any n0 never hits, nonnegativity and RO-04 give liminf A_+>=w_(n0)/7>0. In particular if some nonterminating n<=H exists, the limiting gap is at least

    8/[7 pi² (2H-1)²].

There is also a finite height certificate. With L_H=bitlength(H) and 1-rho<=1/[2(8L_H+6)], if a rigorous upper bound gives A_+(rho)<w_H/14, then every positive integer n<=H hits the cycle. Proof: any nonhitter in that height range would contribute at least w_H/14 already at that rho. This is a collective analytic sufficient certificate with a known explicit threshold, not a finite verification of all n or a way to manufacture the necessary upper bound for arbitrary H. For fixed H, if every n<=H terminates but a larger nonhitter exists, the bound may never succeed because the measurement retains contributions from all positive labels. Do not claim equivalence for each finite H. Universal decay of the trigamma-weighted Abel response remains OPEN.

## RO-06 — Verdict and research interface

The direct representation is now exact in the sense of source -> phase -> Fourier -> marked word -> entire defect. The bank is independent of the selected seed but expensive. The positive-only conditioning preserves support and yields one source-averaged Gamma/trigamma observable with an explicit survivor gap. No analytic argument presently shows its required vanishing. One cannot pay that debt by assuming generic smoothness, taking an unpriced continuum limit, averaging all signed labels, assuming random independent parity, or identifying a finite spectral zero with a polynomial.

Next verdict-changing lamp: bound the genuine positive-weighted defect coefficients or their Abel response using the marked inverse residue bank, not replay-derived fits. One possible path is derive a uniform signed cancellation estimate on the trigamma sums restricted to equal-last-parity words, with the original positive-source weights preserved, then establish that their Abel average tends to zero. Since the terms are nonnegative, a persistent survivor would leave a concrete lower gap; finite small values at chosen rho are not an all-aperture proof. Compare exact same construction for the 5x+1 period-seven positive control (13,...), and the signed negative cycles. A proof of decay on the original carrier has to discriminate those; an analytic device that also claims decay for those controls has changed the target or source. The degree and natural-boundary tests distinguish eventual periodicity from escape, while the positive defect gap also excludes nontrivial cycles if decay can be established. This is not a claim that an arbitrary nonperiodic signal is an escape on the actual source; the integer injectivity and parity marks are essential.

Fellowship: Frodo retains actual seed and clock; Sam keeps inverse bank, source-domain marks, and positive weights; Smeagol proposes analytic compression; Gandalf certifies the normalized Fourier kernel, actual parity gate, defect gap and finite truncations; CUCC identifies the coupled word and original integer. Gollum is the unsigned/negative contaminated continuum or an unproved assertion of uniform analytic decay. SUCC/FUCC are not two independently sampled witnesses. No physical spin, energy, gravity or rotation theorem asserted. RO-01 inherited plus scoped representation; RO-02–05 proved local/conditional criteria; selected universal analytic upper bound and Collatz OPEN.

## Validation and reproducibility

Executed JS probe.mjs in the tool runtime, then re-fetched and replayed exact source (Git blob a131920ba2a2a5572232fa0fc126c83764a66718). Exact counts: 8,190 inverse words through length 12, 24,570 signed source/literal endpoint checks, 8,188 word refinements, 8,188 defect gates, 2,793 symbolic Fourier coefficient refinement tests, 141 root cardinal controls. Direct verifier checked 47,119 finite survivor prefixes among seeds 1..1200 over at most 250 ticks; 1,200 observed trivial-cycle hits and exact last-defect index checks. Four signed/multiplier nontrivial cycle controls. 42 real-continuum numerical partition and refinement smoke cases, max discrepancy 2.21e-14; not interval certificates. Exact polynomial and arithmetic proofs independent of floating tests.

Independent Python execution (standard library, actual committed source blob 7e4e7cfca1187151118c3500278a63dd0ede8216): 27,648 holdout inverse-word/literal endpoint checks across (a,m)=(3,13),(3,14),(5,10),(9,11), using direct closed Bernstein residue sum, not append recurrence; 21 exact positive-weighted finite mixture grouping checks; 248 numerical sinc²-periodization comparisons with analytic truncation envelope. Five exact Abel upper certificates for n=3,7,27,97,871 using independently replayed literal defect coefficients, NOT a claim to have evaluated the exponentially large direct bank at those depths. The certificate is verified by integer comparison with 1/14; reported decimal bounds are only display approximations. Observed cycle-hit times in shortened clock: 4,10,69,74,112 respectively; these are hits of {1,2}, not necessarily 1. Different implementation and holdout ranges, same researcher; no blind witness claim. Run node probe.mjs; python independent.py. Full checkout and AGENTS-required provenance, unittest, observer-foundations, ordinal-report, Lean and hosted CI not certified in this round. No main merge.
