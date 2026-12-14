# PRINCIPIA MODULATIONIS — positive oriented phase current and source closure

2026-12-13. Additive standalone packet from main 4f36fefefd779962d8dd1f76a36e103bd8972408, AGENTS.md, docs/COLLATZ_FRONTIER.md and docs/CUCC.md. Read-only live donors: #921 4045a42531935e2a241469dacc722cfac2da7f68 GA-31–34; #922 b2399a22413275bf34ce52d4c78df7d7f55ba4f1 NV-08–10; #923 advanced from 046e727876267571e50211c5d425a698db7777e7 to 6ce059eb7e1479e4d499a50deb40914e6f9a2bfe during this session. Read CYCLOTOMIC_CLOSURE.md and CHEBYSHEV_FM.md RO-07–18 at the latter cut. Credit RO-13–18 for the FM cocycle, distinct-state bandwidth, conditional Benford law and escape-line detector; no independent novelty claim for those results. #915 metadata and file inventory consulted, not full proof audit. Classical antecedent: Lagarias–Soundararajan, Benford's Law for the 3x+1 Function, JLMS 74 (2006), 289–303, DOI 10.1112/S0024610706023131 (publisher abstract consulted). This packet adds oriented positive arc-current conservation, its winding/height balance, a uniform one-harmonic and current closure certificate, and rational source enclosures. No physical-field inference, no Collatz proof, no main/donor changes.

## MD-01 — a positive FM current in the common circle [PROVED LOCAL]

Use actual positive n, y_0=oddpart(n), y_(j+1)=(3y_j+1)/2^a_j, a_j=v2(3y_j+1). Write alpha=log_2 3, L_j=log_2 y_j, theta_j=L_j mod1, e_j=log_2(1+1/(3y_j)), R(theta)=theta+alpha mod1. Then L_(j+1)-L_j=alpha-a_j+e_j, theta_(j+1)=R(theta_j)+e_j mod1. Crucially 0<e_j<=e_*=2-alpha=log_2(4/3). The correction is an oriented positive arc, not an unsigned distance or arbitrary angle branch.

For 0<rho<1, define probability occupation and positive arc measure on T:

    mu_n = (1-rho) sum_(j>=0) rho^j delta_(theta_j)
    Lambda_n = (1-rho) sum_(j>=0) rho^j integral_0^e_j delta_(R(theta_j)+t) dt
    J_n=Lambda_n(T)=(1-rho) sum rho^j e_j.

The arc measure has Haar density between zero and one since each correction arc is shorter than a full turn and the weights sum to one. Test with any C^1 periodic f; the fundamental theorem of calculus and Abel shift yield

    <f,(I-rho R_*)mu_n> = (1-rho) f(theta_0) + rho <f',Lambda_n>.
    (I-rho R_*)mu_n = (1-rho) delta_(theta_0) - rho partial_theta Lambda_n

in distributions. For positive-exponent Fourier convention, M_(n,h)=int exp(2pi i h theta)dmu_n, F_(n,h)=int exp(2pi i h theta)dLambda_n and lambda_h=exp(2pi i h alpha),

    (1-rho lambda_h) M_(n,h)=(1-rho) u_(0,h)+2pi i h rho F_(n,h).

At h=0 this is mass conservation, not a determination of J. For all integer h, |F_(n,h)|<=J_n; every finite Toeplitz matrix [F_(n,k-l)] is PSD since its quadratic form is an integral of an absolute square. Thus a proposed collection of harmonic transport measurements must pass joint positive-current constraints, not merely individual bandwidth tests. The transport sign is declared; changing it changes the identity. For d=2^k, pushforward D_d(theta)=d theta mod1 and rescale current by d: Lambda^(d)=d (D_d)_* Lambda. Its mass is d J, and h-th Fourier coefficient d F_(dh). This is precisely the lifted arc integral of length d e_j at harmonic d, including multiple windings. No assertion that a wrapped high-harmonic density is <=1. Chebyshev coherence is an exact shared-source constraint, not independent oscillators.

All results remain true under the original classical mixture w_n=8/[pi^2(2n-1)^2] by linearity and boundedness. No untagged amplitudes of distinct sources are added.

## MD-02 — total winding/height ledger and stationary flux [PROVED LOCAL]

Define K_n=(1-rho)sum rho^j a_j, H_n=(1-rho)sum rho^j L_j. Since y_(j+1)<=2y_j, L_j<=L_0+j, and a_j<=log_2(3y_j+1), these sums converge; also sum_n w_n log n is finite. The exact lifted accounting gives

    J_n=K_n-alpha+(1-rho)/rho (H_n-L_0).

