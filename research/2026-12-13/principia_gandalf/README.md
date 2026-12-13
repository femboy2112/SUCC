# PRINCIPIA GANDALF — circle–line aperture, cycloidal clock and arithmetic places

Research packet, 2026-12-13. Additive draft; no canonical theorem or mainline edits. Base main 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md governs. Author's intuition: Gandalf is the observable window where circle and line dynamics mesh in a causally arithmetic sense; the circle is read through roots of unity and the line through arithmetic places. Preserve the SUCC × FUCC ~ CUCC source-conditioned contract. The December 13 dialogue also proposed a general relativistic geometry and observed the cotangent/brachistochrone/rapidity identity. Here these are typed, proved where possible, and separated from physical or statistical conjectures.

## Provenance and scope

Read-only predecessors on the pinned main:
- [CUCC and fellowship](../../../docs/CUCC.md): Gandalf audits viability and lawful transport; a matching label is not source identity.
- [TEMPESTIVITATIS](../../2026-12-11/principia_tempestivitatis/README.md): TE-01–08 distinguish viability, aperture, alarms and depth clocks.
- [SOCIETATIS](../../2026-12-11/principia_societatis/README.md): retain clocks, anchor, transcript and candidate fibers.
- [Circle/line observer](../../2026-11-10/circle_line_lr_observer/README.md): rational projective conic, Euclidean arclength, constructive finite L/R prefixes; no normality theorem.
- [Geometry frontier](../../../docs/GEOMETRY_FRONTIER.md) and [literal BBP source](../../../docs/principia/SOURCE_PASSPORT.md): geometry/transport and source contract.
- Earlier dialogue (Oct 24–31): finite cyclic quotient of successor, circle seam, winding/odometer and compatible solenoidal observations, discrete Green trace and Basel limit. Dec 12: Gandalf g=cot(alpha/2), susceptibility 1/(1-cos alpha), and distinct latest-safe stopping rule. These are recovered context, not claims to have independently validated every donor.

No imported code changed. The mathematical ingredients (Cayley transform, cycloid, Fourier diagonalization, cyclotomic polynomials, mass shell) are classical; the synthesis and proposed source-specific use are the new research direction, not a priority claim.

## GA-01 — marked projective equivalence and explicit dynamics [DISCLOSED]

Let z=exp(i alpha) in the unit circle, with marked seam z=1. The coordinate and its inverse are

$$
G(z)=i\frac{z+1}{z-1}=\cot(\alpha/2),\qquad
z=\frac{G+i}{G-i}.
$$

The real projective line includes infinity, corresponding to z=1. On 0<alpha<2pi this is a decreasing bijection onto R, with

$$
\frac{dG}{d\alpha}=-\frac{1+G^2}{2}=-\chi,\qquad
\chi=\frac1{1-\cos\alpha}=\frac{2}{|1-z|^2}.
$$

For w a circle rotation with coordinate H, G(wz)=(HG-1)/(H+G) in the projective sense. This follows from the cotangent addition law or direct substitution. Thus one fixed circular successor acts by an exact Mobius map on the line. The integer step index, the projective coordinate G and the unwrapped angular lift are distinct observables. G is NOT an additive successor coordinate.

On a closed seam-excluding arc with |1-z|>=delta>0, chi<=2/delta^2 and the chart is Lipschitz in angular distance along that arc. As z tends to the seam its susceptibility diverges. The inverse chart is well defined at infinity only projectively; replacing infinity by zero loses information. Global chronological order needs an orientation, a lift/winding and an origin. The Cayley chart alone cannot supply them.

## GA-02 — cycloidal clock and rapidity [DISCLOSED coordinate identities; OPEN native action]

For a>0 consider the cycloid x=a(alpha-sin alpha), y=a(1-cos alpha), with y positive downward. For 0<alpha<2pi, dy/dx=G and a/y=chi. The usual gravity-from-rest model with constant g0>0 gives speed sqrt(2g0 y) and arc speed ds/dalpha=2a sin(alpha/2), so dt/dalpha=sqrt(a/g0). This is the classical brachistochrone geometry on its usual admissible first-arch segment. Do not assert a global optimum for arbitrary endpoints, multi-arch paths, or an arithmetic cost.

On the positive chart 0<alpha<pi and a massive 1+1 Minkowski energy-momentum shell, M=mc^2>0,

