# PRINCIPIA SYNCHRONIAE ARITHMETICAE
## Native phase synchronization, reciprocal kinetic metric, and redshift-resolved arithmetic atom spectroscopy

Research-only, additive, stacked on **PRINCIPIA CYCLOTOMIAE RECIPROCAE** (CR, draft #1022, head `42ec14159eabe704d97305109a5663730a21ff6c`, tree `e1b43a81088525a3c6ea2b66c3622dd81a4333ff`). Its parent IR #1019 constructs the marked null-information CUCC seed. No historical defaults or theorem statuses changed.

### Hole contract

**Steelman.** A fixed completed causal carrier may be seen through a moving observer whose finite spectral readout exhibits reciprocal phase correction and redshift. A recursively enlarged atom observed through a proportionally enlarged clock may have the same local line spectrum as a smaller atom. It is the *metric of observation* that changes, not necessarily an invariant energy of the carrier. Identify the exact source correction and the compensating metric; separate exact equivalence of local readouts, exact source identification, and asymptotic universality. No physical cosmological constant, Planck scale, observer velocity, or Einstein equation is assumed.

**Target / scope.** All integer n>=0, k,g>=1, all signed rational lifted harmonics h, exact canonical Duck source (four marked lanes), its IR measure resolvent, the authentic IG/RG 1/16-shifted lag block and Gamma law, and the NG Aphex all-mode Green kernel. For finite probes the omitted future is one shared signed/labeled source fiber, not reset at a block boundary. For kinetic transport retain the bilateral RG port bank and raw Gamma gauge. For normality use only the actual chronological lag sequence, not a freely resampled population. Explicitly separate a metric on a clock quotient from an invariant metric on its marked lift.

**Acceptance.** (i) derive the complete signed measure-valued SUCC/FUCC phase correction and exact Gamma mass/Mellin joining; (ii) prove co-transported kinetic invariance on its stated domain with a mutation that fails; (iii) characterize both exact tick indistinguishability and the full Gamma readout's ability to split it, plus rigorous asymptotic indistinguishability envelope; (iv) find a true normality-equivalent selected Aphex condition without confusing phase locking or universal Gamma profile with normality. No finite diagnostic is the missing asymptotic estimate.

**Sources.** [Duck](../../../observational_succ/duck_bbp.py), [IR pole resolvent](../principia_redistributionis_informationis/POLE_CONSTRUCTION.md), [IR exact boundary and near-source controls](../principia_redistributionis_informationis/README.md), [IG](../../2026-12-23/principia_interstitii_gamma/probe.py), [RG](../../2026-12-23/principia_reciprocitatis_geometricae/probe.py), [NG](../../2026-12-23/principia_nexus_geometrici/probe.py), [CT tomography](../principia_consensus_tomographiae/tomography.py), [CR](../principia_cyclotomiae_reciprocae/README.md). [Main frontier](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md) separates the native normality spine from the selected Riesz inequality. No new claim about either frontier beyond the explicit equivalence below. Pinned blob list in SOURCE_BLOBS.txt. The parent Gamma chart has a factor 1/16: ignoring it would change the phase correction by sixteen.

## SA-01 — The phase exchange is the authentic Gamma transfer measure, not just a matching scalar

Put b=16, t in [0,1], lane marks (d,c)=(0,4),(3,-2),(4,-1),(5,-1), mu_d=c t^d dt, M(t)=t^8 and Q(t)=M(t)/b. (Here Q is a multiplication function, not the rational-number notation in the code.) The IR solutions are

    nu_d = mu_d/(b-M),
    S_{d,n}=(1-Q^n)nu_d,  F_{d,n}=Q^n nu_d.

Their complete marked sum is nu_d. Write the **parent IG/RG normalization** for raw fields as

    u_{d,n}=b^(n-1) S_{d,n},   f_{d,n}=b^(n-1) F_{d,n},
    x_{d,n}=u_{d,n}+f_{d,n}=b^(n-1)nu_d.

For canonical Duck's full scalar U_n,T_n,X_n, the integrals summed over d are U_n/b,T_n/b,X_n/b respectively. This applies at n=0 too (the accrued field vanishes). Set L_{d,n,k}=u_{d,n+k}-u_{d,n}, H_{d,n,k}=f_{d,n+k}-f_{d,n}, C=L+H. The one-step lag recurrence follows by subtraction of the native source update

    L_{d,n+1,k}=b L_{d,n,k}+(M^(n+k)-M^n)mu_d/b,
    H_{d,n+1,k}=b H_{d,n,k}-(M^(n+k)-M^n)mu_d/b.

For B_g(y)=sum_{j=0}^{g-1} b^(g-1-j)y^j, iterate g steps. Define the *signed marked transfer* measure

    lambda_{d,n,k,g}=(1/b) M^n(1-M^k) B_g(M) mu_d.

Then, exactly on the full four-lane measure space,

    L'=b^g L-lambda_d,   H'=b^g H+lambda_d,   C'=b^g C.

With q=h/b^g, co-transport the phase functional rather than freezing its coordinate:

    q L' - h L = -q lambda_d,
    q H' - h H = +q lambda_d,
    q C' - h C = 0.

These are signed measure equalities, including the individual negative lanes. Integrate any bounded Borel function (or any integrable moment with the appropriate signed total variation); the reciprocal identity survives. In particular on x=-log(t), the sum of lambda_d is

    d lambda(x)= e^(-a x) P(e^(-x))(1-e^(-8k x)) B_g(e^(-8x)) dx / b,
    a=8n+1,   P(t)=4-2t^3-t^4-t^5.

Exactly the positive RG source density from IR-00 §5, because P>=0. Under the original lane decomposition, P is still the sum of all four signed terms. Its mass M_0 is negative IG's actual signed block A_{n,k,g}; no fitted phase or artificial source. Define the authentic calibrated Gamma multiplier

    R(omega) = integral (a x)^(i omega) dlambda / M_0,  omega real.

The complex Mellin image of the SUCC transfer is -q M_0 R(omega) and of FUCC is +q M_0 R(omega). At omega=0 these are the real lifted phase-argument corrections (in turns; multiply by 2 pi for radians). At nonzero omega they are complex response **coefficients**, not automatically real phase angles. This is the source-native intertwiner of the entire linear exchange, not a claim that the result is an EHHS wavefunction or that CT's prepared-state spectral distribution has been identified with empirical circle phases. The integer moment tests p=0..3 use exact factorial-integrals and keep per-lane, per-tick signs.

**Composition:** lambda(n,k,g+j)=b^j lambda(n,k,g)+lambda(n+g,k,j) by B_{g+j}=b^j B_g+y^g B_j. Consequently the normalized corrections add under the harmonic transport. Inverse transport requires the exact marks. The complete phase is constant even with any compatible common omitted future; do not set it to the center estimate.

**Stationarity vs oscillator.** For h>0, the summed SUCC lag phase correction is strictly negative and the FUCC correction positive (reverse signs for h<0). Exact raw source lag mass is positive and decreasing in age at fixed k,g. Thus this is a reciprocal phase-tracking law; the co-transported real argument is not an alternating oscillator merely because the plotted complex response may wind. Actual oscillatory feedback, a physical standing wave, or a damping equation is NOT derived. The fraction q is in the lifted dual Z[1/16] if h starts there (or a declared real/rational lift more generally), not an ordinary character of R/Z unless integral. Dropping the integer deck gives the explicit noninteger phase mutation in receipt.json.

**Complete carry.** For a finite canonical source cut J>=n+k+g let A_J=sum_{j<=J} b^-j r_j and A=A_J+epsilon from IR, 0<=epsilon<=b^-J r_(J+1)/15. The omitted common coefficient in the parent lag complete coordinate is (b^(n+k)-b^n)/b; in the successor this is multiplied by b^g, exactly compensated by q. Its contribution to the *complete phase itself* is still h(b^(n+k)-b^n)epsilon/b. We record it, all four signed lane remainder intervals, the original lane marks and the raw center decks. The proof is for all epsilon compatible with the source; finite intervals never certify a false exact phase. The source grammar uniquely selects epsilon in its inverse limit. Unknown future spectra and the physical clock remain separate open objects.

## SA-02 — Arithmetic kinetic rigidity, not an infinite-mass artefact

There are two distinct metrizations of the same one-tick observation.

On the D-cycle, the character h gives the turn h/D (mod 1) and order D/gcd(D,h); the normalized counting inner product and CR reciprocal Green imply the kinetic operator H_D=(D^2/2)(2I-S-S^-1), with eigenvalue

    lambda_D(h)=2 D^2 sin^2(pi h/D).

At fixed signed h, refinement D->L D redshifts the *local phase increment* by L without changing the unwrapped gradient 2 pi h. In fact lambda_D(h)<=2 pi^2 h^2 and tends to 2 pi^2 h^2 as D grows. For 0<|h|<D/2, the exact sinc calibration lambda_D(h)/sinc(pi h/D)^2 gives this continuum eigenvalue; sinc(x)=sin(x)/x. This calibration requires the unwrapped harmonic; it is not recoverable from a wrapped tick phase alone. At a fully aliased nonzero h the discrete eigenvalue can vanish and the division is undefined. Retain those marks; do not divide by zero or declare their energy physically absent.

**RG bilateral kinetic lift.** The source/phase cocycle of SA-01 acts by a diagonal unit-modulus rotation on each signed primitive port (u,d), u integer nonzero not divisible by b, d integer; h=u b^d. RG's raw Gamma coefficient gauge is G_{n,k}=n!(n+k)!. Its exact transport is

    v'_(u,d-g)=(G_{n,k}/G_{n+g,k}) exp(-2 pi i q M_0) v_(u,d).

The additional explicitly declared phase rotation is the SA-01 SUCC correction (FUCC has conjugate rotation); one may equivalently work in the compensated phase frame without it. This is a diagonal phase lift of the proved measure cocycle over the inherited RG shift. It composes because the corrections add and Gamma factors telescope. Distinct source excitations or a different preparation are not claimed to be this passive transport.

Use the continuum arithmetic kinetic operator of the SUCC circle H=-1/2 d^2/dx^2 (unit-period x) on the invariant harmonic h*=u b^(n+d). On the bilateral bank define

    K_n(v) = 2 pi^2 sum_(u,d) |u b^(n+d)|^2 |G_(n,k) v_(u,d)|^2.

Domain: complex banks with finite gauged l^2 norm and finite above quadratic form; finite support is the executable domain. This assigns a form on the signed marked lift, **not** the physical EHHS energy of the empirical phase field. At n+g,d-g the invariant h* is exactly unchanged and the Gamma-gauged modulus preserved. The map is a weighted form isometry with explicit inverse; it preserves the form domain, and K_{n+g}(v')=K_n(v). Orthogonal split into d>=0 readout and d<0 memory gives exact total K=K_read+K_memory. No negative-depth or signed coefficient deletion. A fixed uncalibrated raw Gamma bank norm or fixed coordinate h need not be conserved. The code stores rotations in exact turns separately from exact complex rational coefficients, with composition and modulus proof (not floating evaluation).

**What fixes the metric?** Only relative kinetic normalization is forced by this port transport: for diagonal forms sum w(n,u,d)|v|^2, invariance iff w(n+g,u,d-g)/G_(n+g,k)^2 = w(n,u,d)/G_(n,k)^2. Every nonnegative function of the invariant u,n+d is allowed. The above quadratic is selected by matching H on the declared unit-period circle rail at n=0; this is an explicit model calibration, not deduction of a unique physical action scale. No equality to the finite-difference NG chord kinetic is assumed: IG establishes a local |t|-cusp, so an unrenormalized second-order chord quotient is not this quadratic. That physical joining remains open. Likewise a divergent raw coordinate or arbitrarily large conductor does not imply a divergent invariant energy.

## SA-03 — Arithmetic atomic spectroscopy: exact quotient twins versus complete source discrimination

### A. Same tick angle, different calibrated metric

For two marked atoms (h,D),(h',D'), equality of ALL integer-tick scalar character responses is equivalent to h/D=h'/D' mod 1: necessity by tick 1, sufficiency by taking powers. Their reduced order agrees, and the exact collision class is the reduced rational angle plus all lifts and integer windings. In particular (h,D)->(L h,L D) preserves the whole local tick spectrum and order, while (h,D)->(h,L D) gives a different redshift (same continuum harmonic, finer sampling). This is the mathematically precise scope of the author's larger-redshifted/smaller-unshifted atom intuition.

For the first transformation and nonzero tick eigenvalue,

    lambda_(LD)(Lh)=L^2 lambda_D(h),   w_(LD)(Lh)=L^-2 w_D(h).

Here w=1/lambda is CR's nonzero reciprocal Green weight. Thus an exactly equal local line does NOT identify the kinetic normalization; missing D changes the inferred metric. Both forms agree if the local Hamiltonian is divided by the square of its own clock scale; this is a choice of units. A pseudometric on the marked atoms induced by circle distance of h/D has nontrivial zero-distance fibers. Keep the full marks (h,D, winding, order) and the refinement aliases/constant from CR; do not call the many-to-one quotient a bijective causal map. This is an arithmetic observation metric, not spacetime curvature.

### B. Exact native Gamma law resolves the scale ambiguity

Let an uncalibrated observer measure z=s x, s>0, of the native probability dlambda/M_0. The density after normalization is, up to a positive scalar,

    exp(-a z/s) P(exp(-z/s)) (1-exp(-8k z/s)) B_g(exp(-8z/s)).

It is a finite signed exponential polynomial, positive on z>0. Equality of full log-Mellin characteristic functions E[z^(i omega)] for all real omega implies equality of these probability laws by uniqueness of the Fourier transform of log z; conversely equality of laws gives equal responses. (No finite-frequency or finite-n tomography claim.) Equality of the densities a.e. is equality everywhere by continuity.

As z tends to infinity, the first exponential rate is a/s; the first subleading exponent is (a+3)/s because k>=1 and B_g begins at rate zero then 8. Its relative coefficient is -1/2, independent of k,g. Distinct finite exponential rates are linearly independent (remove the leading term at infinity and repeat). Therefore equality of full densities identifies both leading rate and this **first rate gap** 3/s, hence s and a, and then n. Removing the known factors exp(-a z/s) and P(exp(-z/s)), equality up to the leading coefficient identifies the polynomial (1-y^k) B_g(y), y=exp(-8z/s). Its k roots on the unit circle and g-1 roots on the circle of radius b are disjoint: B_g(y)=(b^g-y^g)/(b-y), with the removable root y=b excluded. Root counts recover k and g, including g=1. Thus on the exact marked family, full normalized Gamma spectroscopy identifies (n,k,g,s), even without the mass. Retaining original signed lanes additionally records source identity/orientation; no assertion that arbitrary unmarked measures, nonnative source grammar, or a finite list of probes can be separated by this argument. CT's finite alias obstruction is respected.

This is a real distinction between a single tick rail and the authentic multi-rate pole source. It is not evidence that microscope photons or GR measure these arithmetic atoms.

### C. Rigorous asymptotic near-twins: a universal Gamma profile with explicit debt

Use the RG rectangle probability pi_R on c=8j+u+v, with marks j=0..g-1, d=3,4,5, u in [0,d], v in [0,8k] and weight b^(g-1-j) times (2,1,1). Normalize by total rectangle volume V. Let Cmax=8(g-1)+5+8k. The calibrated z=a x density becomes the normalized rate mixture

    p(z)=p0(z) L(z)/Z,
    p0(z)=z^2 exp(-z)/2 (Gamma(3,1)),
    L(z)=E_R exp(-c z/a),
    Z=E_R (1+c/a)^(-3) = 8 a^3 M_0/V.

Since exp(-Cmax z/a)<=L(z)<=1 and Z<=1, min(p,p0)>=p0 L pointwise. Hence the exact total variation bound

    TV(p,p0)<=1-Z<=1-(a/(a+Cmax))^3.

It follows for every real omega, simultaneously, |R(omega)-Gamma(3+i omega)/2|<=2(1-Z). No asymptotic quadrature or empirical normality input. For fixed k,g as n grows (or more generally Cmax/a->0) all these readouts become arbitrarily close to the same Gamma characteristic, even though their exact full laws remain distinct by SA-03B. Two native charts have TV distance <= the sum of their two bounds by the triangle inequality. The bound can be weak for moving k,g; **do not use fixed-lag asymptotics in near-horizon regimes without paying Cmax/a**. All marks, exact mass and normalized rate moment defects remain in the packet. This is a quantified notion of approximate rather than exact indistinguishability.

The calibrated log coordinate has an exact spectral spread identity as well. Tilt the rectangle probability by (1+c/a)^(-3)/Z, call the result pi_tilt. Conditional on c, z has Gamma(3,rate 1+c/a). Equivalently take Y~Gamma(3,1) independent of the tilted c, and z=Y/(1+c/a). Therefore

    E log z = psi(3) - E_tilt log(1+c/a),
    Var(log z) = psi_1(3) + Var_tilt(log(1+c/a)),
    psi_1(3) = sum_{j>=0} (j+3)^(-2) = pi^2/6-5/4,
    0 <= Var_tilt(log(1+c/a)) <= [log(1+Cmax/a)]^2/4.

The first two identities follow by independence and differentiation of Gamma moments; the last by bounded-range variance. The value psi_1(3) follows from the convergent logarithmic Gamma derivative series (equivalently remove the first two terms of zeta(2)). This is a centered Mellin-generator quadratic on the literal positive mixture: -d^2 log|R(omega)|/domega^2 at zero. Pure scalar redshift adds a constant to log z and leaves this spread invariant; the actual shift of native rate mixture adds the explicit nonnegative debt. It need not be the circle kinetic K_n in SA-02, still less the physical stress tensor. This is a candidate spectral analogue of a universal reference value, **not** a cosmological constant, vacuum energy density, or evidence for pi normality. Native Gamma universality follows locally from the pole/lag zero of order two, not from globally uniform digit statistics.

## SA-04 — The actual selected redshift uniformity criterion

Let X_n=b^n A be canonical completed Duck phases, reduced mod 1 only for this explicitly declared ordinary-character observable. (In the parent lag chart X_n/b=X_(n-1) for n>=1, so a one-tick change of starting index recovers the same asymptotics.) For ANY one fixed k>=1, write

    y_n = X_(n+k)-X_n = (b^k-1) X_n,
    mu_N = N^-1 sum_{n<N} delta_{X_n mod 1},
    eta_(N,k) = N^-1 sum_{n<N} delta_{y_n mod 1}.

Both empirical distributions shift under the radix map up to a single endpoint replacement. Define the NG/BE unweighted-chronology all-mode Aphex transverse Gram using precisely m=b (not an arbitrary lag-dependent chart size):

    J(eta)=integral B2(x-y) d eta(x) d eta(y)
          =sum_{h!=0} |hat eta(h)|^2/(2 pi^2 h^2),
    T_b(eta)=J(eta)-b^-2 J((b)_*eta)
            =sum_{h!=0, b not divides h} |hat eta(h)|^2/(2 pi^2 h^2).

This is NG's transverse kernel, not a newly chosen phase averaging function. Since the transported y-list replaces only its first term by the successor endpoint, and B2 has range length 1/4, at most 2(N-1) off-diagonal terms change. Thus exactly

    |J((b)_*eta_(N,k))-J(eta_(N,k))| <= (N-1)/(2N^2),
    |T_b(eta_(N,k))-(1-b^-2)J(eta_(N,k))|
           <= (N-1)/(2b^2 N^2).

No stochastic approximations. The same bound holds for every finite completion A_J. Thus T_b->0 iff J->0 iff eta_(N,k) tends weakly to Haar (positive summable Fourier weights + Weyl/density of trigonometric polynomials).

**The fixed-lag equivalence is two-sided.** If pi is base-b normal (equivalently A=pi/b normal by finite shift), then mu_N->Haar and eta_(N,k)=(m)_*mu_N->Haar for m=b^k-1, as multiplication by the nonzero integer m sends Haar to Haar. Conversely suppose eta_(N,k)->Haar. Every weak accumulation point mu of mu_N is invariant under multiplication by b, by telescoping continuous tests, and satisfies (m)_*mu=Haar by continuity of the multiplication map. Such a mu must be absolutely continuous relative to Haar: for any Borel null set E, its image under the finite covering x->m x is null (split the circle into finitely many injective Lipschitz charts), and mu(E)<=mu(m^-1(m E))=Haar(m E)=0. The Riemann-Lebesgue lemma then gives hat mu(h b^j)->0 for h!=0, while radix invariance forces hat mu(h)=hat mu(h b^j). Hence mu=Haar. Compactness and uniqueness of accumulation points give mu_N->Haar. In particular, for any single fixed positive lag k,

    pi base-16 normal <=> T_16(eta_(N,k)) -> 0 as N -> infinity.

**Where the new obligation lies:** prove selected chronological Aphex transverse decay for one fixed k, with all chronology and source conditions, not only moving-frame co-transport phase equality, local Gamma universality, or averaged auxiliary charts. This is a source-specific normality-equivalent reformulation of Weyl, not a proof of the required decay. The missing bound is genuinely a global empirical cancellation inequality, distinct from the audited Riesz bank bound. The inverse implication uses radix invariance critically; uniformity of a pushforward of an arbitrary one-off measure is insufficient. A uniform 16-grid even gives T_16=0 but its 16-push collapses to a point; it does not meet the longitudinal limit hypothesis.

If pi is normal, then every fixed ordinary lag harmonic sees asymptotically uniform phases. More generally for several fixed k the joint lag vector has limiting Haar pushed onto the one-dimensional subtorus x->((b^k-1)x)_k, NOT independent Haar in the full product. Thus there are exact resonances even under normality. Arbitrary n-dependent frames, moving selection windows, and co-transported fractional h_n are outside this conclusion. Uniformity of physical redshifts in all directions is not deduced.

**Finite certified receipt:** Use a common finite pole cut J, A_J, epsilon as in SA-01. Each lag center y_(n,J)=m b^n A_J has error coefficient m b^n, so error <=m b^n epsilon_max. J has pair Lipschitz constant giving error <=2 mean row error. For NG kernel slope bound (b-1)/b, transverse error <=2(b-1)/b mean row error. Store exact intervals, shifted budget, source journal and the common unknown. These charts are small deterministic checks of the identity, not estimates along the required infinite limit.

## Crucible / verdict / unresolved ledger

- The zero-seeded source plus correct analytic FUCC boundary is not an all-zero stream (IR). An exactly synchronized but inadmissible homogeneous rival X_n=0, T_n=-U_n has the SAME source correction/Mellin law, yet maximal locked-circle Green. It fails the positive terminal FUCC boundary, recorded explicitly. This kills any claim that phase exchange by itself forces typicality, without treating it as an admissible native rival.
- For arbitrary locked populations, T_16=(1-16^-2)/6. Uniform finite grid T_16=0 is a useful one-chart negative control, not a certificate of longitudinal convergence. IR's rational near-source rivals remain distinct from the exact pole grammar.
- Deck loss, Gamma gauge omission, missing negative depths, and changing the calibrated metric on a tick-equivalent atom each have exact failure receipts. Finite Gamma moment/phase probes do not prove infinite completeness; full-function source signature separation is a different claim from finite state tomography.
- **OPEN:** source-specific T_16 selected decay, cofinal control when lag/block grow with n, derivation of physical time and EHHS stress, identification of a naturally prepared state whose operator spectral law is the actual empirical lag law (not a metric selected independently), and dynamical feedback/standing-wave conditions. No independent effective cosmological constant or quantum/gravity equivalence has been established.
- All proofs above use explicit source/boundary choices. Unknown-unknown carry means the omitted source interval, each signed lane, signed harmonic, deck, refinement alias, unobserved port, and unproved cross-domain identification are not equated to zero. It cannot certify information outside a declared mathematical domain. The next discriminating lamp is to use the actual four-pole/Mellin phase transfer, not its asymptotic scalar profile alone, to bound the selected chronological T_16 while retaining the moving near-full-conductor character sectors. A successful estimate must resist locked and near-source controls and survive the native source grammar, not just reproduce the universal Gamma envelope.

See [CLAIMS.md](CLAIMS.md), [VALIDATION.md](VALIDATION.md), [receipt.json](receipt.json) and `python research/2026-12-24/principia_synchroniae_arithmeticae/probe.py`. No merge or historical status promotion.
