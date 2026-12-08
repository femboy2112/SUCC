# GEMINI — exact matched carriers with competing normality truths

Authorial direction (2026-12-06): if a fixed spectral observer cannot distinguish normal from locked arithmetic, hold competing carrier models with matched nuisance data and expose the truth-bearing difference. Parent #705, exact 1c2f630fba15c29615ff87fcf4df537b3dafb025. Historical source contracts remain unchanged.

Prior work (credited, not silently reinvented): #467 at 1bbc2b69d79a5c85df10459c13173563ca44bcd3, Causal Echo Tomography CE-01–05, already supplies compact moment-null echoes, matched finite zero-seeded normal/nonnormal endpoints with real coefficients, rational atomic nonnormal alternatives, and phase amplification. #689 supplies all-moment uniqueness; #704 HA-01–08 and #705 ZS-01–08 supply the harmonic and spectral windows. The new construction gives BOTH truth labels with rational forcing at EVERY clock, exact unweighted sum matching, and (compact-support variant) the entire negative-integer spectral calibration tower while preserving all original time-source poles. No claim of world priority.

## GM-01 — scope of the paired-model contract

Define the original source
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)
        = integral_0^1 u^(n-1) w(u) du,
    w(u)=[4-2t^3-t^4-t^5]/(8t^7), t=u^(1/8),
    U_0=0, U_n=16U_(n-1)+r(n),
    x=integral_0^1 w(u)/(16-u) du=pi/16.

For any perturbed density w+g>=0 of the admitted class define the corresponding r_g, U_g and x_g by the SAME maps and literal zero seed. These are counterfactual SOURCE variants, not new claimed representations of pi. The exact recurrence and entire fixed forcing, together with the exact seed, determine one orbit. Two models with different normality cannot both have that complete passport. Even four exact values identify the weights in the restricted four-known-pole family (Cauchy matrix invertibility); source identification is distinct from proving normality. The broader model class below is explicitly declared.

By factorization 4-2t^3-t^4-t^5=(1-t)(4+4t+4t^2+2t^3+t^4) and 1-t>= (1-u)/8, we have w(u)>=(1-u)/16 for 0<u<1. Any signed g with |g(u)|<=(1-u)/32 leaves the density between w/2 and 3w/2, and all original strict Hausdorff moment differences remain positive. It preserves the actual original first N unwrapped states if integral u^j g=0 for 0<=j<N. Matching finite real moments does not imply matching all source time values, nor exact prime-primary data beyond those matched clocks.

## GM-02 — a minimal analytic null direction

Fix N>=1, L=N+1, K>=3. Define rational polynomials
    f_L(u)=u^L(1-u)^(L+K-1),
    p_L(u)=f_L^(L)(u)/L!,
    g_L(u)=(1-u)p_L(u)=(1-u)^K h_L(u).

Integration by parts L times (the derivatives through order L-1 of f vanish at both endpoints) gives integral u^j p_L=0 for 0<=j<L. Hence
    integral u^j g_L=0, 0<=j<N,
    integral g_L/(1-u)=0,
    m_L=integral u^(L-1) g_L=(-1)^(L+1) Beta(L+1,L+K) !=0.

The second identity matches the entire unweighted sum of the actual forcing. The next identity gives the first new forcing value, at clock L. All quantities here are rational. The exact endpoint response is
    J_L=integral g_L/(16-u)
       =(-1)^(L+1) 15 integral f_L(u)/(16-u)^(L+1) du,
    15/16^(L+1) < J_L/m_L < 15/15^(L+1).

Proof: (1-u)/(16-u)=1-15/(16-u), integral p=0 and L integrations by parts. This ratio is a source-coordinate aperture, not an asymptotic cancellation bound.

The degree L+K is MINIMAL among nonzero polynomial g divisible by (1-u)^K with the stated N moments and unweighted sum fixed. Indeed write g=(1-u)^K h. The constraints imply h is orthogonal under positive weight (1-u)^(K-1) to the span of 1 and (1-u)u^j (0<=j<N). This spans all polynomials through degree N. If deg h<=N, testing against h yields h=0; at degree N+1 the nullspace is one-dimensional by positive Gram rank. Our polynomial has exactly that degree (derivative of the highest monomial is nonzero). Thus this is a maximally constrained one-dimensional matched perturbation at minimal polynomial degree, not a claim about a minimal proof of normality.

The analytic time-source correction is sum over rational coefficients g_j/(z+j); it does add possible poles at nonpositive integers. It leaves the original four positive-location poles/residues intact but NOT the complete pole set. The compact version in GM-03 preserves the entire pole set.

## GM-03 — compact source-null direction with all original pole data

Use [a,b]=[1/4,1/2], w_*=b-a=1/4, t=(u-a)/w_*. Fix L=N+1 and K>=2. Define on 0<=t<=1
    f_L(t)=t^(L+K)(1-t)^(L+K),
    p_L(t)=f_L^(L)(t)/L!,
    g_L(u)=(1-u)p_L(t) for a<=u<=b, 0 outside.

