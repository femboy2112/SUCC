# PRINCIPIA RADICIS — rooted square, harmonic finite-part aperture, negative-zeta detector and the arithmetic boundary

2026-12-13 America/New_York. Author cue: 2-log_2(3)=2(1-log_2(3)/2), resembling inverse-golden minus Euler–Mascheroni with a point-rooted reference. Steelman: recover the genuine rank-two normalization, distinguish algebraic projective weights from logarithmic finite parts, derive source-preserving positive band and height resolvents, then exploit the integer root in a compressed exact block map. Test against a coherent negative-anchor boundary. Additive continuation of MODULATIONIS MD-01–04, predecessor 6060ebb3d5350acb9fa472604f984b3bc55726d6 on draft PR #924; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. Read AGENTS.md; read-only donors #915 4eae236deb98104bce3db74c5c4ce7d9bb6c45c7 RECURSIVE_CAUSAL_RECTANGLE.md RR-01–05, CAUSAL_LOGARITHMS.md, BETA_SPIRAL_CENTERS.md; #916 65e66262f6e496cab727d37e60b60adb78efdd51 FR-01–04; main docs/wiki/The-Oily-Macaroni-Principle.md; #923 6ce059eb7e1479e4d499a50deb40914e6f9a2bfe RO-13–18 and prior RO-07–12; negative-anchor precedent #922 b2399a22413275bf34ce52d4c78df7d7f55ba4f1. No donor edits, no canonical promotion. Classical meromorphic zeta, Laurent expansion and integer values checked at NIST DLMF 25.2 and 25.6 (https://dlmf.nist.gov/25.2 and https://dlmf.nist.gov/25.6). All new claims below have elementary proofs; no priority assertion, physical identity, universal Collatz, BBP normality or RH inference.

Notation: original source n>=1 with w_n=8/[pi^2(2n-1)^2]. The actual odd-event trajectory is y_0=oddpart(n), y_(j+1)=A(y_j)=(3y_j+1)/2^a_j, a_j=v2(3y_j+1). All y_j positive odd, alpha=log_2 3, e_j=log_2(1+1/(3y_j)). The shortened clock has two states in the trivial cycle; the odd clock has one. Set x_j=1/y_j, e_*=2-alpha, d_C=e_*/2=ln(4/3)/ln4. Keep the dyadic clock/word and actual integer labels whenever selecting an arithmetic trajectory.

## RD-01 — the rooted projective square and the shared Euler finite part [PROVED LOCAL]

The exact gap-two branch F(y)=(3y+1)/4 is affine with root 1; F(y)-1=(3/4)(y-1). Its projective matrix [[3,1],[0,4]] has eigenvalues 4,3. After division by 4 it is row-stochastic and reducible, with the second state absorbing; the nonconstant eigenvalue is 3/4. Its powers contract the first coordinate toward 1. This Markov readout of the affine matrix is declared, not a probabilistic substitution for literal Collatz. The actual branch is legal only when a(y)=2. In particular its normalized logarithmic transverse contraction is exactly

    -ln(3/4)/ln4 = 1-log_2(3)/2.

Contrast RR-04's golden matrix [[0,1],[1,1]], with Perron eigenvalue phi and other eigenvalue -lambda, lambda=1/phi. Its projective map x->1/(1+x) fixes lambda and -phi; the oriented cross-ratio multiplier is -lambda^2. The Perron-conjugated row-stochastic matrix [[0,1],[lambda^2,lambda]] is irreducible (and aperiodic). The difference is affine integer anchor versus projective aspect ratio, not a claim that the golden map lacks fixed points. The original Oily scalar is (1-gamma)-lambda^2=lambda-gamma, using the Gamma(2) log and branching fixed-point observers. Neither the golden determinant residual-life mean nor the eigenvalue logarithm equals lambda by definition. Do not equate d_C with the Oily scalar.

For integers 0<a<=b, compare harmonic sums and integrals:

    H_b-H_a <= ln(b/a) <= H_b-H_a+1/a-1/b.

