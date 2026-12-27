# PRINCIPIA SPECTROSCOPIAE CAUSALIS
## Native Gamma fingerprint inversion, return torsion, and the source-directed diagonal band for selected Aphex cancellation

Research-only continuation of PRINCIPIA SYNCHRONIAE ARITHMETICAE (SA, draft #1023, head `f905aa851ab551217f8116a56ff4091e964fe0e1`, tree `e42a3a4e3edbb9049ac1a81bb5d9ae608ca4e68f`). Its base is CR #1022, then IR #1019. Additive; no historical theorem promotion.

### Hole contract

**Steelman.** The useful invariant of an arithmetic atom is not its enumerable label alone but its return map, winding, fibers and signed source fingerprint. The author's Cantor observation is taken as an *addressing instrument*: a finite rule for each coordinate of a countably addressed infinite form, and a coherent diagonal of source-cut addresses for the actual return geometry. We distinguish that from claiming that an arbitrary infinite path has been finitely traversed, or that diagonalization itself selects a normal path.

**Target.** Derive a quantitative source-directed diagonal reduction of the selected Aphex Gram of SA-04 to signed Gamma-fingerprint flux, retaining winding, conductor and all unfinished source intervals. Prove the inverse map from native lag mass to source aperture, the complete-vs-local topology discriminator, and a quantitative Fourier lift. Test a shape-only/width-only counterfeit and finite fingerprint mutants. Show exactly which signed sum remains open; do not exchange a source-hypothesis average for the selected native address.

**Domain:** radix b=16, canonical Duck A=pi/b and X_n=b^n A from IR's zero seed (BBP is the dependency identifying A with pi), fixed integer k>=1 unless stated, finite chronological windows starting s>=0, exact pole grammar, signed marked source, gamma block n>=0,k>=1,g>=1 in IG/RG's 1/b convention, arithmetic circle/solenoid and ordinary integer harmonics for the selected Gram. All averaging on candidate alpha is explicitly over a declared Lebesgue interval, not a physical law of the native source. No quantum or gravitational identification.

**Sources:** [Duck](../../../observational_succ/duck_bbp.py), [IR](../principia_redistributionis_informationis/POLE_CONSTRUCTION.md), [RG](../../2026-12-23/principia_reciprocitatis_geometricae/probe.py), [NG](../../2026-12-23/principia_nexus_geometrici/probe.py), [CR](../principia_cyclotomiae_reciprocae/README.md), [SA](../principia_synchroniae_arithmeticae/README.md). [Main frontier](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md) separates selected coherent Riesz bank bounds from the normality spine: this packet does not assert an estimate of that bank. The proofs are new combinations of classical Fourier, integration, topology and the native source, not claims of new classical theorems.

## SC-01 — Invert the authentic Gamma source fingerprint

Use r_j as in Duck/IR, b=16, offsets d=0,3,4,5 and signs c=4,-2,-1,-1. SA-01 gives the positive total lag mass, in the parent 1/b normalization, for unit block g=1:

    M(n,k) = integral dlambda_(n,k,1)
           = (r_(n+1)-r_(n+k+1))/b.

Each signed lane obeys the same identity with its own r_(j,d)=c/(8j+d-7). Positivity of the total follows from the literal rectangular representation. Its quantitative native bounds are

    15 k/(8n+1+5+8k)^3 <= M(n,k) <= 15 k/(8n+1)^3.

Proof: RG rectangle weights have total volume 120k, integrate x^2 exp(-(a+c)x) dx = 2/(a+c)^3, divide by b. M decreases strictly in n by positivity of the rectangle density. Individual signed lanes remain separable.

**Mass-to-source inversion.** Because each pole tends to zero,

    r_j = b sum_(ell>=0) M(j-1+ell*k,k).

The same identity is signed and exact by lane. Without the terminal r->0 boundary, a k-periodic homogeneous source is invisible to this difference operator. At k=1 the complete canonical coordinate is therefore

    A = b/(b-1) sum_(n>=0) (1-b^(-n-1)) M(n,1).

Telescoping and Tonelli for the positive total (absolute convergence for the four individual lanes) prove the formula. This is a reconstruction from the *masses* of authentic whole fingerprints, not from arbitrary normalized curves with lost mass. If the masses alone are known, the boundary is essential. Full normalized native fingerprint also identifies n,k,g,scale (SA-03B) under the prescribed source grammar; it then gives the anchor from that grammar.

**Finite addressed reconstruction:** for J>=1 retain M(0,1),...,M(J-1,1) and the literal terminal r_(J+1), including all four lane masses and anchors. Recover the previous J forces backwards via r_j=r_(j+1)+b M(j-1,1). Consequently the actual finite hypothesis aperture in IR is

    I_J=[A_J,A_J+delta_J],
    A_J=sum_(j<=J)b^-j r_j,
    delta_J=b^-J r_(J+1)/(b-1),        A_0=0.

This is the Gamma-inverted source address (no extra chosen cutoff value). The native A is in every I_J. The intervals are nested and shrink. The receipt compares independent exact mass, rectangle and Duck paths. Normalized-only responses need their mass or known grammar; this theorem does not identify arbitrary sources by their shapes.

### Selected lag source-payment bound

In canonical (not scaled) coordinates use accrued U_n, tail T_n, X_n=U_n+T_n. Let u_n=U_(n+k)-U_n and e_n=T_(n+k)-T_n. The block recurrence is e_(n+1)=b e_n+b M(n,k), with true subexponential terminal condition e_n->0. Thus

    e_n = -sum_(j>=0) b^-j M(n+j,k) < 0.

Truncate at depth d; the remaining negative magnitude is bounded by b^(1-d) M(n+d,k)/(b-1). Each signed lane has its own one-sided bound with its own sign. For any s,N,k,

    |e_n| <= b M(n,k)/(b-1),
    sum_(n=s)^(s+N-1) |e_n|
      = sum_(j=0)^(k-1) (T_(s+j)-T_(s+N+j))
      <= k T_s.

The telescoping identity holds also for N<k. Put K(x)=B2({x})-b^-2 B2({b x}), the native NG Aphex kernel with slope magnitudes <=L=(b-1)/b; K(0)=K0=(1-b^-2)/6. Denote the selected energy E_N(s,k)=mean_(i,j) K(y_i-y_j), y_i=(b^k-1)b^(s+i) A, and accrued version E_raw=mean K(u_(s+i)-u_(s+j)). We obtain

    |E_N-E_raw| <= (2L/N) sum |e_n|
                 <= min( (2L b/((b-1)N)) sum M(n,k), 2L k T_s/N ).

The finite common source interval gives an additional independent certificate at any J>=s+N+k-1: error in y_n is its coefficient (b^k-1)b^n times delta_J, and pair Lipschitz gives error <=2L mean row error. The sharper signed Gamma tail intervals are intersected, not replaced by zeros. This is a decaying **transfer error**, not decay of E_raw itself. Sign of pair work is governed by the actual phase chamber, not just positivity of M. Raw lifts, per-lane signs, complete lag intervals and shared residual all remain in receipt.

## SC-02 — Topological return fingerprint: the hole count is not enough

A scale-free tick signature forgets how the circle is covered. The actual k-step radix return on S^1 is f_k:x->b^k x (mod 1). Put m=b^k-1. Its lag map is the group homomorphism f_k-id:x->m x, an m-sheeted covering with kernel Z/mZ. The same observed lag angle has m possible reference phase addresses.

A canonical topological object attached to this return is the mapping torus T_(f_k)=(S^1 x [0,1])/((x,1)~(f_k(x),0)). It is a CW complex, not generally a manifold or a spatial torus. Its cellular chain groups are Z in degree 2, Z^2 in degree 1 (circle and time loop), Z in degree 0. d_1=0; a cylinder cell attaches by the difference of the circle's initial loop and its b^k-fold return, so d_2(1)=(1-b^k,0), up to orientation. Smith reduction gives

    H_0=Z, H_1=Z directsum Z/(b^k-1)Z, H_2=0.

Thus **every k has the same rational first Betti number 1, yet different first homology torsion** (15,255,4095,...). The torsion here is canonically the character quotient of the lag ambiguity: coker(f_k^*-id) on the integer circle characters, dual to ker(f_k-id) on circle phases. This is stronger than genus/number of holes or computational step count. It is not a classification of all arithmetic atoms or a physical topology claim.

The coherent b-adic inverse-limit circle (solenoid) retains the fractional labels from SA: its characters are the direct limit of integers under multiplication by b, Z[1/b]. Explicitly the level-j character p corresponds to p/b^j, coherent under refinement. Its Cech H^1 has the same direct-limit description by continuity of Cech cohomology on this compact inverse system. The return acts by multiplication b^k, and its character cokernel is Z[1/b]/m Z[1/b] isomorphic to Z/m because gcd(b,m)=1. Ordinary labels may be enumerable while the compact phase space is not; quotienting or enumerating addresses does not preserve the marked maps or homology.

**Exact retained energy of the cover.** Average a phase measure mu under translations by a/m for a=0,...,m-1, call it R_m mu. Fourier coefficients survive exactly at h divisible by m; since w_h=1/(2 pi^2 h^2), the full Green budget is

    J(R_m mu)=m^-2 J(m_*mu),
    J(mu)=J(R_m mu)+[J(mu)-m^-2 J(m_*mu)].

The bracket is nonnegative signed-mode complement from the torsion fiber, not evidence of normality or a disposable correction. The averaging projection commutes with the radix push since b permutes ker(m). A finite exact rational test uses the Bernoulli multiplication identity for the pair kernel, not a numerical eigenbasis. Mere zero torsion-projected energy does not exclude a nonuniform fiber law.

### Quantitative lift from the selected transverse energy to all original fixed characters

This strengthens SA-04's two-sided asymptotic proof. Let mu_N be the chronological population of X_(s+i), eta_N=m_*mu_N the k-lag population, T=E_N(s,k)=T_b(eta_N). For signed integer h!=0 write h=b^v u with b not dividing u. Denote F=hat mu_N and G=hat eta_N (either common Fourier sign convention). Let R>=1 and compare F(u) with the average of F(u b^(ki)), i=0,...,R-1. A chronological shift by j costs <=2j/N in any unit-modulus character average. The error of this first average is <=k(R-1)/N.

By Cauchy-Schwarz, the squared modulus of this average is bounded by the population average of the squared pointwise character sum. Expand it: the diagonal contribution is 1/R, and a pair i<i+d has frequency difference b^(ki) u(b^(kd)-1). This is exactly a multiple of the torsion m. More precisely the lag character is

    ell_d=u(1+b^k+...+b^(k(d-1))),    b does not divide ell_d.

The remaining b^(ki) shift on eta_N costs <=2ki/N. The exact primitive Aphex weights for signed +/-ell give |G(ell_d)|<=pi |ell_d| sqrt(T). Summing i<j (sum i=R(R-1)(R-2)/6) gives the finite inequality

    |F(h)| <= (2v+k(R-1))/N
              + sqrt(1/R
                     + (2/R^2) sum_(d=1)^(R-1) (R-d) min(1,pi |ell_d| sqrt(T))
                     + 2k(R-1)(R-2)/(3NR)).

This bound also holds for any real completion alpha in place of A, at a fixed start, since only chronological radix shift and exact lag map were used. The proof applies to all R (small R or large boundary errors may yield only a trivial bound). The test implementation uses pi<4 and an outward-rounded rational square root; an independent certified Fourier oracle using Machin's pi interval and rational Taylor enclosures checks actual finite rational source centers. No finite scalar test stands in for the proof.

For fixed h,k and T->0, choose R->infinity slowly with R/N->0 and b^(k(R-1)) sqrt(T)->0, e.g. R-1 no greater than both sqrt(N) and log_b(1/T)/(4k) (if T=0 use sqrt(N)). This proves fixed-character decay quantitatively using only the selected primitive transverse energy. It does not first require putting back its missing harmonics by a separate operator preparation. For a finite character cutoff H, sum the resulting squared bounds with Green weights and add the residual tail <=1/(pi^2 H). Torsion congruence is precisely what makes this lifting possible. It does NOT furnish T->0 in the first place.

## SC-03 — Exact winding cancellation on a hypothesis interval, with the horizon obstruction

Let phi(x)=(B3({x})-b^-3 B3({b x}))/3, B3(t)=t(t-1)(t-1/2). It is continuous, periodic and phi'=K, so a complete integer winding integrates to zero exactly. Since |B3|<=1/8, osc(phi)<=Cphi=(1+b^-3)/12. K has range length 1/4 (slope formula from NG, min at 1/2 for b even).

For any interval I=[a,a+delta], delta>0, and positive integer pair degree q, define

    F_q(I) = (phi(q(a+delta))-phi(q a))/(q delta).

This is exactly the uniform interval mean of K(q alpha), not a new fitted observable. It carries both endpoint decks, signed fractional remainder and number of full turns. For the actual selected lag window, i<j and

    q_ij=m b^(s+i)(b^(j-i)-1) = m (b^(s+j)-b^(s+i)).

These degrees are distinct within a window: the exact b-power valuation recovers s+i, then the remaining b-power minus one gives j-i. The mean Aphex energy is

    Avg_I E_N = K0/N + (2/N^2) sum_(i<j) F_(q_ij)(I).

Using |F_q|<=Cphi/(q delta) and geometric summation,

    sum_(i<j) 1/q_ij <= b^(2-s)/(m(b-1)^3),
    0 <= Avg_I E_N <= K0/N + 2 Cphi b^(2-s)/(N^2 delta m(b-1)^3).

A conditional winding-cancellation bound, exact even in huge unresolved conductor sectors. Can also clip at K0. Independent trapezoidal integration on every fold chamber verifies finite integrals. For modest total fold count, the union of pair fold knots partitions I into intervals where whole E_N is affine, so the endpoint sweep computes its **exact minimum and maximum on the hypothesis fiber**. Over a larger winding budget the receipt retains total wall count, periodic antiderivative, discrepancy envelope and an explicit non-exact range flag. No forced finite enumeration of enormous covers.

**Horizon:** native delta_J lies between b^-J/(8J+6)^2 and b^-J/(8J+1)^2 (rewrite r_(J+1) as 6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)], a=8J+1). If all endpoints through s+N-1+k are known at J, every q_ij delta_J<1. This says interval length less than a full turn, not that it never crosses an integer boundary. If b^s delta_J>=1 (e.g. s>=J+ceil(log_b((8J+6)^2))), the residual aperture permits strong averaged cancellation. This is the moving hypothesis horizon, not access to a secretly random future.