The same identity holds after source averaging. This is the total current ledger: winding plus height increment, not just the circle projection. For a genuine odd cycle C with p states and total integer winding K_C, its limiting current is the average arc measure of its p states, with mass

    J_C=K_C/p-alpha>0.

This follows by summing the height identity around the actual integer cycle. Rational periodic words must first pass the positive integer gate. A hypothetical escaping orbit visits distinct odd states tending to infinity, hence e_j->0 and J_n->0; its current measure tends to zero in total variation, while its mantissa occupation tends to Haar by RO-14 or the MD-01 Fourier equation (lambda_h!=1 for h!=0 by prime factorization). For eventual periodicity, Abel averaging converges to the cycle's occupation and arc measures. Dominated convergence over the positive source therefore gives

    mu_* = W_E Haar + sum_C W_C (1/p_C) sum_(y in C) delta_(log_2 y mod1)
    Lambda_* = sum_C W_C Lambda_C
    J_* = sum_C W_C (K_C/p_C-alpha).

Here W_E and W_C are genuine escape and basin weights, not counts of rational words. The map y->log_2 y mod1 is injective on positive odd integers (equal phases force the ratio to be an integral power of two). Thus mu_*({0})=W_1 exactly; Haar gives zero mass to the point. The trivial shortened two-root cycle corresponds to the odd fixed point y=1, whose Lambda_C is the oriented arc from alpha mod1 to 0. The donor RO-16/17 shows escape instead becomes an irrational atom in the scalar temporal spectrum, while RO-08/09 sees Haar in the full-state temporal spectrum. These are different instruments; they are not contradictory or independent source witnesses.

## MD-03 — finite uniform current and one-harmonic closure gates [PROVED LOCAL; vanishing estimate OPEN]

Let B be the set of actual positive seeds not reaching 1, W_B=sum_(n in B) w_n=W_E+sum_(C != {1}) W_C. Suppose every positive odd x<M is certified to reach 1, for odd M>=3 (M=3 follows trivially; probe checks M=1025). Then every odd state of every bad seed is >=M, since any smaller state would imply capture. Let G_n=J_n/e_* and G_+=sum w_n G_n. From log(1+t)<=t, log(4/3)>=1/4, for bad seeds

    0<=G_n<=e_M/e_*<=4/(3M), where e_M=log_2(1+1/(3M)).

All other seeds have G_n<=1, so for EVERY rho in (0,1),

    W_B <= (1-G_+(rho))/(1-4/(3M)).

For M=3 the stronger elementary bound e_3/e_*<1/2 also follows from (10/9)^2<4/3. For good seeds G_n->1; all bad seeds obey the uniform bound. Thus Collatz iff G_+(rho)->1 as rho->1, equivalently limsup G_+=1. Positive full-support weights are essential: a single exceptional seed n costs at least w_n. This is a single normalized current target for both periodic and aperiodic exceptions. It is a re-expression of the source-specific burden, not an unconditional proof of saturation.

For the first harmonic M_(n,1), MD-01 implies on bad seeds

    |M_(n,1)| <= [(1-rho)+2pi rho/(3M ln2)]/|1-rho lambda_1|
              <= 1-rho+rho*pi/M.

Indeed 3^2>2^3 and 3^4<2^7 imply alpha in (3/2,7/4), so Re lambda_1<=0 and |1-rho lambda_1|>=1; ln2>2/3 by the positive atanh expansion. For M>=5, using pi<22/7 and P_+=sum w_n M_(n,1),

    W_B <= (1-Re P_+(rho))/(rho*(1-22/(7M))).

Good seeds have M_(n,1)->1, and all bad seeds satisfy the above modulus bound. Consequently Re P_+->1 is equivalent to universal capture, with a uniform finite gap. It is not merely the RO-17 escape-band test: cycles and escapes both cost a deficit. The current gate avoids complex-phase numerical error and is preferred for exact rational checks. It directly probes a smooth reciprocal-height observable, so success cannot be interpreted as a new shortcut unless the bank evaluation yields a genuine new estimate. Current smallness is NOT capture: conditional escapes have J->0, and very high terminating prefixes can also have arbitrarily small current on any fixed finite window.

## MD-04 — positive source current from inverse arithmetic bank [PROVED LOCAL]