$$
u=E+pc=Me^\eta,\quad v=E-pc=Me^{-\eta},\quad uv=M^2,\quad
\alpha=2\arctan(e^{-\eta}).
$$

Consequently G=e^eta=sqrt(u/v), chi=(1+e^(2eta))/2=(u+v)/(2v). The transported gravitational clock is

$$
t(\eta)=2\sqrt{a/g_0}\arctan(e^{-\eta}),\qquad
dt/d\eta=-\sqrt{a/g_0}\operatorname{sech}\eta.
$$

The integral over the full real rapidity line of sech eta equals pi by this change of variables; the clock range on the half arch is pi sqrt(a/g0). This is a finite coordinate-clock interval, not finite computation of an infinite orbit, a universal intervention time, or an independent proof of normality. The other circle half has negative G and is not this positive-energy rapidity chart. At alpha=pi the chart gives G=0 (eta -> -infinity); at alpha=0 it gives G=infinity (eta -> +infinity).

Haar phase measure pulls back to Cauchy density dG/[pi(1+G^2)] on R. Conditional Haar on the positive chart pulls back to sech(eta)deta/pi. Hence the transported clock and conditional Haar share a normalized measure **in this declared model**. Neither is the actual selected BBP measure by fiat.

## GA-03 — arithmetic successor and the inverse Green operator [DISCLOSED]

For m>=2, take H_m=C^m with marked orthonormal states |j>, j in Z/mZ. Define S|j>=|j+1 mod m>, zeta=exp(2pi i/m), and |h>_F=m^(-1/2) sum_j zeta^(-hj)|j>. Then S|h>_F=zeta^h|h>_F. Let P0=|0>_F<0|_F and Q=I-P0. All inverses below are on QH_m; extend them by zero on P0, not by assigning a finite value to the original seam pole.

$$
\widehat G_m=i(S+I)(S-I)^{-1}|_{QH_m},\quad
\Delta_m=2I-S-S^\dagger,\quad
\widehat\chi_m=\frac{Q+\widehat G_m^2}{2}=2\Delta_m^+.
$$

Proof: the Fourier eigenvalues are G_h=cot(pi h/m), chi_h=1/(1-cos(2pi h/m)), and lambda_h(Delta)=4 sin^2(pi h/m); chi_h lambda_h=2 for h!=0. They are real, hence G and chi are self-adjoint and chi is positive definite on Q. S and G are the same cyclic successor read in reciprocal coordinates, not independent witnesses. Equivalently

$$
\langle\psi|\widehat\chi_m|\psi\rangle
=\sum_{h=1}^{m-1}\frac{|\langle h|\psi\rangle|^2}{1-\cos(2\pi h/m)}.
$$

The marked physical-state seam and the constant spectral sector are different typed objects; the Cayley pole is at the eigenvalue 1, not a deleted position ket. This is the precise Green-function sense in which Gandalf weights a vanishing spectral gap. No timing policy follows merely from this static operator.

## GA-04 — trace, continuum and zeta bridge [DISCLOSED]

Let F_m(X)=(X^m-1)/(X-1)=prod_{h=1}^{m-1}(X-zeta^h). For any polynomial F with roots r!=1 on the unit circle, writing A=F'(1)/F(1), B=F''(1)/F(1), we have

$$
\sum_r\chi(r)=-2\sum_r\frac{r}{(1-r)^2}=-2(A^2-B-A).
$$

Indeed sum 1/(1-r)=A, sum 1/(1-r)^2=A^2-B, and chi(r)=-2r/(1-r)^2. For F_m, A=(m-1)/2 and B=(m-1)(m-2)/3. Therefore

$$
\operatorname{Tr}'\widehat\chi_m=(m^2-1)/6,\qquad
m^{-2}\operatorname{Tr}'\widehat\chi_m\to1/6.
$$

Use signed integer representatives h of the finite frequencies, one representative of the Nyquist mode if m even. Embed the finite Fourier modes in L^2(R/Z), extending by zero outside the finite band. For fixed nonzero h, chi_m(h)/m^2 -> 1/(2pi^2 h^2); for 1<=|h|<=m/2 the concavity bound sin(pi |h|/m)>=2|h|/m yields chi_m(h)/m^2<=1/(8h^2). Dominated convergence of the summable absolute diagonal difference gives trace-norm convergence to H^{-1} on mean-zero modes for H=-(1/2)d^2/dx^2. Hence