Both inequalities follow by monotone rectangle comparison. Thus H_(bN)-H_(aN)->ln(b/a) with explicit rational error <=(1/a-1/b)/N. In particular d_C=[(gamma+ln4)-(gamma+ln3)]/ln4, since H_(bN)-ln N->gamma+ln b. The common Euler–Mascheroni finite part cancels; this is structurally different from subtracting gamma from an algebraic weight. For a literal state y, the THREE integer endpoints (3yN,(3y+1)N,4yN) split the exact harmonic difference at finite N. As N increases, the two pieces converge respectively to ln(1+1/(3y)) and ln(4y/(3y+1)), with the rectangle errors above (uniformly bounded by 1/(3N) on positive y). Their sum is ln(4/3), for all y. The second piece vanishes exactly at y=1. No regularized divergent sum is treated as a positive ordinary sum.

## RD-02 — the positive rooted-band profile and its Mellin finite parts [PROVED LOCAL]

Use the probability occupation beta_rho on compact reciprocal-height space K={0} union {1/y:y positive odd}, defined by

    beta_rho = sum_n w_n (1-rho) sum_(j>=0) rho^j delta_(x_j(n)),  0<rho<1.

There is NO atom at 0 at finite rho. Define t_0=ln3,t_1=ln4 and f_rho(t)=beta_rho{x: ln(3+x)>=t} for t_0<t<t_1. The actualized current at state x cuts the fixed band [t_0,t_1] at ln(3+x):

    ln(4/3)=int_3^(3+x) dt/t + int_(3+x)^4 dt/t.

The first piece is ln2 times the MD-01 oriented arc length. The source-normalized current from MD-03 is exactly

    G_+(rho)=int_(t_0)^(t_1) f_rho(t) dt / ln(4/3).

The function f is decreasing, bounded between 0 and 1, and the source weight is retained. This is a declared real logarithmic coordinate, not physical energy.

For Re s>1 form the analytic dilation difference

    E_rho(s)=zeta(s) int_K [3^(1-s)-(3+x)^(1-s)] dbeta_rho(x).

The matched total-band response E_full uses x=1. The bracket equals (s-1) int_(ln3)^(ln(3+x)) exp(-(s-1)t) dt by direct differentiation. Consequently

    E_rho(s)=(s-1) zeta(s) int_(t_0)^(t_1) exp(-(s-1)t) f_rho(t) dt.

The compact support and bounded profile make the integral entire; (s-1)zeta(s) is entire by its simple pole of residue 1. Therefore E is entire, and E_rho(1)=int f, E_rho'(1)=int (gamma-t)f by Laurent expansion. Ratio to E_full at s=1 gives G_+. This supplies a source-conditioned finite-part family, with common Euler term and explicit arithmetic cut. The shared zeta factor is introduced as a matched analytic comparison and cancels in the ratio. It does NOT provide new prime data or force a positivity statement on the original completed Weil form. In particular (s-1)zeta(s) alone is not asserted to be a probability Laplace transform. Divide out that common factor for the actual positive compact-band Laplace transform.

## RD-03 — negative odd zeta apertures isolate the integer root uniformly [PROVED LOCAL; selected asymptotic OPEN]

For real k>0 define the right-end exponentially weighted relative band

    Q_k(rho)=int exp(k t) f_rho(t) dt / int exp(k t) dt
             = int_K [((3+x)^k-3^k)/(4^k-3^k)] dbeta_rho(x),

with the same band endpoints. It is the removable relative E_rho(1-k)/E_full(1-k) even where the common zeta factor vanishes (positive real integral denominator after removal). At positive even k=2,4,..., negative odd zeta values are nonzero; the ratio uses genuine analytic evaluations. At k=2, using zeta(-1)=-1/12,

    E_rho(-1)=(6 int x dbeta_rho+int x^2 dbeta_rho)/12,
    E_full(-1)=7/12,
    Q_2=(6 int x dbeta_rho+int x^2 dbeta_rho)/7.