Let R_q(A,I)=K(q A)-F_q(I) be the selected-point debt. It obeys |R_q|<=min(1/4,L q delta). Splitting by gap j-i<=R pays the nearby contribution to the mean-vs-selected discrepancy by <=R/(2N); the signed far remainder is not paid by this bound. The selected point is not uniform over I_J. For each fixed J the mean tends to zero, and for fixed N the mean approaches the selected E_N as J->infinity. Exchanging these limits would be exactly the missing proof. Locked intervals [0,delta_J] with the same native widths, but wrong centers, give a decisive countercontrol (mean tends to zero at fixed J, selected E_N=K0 for all N).

For completeness, with ANY fixed nondegenerate I, the bound is summable along N=ell^2. Markov/Borel-Cantelli for each rational threshold then gives E_(ell^2)->0 for Lebesgue-almost-every alpha in I. The average Hilbert feature norm has interpolation bound 2 sqrt(K0)(N-M)/N when M<=N, so this extends to all N. SA-04's proof (which uses just the radix orbit) yields normal alpha almost everywhere on I. This is the classical metric-typicality conclusion, including a source-addressed interval rate, not selection of the special native A.

## SC-04 — Cantor addressing: the source-selected winding diagonal

This is the principal narrowing. No single common source cut is needed for all pairs. The native aperture gives every pair its own **critical cut**

    j*(q)=max{J>=0: q delta_J>=1},
    q delta_(j*(q)+1)<1.