$$
\operatorname{Tr}'H^{-1}=\zeta(2)/\pi^2=1/6=-2\zeta(-1).
$$

The last equality uses the classical zeta continuation value. The finite trace was proved independently of it. This recovers the earlier inverse-Hamiltonian trace in a concrete finite arithmetic carrier; it does not prove normality or supply a gravitational stress tensor.

## GA-05 — primitive cyclotomic resolution and arithmetic place norm [DISCLOSED]

For m>1 decompose the nonconstant modes by the exact order d>1 of zeta^h. Let P_d project onto that order sector (d|m), rank phi(d). Define J_2(d)=d^2 prod_{p|d}(1-p^(-2)). Each sector is isospectral to the primitive d-th roots. Möbius inversion of GA-04, grouping roots by order and setting the d=1 contribution to zero, gives

$$
\operatorname{Tr}(P_d\widehat\chi_m)=J_2(d)/6.
$$

Also, for a primitive d-th root r,

$$
\chi(r)=-2r/(1-r)^2,\quad
\prod_{r\ \mathrm{primitive}}\chi(r)
=2^{\varphi(d)}/\Phi_d(1)^2.
$$

The product is over all primitive complex roots (conjugate equal real values are counted with their multiplicity). Proof: chi(r)=2/[(1-r)(1-r^{-1})]; inversion permutes the primitive roots, so each denominator product is Phi_d(1). The identity (X^d-1)/(X-1)=prod_{e|d,e>1}Phi_e(X) at X=1 gives d=prod_{e|d,e>1}Phi_e(1). By induction the primitive seam norm Phi_d(1)=p for d=p^k, and 1 for other d>1. This is an exact, nontrivial arithmetic-place readout of the same geometric aperture.

At a non-Archimedean place over prime p with v_p(p)=1, r of order p^k has v_p(1-r)=1/phi(p^k): it reduces to 1 in residue characteristic p, and (1-r^a)/(1-r)=1+...+r^(a-1) is a unit for p not dividing a; taking the product over conjugates gives the result. Thus v_p(chi(r))=v_p(2)-2/phi(p^k). For d not a prime power, 1-r is an algebraic unit by the norm formula, so v_p(chi(r))=v_p(2) at all finite places. For d a power of a different prime, the denominator is a unit at p. These claims are in the relevant cyclotomic number field, using algebraic place embeddings, NOT a claim that real cotangent is globally analytic over Q_p. G itself lives in the extension adjoining i if necessary. The marked seam r=1 is excluded from all of these formulas.

The prime-power case displays an exact link between circular closure and non-Archimedean resolution: the same factor 1-r controls real chart singularity and arithmetic ramification. It does not identify different embeddings, or equate place valuations with observer probabilities.

## GA-06 — line, roots of unity, lift and source-conditioned aperture [DISCLOSED finite claims; proposed operational design]

The additive integer line maps to each cyclic quotient by n -> n mod m -> exp(2pi i n/m). The map preserves successor, and multiplication by b acts by z -> z^b. On the circle this has b inverse branches for b>=2. On a finite order-m clock it has gcd(b,m) preimages on its image. Recovering the original integer requires a declared lift, winding/quotient, or a candidate window on which residues separate.

For consecutive candidates [L,L+W-1] in Z, this phase report is injective iff W<=m. Proof: a collision has nonzero difference divisible by m; if W>m use L and L+m. Combining finitely many moduli replaces m by their lcm, by the elementary divisibility criterion. For coprime moduli this is CRT. The point at the seam is a valid phase but is not a finite real coordinate; include a seam flag or mark the observation unavailable. The system of compatible mod-m readings lives in the profinite completion Z-hat, not in a single cyclic observation, and not identically in R or S^1. All readings together distinguish integers but include generalized profinite states not equal to any integer. A continuous circle lift R->R/Z has its own real topology and winding. These distinctions are load-bearing.

An exact finite aperture can be declared as (source ID, tick, orientation, clock m, viable candidate set V, chart domain, retained winding, error radius, allowed action/cost/deadline). For exact unwrapped consecutive candidates, the above width test is necessary/sufficient for phase-only recoverability. For a seam-free connected arc and bounded angular error epsilon whose entire uncertainty arc has |1-z|>=delta, chart error <=2 epsilon/delta^2. This is a sufficient calibration bound, not a necessary intervention criterion. If distinct candidate uncertainty sets intersect, do not mark the source resolved merely because a chart output is stable.