All integer k have positive rational polynomial decoder in x by the binomial theorem. No unverified zeta value is needed to evaluate the ratio. Denote root occupation b_rho=beta_rho{1}. If tau(n) is first odd-event hit of 1 (infinity on bad seeds), b_rho=sum_n w_n rho^tau(n), with rho^infinity=0. This follows by summing the entire geometric tail at the absorbing odd root. Hence b_rho increases to the true trivial basin weight W_1. Every other point of K has x<=1/3. Set

    R_k=((10/3)^k-3^k)/(4^k-3^k) <= (5/6)^k/[1-(3/4)^k].

The pointwise decoder is one at x=1 and between zero and R_k elsewhere. Therefore uniformly for ALL rho,

    b_rho <= Q_k(rho) <= b_rho+(1-b_rho) R_k,
    max(0,(Q_k-R_k)/(1-R_k)) <= b_rho <= Q_k.

The bounds are sharp for arbitrary measures on K by mixing root with x=0 or x=1/3; these are controls, not claimed selected occupations. Q_k is decreasing in k because the exponential tilt on [t_0,t_1] shifts its mass toward the right (differentiate the expectation of a decreasing profile: its covariance with t is nonpositive by the two-copy covariance identity). Uniform convergence as k->infinity recovers b_rho, not an assumed limit. In particular

    W_bad=1-W_1 <= (1-Q_k(rho))/(1-R_k).

For ANY k=k(rho)->infinity as rho->1, Q_k(rho)->W_1; no limit exchange assumption is needed because the error R_k is uniform. Collatz iff the resulting limit equals 1. At k=2 the nonroot bound is 19/63. Negative zeta samples have a genuine root-resolving effect here through the relative arithmetic polynomial, NOT through the independent analytic values of zeta alone. A high k does not produce a new termination proof; it approaches the actual root occupation observable.

## RD-04 — height resolvent: cycles are poles, escape is lost residue at infinity [PROVED LOCAL]

Use the same beta_rho, not a new reference ensemble. On C excluding the negative odd integers define

    S_rho(z)=int_K x/(1+zx) dbeta_rho(x)
            =sum_(y positive odd) beta_rho{1/y}/(y+z).

For each compact z-set avoiding these possible poles, the integrand is bounded and continuous on K jointly with z (at x=0 it is 0); the series is normally convergent. At each fixed rho, every positive odd y has positive occupation by the n=y term. Its residue at -y is exactly the occupation of y. In addition

    G_+(rho)= [int_0^(1/3) S_rho(t) dt]/ln(4/3).

Proof: integrate 1/(y+t), then average nonnegative quantities.

Let E be actual nonrepeating odd trajectories and B_C true basins of primitive odd integer cycles. Nonrepeating paths visit distinct odd integers tending to infinity; eventually periodic paths have ordinary periodic Abel averages. Thus by bounded convergence per seed and summable weights,

    beta_rho => beta_* = W_E delta_0 + sum_C W_C/p_C sum_(y in C) delta_(1/y).

This is unconditional classification of the limiting measure, not a computation of the basin masses. The limit S_*(z) is uniform on compact sets off possible poles, by the joint uniform continuity and weak convergence (finite z-net argument). Its residue at -y is the corresponding cycle's W_C/p_C, or zero if y not periodic. The root residue at -1 is W_1; different odd cycles have disjoint states. The missing mass is exactly W_E. Indeed

    lim_(t->+infinity) t S_rho(t)=1 for fixed rho<1,
    lim_(t->+infinity) t S_*(t)=1-W_E.

Both limits follow by bounded convergence, since tx/(1+tx)->1_{x>0}. This exhibits a precise order-of-limits defect: first increase t and then rho gives 1; first rho and then t gives 1-W_E. No assertion of a nonzero defect for actual Collatz. Also f_*(t)=Pr_beta*{ln(3+x)>=t} has right-limit 1-W_E at ln3 and equals W_1 on the plateau ln(10/3)<t<ln4, with jumps W_C/p_C at the intermediate genuine odd-cycle cuts. These statements refer to the limiting distribution and its one-sided profile, not to pointwise convergence at every cut without a continuity argument. On K every fixed positive height is isolated, so the corresponding cut event is a finite clopen set away from 0 and does converge.