For finite source height H and odd depth J, use RO-18 affine bank: a shortened word of length m with j odd bits gives 2^m y=B n+C, B=3^j; require endpoint odd. The single residue is n=r mod 2^(m+1), r=(2^m-C)/B mod 2^(m+1), taking least positive representative. Then y=(Bn+C)/2^m. For each n,j exactly one eligible word and m. Since 2^m y<=4^j n, m<=floor(log_2 H)+2j for n<=H. The compiler selects the labels without stepping any selected n; complexity is exponential. Direct oracle comparison is separate.

On each word cylinder set n=r+2^(m+1)q, y=y_r+2Bq, q>=0. Positive current numerator can be written directly as

    sum_(q>=0) (2(r+2^(m+1)q)-1)^(-2) int_0^1 dt/(3(y_r+2Bq)+t),

by ln(1+1/(3y))=int_0^1 (3y+t)^(-1)dt. Alternatively expand ln(1+1/(3y)) in its uniformly alternating series, with exact rational summands; for each power k the progression is a rational product of two shifted inverse powers. These are positive source-conditioned inverse-bank expressions, not averages over artificial words. No analytic continuation or unproved exchange of singular limits used. Infinite m truncation at m<=D for fixed j discards only n>=2^(D+1-2j) by the clock budget, when D+1>=2j; a half-cell tail bounds the discarded mass. No efficiency claim for this infinite progression form.

Exact rational calibration, avoiding pi: define Z=sum_(n>=1)(2n-1)^(-2)=pi^2/8; Z_H truncated and T_H=1/[2(2H-1)] from decreasing integral comparison. Then Z_H<=Z<=Z_H+T_H. With l(y),u(y) the even-12 and odd-11 Taylor sums for ln(1+1/(3y)), l(y)<=ln(...)<=u(y). Let N_l,N_u be the finite sum over 1<=n<=H, 0<=j<=J of (1-rho)rho^j (2n-1)^(-2) times l(y),u(y). All are rational for rational rho. Since 0<=G_n<=1,

    N_l/[(Z_H+T_H)u(1)] <= G_+(rho)
      <= min(1, N_u/[Z_H l(1)] + T_H/Z_H + rho^(J+1)).

This proves a finite enclosure with exactly the original source, not a fitted spectral surrogate. Any certificate W_B<w_H excludes exceptions through H; with H=63,J=5,rho=1/2 the probe is merely calibration, not a new height record. A meaningful next attack is a source-uniform lower bound G_+(rho)>=1-o(1) derived through the inverse-bank progression sums or phase-current positivity plus real winding/height constraints, WITHOUT assuming the selected orbit enters the basin, or replacing the selected bank by independent gap probabilities. Fixed finite-cylinder bounds cannot suffice: 2^L-1 gives L-1 consecutive k=1 odd transitions at high height, regardless of eventual fate. MD-01 supplies the joint harmonic feasibility constraint but does not establish this bound.

## Validation and adversarial ledger

Run python probe.py. Local execution: all 512 positive odd seeds below 1025 reached 1; 11,373 odd steps, max 65. 14,892 compiled word entries, 378 (seed, odd index, actual clock) labels matched direct oracle at H=63,J=5. Exact signed/mutant winding product: 3x+1 [1], [-1], [-5,-7]; 5x+1 [1,3], [13,33,83]. Negative signed modulation reverses orientation using log abs; these sources must not enter the positive current measure. Exact 256-step high all-gap-1 prefix from 2^257-1 is NOT classified as escaping. 72 floating harmonic/arc/Abel smoke cases (maximum local residual 1.64e-14); not interval phase certification. Exact rational current enclosure at H=63,J=5,rho=1/2: [0.937678746017,0.959607529903]; W_B<=0.062402427872 with M=1025. These decimal endpoints are outward rounded from Fraction calculations; not a competitive bound, and no new individual seed beyond the cutoff certified. Source SHA-256 020557b73df4b29add1e6d0c1be215a726dd1acdf3fdbb95402c792ab6145670; git blob 104e27ec0d63db273a8cdb7df5836894878d562d. No full repository checkout, provenance/unittest/foundations/ordinal/Lean or hosted CI claimed. Draft only.

MD-01–04: PROVED LOCAL under stated actual carrier, with finite calibration separately OBSERVED. OPEN: the universal selected lower current limit. REFUTED as a generic inference: phase coherence alone forces terminal capture (RO-16 proves the opposite conditional escape signature; 5x+1 nontrivial cycles and exact finite high-prefix controls expose the missing arithmetic constraint). Positive phase current is not a physical conservation law. Neither same-model derivations nor two observables on one selected bank constitute independent provenance.