The latest-safe Gandalf stopping event is the TEMPESTIVITATIS viability event: first information state where the current action can still secure the declared goal but an admissible outcome of WAIT forfeits that guarantee. It must use observable candidate sets and actual lawful probes, not hidden-world knowledge. A chart threshold may provide a conservative alarm; it is neither necessary nor sufficient for all sources. E.g. an independently authenticated lift makes even a seam crossing harmless, while a window with W>m remains aliased far from the seam. If no lawful probe pays the cost before the deadline, return AMBIGUOUS/NOT_VIABLE.

Application to BBP: retain literal zero seed, source clock, r(n), unwrapped rational state and real tail. The completed phase obeys z_{n+1}=z_n^16. Its Cayley conjugacy transports exactly that same map; it cannot turn its 16 inverse branches into a unique source. Initial shift 16^(-N) aliases circle reports for all n>=N but not the original history. The phase-only chart is bijective on its projective domain, so cannot create new discrimination. For accelerated Collatz, an exact finite parity/valuation word requires its retained branches and original starting interval; do not identify a congruence certificate with actual termination.

## GA-07 — general relativistic carrier [DISCLOSED examples; conjectured arithmetic identification]

A proposed abstract carrier has (X, admissible causal relation, invariant I, lawful frame transformations, source-bound observation maps). The Lorentzian interval is an indefinite quadratic invariant <psi|eta|psi> with T^* eta T=eta; flat Minkowski is a particular metric, general Lorentzian metrics vary by point. Other invariant geometries and cone/causal structures need not be quadratic or even smooth. These broad categories are not all nested or necessarily physically relativistic.

For 2x2 Hermitian X=[[ct+z,x-iy],[x+iy,ct-z]], det X=c^2t^2-x^2-y^2-z^2. X -> AXA^* for A in SL(2,C) preserves det and positive semidefinite order, recovering proper orthochronous Lorentz transformations (double cover). For n>2 the same algebra gives invariant det on Herm(n) and PSD causal order, with real dimension n^2, homogeneous degree n. Congruence preserves PSD order by the quadratic form test and determinant by multiplicativity. The determinant-zero set alone is not the boundary of the future cone (indefinite singular matrices exist); specify PSD order. No experiment or carrier theorem is claimed.

In the dialogue's provisional energy mnemonic, E^2= m^2c^4 + p^2c^2 (E^2 CUCC, m^2c^4 SUCC, p^2c^2 FUCC), the invariant is the difference of energy and momentum terms, not an assertion that CUCC equals an arbitrary sum of reports. The null-rail product uv=M^2 gives reciprocal boost dilations. It is only a model of a possible source-derived invariant. Fourier duality and a common chart alone do not entail Lorentzian symmetry or a physical light cone.

## Crucible, verdict and next discriminator

- Constant source / biased irrational source: an exact circle chart, Green operator and cycloidal parameter exist without normality. Even uniform discrete roots give a divergent unscaled susceptibility average as m grows; rare near-seam modes matter. Cannot use a Haar clock as evidence of Haar source law.
- Aliased sources n and n+m: identical root, G and chi, distinct unwrapped sources. Marked winding or another modulus may split them; no unearned authentication.
- A fixed reparameterization can reproduce the rapidity clock in an arbitrary source with no meaningful cost. The brachistochrone functional is T[gamma]=integral ds/sqrt(2g0 y) only in the classical gravity model. It is not yet derived from arithmetic. If proposing an arithmetic minimizer, specify admissible paths, actual paid resources, physical vs depth vs elapsed clock, cost, and boundary conditions. Compare against a direct lookup, wait, other chart and arbitrary positive reparameterizations; do not fit cost to a preferred path.
- Source-bound next probe: freeze an actual BBP or Collatz source and independently calibrated cost/error budget. Predeclare candidate windows (including W=m, m+1), matched shifted seed aliases, seam and nonseam points, additional coprime modulus / retained lift as controls. Predict exact injectivity and bound; pass only if held-out source replay agrees with the predicted splitting and intervention preserves guaranteed viability at lower paid cost than admissible competitors. Fail on false certainty or wrong deadline; ambiguous if probe unavailable or cost model not independently calibrated. Native minimum-time principle and selected-source transfer are OPEN.
- TLICA: chart contact and toolkit-relative fiber resolution are independent of source-map adequacy; an equivalent chart adds no independence, and a large chi measures sensitivity, not truth. Source-specific probe availability and budget determine viability. No aggregate truth score.