Equivalently W_E=lim_(H->infinity) lim_(rho->1) beta_rho{ x<1/H }, taking H integer or real positive; this set is clopen in K for each finite H, because its complement is finite isolated points. Uniform tightness of the positive height law near rho=1 excludes escape. A uniform bound on the actual Abel average of any nonnegative function of y tending to infinity would suffice by Markov's inequality. It would NOT by itself exclude nontrivial finite cycles. No such uniform coercive bound is claimed.

## RD-05 — exact root-run compression and parity of its exit kick [PROVED LOCAL]

For y>1 positive odd, v=v2(y-1)>=1, r=floor((v-1)/2). Then r is EXACTLY the number of consecutive a=2 odd steps before the next non-2 step. Indeed 3y+1≡4 mod8 iff y≡1 mod8; while legal the centered map multiplies by 3/4 and decreases v by 2. The endpoint of the maximal run is

    z=1+3^r (y-1)/4^r.

The remaining v2(z-1) is 1 or 2. If it is 1 then z≡3 mod4 and a(z)=1. If 2 then z≡5 mod8 and a(z)>=3. Thus the orientation of the next kick is determined by the parity of v:
    
    v odd -> a=1,
    v even -> a>=3.

The root y=1 is a separate absorbing case, not a finite run. No nonroot y can follow the winding-two affine branch forever. The block (r,a), a!=2, has exact root-centered affine map on its marked legal domain,

    A(z)-1 = [3^(r+1)/2^(2r+a)](y-1) + (2^(2-a)-1).

The run is compressed without losing arithmetic chronology: retain r,a and initial y to reconstruct every skipped state. The full block uses r+1 odd events. By multiplying (3y_j+1)/(3y_j) along the a=2 run,

    product_(j<r)(1+1/(3y_j))=(4/3)^r z/y.

Equivalently the unweighted total normalized defect along the run equals ln(y/z)/ln4, exactly. The general step deficit is
    ln[4y/(3y+1)]/ln4 = 1-a/2 + log_4 y-log_4 A(y).
The weighted time ledger must retain all Abel time weights; the unweighted telescoping identity cannot replace them. In particular this is an exact branch compression, not a proof that skipping runs changes convergence.

## RD-06 — source-specific initial long-run tail and orientation bias [PROVED LOCAL; time-uniform extension OPEN]

The actual trigamma prior is NOT Haar on binary cylinders. For s>=1 put
    P_s=Pr_w{y_0>1, v2(y_0-1)>=s}.

Every such source is uniquely n=2^ell(1+2^s m), ell>=0,m>=1. Thus

    P_s=(8/pi^2) sum_(ell>=0,m>=1) [2^(ell+s+1)m+2^(ell+1)-1]^(-2).

After factoring the denominator, the shift b_ell=(1-2^(-ell-1))/2^s is between 0 and 2^-s. Termwise
    (1+2^-s)^(-2) m^-2 <= (m+b_ell)^(-2) <= m^-2.

Using sum 4^-ell=4/3 and zeta(2)=pi^2/6 gives exact bounds
    (1+2^-s)^(-2) U_s <= P_s <= U_s,
    U_s=(4/9)4^-s.

In particular
    Pr_w{y_0>1,r(y_0)>=r} ~ (1/9)16^-r,
with explicit relative bounds from s=2r+1, not a fitted exponent. For fixed d>=0, P_(s+d)/P_s->4^-d as s->infinity. The conditional excess v-s therefore tends to the geometric law (3/4)4^-d; tails are uniformly bounded by 4^-d/(1+2^-s)^(-2). For s odd, the conditional next-kick-1 probability tends to sum_(d even)(3/4)4^-d=4/5, versus 1/5 for a>=3. A uniform odd 2-adic Haar cylinder would instead yield excess law (1/2)2^-d and orientation probabilities 2/3,1/3. This is a genuine source-dependent difference for long INITIAL runs, not iid sampling, not an empirical selected time frequency, and not a bound for the whole trajectory. The missing estimate is transfer of source control to selected visits near the infinite observation horizon.

## RD-07 — the coherent negative fixed-point ghost in the arithmetic boundary [PROVED LOCAL control]