p_L vanishes to order at least K at both endpoints, and has rational coefficients. All moment integrals are rational (affine change of variable to t). Integration by parts gives the same matched N moments and integral g_L/(1-u)=0. The first new moment is
    m_L=(-1)^(L+1) w_*^(L+1) Beta(L+K+1,L+K+1).
The actual endpoint response is
    J_L=(-1)^(L+1) 15 w_*^(L+1)
            integral_0^1 f_L(t)/(16-a-w_*t)^(L+1) dt !=0,
    15/(16-a)^(L+1) < J_L/m_L < 15/(16-b)^(L+1).

The strict inequalities follow from a positive beta-weight integral on the open interval. The perturbation is supported strictly inside (0,1); thus delta r(z)=integral_a^b u^(z-1)g(u)du is entire in complex time z. It is O(b^(n-1)) as n->infinity. All original time-source poles, principal parts, and every inverse-power asymptotic coefficient remain unchanged. This stronger all-pole statement is inherited in spirit from CE-01; the rational-ladder and zeta calibration additions follow below. An entire correction need not be a rational function. Imposing the exact rational four-pole contract eliminates it.

## GM-04 — rational stabilization ladder, BOTH truth labels

For either of GM-02 or GM-03 let L run over L0=N+1, L0+1, ... with K fixed. Choose a rational positive scale a_L such that
    a_L D_L <= 2^(-(L-L0+6)),
where for GM-02 take D_L=1+sum |h_(L,j)|2^j, and for GM-03 take D_L=1+sum |p_(L,j)|. These are computable integer bounds. Then any series g=sum lambda_L g_L with rational |lambda_L|<=a_L converges uniformly relative to (1-u) on [0,1], with |g|<=(1-u)/32. In the analytic case the series for g/(1-u)^K converges normally on |u|<2 with an absolutely summable coefficient norm at radius 2. In the compact case it is supported on [a,b], continuous, and its time Mellin transform is entire; no claim of global real analyticity or C-infinity at the compact-support endpoints. One can increase K for individual basis endpoints; only uniform continuity is needed for the integral arguments.

For each L choose a positive rational lower bound b_L<=a_L |J_L| using the beta lower estimates above, explicitly b_L=a_L times 15 |m_L|/(16-a)^(L+1) for compact a=1/4, and a=0 for analytic. Then b_L->0. For ANY real target x' with |x'-x|<b_(L0)/2, inductively choose rational lambda_L so
    |lambda_L|<=a_L,
    |e_(L+1)|<b_(L+1)/2,
    e_L=x'-x-sum_(j<L)lambda_j J_j.
Indeed |e_L|<b_L/2 implies |e_L/J_L|<a_L/2; rational numbers can approximate this ratio to arbitrarily small positive tolerance, in particular b_(L+1)/(2|J_L|). This defines an infinite sequence of rational coefficients with residual->0. The sum of its endpoint contributions is x'-x by uniform convergence. At every clock n ONLY the finitely many L<=n can contribute to the moment integral, since all later directions annihilate u^(n-1). Therefore r_g(n) is rational exactly for every n, and all U_g,n are rational. This is not a sequence of different horizon-dependent seeds: each target defines one full infinite source with U_0=0. For computable x' the selection is computable by certified intervals and enumerating rationals until the strict inequalities hold. J_L is computable, for example via the positive binomial/beta series in the probes with an explicit geometric remainder.

Thus there is a genuine OPEN interval of endpoints of positive rational-at-every-clock moment sources matching the original N terms, original unweighted sum, and the analytic or compact regularity contract. The compact variant also matches all original time-source poles and asymptotics. By scaling down all a_L by any positive rational factor one can make the entire perturbation arbitrarily small while retaining a nonempty interval.

Every such interval contains a base-16 cylinder (finite radix prefix) and, within that cylinder, two computable irrational endpoints:
  normal: append the concatenation of all positive integers in hexadecimal (classical base-b Champernowne theorem);
  nonnormal: append digit 1 at square positions and 0 elsewhere (nonzero-digit density zero, unbounded zero gaps and infinitely many ones imply irrationality).
See Copeland–Erdos general theorem as stated in Pollack and Vandehey, Canadian Mathematical Bulletin 58 (2015), DOI 10.4153/CMB-2014-047-2; finite prefix changes preserve normality. Either endpoint can be chosen in any prescribed original finite completed-digit cylinder by shrinking the interval (the actual x is irrational and not on a finite radix boundary). Both target labels have the SAME finite exact original source history, zero seed, rationality at all clocks, positive density, unweighted forcing sum, and—in compact class—all time-source pole data/asymptotic jets. They are different source laws outside the matched observation fiber; do not describe them as both satisfying the literal four-pole law. The finite probes execute eight rational ladder steps for each explicit endpoint type, not the infinite construction itself.

Status GM-01–04: scoped paper deductions; the exact source and seed remain the target. This is an explicit extension of #467, not an original-source counterexample or an independence/undecidability theorem. The next lamp is the spectral calibration test in SPECTRAL.md.