## Claim ledger (local)

| ID | Verdict / status | Boundary |
|---|---|---|
| GA-01 | DISCLOSED | Exact projective chart and rotation; chronological lift extra |
| GA-02 | DISCLOSED coordinate and clock identities | Classical gravity and massive positive chart only; native action CONJECTURED |
| GA-03 | DISCLOSED | Nonconstant sector of the finite cyclic successor |
| GA-04 | DISCLOSED | Finite trace and stated Fourier embedding trace-norm limit |
| GA-05 | DISCLOSED | Primitive root sectors and algebraic place norm |
| GA-06 | DISCLOSED finite width and Lipschitz claims | Operational arithmetic deadline design CONJECTURED, source transfer UNVERIFIED |
| GA-07 | DISCLOSED algebraic invariant examples | Native CUCC relativistic dynamics CONJECTURED |
| Normality / Collatz / physical unification | OPEN | No status promotion |

## Validation receipt

Exact standalone SymPy rational checks executed in a separate Python runtime: primitive susceptibility trace from cyclotomic derivatives equals J2(m)/6, Phi_m(1) equals the prime-power norm for all 2<=m<=128; exact rational matrices for 2<=m<=16 satisfy C^T=-C, (Q-C^2)/2=2 Delta^+, trace=(m^2-1)/6 where G=iC. No tolerance, no digit oracle. The companion script reproduces these finite checks. These are sanity checks, not independent proof of universal arithmetic statements. Full repository provenance, unittest, observer-foundations and ordinal-report commands were NOT run in a repository checkout by this session (connector-only write path); CI and integration remain to be verified. No claims of green CI or merge.

## Continuation — Gandalf II

[Oily-macaroni action ledger (GA-08–13)](OILY_MACARONI_ACTION.md) derives the exact signed-flow cost, deadline, dual discrimination threshold, heat record, covering decomposition and selected radix-orbit reduction. [Standalone verification](verify_action.py) records exact finite checks. Native arithmetic cost and selected-source transfer remain open.

## Continuation — Gandalf III

[Selected CUCC primitive coupling (GA-14–18)](CUCC_PRIMITIVE_COUPLING.md) identifies primitive Green energy with the inverse-cycle-Laplacian action of the actual joint digit experiment, gives a signed piecewise-linear kernel and four binary aperture rails, and isolates the selected prime/complement covariance with a finite cyclic-diagonal table criterion. [Exact standalone source and countermodel checks](verify_cucc.py) include literal BBP and alternative Gaussian-clock receipts. The selected mixed decay estimate and pi normality remain open.

## Continuation — Gandalf IV

[Multi-prime whitening and irreducible CUCC resonance (GA-19–24)](CUCC_RESONANCE.md) applies Bourgain–Chang incomplete composite-modulus power sums to any fixed number of actual good prime rails. The resulting Gram bound pays every transverse mixed harmonic and all proper marginals of fixed-order joint couplings. The fixed-resolution mixed table approaches the Haar-on-fibers reference with the original common-sum law retained. Exact rational per-shell wrong-seed controls preserve all prime rails while locking the sum, and a bounded proper-order KL-closure criterion isolates a possible source-specific next attack. [Exact standalone verifier](verify_resonance.py) includes independent reference-table integration, primary/CRT/clock checks and locked-seed mutations. The common selected resonant diagonal, native closure and pi normality remain OPEN.

## Continuation — Gandalf V

[Trigonometric CUCC, oriented area and logarithmic action (GA-25–30)](TRIGONOMETRIC_CUCC.md) derives the exact real quadrature split, a one-sided signed orientation criterion for the selected primitive Green resonance, a sorted real-line evaluator, the forced projective Chebyshev map and drift-corrected cosine-return gate. The radix sine product telescopes into a logarithmic susceptibility ledger; an independent published irrationality-measure bound for pi gives a wide-window action lower bound and a rational wrong-seed height obstruction. The uniform-integrability route to R0/R1 and its lacunary countermodel identify the remaining tail estimate. [Exact standalone verifier](verify_trigonometric.py) and [raw execution receipt](trigonometric_receipt.txt) retain the finite checks. The selected orientation sign, logarithmic tail control, R0/R1 and pi normality remain OPEN.

## Continuation — Gandalf VI