For native q_ij the set is nonempty: q>=225 and delta_0=47/225. It is a finite address, since delta decreases faster than b^-J, and is computable by monotone search using the exact reconstructed source. In particular

    b^J (8J+1)^2 <= q < b^(J+1)(8J+14)^2,  J=j*(q),

by the preceding lower/upper aperture bounds. Thus J=log_b q-2 log_b(log_b q)+O(1) as q->infinity. This is not an arbitrary fitted address.

### One diagonal per later endpoint, with at most one tick ambiguity

Define Q_j=m b^(s+j) and D_j=j*(Q_j). Then

    q_ij=Q_j(1-b^(-(j-i))),    L Q_j<=q_ij<Q_j,
    D_j-1<=j*(q_ij)<=D_j.

Proof: q_ij delta_(D_j-1)>=(b-1) Q_j delta_(D_j)>1 if D_j>=1, while q_ij<Q_j guarantees the other inequality. Moreover D_(j+1)-D_j is 0 or 1, since Q_(j+1)=b Q_j and delta_(J+1)<delta_J/b. This exhibits a precise monotone staircase of source addresses for increasingly large endpoint atoms. For fixed k,s, D_j=j+s+log_b m-2 log_b j+O(1) as j->infinity. The number of pauses is logarithmic to within bounded error. The topology and the Gamma aperture jointly determine which cuts must be paired. A plain enumeration of pair labels lacks this relation.

