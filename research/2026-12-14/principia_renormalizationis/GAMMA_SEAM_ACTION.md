# PRINCIPIA GAMMATIS — arithmetic frame seams, reciprocal anchor triangles and Oily Green action (RN-30–37)

2026-12-14 local date. Additive continuation of [RN-24–29](SIGNED_PHASE_COUPLING.md), draft PR #930, preceding head a30a53650fa8af576740163b7d1432894d92d815, Main XXX base 4830c1eecf1cbe99955fafebd6b47a60b9930053. Author cue: the transitions between signed and fractional arithmetic reference frames should be the object of Gandalf's inverse Hamiltonian and least-action analysis; conjectured Gamma, Euler–Mascheroni and Oily-Macaroni coupling.

Steelman: derive the exact chronological change-of-reference law, including an arithmetic phase-transfer relation for composed rational anchors; use the actual legal integer source ray to calculate the analytic finite part of a seam and a positive retained-action ledger; compare to the two-clock Haar reference without replacing the selected source. These are mathematical objects, not a physical energy, thermodynamic phase change or a proof of Collatz.

Passport: read AGENTS.md, RN-24–29, [RADICIS RD-01–08](../../2026-12-13/principia_modulationis/radicis/README.md), [GANDALF GA-56–61](../../2026-12-13/principia_gandalf/NEGATIVE_ACTIVATION.md), [ACTIONIS AC-05](../../2026-12-12/principia_actionis/README.md), [UNITATIS UC-03](../principia_unitatis_cucc/CUCC_FOUNDATIONS.md), and [canonical Oily-Macaroni](../../../docs/wiki/The-Oily-Macaroni-Principle.md). The previous Gamma-Poisson/BBP model and golden branching complement are not a Collatz theorem. Classical special-function identities verified against NIST DLMF [5.5](https://dlmf.nist.gov/5.5), [5.7](https://dlmf.nist.gov/5.7), [5.15](https://dlmf.nist.gov/5.15). No claim of novelty for affine composition, ultrametric valuation, Gamma recurrence or Hilbert least squares. New local synthesis: exact asymmetric anchor precision, actual Collatz-cylinder seam Gamma products, and exact retained versus visible seam action. No archival, main, sibling or canonical ledger changes.

## RN-30 — the actual reference-frame transition law [PROVED LOCAL]

Use RN-03's complete blocks B_(r,s)(x)=(3^r x+3^r-2^r)/2^(r+s), r,s>=1, with legal shortened-clock word 1^r 0^s and positive odd endpoints. For any nonempty finite block word w use RN-24's notation

    F_w(x)=g_w x+b_w,
    g_w=3^R_w/2^K_w, b_w=D_w/2^K_w,
    c_w=b_w/(1-g_w)=D_w/(2^K_w-3^R_w).

The rational periodic anchor c_w is a ternary unit with odd numerator and denominator prime to 6. The same map acts legally on its rational periodic anchor. No nonempty word has g_w=1. For actual consecutive legal blocks (or groups of blocks) F_i, let x_(i+1)=F_i(x_i), c_i its anchor, and delta_i=x_i-c_i. At the next frame,

    delta_(i+1)=g_i delta_i+c_i-c_(i+1).

The outgoing displacement before changing frame is eta_i=x_(i+1)-c_i=g_i delta_i; the frame-change injection is b_i^seam=c_i-c_(i+1). Therefore delta_(i+1)=eta_i+b_i^seam. This is a signed affine cocycle, not an extra physical force on x. The actual integer x_(i+1) is unchanged by the re-centering.

With G_0=1 and G_i=prod_(j<i) g_j, normalize the displacement e_i=delta_i/G_i. Then

    e_(i+1)-e_i=(c_i-c_(i+1))/G_(i+1).

This is the exact transported seam increment on one common basis (real affine seed coordinate); sign is retained. Multiplication by g_i consumes K_i binary valuation digits and adds R_i ternary digits to a nonzero displacement. At the seam, for p=2 or 3,

    v_p(delta_(i+1)) >= min(v_p(eta_i),v_p(b_i^seam)),

with equality if the two valuations differ, and possible cancellation/refill only if equal (v_p(0)=infinity, with zero-pole flags kept separately). Thus a genuine strict precision increase beyond both incoming terms requires an exact equality of valuations followed by cancellation of their unit parts. A refill is not additional contact or a new integer.

At the 27 ->31 ->121 seam the two local references are c=-5 and d=-211/179. The incoming displacement at 31 is 36; the seam injection c-d=-684/179; the new displacement is 5760/179. Thus

    binary valuations: 2,2 -> 7;
    ternary valuations: 2,2 -> 2.

Five binary digits are restored at the chart change, not by reverse physical time. This exact cancellation creates the next frame's long legal prefix. The previous reference's finite residence theorem RN-24 therefore cannot be added across changes as if the binary budget were monotonically consumed.

## RN-31 — composed anchor triangle, reciprocal precision and order [PROVED LOCAL]

Let u,v be nonempty words, applied in chronological order u then v. Write c=c_u,d=c_v,g=g_u,h=g_v, and e=c_uv. Ordinary affine composition gives

    e=[h(1-g)c+(1-h)d]/(1-hg),

    e-c=[(1-h)/(1-hg)](d-c),
    e-d=[h(1-g)/(1-hg)](c-d).

If c=d all three anchors coincide. Otherwise put a=v2(d-c), b=v3(d-c). Since 1-g and 1-h have ternary valuation zero and binary valuations -K_u,-K_v, respectively, the exact arithmetic triangle is

    v2(e-c)=K_u+a,       v3(e-c)=b,
    v2(e-d)=a,           v3(e-d)=R_v+b.

Proof: the numerator and denominator of 1-hg have the same valuation pattern with K_u+K_v; apply the two displayed difference formulas and v3(h)=R_v. No phase guessed or wrapped. This is asymmetric: the composite anchor gains binary precision relative to its forward prefix and ternary precision relative to its reciprocal suffix. A common reference is not an arithmetic mean of the two local frames. In the real place the affine weights may have opposite signs when the words mix contracting and expanding gains. All primes dividing anchor denominators are retained; the seam difference itself need not obey a product formula involving only 2,3,infinity.

For 27, u=(2,1), v=(5,1), c=-5, d=-211/179, e=-2903/1675. The seam has (v2,v3)=(2,2); e-c has (5,2); e-d has (2,7). These are exact numerical instances of the general law.

This also gives a finite reconstruction instrument. Suppose a candidate rational composite anchor p/q (lowest terms, q>0, gcd(q,6)=1, |p|,q<=H) must satisfy the prefix congruence modulo 2^(K_u+a) and suffix congruence modulo 3^(R_v+b) above. If 2^(K_u+a)3^(R_v+b)>2H², there is at most one such rational: the cross product of two candidates is divisible by that modulus and has absolute value <=2H². Existence and legal word still require the actual source and affine formula. Without a height bound this is not a unique decoder. Congruence conditions alone do not identify the reference.

Order control: the difference of the two *formal* composed maps F_v F_u and F_u F_v is the constant (1-g)(1-h)(d-c). It is nonzero iff c!=d. These different orders generally occupy different legal parity cylinders and cannot both be asserted as the actual chronological path of one integer. The scalar re-centering cocycle is flat under a closed chart-only change at fixed x, whereas rearranging physical arithmetic gates changes their affine intercept. Preserve that distinction.

## RN-32 — exact Gamma seam on an authenticated positive integer cylinder [PROVED LOCAL]

For a fixed finite complete chronological block word W of total R,K with first growth r>=2, take any actual legal lane source n_0=3 mod12. Such a source exists by the binary parity cylinder and CRT. All integers

    n(t)=n_0+S_0 t, S_0=3*2^(K+1), t>=0,

are legal lane sources for the SAME word. The final odd endpoint bit is included in the binary cylinder; CRT supplies the multiple of 3. At every intermediate block boundary the actual state is x_i(t)=x_i(0)+S_i t, with S_i=S_0 G_i a positive even integer. No synthetic distribution or independent sampling is needed. This is one coherent actual arithmetic ray, not a claim that an arbitrary source selects this word or that it terminates.

At a seam at x_i from c to d, define

    alpha=(x_i(0)-c)/S_i, beta=(x_i(0)-d)/S_i.

On the ray the oriented displacement ratio is exactly (t+beta)/(t+alpha). For the following analytic formulas require alpha,beta>0. If not, retain the finite initial prefix/poles and explicitly shift to a tail t>=t_0 where both are positive; shift BOTH offsets by t_0. This changes the aperture and finite part and must not be silently done to claim a statistic at the original source.

For N>=1 the literal product is

    P_N(alpha,beta)=prod_(t=0..N-1) (t+beta)/(t+alpha)
      =Gamma(N+beta)Gamma(alpha)/(Gamma(N+alpha)Gamma(beta).

By the elementary Gamma ratio asymptotic, N^(alpha-beta) P_N -> Gamma(alpha)/Gamma(beta). Thus Gamma occurs exactly as the regularized multiplicative seam transfer on this actual integer ray. The logarithmic finite part is logGamma(alpha)-logGamma(beta). This is a coherent family across source translates, not a time average of one positive orbit.

A natural discrete-minus-continuum seam defect (an Oily-type instrument, with the left-cell convention declared) is

    O_N=sum_(t=0..N-1) log((t+beta)/(t+alpha))
        - integral_0^N log((u+beta)/(u+alpha)) du.

Let F(z)=logGamma(z)-z log z+z. Direct integration and the Gamma ratio give

    O=lim O_N=F(alpha)-F(beta).

This is a signed finite part. If beta>alpha the summand f(t) is positive decreasing, hence 0<=O<=f(0) and 0<=O-O_N<=f(N); reverse signs for beta<alpha. In either case |O-O_N|<=|log((N+beta)/(N+alpha))|<=|beta-alpha|/(N+min(alpha,beta)). These bounds follow by summing the upper and lower rectangle inequalities cell by cell. They are exact mathematical error bounds, not interval evaluation of special functions in the numerical probe. Other quadrature conventions produce other finite parts; do not assert this one is uniquely forced.

Its infinitesimal seam price is

    partial_beta O(alpha,beta)|_(beta=alpha)=log(alpha)-psi(alpha).

At the unit displacement alpha=1 this equals Euler–Mascheroni gamma because psi(1)=-gamma. The unit normalization is a specified special point, not an assertion that every actual seam occurs there. Gamma and digamma at actual normalized offsets are more general. E.g. the 27 cylinder for the first two blocks has S_0=3072, S_1=3456, alpha=1/96 and beta=5/537. No arbitrary golden rate was inserted. The 65-digit numerical smoke gives logGamma(alpha)-logGamma(beta) about -0.112832394525 and O about -0.107724812056; both signed negative here. These are illustrative evaluations, not interval-certified decimal constants.

**Telescoping obstruction.** Along any one authenticated ray with the same normalizing transported scale S_i, the normalized outgoing offset beta at one seam equals the incoming alpha at the next: inside a fixed frame both x-c and S multiply by g. After any common tail shift all alpha,beta are positive. Therefore the products of the P_N and their renormalized Gamma ratios telescope to the first and last offsets; the O defects likewise telescope exactly. This remains true even if an intermediate seam refills a large valuation. A closed normalized chart chain can have zero total scalar defect and nonzero individual seam defects. Signed Gamma/Oily sums alone cannot be a strictly positive additive transition count or coercive pathwise dissipation. Taking absolute values would be an additional action choice. The anchor triangle and chronology cannot be dropped.

## RN-33 — positive seam Green form and Oily retained-action split [PROVED LOCAL, declared metric]

On the positive-offset ray of RN-32, use the real Hilbert space ell²(N_0) with counting measure and reciprocal response

    u_alpha(t)=1/(t+alpha).

It is square summable for alpha>0. This is the derivative of the native log displacement ratio with respect to its shift. Its inner product is the exact trigamma/digamma kernel

    G(alpha,beta)=sum_(t>=0) 1/((t+alpha)(t+beta))
                =(psi(beta)-psi(alpha))/(beta-alpha), alpha!=beta,
    G(alpha,alpha)=psi_1(alpha).

This follows by partial fractions and the convergent difference form of the digamma series, or by taking a derivative. The Gram matrix on distinct positive offsets is strictly positive definite: a finite linear combination of the reciprocal functions vanishing at all nonnegative integers has a numerator polynomial with infinitely many zeros, hence is identically zero; the residues at its distinct poles force every coefficient zero. Thus this is a nondegenerate Green test form for any finite declared dictionary of distinct offsets. Its inverse exists there. No identity with the physical Hamiltonian or the circle Laplacian from earlier SUCC is assumed. For a coefficient-space observation matrix, the UC-03 transported form is obtained by the same linear pushforward/polarization rule; an invertible metric without a calibrated observation is not physical evidence.

The squared seam action is

    E(alpha,beta)=||u_beta-u_alpha||²
      =psi_1(alpha)+psi_1(beta)-2 G(alpha,beta)>=0,

zero iff alpha=beta. It is the squared norm of a reciprocal difference across the actual source cylinder; sign of the logarithmic defect is a separate observable. Exact partial sums are rational for rational offsets. For N>=1 the omitted tail is bounded above by

    (alpha-beta)^2/[3*(N-1+min(alpha,beta))^3],

by termwise comparison with the decreasing reciprocal fourth power and an integral. No stochastic interpretation is required. At the 27 seam the high precision smoke gives E about 129.96000127434 in this particular normalized counting metric. The magnitude is scale/metric dependent and not a physical energy.

**Gandalf's actual linear minimum and retained ledger.** Write d_i=u_(a_(i+1))-u_(a_i) for a chronological chain of normalized seam offsets on the same ray, and Delta=sum d_i. Choose positive declared seam weights w_i and W=sum w_i. On the relaxed Hilbert-space problem with fixed Delta the unique least-action increments are d_i^*=w_i Delta/W, and

    sum_i ||d_i||²/w_i
      = ||Delta||²/W
        + sum_i ||d_i-w_i Delta/W||²/w_i.

Proof by expanding the last term; the mixed term cancels because the increments sum to Delta. Equivalently the inverse Green form of the endpoint-sum observation is the scalar 1/W times identity on the response space. The residual is orthogonal to the minimum lift in the weighted direct-sum Hilbert metric. This is the UC-03/AC-05 action construction specialized to the actual reciprocal response bank, not a new fundamental action principle. The relaxed increments need not be realizable as legal Collatz charts.

Interpretation: the endpoint observer sees only the first term; the chronological observer keeps the second. The second can be strictly positive when Delta=0. A closed chart chain alpha->beta->alpha with unequal positive offsets is an explicit hostile control: scalar Gamma and O vanish, visible action is zero, yet the retained action is positive. This is a mathematically exact Oily-Macaroni-type separation of accessible and retained differences. No heat, entropy production or irreversible physical loss follows. The metric weights are a choice; the exact identity holds for any positive ones. A positive sum of seam costs does not imply it decreases as the actual integer evolves or that it has a finite global budget. Such a budget would be new arithmetic information, not an automatic consequence of least squares.

## RN-34 — independent Gamma(2) and Euler limit from the two whole-block clocks [PROVED LOCAL, reference ensemble only]

RN-07 proves that on normalized odd 2-adic Haar, one block's growth and compression clocks r,s>=1 have joint law 2^(-r-s). Introduce a common total-shortened-length tilt z^(r+s), 0<z<2, and normalize. This is an explicitly changed law, equal to Haar only at z=1. Put p=1-z/2, q=1-p. The tilted joint law is

    Pr_p(r,s)=p² q^(r+s-2).

The two clocks are independent geometric(p) on the positive integers. Let N=r+s. Then Pr(N=n)=(n-1)p² q^(n-2), n>=2, and the conditional split r|N=n is uniform on 1,...,n-1. Hence as p->0, pN converges in law to Gamma(2,1): the Laplace transform is [p exp(-pt)/(1-q exp(-pt))]^2 -> (1+t)^(-2). A useful exact finite Euler identity comes from the harmonic generating function. With H_m=sum_(j=1)^m 1/j,

    E_p H_(N-1)=p² sum_(m>=1) m q^(m-1) H_m=1-log p,

using the derivative of sum H_m q^m=-log(1-q)/(1-q). Therefore E[H_(N-1)+log p]=1 at EVERY p. Since H_(N-1)-log N is bounded and tends to gamma and N->infinity in probability, bounded convergence of this difference yields

    lim_(p->0) E log(pN)=1-gamma=psi(2).

This proves the log-moment limit without an unproved exchange involving an unbounded logarithm. The shape two is supplied by the two clock factors. A one-clock reference would give Gamma(1,1) and -gamma. Different tilts need not produce this shape: for geometric rates p and c p, fixed c>0, the Laplace limit of p(r+s) is (1+t)^(-1)(1+t/c)^(-1), not Gamma(2,1) unless c=1. The common tilt was chosen because it weights the total shortened duration; it is not forced by actual selected Collatz dynamics.

**Gamma-Poisson comparison with the canonical Oily source.** Conditional on N, mark each shortened tick independently with probability theta p (theta>=0 fixed, p small enough), and let M count the marks. This is an explicit auxiliary measurement. Then for t>=0, 0<=w<=1,

    E exp(-tpN) w^M = [p v/(1-q v)]²,
    v=exp(-tp)(1-theta p+theta p w),

which tends to [1+t+theta(1-w)]^(-2). At theta=1 this is exactly the same transform class as the canonical rank-two Oily-Macaroni model, by a different declared reference construction. If one separately iterates the limiting count generating function (2-w)^(-2) as an offspring law, its least fixed point in [0,1] is phi^(-2); the other fixed point there is 1. Writing lambda=phi^(-1) gives the same scalar

    Omega=(1-gamma)-lambda²=lambda-gamma.

The golden rate comes from the auxiliary limiting offspring fixed point, not from an actual Collatz root, a native golden transition force, or the real-seam offset of RN-32. Matching a transform is a proved reference equivalence, not identity of sources. Theta=1 and symmetric tilt are specified model choices.

## RN-35 — a hostile sign-split control: the same Oily limit on both sides [PROVED LOCAL, reference ensemble only]

Does this Gamma/Oily limit distinguish expanding negative anchors from contracting positive anchors? No. Under the tilted law RN-34, the block gain is g=3^r/2^N, and the sign boundary is r/N>alpha_*=log 2/log 3 for expansion. Equality cannot occur at integer r,N. Conditional on N=n, the split is discrete uniform. As p->0, N->infinity in probability, so

    (pN,r/N) converges jointly to (Y,U),

where Y~Gamma(2,1), U is uniform on [0,1], and the two are independent. Proof for bounded continuous product test functions: the conditional average of any continuous function of r/n tends to its uniform integral by Riemann sums, uniformly once n exceeds a fixed threshold. Combine this with weak convergence of pN; the small-N event vanishes. Product tests determine the joint law (tightness on the first coordinate and compactness of the second). The sign boundary has zero limiting mass, so expansion has limiting mass 1-alpha_* and contraction alpha_*, both positive. Neither describes a selected integer orbit.

The conditional Laplace/count transforms from RN-34 have exactly the same limit after conditioning on either sign: conditional on N the auxiliary marks do not depend on r, while the sign probability tends to its nonzero constant. Bounded convergence of the conditional probabilities reduces the weighted transform to the same unconditional limit. The log moment also has the same limit in either sector: uniform integrability of log(pN) follows, for p small, from P(pN<=x)<=x²/2 for x>0 (sum the negative-binomial mass up to floor(x/p)), and P(pN>x)<=2/x by the mean E[pN]=2. Integrating these exponential log-tail bounds yields uniform integrability, also conditional on a sign event whose probability stays bounded away from zero. Thus even the limiting Gamma-Poisson Oily scalar can be identical in both reference sign sectors.

This is a discriminating counterexample to the proposed implication “recover Gamma(2), gamma or Omega, therefore obtain contraction/positive root connectivity.” Those constants recover the symmetric two-clock limit but are blind to the phase split under this declared reference. RN-32's actual seam offset and RN-31's asymmetric anchor valuations are different, source-marked instruments. A proof needs a constraint coupling them along the selected positive arithmetic history, not merely agreement of scalar limits. No probabilistic model of phase switches on actual integers has been inferred.

## RN-36 — verdict and next arithmetic lamp

The exact local transition law and anchor triangle (RN-30–31) are disclosed within the marked word setting. The Gamma product and finite part (RN-32), positive response kernel and orthogonal split (RN-33), and two-clock limits (RN-34–35) are proved local with the domains and choices stated. The underlying special-function identities and least-squares projection are classical/inherited. A scalar-only global descent theorem is refuted as an inference by telescoping and the sign-conditioned reference controls. Universal Collatz and the uniformly bounded asynchronous whole-block certificate question remain open. No global bound on seam action, selected-source occupation, number of refills or dictionary of anchors has been proved.

The next lamp is a source-conditioned arithmetic price of a phase refill: at an actual seam with equal incoming p-adic valuations, bound the additional valuation attained through cancellation by a source-height/anchor-denominator certificate, while retaining the signed reference numerator and the other place's clock. RN-31 supplies exact congruences and a rational reconstruction threshold, but a global bound on the denominators/height of the reference family is still needed. Then seek a well-founded potential on the actual positive roots or a strictly smaller legal common-future lane certificate whose Green action is calibrated independently of the desired verdict. Pass: explicit arithmetic bound for all competing references in a declared source class, or a total well-founded witness construction. Fail: a legal family violating the bound, e.g. repeated -5 shadows or large fractional anchors. Ambiguous: reference averages, finite fits, a positive cost with no summable budget, or matching Gamma/Oily scalars.

Frodo follows the native chronological blocks; Sam retains both anchors, word, actual integer, source-ray label and hidden response; Smeagol proposes a rational composite anchor or reciprocal witness; Gandalf enforces the two-place triangle, rational height guard and calibrated Green action; Gollum confuses frame re-centering or reference expectation with actual arithmetic descent. CUCC records all these as compatible reports, not independent evidence or a new truth score.

## RN-37 — no free phase refill: arithmetic reference-height price [PROVED LOCAL]

This resolves the local height-price part of RN-36's lamp, not the global budget. For a reduced rational anchor c=p/q, q>0 and coprime to 6, define its ordinary arithmetic height H(c)=max(|p|,q). For a positive integer x!=c let A=v2(x-c), B=v3(x-c). Both valuations are nonnegative since the denominator is prime to 6. The nonzero integer L=qx-p is divisible by 2^A 3^B. Hence

    2^A 3^B <= |qx-p| <= H(c)(x+1).

Equivalently A log 2+B log 3 <= log H(c)+log(x+1). This is an exact source-specific price in the real numerator-height ledger, not a physical energy. At a frame seam with new anchor d and nonzero outgoing displacement, it bounds the regained precision by the actual endpoint height and the new reference height. In particular the precision cannot be supplied for free by a bounded dictionary of bounded-height anchors at a bounded positive state. At x=d the pole is a separate exact-match report; the inequality does not apply.

For the composite anchor triangle of RN-31 with c!=d, let e=c_uv, a=v2(d-c), b=v3(d-c). Cross multiplying the reduced rationals shows

    H(e) >= 2^(K_u+a) 3^b / (2 H(c)),
    H(e) >= 2^a 3^(R_v+b) / (2 H(d)).

Proof: the corresponding nonzero cross products are divisible by the indicated powers of 2 and 3 by RN-31, while each has absolute value <=2 H(e)H(other). This supplies a necessary arithmetic height price for simultaneous preservation of prefix and suffix precision. It complements the uniqueness threshold of RN-31.

More importantly, for a FIXED actual positive ternary root n and any nonempty prefix word w with endpoint y and cumulative K,R, RN-24/25 give v2(n-c_w)>=K+1, v3(n-c_w)=0, v3(y-c_w)=R, v2(y-c_w)>=1. Thus

    H(c_w) >= max( 2^(K+1)/(n+1), 2*3^R/(y+1) ).

There is no fixed finite bounded-height dictionary of cumulative periodic anchors for arbitrarily long actual prefixes of a fixed ternary root (even if its trajectory has already reached 1 and the word is extended with the trivial block). This is a stronger obstruction to forgetting chronology than a fixed-reference residence bound. It does NOT preclude a finite dictionary of LOCAL anchors, and does not exclude periodicity or escape: the cumulative anchor changes as one records a longer prefix from the original root. A proposed proof must explain which information can be compressed without silently treating the cumulative reference as a bounded state.

Concrete seam family: u is h copies of (2,1), c_u=-5, and v=(5,1), c_v=-211/179. Then a=b=2 and the composite height obeys H(e)>=2^(3h+2)*9/10 for all h>=1. Two fixed local reference heights 5 and 211 generate unbounded cumulative reference height. This does not require a positive source to repeat indefinitely: finite positive lane realizations of the marked word exist by RN-32's CRT cylinder (and terminating realizations by FO-04). The result is about the legitimate rational anchor of the marked concatenation.

At 27->31 the new anchor height is 211; the actual numerator displacement 5760 is exactly 2^7*3^2*5. The binary refill therefore has a real integer factor ledger. In this example 2^7*3²=1152<=5760<=211*32. Both the p-adic clock and the rational numerator/denominator costs must be retained. The open problem is to produce a summable global budget or an actual strict smaller-root witness, not just the local inequalities. No global bound or Collatz proof.

Exact independent BigInt verification (phase_height_probe.mjs): 2,256 unequal ordered single-block pairs; 16,386 cumulative root prefixes (2,731 lane roots, six blocks each); 16,127 nonzero local reference price checks; twelve explicit -5-prefix/Mersenne suffix anchor heights. Executed in JS isolate, byte-matched remote Git blob a2743ed690d968838a43bd72c8602ea417df8868, raw phase_height_receipt.json. Counts are finite regression, not proof of any asymptotic trajectory law.

## Validation / exact scope

- phase_gamma_probe.py: executed in the local container, Python standard-library Fraction and literal shortened replay; 2,730 fresh positive lane seeds 65547..98295, five marked blocks each; 13,650 edge transports, 27,300 genuine translated-ray replays, 19,734 p-adic seam comparisons (9,867 per place), 10,920 composition checks, 8,190 scalar telescopes, 10,920 finite Gamma-product recurrence checks, 12 exact Green decompositions including three closed-chain controls, 36 finite Gram comparisons, 336 mark generating function checks, 112 conditional-clock checks, 16 rational generating function tail checks. Exact executed Git blob 025d38b451a265b248654975b132d94b99bf8ce1 verified on repository; raw phase_gamma_receipt.json. Valuation increases beyond the minimum of the two input valuations (9867 at 2 and 541 at 3) refer only to nonzero distinct seams in this bank and are not selected infinite rates.
- anchor_triangle_probe.mjs: executed BigInt function in JS isolate; 3,906 distinct single-block ordered anchor pairs, 63 equal-anchor controls, 1,200 multiword pairs, 27 fixture. Serialized source byte-matched remote blob 1cd8e69431e235c05304305388d9afad00fb954c, raw anchor_triangle_receipt.json. The Python literal method additionally checked the real composition law. Same-model author, different implementation, no blind human review.
- gamma_numeric.py: executed mpmath 1.3.0, 65-digit arithmetic, four actual seam partial-sum/energy checks against analytic bounds and four tilted clock evaluations, blob d3b41ae316f341798271daa6312b6d13d5f45658 matched remote. Raw gamma_numeric_receipt.json explicitly numerical smoke, not interval-certified. The analytic error bounds and limiting identities are proved in RN-32–35; decimal smoke not their proof.
- Full authenticated checkout/provenance/root test suite/foundations/ordinal/Lean/hosted CI not established in this session. Draft only, no main merge or physical inference.