[Chebyshev, the binary square and the ternary CUCC gap (GA-31–34)](CHEBYSHEV_COLLATZ.md) makes the CONVOLUTIONIS variance/journal rail an exact Chebyshev curvature, identifies the two gaps between 2^n, 3^n and 4^n in degree and derivative, compiles arbitrary marked parity-word signal evaluations into integer-harmonic Chebyshev jets, and gives the exact common circle fiber for a marked affine word. [Exact BigInt checks](verify_chebyshev_bridge.js) executed in this session. Neither Collatz termination nor selected BBP resonance cancellation follows from these identities alone.

## Continuation — Gandalf VII

[Analytic Collatz engine, signal generation and Fourier inverse basin (GA-35–39)](ANALYTIC_COLLATZ_ENGINE.md) reverses the marked Chebyshev compiler: exact polynomial parity evaluation, cube/rotation and spectral decimation execute the actual shortened Collatz rule; synchronized phase and curvature registers generate the literal convolution. The Chebyshev factor code is a reversible marked word journal. A root-of-unity projector on the signal-bank recursion generates every exact-depth positive predecessor of a fixed endpoint, with the sharp finite observation conductor stated separately. [Exact analytic-engine checks](verify_analytic_collatz.js) and [independent inverse-graph checks](verify_inverse_fourier.js) executed in this session. Universal coefficient coverage (Collatz termination), selected BBP cancellation and pi normality remain OPEN.

## Continuation — Gandalf VIII

[SUCC–FUCC reference-frame rotation (GA-40–44)](SUCC_FUCC_ROTATION.md) takes the exact adjoint of the inverse Fourier bank to obtain its compiled forward coefficient evolution, exchanges binary and ternary apertures, and constructs a common rational incidence kernel and genuinely isometric marked quarter-turn. The selected affine word also supplies a canonical reciprocal-scale boost in an auxiliary dual reference plane. The exact forward descent projector retains both rapidity and the affine signal; the negative-rapidity non-descent control x=7 distinguishes them. [Exact BigInt verifier](verify_succ_fucc_rotation.js) executed on all words through depth ten and signed coefficient maps. Universal selected descent/Collatz, physical identification and BBP normality remain OPEN.

## Continuation — Gandalf IX

[Objective CUCC limit and causal sectors (GA-45–49)](OBJECTIVE_CUCC_LIMIT.md) distinguishes the actual marked history limit from the profinite parity completion, identifies the completed Collatz-only algebra with the block algebra of weak causal components, and gives a weighted graph Hamiltonian whose kernel has one mode per component. The strong-vs-uniform descent limit and real/2-adic/3-adic cycle completion separate source identity from universal connectivity. [Exact objective-limit verifier](verify_objective_limit.js) executed in this session. Scalar center, unique zero mode, universal place agreement and Collatz remain OPEN; pi normality unaffected.

## Continuation — Gandalf X

[Total-system CUCC center, mixed moments and quadratic adelic debt (GA-50–55)](TOTAL_CUCC_CENTER.md) retains the actual transported state and signal jointly, including their covariance and all finite moment contractions. It subtracts the complete two-cycle's transported intrinsic variance to obtain an exact quadratic cycle discriminator, its signed odd/even work ledger and all-place product balance. It distinguishes finite-moment mass weights from a graph null-mode measure, and supplies a bounded total-defect observable equivalent to the remaining objective Collatz limit. [Exact total-center checks](verify_total_cucc_center.js) and [quadratic work checks](verify_cucc_quadratic_work.js) executed in this session. Native physical center of mass, universal defect decay and BBP transfer remain OPEN.

## Continuation — Gandalf XI

[Signed Collatz activation, Hurwitz finite parts and the arithmetic square (GA-56–61)](NEGATIVE_ACTIVATION.md) constructs actual positive/negative support rays from marked periodic rational anchors, reads the exact integer-cycle seam via the Hurwitz-zeta and circle inverse-Hamiltonian gap, and recovers the square of the periodic denominator from its reduced rational denominator. It retains the signed center atom in the full polynomial finite-part ledger and derives a bilateral finite-word rescue and a source-height/valuation gate for negative shadows. The latest QUADRATURAE denominator and discriminant work is a read-only donor. [Exact word/activation verifier](verify_negative_activation.js), [independent finite-difference boundary controls](verify_activation_boundary.js), and [Python residue holdouts](negative_activation_holdout.py) retain the executed checks. The selected positive cycle and escape estimates, universal Collatz and BBP normality remain OPEN.