### Diagonal flux identity and uniformly small off-band carry

For integer W>=0, select lower cut l_j=max(0,D_j-W) and upper cut u_j=D_j+W+1. The authentic interval sequence I_J is nested. For every pair in row j define its signed flux

    F_(q_ij)(I_(u_j))-F_(q_ij)(I_(l_j))
       = sum_(J=l_j)^(u_j-1) [F_(q_ij)(I_(J+1))-F_(q_ij)(I_J)].

The second expression is a signed source refinement flux, not a sum of positive energies. When D_j<W include the explicitly retained initial lower boundary F_q(I_0) in that pair, rather than throwing away the clipped part. Let DFlux_N,W be 2/N^2 times the sum of these signed band fluxes and clipped initial boundary terms. All terms are exact rational functions of finite source cuts and the periodic cubic primitive.

**Theorem.** For every s,N,k,W on the native path,

    | E_N(s,k) - K0/N - DFlux_N,W | <= (Cphi/L + L) b^-W.

Proof: if D_j>=W, then q_ij delta_(D_j-W)>=L b^W, so the early mean is bounded |F_q(I_l)|<=Cphi/(L b^W). If D_j<W that early term was explicitly retained, so no early error. At the upper cut, q_ij delta_(D_j+W+1)<b^-W, because Q_j delta_(D_j+1)<1 and each further shrink is faster than b^-1. Hence |K(q A)-F_q(I_u)|<=L b^-W for the actual A in I_u. Sum over pairs with 2/N^2 factor <=1. Proof is uniform over all native A compatible with the upper cuts; no random point selection. Raw band flux without the clipped boundary differs by at most 2 Cphi b^(2-s)/(N^2 delta_0 m(b-1)^3); the exact boundary is retained in the receipt and used in the stated theorem.