Consider the compact reports (1/y, exp(2pi i log_2 y), y in Z_2^units, y in Z_3) for actual positive odd y, retaining gap a. Choose arbitrary theta on the circle (represented by c in [1,2), c=2^theta). For depth L put M_L=2^(L+1)3^L. Pick positive odd n_L≡-1 mod M_L in [2^m c,2^m c+M_L) with m=m(L) so M_L/2^m->0 and m->infinity. This is elementary arithmetic progression selection, not a claimed actual infinite positive nonrepeating trajectory. For the first L odd events,
    y_j+1=(3/2)^j(n_L+1), a_j=1 for j<L.
Indeed before each of the first L steps y_j≡-1 mod4, hence v2(3y_j+1)=1. Moreover v2(y_j+1)>=L+1-j, v3(y_j+1)>=L+j. For every fixed finite j, as L increases the reciprocal height tends to 0, the binary AND ternary states tend to -1, the phase tends to exp(2pi i(theta+j alpha)), and the gap is 1. These are exact limits in the product topology; the negative odd fixed point -1 has a(-1)=1. They show a graph-closure orbit at infinity with all finite-window placewise constraints. Its Haar phase law at x=0 with both p-adic coordinates -1 is invariant under rotation by alpha; the lifted growth is alpha-1>0 and the limiting correction vanishes. It is not the actual positive arithmetic diagonal. Both binary and ternary reports can converge together to a negative anchor while real height goes to positive infinity. This is a concrete reason the negative sector is relevant as a control of boundary closure, not as a cause of a positive escape orbit.

The same positive-source initial tail calculation supplies the cost of such a joint cylinder. For even M>=4, Pr_w{y_0≡-1 mod M} uses y_0=M m-1,m>=1, n=2^ell y_0. Factor [2^(ell+1) M]^2 from (2n-1)^2; the shifted denominator is (m-b)^2 with b=(1+2^(-ell-1))/M <=3/(2M). Hence

    (4/9) M^-2 <= Pr_w{y_0≡-1 mod M}
              <= (4/9) M^-2 (1-3/(2M))^-2.

For selected odd-event occupations there is at least a rigorous moving-aperture bound. Since y_j<=2^j n, for integers H,J>=1 with 2^(J-1)H<M-1, no n<=H at j<J can hit the cylinder. Thus its Abel mass is bounded by
    sum_(n>H) w_n + rho^J <=4/[pi^2(2H-1)]+rho^J.
This uses the actual source and clock and proves suppression when precision grows sufficiently fast compared with the aperture and source truncation. It gives no time-uniform vanishing at FIXED precision as rho->1. Nor is every conceivable escaping orbit forced to shadow -1; that is a hostile model, not a classification of escape.

## RD-08 — the sharp source-resolution debt [PROVED LOCAL obstruction]

On the Borel state space consisting of the actual embedded positive odd diagonal and the particular ghost circle above, let P be the genuine odd map on the diagonal and the graph-closure rotation on the ghost. This extension is a declared control; no ghost is an original source. Let nu_0 be the original law of y_0 and mu_rho the exact discounted occupation on this space. The source equation is

    (I-rho P_*) mu_rho=(1-rho) nu_0.

For finite signed measures with total variation norm, P_* is contractive and the inverse is the convergent Neumann series of norm at most 1/(1-rho). For any candidate nu with source residual r=(I-rho P_*)nu-(1-rho)nu_0,
    ||nu-mu_rho||_TV <= ||r||_TV/(1-rho).

This amplification is sharp even under positivity and normalized mass. Let sigma_inf be the invariant ghost measure from RD-07, supported disjointly from actual sources and occupations. For 0<c<=1 set nu=(1-c)mu_rho+c sigma_inf. Its residual equals c(1-rho)(sigma_inf-nu_0), of norm exactly 2c(1-rho); its actual TV error is 2c. Thus O(1-rho) residual alone cannot certify absence of a fixed exceptional boundary mass. A residual o(1-rho) in TV (or a separate rigorous tightness/source certificate) would resolve this particular ambiguity. No assertion that all possible analytic proof strategies fail; this is an exact countermodel to dropping the small source term or accepting its own scale as a vanishing error. It is not a counterexample to Collatz. Likewise no bounded corrector V on actual odd states can have V(y)-V(A(y))>=c>0 uniformly at every y>H: arbitrarily long positive a=1 prefixes wholly above H from RD-07 contradict boundedness by telescoping. A suitable unbounded/source-integrable corrector or a genuine nonlocal weighted estimate remains possible.

