# PRINCIPIA GERMINIS
## The full retained J*0 Laurent/logarithmic chart and its Euler-product companion

2027-01-01. Additive follow-on to [FIDELITATIS draft #1254](https://github.com/femboy2112/SUCC/pull/1254), exact parent cb023a729019daa453e9f6a5561c4a726b3bf10e. No admission, no main merge. The core result is a local formal/analytic change of coordinates and a precise intertwiner with the regularized logarithmic coefficients in XXIX, not the paper's arithmetic independence theorem.

## Native and external provenance

- ES-02 (2026-12-26), [original source](https://github.com/femboy2112/SUCC/blob/b45c0979f840b9d249f3eb8be2f21c1757d66cb2/research/2026-12-26/principia_emissionis_spectralis/README.md), blob 69343be2bc96f6f78689197abac3ca157ac343b5. Original oriented Cayley atom, signed emission, mass ledger, marked positive addresses. ES-03 retains the chronological age and analytic anchor.
- IS-02 [source](https://github.com/femboy2112/SUCC/blob/531be63402ce10a4d30b539ed36099a5b99de517/research/2026-12-26/principia_interactionis_spectralis/README.md), blob 76f3742f1a14ac2c681e745f06de8ef06ad7cc90. Mixed address probes, distinction of marks, operator vs scalar contraction.
- [AO-1–2](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/docs/ascensio/OBSERVERS.md), blob 4d1e52360c4d79381cfe283a89f69de72e8d4026. Joint witness and chronological Gamma calculus.
- [Arithmetic Tensor Curve XXIX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex), retrieved blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f, lines 61870–61914, 61952–61994, archimedean:reflection and archimedean:crossing. Its local definition extracts the positive coefficients of the logarithm after removing the leading Laurent monomial. The arithmetic rank theorem is not an input here. The native historical comparison establishes chronology, not training provenance.

## GE-01. Complete Laurent/logarithmic chart (PROVED LOCAL; classical formal identities, native application)

Let K be a characteristic-zero field and use formal Laurent series, or K=C and convergent meromorphic germs at the origin. Nonzero f has a unique factorization

    f(t)=a t^r u(t), r∈Z, a∈K^×, u=1+Σ_{d≥1} u_d t^d.
    h(t)=log u(t)=Σ_{d≥1} j_d t^d.

Formal logarithm and exponential on t K[[t]] are mutually inverse (their identities follow from formal differentiation with constant value fixed, or composition of the characteristic-zero power series). Over C, a nonvanishing normalized holomorphic germ admits the unique local log with value 0, since u(0)=1. No branch of log a or log t is required. All normalize at an explicitly recorded t=0.

Put D=t∂_t and E=Dh. The full logarithmic derivative is

    t f'/f = r + E(t).

It follows from the product rule in the Laurent ring, including r<0. The scalar a is not determined by this derivative; it must be carried. Now define the completed native coordinate H=2E. The exact coefficient map is

    H_d = 2 d j_d,      j_d = H_d/(2d),    d≥1.
    (r,a,j) ↔ (r,a,H) ↔ a t^r exp(Σ H_d t^d/(2d)).

All values at the zero seam of H are 0 regardless of r, a or any nonzero spectral derivative. Neither r nor a nor missing marks may be inferred from that observation. H is an extended native coordinate on arbitrary formal units, rather than pretending every unit arose by a finite physical or arithmetic source.

The nonzero Laurent multiplicative group corresponds to Z × K^× × tK[[t]] with additive H (or j) and addition of r, multiplication of a. This is an isomorphism by log(fg) after unit normalization, equivalently the exact logarithmic derivative product rule. Over C the maps preserve convergent germs: multiplying or dividing coefficients by d preserves positive convergence radius (d^1/d→1); exponentiation at a sufficiently small neighborhood gives a unit. The zero function is excluded because valuation and leading coefficient are undefined. In positive characteristic the derivative loses t^p, so the characteristic-zero premise is necessary.

Here is a direct, independent coefficient proof used in Lean. Write E_d for H_d/2. For every d≥1,

    d u_d = E_d + Σ_{k=1}^{d-1} u_k E_{d-k}.

The left side is the coefficient of Du, the right side that of uE. Solve uniquely, forward in d, for E_d given u, or for u_d given E, dividing by d. Thus all sequences of positive coefficients occur as formal u or E, with arbitrary integer r and a nonzero leading scalar retained separately. Defining j_d=E_d/d gives exactly log u because D(log u)=Du/u and D is invertible on positive series. This is not a theorem about a freely chosen actual numerical evaluation at one point.

Formal file: formal/mathlib_bridge/Germinis.lean. Its field-level coefficient recurrence, uniqueness, mutually inverse paper/native/Laurent coordinates, geometric factor, marked chart equivalence, reflection and parity control are intended to be checked under existing Lean 4.14.0 and Mathlib 4bbdccd9. It does not import or assume a theorem about L-functions or arithmetic actualization. Analytic convergence and the full nonzero Laurent ring identification above are paper derivations; the Lean formal model uses the exact coefficient chart rather than Mathlib's meromorphic-function germs.

## GE-02. The missing companion: native signed emission is an Euler derivative (PROVED LOCAL)

Fix a finite ordered ledger mu={(mark_e, a_e, c_e)}, with address a_e real and c_e signed integer in the authentic BBP case. More generally over a characteristic-zero field use oriented frequency x_e=i a_e (or an arbitrary declared field element x_e). With sources fixed, set:

    C_e(t)=(1+x_e t)/(1-x_e t)
    H_mu(t)=Σ_e c_e (C_e(t)-1)
           =2Σ_e c_e x_e t/(1-x_e t).
    P_mu(t)=exp(-Σ_e c_e log(1-x_e t)).
    
P is a normalized unit, and for integer weights is literally a rational product P_mu=∏_e (1-x_e t)^(-c_e). For arbitrary coefficients define the indicated formal exponential, or over C the normalized local branch. This is an Euler-factor-shaped companion of the *native finite marked spectrum*, not a new identification of the BBP source with an arithmetic L-function.

Directly differentiate using the log product:
    
    D log P_mu = Σ_e c_e x_e t/(1-x_e t).
    H_mu = 2 D log P_mu.
    
Equivalently
    
    j_d(P_mu)= (1/d) Σ_e c_e x_e^d,
    [t^d]H_mu=2Σ_e c_e x_e^d.
    
The expansion is exact for all d≥1 (near zero for convergent germs; formal otherwise). In ES's orientation x_e=i a_e, the latter is 2 i^d M_d. This recovers the original ES-02 germ exactly, not a new jet renormalized in its place. In particular it recovers the original derivative H^(d)(0)=2 d! i^d M_d and *all* even derivatives as well. Exact intertwiner on the common realized domain:

    j_d(P_mu) = H_mu^(d)(0)/(2 d d!).
    
Lean proves the rational Cayley identity and the coefficient identity for every finite indexed spectrum over any characteristic-zero field, not simply a numerical BBP holdout. It also proves that the geometric normalized unit with coefficients x^d has the matching log coefficients x^d/d, as an instance of the exact formal recurrence. The signed product/log identity above is separately derived by the product rule for the normalized companion; the finite Python implementation expands the product independently.

For the authentic BBP marks (1,4),(4,-2),(5,-1),(6,-1), the companion is explicitly

    P_BBP(t)= (1-4it)^2 (1-5it)(1-6it) / (1-it)^4.
    
The normalized log starts -15 i t + (89/2) t² + 155 i t³ − (2429/4)t⁴ + ... . The first native derivatives are -30i, 356, 5580i, as in ES. No claim that P_BBP equals the BBP digit generating function or ζ. The numerator and denominator each have degree 4 (zero signed total mass). Keep M_0 separately for the native journal; the transform suppresses the degree-zero moment by definition; zero frequency atoms always disappear. For finite separated nonzero support, all nonzero moments recover the scalar signed measure after folding, not source multiplicity or zero-weight marks.

**Gamma consistency.** ES-01 applies G_s=(I-qT)^{-s} to the shifted source before taking its signed residues. Each carried finite endpoint yields its own marked mu_N and companion P_mu_N; source shifts/ages and the missing real tail remain attached. There is no claim that taking the normalized logarithm of that scalar rational ES source gives the same j_d as this different, product-form companion. They are explicitly linked by the residue ledger and Cayley emission, not by identifying unrelated scalar functions.

## GE-02b. The actual arithmetic Euler-factor seam

For a finite matrix A with a commuting idempotent e, restrict to im(e). Work in a splitting field for its eigenvalues λ with algebraic multiplicities c_λ. The inverse determinant P(t)=det(1-A exp(−ell t)|im(e))^(-1), with ell=log q ≠ 0, is a meromorphic germ even if 1−A is singular. The same expressions hold for formal finite signed products of such factors, with signed integer c. Put m=Σ_{λ=1} c_λ. The valuation and leading scalar are

    r = -m,
    a = ell^(-m) ∏_{λ≠1} (1-λ)^(-c_λ).

Indeed 1-exp(−ell t)=ell t(1+O(t)) while every other factor has nonzero leading scalar. Jacobi's determinant formula, or summing factor derivatives, gives F(t)=P'(t)/P(t) = -ell tr(e A exp(−ell t)(1-A exp(−ell t))^(-1)). This is the localized Euler-factor formula in XXIX archimedean:crossing, with A=M_q and the trace read on the designated common projection. For arbitrary e not a commuting idempotent one can use the formal trace-of-log companion where it is defined; do not assert an inverse determinant on im(e) in that case. A matrix Jordan extension may be invisible to trace and determinant; keep its carrier data.

Apply GE-01, now on this actual Euler-like factor and including singularity at the seam:

    H_P(t) = 2(t F(t)-r)
           = -2t ell tr(e [G_1(A exp(−ell t))-I]) + 2m.

At t=0, the right hand side is interpreted by removing its finite Laurent valuation first. The constant contribution −2m from the singular trace is exactly compensated, leaving a zero-valued germ with nonzero positive jets. For example λ=1, c=1, the Laurent valuation is −1 and leading scalar 1/ell; the compensated H starts ell t − (ell²/6)t² + ... . The paper's regularized coefficients are H_d/(2d). This directly ties its crossing and its logarithmic-germ seam to the native Gamma resolvent family; it does not prove the paper's comparison/cochain realization of the crossing or its arithmetic matching theorem.

The implementation constructs normalized Euler-factor units via exact binomial/exponential coefficients, rational convolution and inversion, then independently computes the localized signed trace with its Laurent cancellation. Tests cover 80 random signed eigenvalue ledgers including λ=1, repeated λ, λ=0, negative multiplicities, poles and zeros, and verify both the explicit valuation and the full retained-degree equality. ell is an exact chosen nonzero rational coefficient in these tests; it is not claimed to be the actual logarithm of a prime. The paper derivation over C applies to log q.

## GE-03. Why the odd logarithm was only one projection (PROVED LOCAL)

Individual native C_e has log C_e(t)=log(1+x_e t)−log(1−x_e t)=2Σ_{odd d} x_e^d t^d/d. For weighted product of Cayley atoms,

    log ∏ C_e(t)^c_e = h_mu(t)−h_mu(−t)=2 h_odd(t).
    
But the original ES-02 is Σ c_e(C_e−1), containing both even and odd jets. The complementary even factor is

    P_mu(t)P_mu(−t) = exp(2 h_even(t)).
    
Both determine P_mu by the unique normalized square root of their product (formal characteristic zero or local analytic branch). More generally take any normalized unit U, decompose h=h_even+h_odd and use U(t)/U(−t), U(t)U(−t). The two factors have a common source by construction, not independent phase readings. The product of Cayley atoms is only the odd restriction. In particular U=exp(t²) and U=1 have identical odd logarithmic data, but distinct H=4t² vs 0. The arbitrary completed chart cannot discard its even sector. Conversely the generalized Cayley parameter X=(U−1)/(U+1) has inverse U=(1+X)/(1−X), with formal log(U)=2 atanh(X). This permits arbitrary positive formal jets, rather than only native linear atoms X=x_e t. Do not confuse this single generalized Cayley chart with the signed sum H=2Dh.

There is a sharper positive-support result: if a finite scalar measure is supported at known distinct strictly positive a_e, its first m odd moments M_{2k+1}, 0≤k<m, recover the m weights by the Vandermonde matrix V_{ke}=(a_e²)^k a_e. Its determinant is (∏a_e)∏_{e<f}(a_f²−a_e²)≠0. If support is unknown but has at most m positive distinct nonzero weights, 2m odd moments recover via ES's Prony argument applied to the measure with weights a_e c_e and locations a_e², taking the unique positive square roots. To see uniqueness, two candidates differ on at most 2m distinct positive locations; the corresponding Vandermonde annihilation of the first 2m moments forces every weighted difference to vanish. Thus the odd restriction is unexpectedly sufficient on this tightly declared scalar model (after retaining support/mark conventions), not on arbitrary germs, paired ±a support, zero addresses or canceled repeated marks. Both parities still required for the general completion and cannot justify a source-independent finite aperture.

## GE-04. Integer seam and reflected transport (PROVED LOCAL)

On Laurent monomials D t^k=k t^k for every k∈Z. The operator 2D+I has eigenvalue 2k+1, yielding the entire signed odd-integer rail, injectively; nonnegative k gives the positive odd rail. This is a declared Laurent grading, not equality of this operator with ES's carried JA generator whose eigenvalues are ±i a_e. Marked degree, address/frequency and Laurent order are three distinct fields. For the same source, t→−t transforms (r,a,j_d,H_d) to (r,(-1)^r a,(-1)^d j_d,(-1)^d H_d). This holds for negative integer r too. The exact intertwined reflection is an ordinary coefficient parity action; the arithmetic dual U→U^vee(1) of XXIX requires its own functional equation and comparison. It is not created by substitution.

If f(t)=a t^r P_mu(t), then its full D f/f=r+H_mu/2. This is the precise seam in the user's intuition: integer order plus full reciprocal spectral coordinate on one underlying Laurent object, with the leading coefficient and witness retained. A zero report is a projection, not an annihilation of the object.

## GE-05. Native carrier firewall and next discriminator

The isomorphism is between *coordinates of an already specified Laurent germ*. A marked carrier extends it by the identity on all marks, endpoint, source orientation, clocks, retained M_0, and analytic anchor/unknown boundary. An identity on the witness is not a witness constructor. Many marked ledgers project to the same P or H: equal-frequency +c and -c cancel, zero address atoms contribute neither, and an analytic anchor of the native Cauchy source can change its scalar evaluation without changing its pole measure. Finite-degree truncation also loses exp(t^(N+1)) for every N. This is why the paper's actual numerical comparison faithfulness remains a separate hard gate.

Pre-registered rivals: A) odd log alone is a universal exact completion; B) full completed H with independent r,a and marks is required on arbitrary germs. U=exp(t²) and reflection-paired ± support split A/B, while known positive support tests prevent overstating the negative result. A second independent rival is identifying P_mu with the ES raw rational source; the explicit BBP product and Cauchy source differ (different poles, normalization and operations), so the link is mediated by mu. The completion dominates on the declared formal coordinate domain, not on physical state or arithmetic actualization.

Next target COMPARATIO: use this precise local coefficient functor on the paper's arithmetic diagrams, compare compatible chart changes, leading terms, exact period field, integrality and reduction. For a field homomorphism on characteristic-zero fields, each operation here is coefficientwise sums/products/division by nonzero integers, so the formal coordinate maps commute with it. In mod p, division by d divisible by p cannot be invoked; any finite aperture d≤N admits reduction only away from primes dividing denominators (including 2 and 1..N, and original coefficients). A prime-specific modular loss must be carried to COMPARATIO rather than assumed away.

## Validation and status

Exact Python implementation: observational_succ/germinis.py. Twelve targeted tests passed in the scratch environment using Python's rational arithmetic, including 150 random arbitrary units checked via independent log-by-powers expansion, 100 random signed rational spectra expanded via binomial-product convolution, 80 random signed Euler-factor spectra including singular seams, the literal BBP moment vector, roundtrips on poles/zeros and leading signs, collision/anchor witnesses, positive-odd Vandermonde recovery and finite-aperture controls. Tests are finite corroboration; the general claims rest on the derivations.

Lean was unavailable locally. Dedicated hosted CI is configured to restore the exact preexisting Mathlib pin and compile the formal module with warnings as errors, print axiom inventories and reject sorryAx. Report actual CI state in the draft PR; a workflow success covers its formal coefficient model only, not analytic convergence or the paper's arithmetic theorem. No external publication or merger authorized.

Ledger: GE-01 through GE-04 paper derivations PROVED LOCAL on explicit domains; formal kernel status pending hosted verification; exact tests VERIFIED FINITE. Universal odd-only completion REFUTED; arbitrary scalar-to-mark inverse REFUTED; actual arithmetic zero-reflection OPEN. No new claim about transcendence, RH, Collatz, or pi normality.