**This is a selected error estimate**, not merely an averaged energy identity: it confines all unproved cancellation to a narrow row-dependent band of actual finite source refinements, uniformly controlling the discarded early and late tails without setting them to zero. The diagonal width can be logarithmic. E.g. W_N=ceil(log_b N) makes off-band error O(1/N) while the band contains at most 2 W_N+1 refinement levels per row (the clipped initial boundary is separate).

**The one-sided selected target.** At s=0, any fixed k>=1, take N_ell=ell^2 and W_ell=ceil(log_b N_ell), W_1=0. Combining this theorem and SA-04 with the feature norm interpolation in SC-03 gives the exact equivalence

    pi base-16 normal
       <=> lim_(ell->infinity) DFlux_(N_ell,W_ell) = 0
       <=> limsup_(ell->infinity) DFlux_(N_ell,W_ell) <= 0.

The last equivalence uses E_N>=0, K0/N and off-band errors ->0. Each term of this one countably addressed diagonal is finite and exact, read directly from the native source. Crucially the sequence is not selected *by assuming* the limit goal. A source-specific estimate of its signed sum is still required. This is a new quantitative localization of the selected normality-equivalent hole, not its closure.

### Where the author's Cantor intuition lands

A countable enumeration of all finite prefix addresses is not a parameterization of all infinite paths. The inverse-limit path space {0,...,b-1}^N is uncountable: for any proposed enumeration x^(n), the diagonal d_n=(x^(n)_n+1) mod b disagrees at address n. If the rows are queryable, each digit of d has a finite recipe. The recipe is not a finite completed traversal of every digit. Nor can there be an effective total enumeration of all total computable digit paths with effective digit evaluation: the diagonal would be computable and missing. This does not prevent a specific computable path such as the BBP source from being pinned by a finite formula and coherent cuts.

The author's *allowing form* is used positively here: the array of finite Gram probes has two resolutions, row endpoint and source-cut depth. The exact Gamma-inverted aperture supplies the critical diagonal D_j, and the coefficient 16^-W specifies the partial-walk error to its infinite-place limit. No arbitrary reordering over N can preserve both this return torsion and this quantitative addressing unless it carries the structure explicitly.

A topology-only diagonal cannot prove the signed sum vanishes. Arbitrarily long repeated zero blocks can be arranged after any initial prefix (choose a block longer than all preceding history times the stage), giving a countably specified nonnormal path, while every interval contains normal completions by the previous metric proof. Same address system, different outcomes. More tightly, locked hypothesis intervals [0,delta_J] reproduce **the same** critical staircase, pair degrees, interval widths and band error bound, yet their selected energy is K0. Their signed band flux is asymptotically K0, not zero. These are inadmissible centers for exact BBP and not a counterexample to the native goal; they refute replacing the signed center/phase by the combinatorics of the staircase alone.

## SC-05 — Finite spectral probe mutation: why complete fingerprints are load-bearing

SA-03B separates exact full normalized Gamma laws in the native family. Finite probe observations outside the known grammar are weaker, even when marks and exact masses are retained.