## RD-09 — exact finite calibration, inverse compiler and verdict

The negative-odd decoder is rational on each integer source label. It can be evaluated by the inherited RO-18/MD-04 affine bank: at shortened length m and j odd events, 2^m y=B n+C, B=3^j, odd endpoint iff n congruent (2^m-C)/B mod 2^(m+1). For n<=H the necessary word length is at most floor(log_2 H)+2j. This is exact enumeration, with direct oracle used separately; no polynomial-time claim.

For a finite sum over n<=H, j<=J with rational rho, use raw weight (2n-1)^-2 and Z=sum_n(2n-1)^-2=pi^2/8. Write Z_H truncated and T_H=1/[2(2H-1)] for a decreasing-integral tail, so Z_H<=Z<=Z_H+T_H. Evaluate the rational decoder termwise with outward integer-grid rounding. Divide lower raw numerator by Z_H+T_H, upper by Z_H, then add at most T_H/Z_H+rho^(J+1) to upper for omitted source and time mass. This gives a rigorous enclosure with no floating phase or special-function evaluation.

Executed probe.py locally (Python stdlib Fraction), no full checkout: 384 exact harmonic/log bracket comparisons; 903 rational polynomial/monotonicity/gap comparisons including boundary x=0; 8191 root-run cases, 2724 literal compressed steps, both exit orientations; 1446 exact binary-ternary shadow states at six rational mantissa targets; 2379 affine bank entries, 155 decoded labels with independent direct oracle and four polynomial readouts; 9984 exact initial-tail term bounds; 12 exact two-state residual controls. Finite source calibration at H=511,J=64,rho=9/10, 8872 nonroot evaluations with direct forward oracle and rigorous rational tails (NOT this larger inverse bank executed): b_rho in [0.980127808833,0.980914130034], Q_2 in [0.981932521291,0.983780675767], Q_8 in [0.980340365903,0.982187888124], Q_32 in [0.979084191234,0.980931214620]. The Q intervals have deliberately conservative omitted-time bounds; intersecting with the proven root bounds may tighten them. They calibrate the instrument, not a new height record or competitive global bad-mass estimate. All displayed endpoints rounded outward by exact integer arithmetic. The committed executed probe blob is f5dbfa0dffdb5db54ff8da1f0f18d9f30ed6af8a, SHA-256 bafc98ca5abf901256542917576e4d058d345c5dd7375b6cc7402cd726822a65. Receipt blob f40e03cf31defbd140ae52aea7300e1250977904. Full git checkout unavailable (container could not resolve github.com); no root provenance, unittest, observer, ordinal, Lean or hosted CI certified. Connector readback and immutable tree comparison are separate.

Ledger: RD-01–08 PROVED LOCAL within declared scopes. RD-09 finite tests OBSERVED, analytic enclosures PROVED by stated tail inequalities. REFUTED as generic inferences: equal harmonic finite parts identify golden algebra with Collatz; negative zeta values alone determine selected roots; positive finite-window phase and simultaneous binary/ternary coherence exclude boundary mass; an O(1-rho) source residual alone certifies tightness. OPEN: the true source-selected limit b_rho->1, uniform tightness and positive nontrivial cycle exclusion. Next lamp: apply the rooted block compiler to the original weighted inverse bank, with a time-uniform height/valuation control rather than replacing selected visits by RD-06's initial law. Aim for a genuine source-weighted tightness estimate or a certified lower bound Q_k->1 while retaining the exact Abel time labels. The ghost shows why a limiting compactified eigenproblem alone is insufficient. Frodo authenticates n and chronological marks; Sam carries source/time and real/2/3-adic resource; Smeagol proposes the rooted band and negative-zeta aperture; Gandalf enforces root gate, residue/tail and graph-closure firewall; Gollum tries to identify ghost coherence with actual positive arithmetic support. CUCC retains both reports and the source deficit instead of canceling the source term.