For a rational, executable control let y=t^8 and rho be the pushforward of P(t)dt to [0,1]. Its moments are r_(n+1)>0. For J>=1 there exists a unique monic degree-J polynomial p_J(y) orthogonal to 1,...,y^(J-1) in L^2(rho): the Gram matrix is positive definite since rho has positive density on (0,1). It has rational coefficients by exact rational Gaussian elimination. Perturb the positive lane +4 by epsilon P(t) p_J(t^8), keeping the three negative lanes unchanged. For |epsilon|<=1/(2 sum |coefficients|), total density P(t)(1+epsilon p_J(t^8)) stays positive on (0,1) and the +4 lane stays positive as 0<=P<=4. This preserves each lane's first J source moments, and thus any mass fingerprint using only those moments. It changes complete A:

    p_J(b) integral p_J(y)/(b-y) d rho
       = integral p_J(y)^2/(b-y) d rho >0.

Indeed (p_J(b)-p_J(y))/(b-y) is a polynomial of degree J-1 orthogonal to p_J. Consequently the variation is nonzero, with magnitude per unit epsilon at least ||p_J||_(rho)^2/(b |p_J(b)|). All are exact rational tests and bounds. Rational complete coordinates exist among arbitrarily small perturbations by density and linear dependence on epsilon; the perturbations preserve positivity, chronological exchange and the analytic boundary but not exact pole grammar. Do not assume they preserve the full Gamma laws.

Even a finite set of exact integer Mellin moments, masses and raw source moments can be preserved with compactly supported perturbations. On a closed interval H inside (0,1), their finitely many test functions belong to the span V of polynomial-in-t and polynomial-in-t times (-log t)^p, p a nonnegative integer, with real coefficients. The resolvent f(t)=1/(b-t^8) is not in V: equality on H would extend as real-analytic functions to (0,b^(1/8)), but at the positive endpoint f has a pole and the other functions are analytic. In L^2(H,dt), let g=f-proj_V f; it is continuous and nonzero on H, orthogonal to all tests and integral_H f g=||g||^2>0. Extend by zero outside H and perturb the +4 lane by epsilon g, small enough to preserve both the total positive density and positive lane (P has strictly positive minimum on H). All prescribed finite linear moment tests, including their signed-lane versions, are unchanged; normalized moment ratios with preserved denominators are unchanged too. The completed coordinate varies on a nondegenerate interval. By SC-03 that interval contains normal numbers and rationals (nonnormal). This is a mathematical control for finite tests without assuming the four-pole grammar, not a claim that a finite set of full, continuous Gamma laws leaves the source free. IR's exact grammar rigidity / full-law injection remain intact. The compact-support control is analytical, the polynomial mass control is executed.

## Verdict and next discriminating lamp

- PROVED: signed mass inversion and terminal-aware transfer, torsion return discriminator and exact energy complement, quantitative Fourier lift from selected energy, conditional winding mean and exact finite range sweep, native staircase plus **selected diagonal localization with exp-decaying off-band error**, diagonal normality criterion.
- REFUTED (unrestricted): bare enumeration, Betti-number classification, pair degree/width/staircase equivalence, generic conditional averaging or finite fingerprint matches imply native normality. Receipts and scoped countermodels above. Full native Gamma law remains informative; no finite-countermodel is claimed grammar-valid.
- OPEN: cancel the signed row-addressed DFlux_(N_ell,W_ell) using the actual centers A_J and the complete four-pole phase structure, with normalized far-row contributions and their signed carries (not just width/topology). A next useful probe is adjacent later-endpoint rows on the same/staircase-successive source cut: compare their signed phi endpoint contributions under q->b q, explicitly keeping the source-induced residue of b A_(J+1)-A_J modulo the pair degree. Any claimed cancellation must survive source-address mutation and the locked-center counterfeit. Additional open domains: growing k, physical time/stress, actual EHHS state-preparation, dynamic oscillator feedback, full repository gates. No physical or normality proof.
- Unknown-unknown carry: common source remainder, every signed lane, full cuts and winding/alias counts, phase interval endpoints, clipped boundaries, unenumerated fold range, exact selected far defect, and unproved normalization/state identifications all remain labeled. The mathematical packet does not claim to quantify information outside its declared domain.

See [CLAIMS.md](CLAIMS.md), [VALIDATION.md](VALIDATION.md), [receipt.json](receipt.json), and run `python research/2026-12-24/principia_spectroscopiae_causalis/probe.py`. No merge or edits to prior work.
