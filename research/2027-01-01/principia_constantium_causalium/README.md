# PRINCIPIA CONSTANTIUM CAUSALIUM
## Source-locked integration rails, the Eisenstein boundary discriminator, and Newton open-path comparison

Research-only additive continuation of draft PR #1259 on research/principia-localizationis-hilbertianae-2027-01-01, exact parent 0518e86b1a82e3434bb0d2075ad5350b3985781e. Do not merge into main, change imported theorem status, or mistake an actual arithmetic subdiagram for Paper XXIX's entire rank theorem.

### CCa-00 — Author orientation, hole and falsification contract

Leah's Jan 1 cues in this conversation: “considering the next constant of integration as a next J*0 rail encoding”; “the differential of the constant is assumed to be 0, or 1”; “complex log coded: yes theres an infinite many but there is a coherent basis on which to frame that infinity.” Earlier she asked to preserve fixed mixed-period coefficients, trace actual (a-b) Eisenstein geometry, and reconstruct the OpenAI proof in native SUCC×FUCC~CUCC. This is an exact boundary-recovery interpretation, not a physical least-action law, proof of arithmetic independence, assertion of publication priority, or inference about external authorship.

Father packets: [RC](../principia_residui_comparationis/README.md), [CC](../principia_cohaerentiae_comparationis/README.md), [MC](../principia_mobilitatis_causalis/README.md), [DA](../principia_discriminationis_arithmeticae/README.md), [DC](../principia_descensus_comparationis/README.md). Earlier genuinely relevant source: [DG-53,55](../../2026-12-12/principia_diagonalis/FROBENIUS_EISENSTEIN_SEAM.md) (December 12, signed Eisenstein difference, exact trace/norm, Frobenius/ramification), [RE-01–04](../../2026-12-25/principia_ramificationis_eisensteinianae/MANUSCRIPT.md) (December 25, marked Gaussian/Eisenstein sum and difference, arithmetic product denominators), [DU-01–03](../../2026-12-09/principia_duorum/CLOCKS.md) (December 9, fixed-origin Bernoulli finite-part and dyadic/ternary transport). All links to the exact parent above. Classical inputs: NIST DLMF 25.11.13,17,18 (https://dlmf.nist.gov/25.11), 5.7.6 (https://dlmf.nist.gov/5.7), 5.15 (https://dlmf.nist.gov/5.15); actual modular form from https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/32/2/a/a/ .

Target: derive a source-locked analytic cochain to arithmetic diagram comparison for actual numerical relations with arbitrary fixed mixed-period coefficients. Weak sufficient target: numerical zero -> arithmetic energy guard at finite polynomial size using the same operand diagram. Existing closed-loop sector is exact; open paths and numerical-to-arithmetic transfer are the outstanding holes. Rival A: differentiation plus convenient choice of constant or same residues determines full arithmetic state. Rival B: actual boundary equations and carry are required, and even exact recovery of analytic states is not numerical relation lifting. Distinguish by affine mutations, binary denominator controls, entire open-path perturbations preserving residues, and finite approximants with growing denominators. Recover native results before advancing. All numerical tests are diagnostics; below, analytic derivations explain universal claims. Python tests use exact Fraction unless explicitly marked mpmath.

### CCa-01 — Relative constant and universal anchored jet (PROVED LOCAL)

For an interval I containing 1 and a vector space W over R or C (finite-dimensional suffices; componentwise external coefficient modules can be used formally), the order m derivative D^m:C^m(I,W)->C^0(I,W) has exact split sequence
    0 -> P_(m-1)(I,W) -> C^m(I,W) -> C^0(I,W) -> 0.
Use canonical anchor 1 and primitive
    R_m[f](a)=1/(m-1)! integral_1^a (a-t)^(m-1) f(t) dt .
The oriented integral works for a<1. It has zero derivatives of orders 0,..,m-1 there and D^m R_m[f]=f. The full reconstructed state F is R_m[f]+P. The full boundary may be stored in either Taylor basis (a-1)^j/j! or Newton basis binom(a-1,j). These are bases over Q; changing bases is not itself an integral isomorphism over every ring. On the state with components c_j, partial derivative in a kills every c_j; partial derivative in c_j evaluates its marked basis function, not always 1. The single primitive F=I[f]+c has partial_c F=1; multiplicative F=lambda exp(I[f]) has D_log(lambda) log F=1 on the marked branch. A fixed nonzero complex state's log lifts differ by 2 pi i Z, with path winding; an arbitrary integration constant is NOT just an integer winding. Retain the full path branch, base point and polynomial boundary. The split has the universal property that f and its m boundary coordinates determine exactly one F, naturally in W. The infinite hierarchy is a compatible tower of finite jets, not a claim that every arbitrary smooth full jet determines a germ (flat-function counterexample), nor an infinite elapsed computation.

### CCa-02 — Actual successor/refinement, all orders and binary cost (PROVED LOCAL)

For H(a)=partial_s zeta(s,a)|_(s=0), a>0, the exhaustive integer walk n>=0 gives in Re(s)>1
    zeta(s,a+1)=zeta(s,a)-a^(-s),
    sum_(j=0)^(p-1) zeta(s,(a+j)/p)=p^s zeta(s,a).
The latter is disjoint splitting by n mod p, retaining every j. Continue meromorphically then differentiate at zero, using zeta(0,a)=1/2-a:
    Delta H(a)=log a,
    U_p H(a)-H(a)=(1/2-a)log p,
where Delta is forward unit difference and U_p is the sum over the p refined addresses (a+j)/p. U_p U_q=U_(pq) exactly: index j+p*k is unique in range 0..pq-1 (or reverse labeling, preserve order); the adjustment composes since U_p(1/2-a)=1/2-a. Thus if different p rows give no new boundary freedom, this is a real common-source constraint and not independent sensors by fiat.

Let F=R_m[f]+P and suppose its actual Delta values at 1,...,m-1 and actual refinement (U_2-1)F(1) are known. The boundary of P in Newton coordinates c_j is uniquely recovered: d_j=Delta^j(F-R_m)(1)=c_j for 1<=j<m, by Pascal, and t=((U_2-1)(F-R_m))(1)=P(1/2), as the other endpoint 1 cancels. Therefore
    c_0=t-sum_(j=1)^(m-1) binom(-1/2,j)d_j .
All maps are linear in the input over Q and commute with arbitrary external coefficient maps. The matrix taking c to (t,d_1,...,d_(m-1)) is upper triangular with diagonal 1. Its inverse is the displayed single correction. The m=2 matrix in order (Delta,t) is [[0,1],[1,-1/2]], determinant -1. For H, inputs are known actual operations, not fictitious independent directions; all higher order F derivatives are H^(m)(a)=(-1)^m (m-1)! zeta(m,a) for m>=2 (from H'=psi, DLMF). Delta^j H(1) is the exact finite difference of the log-integer successor inputs. This provides full boundary recovery at each order, not arbitrary independent changes of these constants while F and the source are fixed.

The integral cost matters at 2. The refinement row has binom(-1/2,j)=(-1)^j binom(2j,j)/4^j. Legendre's factorial valuation gives v2(binomial(2j,j))=s_2(j), so the exact least common row denominator at fixed m is 2^e, e=2(m-1)-s_2(m-1): 2j-s_2(j) strictly increases (increment 1 plus trailing-one count). Thus there is a unimodular comparison over Z[1/2], any odd residue ring and every Q-algebra; multiplying the first row by 2^e produces an integer matrix with determinant 2^e. For m>1 its reduction mod 2 loses the constant direction. Pay this denominator or carry the ramified/divided-power chart; never identify a Q inverse with an integral inverse. For affine P=A+B(a-1), (U_p-1)P(a)=(p-1)(A-B/2). After dividing p-1 every p has the same boundary row: p=2 and p=3 do NOT supply two independent rows. Delta is the missing direction. Necessity: any nonzero P is invisible to D^m; any missed comparison direction has a nonzero kernel mutation. Tests include all basis columns through m=18, fixed vector spectators and odd composite moduli. Natural base change preserves actual relations within this finite boundary-state comparison only.

### CCa-03 — Recovering the two actual constants by source operations (PROVED LOCAL)

H(a)=log Gamma(a)-1/2 log(2 pi) (Lerch), H'=psi, H''=zeta(2,a). Hence set R=R_2[zeta(2,.)], H=A+B(a-1)+R. Delta H(1)=log 1=0 gives B=-R(2), and H(1/2)=-1/2 log 2 from the p=2 refinement at 1, giving A=-1/2 log 2+B/2-R(1/2). Identifying A,B by H(1),H'(1) yields EXACT
    gamma=R(2)=integral_1^2 (2-t) zeta(2,t) dt,
    log(2pi)=log 2 + gamma + 2 R(1/2).
For a>0, direct term-by-term twice integration (uniform absolute convergence on positive compact intervals, including oriented intervals):
    R(a)=sum_(n>=1) [(a-1)/n-log(1+(a-1)/n)].
Thus the same complete integer address n has both rational- and log-coded corrections. At a=2, gamma_N=H_N-log(N+1), with H_N the ordinary harmonic sum; at a=1/2, combine precisely the SAME N (no independent cutoff and no discarded birth):
    L_N=log(2/(N+1))+2 sum_(n<=N) log(2n/(2n-1)).
Then L_N -> log(2pi) (Wallis). The gamma tail satisfies 0<gamma-gamma_N<1/(2N) by 0<u-log(1+u)<u²/2. For the other term, 0<-v-log(1-v)<=v²/(2(1-v)) with v=1/(2n); adding gives 0<log(2pi)-L_N<1/N for N>=1. Both finite approximants are ordinary rational/Kummer periods. The exact limiting values are fixed by source, not assumed as constants to compute the finite approximants. But arithmetic of limits of periods does not follow from membership of each finite approximant (Q alone is dense in R). Neither these limits nor the invertible boundary matrix prove independence. Over the actual mixed field M (containing log 2 by the Kummer interval), the invertible affine map identifies the algebraic relation ideal of (gamma,log(2pi)) with that of (R(2),R(1/2)), and the desired transcendence degree is exactly the same. Honest reduction, not proof.

### CCa-04 — Eisenstein difference, genuine algebraic open-path sector (PROVED LOCAL)

DG-53/55 on K=Q(omega), omega²+omega+1=0 and delta=omega-omega²: Tr(x-omega)=2x+1, N(x-omega)-1=x+x², Tr²-4N=-3. The original phase U(x)=(x-omega)/(x-omega²) obeys
    U(a)-U(b)=delta(a-b)/[(a-omega²)(b-omega²)] .
Also d log U(x)=delta dx/(x²+x+1). Over rational marked endpoints and paths avoiding the two poles, this is an actual algebraic differential, with branch/winding carried. No identification of CM discriminants -3 and -4. This recovers the requested (a-b) construction and its exact differential, rather than analogy.

For rational a,b>0, DLMF digamma expansion yields
    psi(b)-psi(a)=(b-a) sum_(n>=0) 1/[(n+a)(n+b)]
               = integral_0^1 (t^(a-1)-t^(b-1))/(1-t) dt.
(The numerator removes the endpoint singularity at 1, and a,b>0 make 0 integrable.) Choose a common positive denominator d, a=A/d,b=B/d. Set t=y^d to obtain the algebraic relative form d*(y^(A-1)-y^(B-1))/(1-y^d) dy on P^1 with cyclotomic poles and endpoints (0,1). For every finite collection of rational anchors choose one common d. Its periods and products are actual ordinary mixed Tate/cyclotomic relative period pairings in the corresponding comparison, with algebraic coefficients (over Qbar or descend finite field if necessary), tensor with every selected fixed spectator object. In the particularly native d=3 pair a=1/3,b=2/3, get exactly
    3 integral_0^1 dy/(y²+y+1)=pi/sqrt(3).
Its denominator is the original norm N(y-omega). Individual psi(a) share the same -gamma modulo these relative periods. The sector detects relative differences but kills gamma; it does not prove arithmetic independence of gamma. One can express the actual cochains as rational functions and retain all their genuine period relations via actual pairings, but cannot infer arbitrary numerical vanishing is an algebraic coboundary. Equality of forms and actual endpoint boundaries are exact; injectivity of unrestricted evaluation is not asserted.

### CCa-05 — Actual elliptic clock, subtract the constant before integrating (PROVED LOCAL)

E:y²=x³-x (conductor 32, Gaussian CM) actual associated modular form f(q)=q product_(n>=1)(1-q^(4n))²(1-q^(8n))². With D=q d/dq and E2(q)=1-24 sum sigma_1(n)q^n (quasimodular), differentiated directly inside |q|<1:
    D log f(q)=E2(q^4)/3 + 2 E2(q^8)/3.
The origin mode is 1. Subtract it and carry q outside:
    f(q)=q exp(integral_0^q [ (E2(t^4)-1)/3+2(E2(t^8)-1)/3 ] dt/t).
The positive part is holomorphic near q=0, and log(f/q) normalized to zero there is unique in the disk (no product zero there). This is the exact multiplicative boundary removal requested. The coefficient h_n=a_(n+1) in f/q is reconstructed integrally, h_0=1, by
    n h_n=-8 sum_(4k<=n) sigma_1(k) h_(n-4k)
          -16 sum_(8k<=n) sigma_1(k) h_(n-8k).
Division exact because of the actual product; arbitrary inputs need not be integral. Integer-address divisor pairing n=d*j, n=2^v odd, and shift by leading mode are all retained. Exact 384 coefficients verified against independent finite eta product multiplication (CC independently checked elliptic point counts). This is NOT a replacement of the elliptic curve by an Eisenstein CM curve; E2 is a quasimodular logarithmic derivative of the actual cusp form.

### CCa-06 — Actual open-path boundary history and rational Newton comparison (PROVED LOCAL)

Use RC-02/03's original coefficient tape a_n, A=pi²/8, integer-addressed Borel resolvent R(z)=sum a_n/[n(z-n)]. At fixed rational 0<r<1 and delta=A/(-log r), RC shows weighted residues b_n=a_n r^n/n. For finite marked I, actual analytic form
    omega^an_I=r^z sum_(n in I) a_n/[n(z-n)] dz
and rational principal-part form
    omega^res_I=sum_(n in I) b_n dz/(z-n).
Their difference is entire. On any piecewise smooth path from u to v avoiding the nonzero poles, the difference depends ONLY on endpoints, however the common residue integrals retain all winding. Put T=-log r. Divided exponential identity
    (r^z-r^n)/(z-n)=-integral_0^T exp(-tz-(T-t)n) dt
(with removable singularity at n) gives exact open boundary difference
    C_I(u,v)=-integral_0^T G_I(T-t)*(exp(-tu)-exp(-tv))/t dt,
    G_I(s)=sum_(n in I) a_n exp(-ns)/n .
The value at t=0 uses removable limit v-u. This is the actual convolution of shared activation history, not a freely chosen analytic primitive. For full I=N (all positive integer addresses), interchange is justified: for compact u,v, kernel bounded on [0,T]; integral exp(-(T-t)n) dt<=1/n. Deligne/Hasse bound |a_n|<=d(n)sqrt(n) gives sum |a_n|/n²<infinity. Thus tail error is <= a compact endpoint/T-dependent constant times sum_(n>K)|a_n|/n². For full path tails, distant poles disjoint, same summability. It need not be an ordinary algebraic period: inverse-log/exponential dependence is not converted to algebraic by declaring it so. RC's B(0) and real/imaginary flat carry remain marked independently.

Here is an actual finite arithmetic open-path comparison **without changing any of the first K source residues**. Set
    P_K(z)=sum_(k=0)^K binom(z,k)(r-1)^k .
For every integer 0<=n<=K, P_K(n)=r^n exactly. This is the native Newton finite-difference expression for a common geometric source; not fit to numerical integrals. For finite I subset {1,...,K}, define arithmetic form omega_(I,K)=P_K(z)*sum_(n in I) a_n/[n(z-n)] dz. Then
    omega_(I,K)=omega^res_I + sum_(n in I) (a_n/n) Q_(K,n)(z) dz,
    Q_(K,n)(z)=(P_K(z)-r^n)/(z-n) in Q[z].
Thus on every path with rational endpoints, the actual arithmetic period is a fixed rational linear combination of log endpoint ratios (plus marked 2pi i winding, branch as fixed by path), plus an exactly rational polynomial primitive. For algebraic endpoints the same holds over Qbar. Tensor this actual finite algebraic relative path diagram with arbitrary fixed external coefficients; no substitution of spectator values. The principal-part periods and all loops agree EXACTLY with the analytic forms for selected I, and path concatenation and reversal compose exactly. This construction doesn't assert period-identity injectivity.

For any integer R>=1 such that path and all selected nodes are in |z|<=R-1, set rho=1-r, choose rho<eta<1. On |z|<=R, |binom(z,k)|<=binom(R+k-1,k), by bounding each factor. Absolute convergence of the binomial expansion (r positive, chosen real log), and its tail, give
    sup_|z|<=R |r^z-P_K(z)| <= B_(K,R)=(rho/eta)^(K+1)*(1-eta)^(-R).
Because difference vanishes at n<=K, divide by z-n using the segment from n to z and derivative bound from Cauchy's radius-one disk inside |w|<=R. Then |(r^z-P_K(z))/(z-n)|<=B_(K,R) on |z|<=R-1 including n. For a finite path of length ell, absolute error in actual vs arithmetic path integral <= ell B_(K,R) sum_(n in I)|a_n|/n. This is a proven uniform bound on fixed finite I, domain and r, not uniform for arbitrarily growing R or drifting r. Take arithmetic approximation at fixed I first; for full source, use the distant tail above and a diagonal with explicit cost. A fixed finite set of spectator values introduces its norm factor; this is not a uniform arbitrary-coefficient bound.

Explicit denominator cost: r=p/d in lowest terms, D_K=d^K K!. Monic falling factorial numerator shows D_K P_K belongs to Z[z]; synthetic division gives D_K Q_(K,n) in Z[z]. For rational endpoints of denominator dividing b, common primitive denominator divides D_K*lcm(1,...,K)*b^K*lcm(I) after including a_n/n. Residues r^n have their own exact denominators. The displayed cost is a safe upper bound, not the optimal height of actual rational values. It can grow factorially while the proved approximation bound at fixed r is only geometric. Thus this construction does not pay Paper XXIX's uniform precision/leading length budget. At r=2^-N the ratio (rho/eta) approaches 1: NO unpriced passage to a joint cofinal limit. The existing RC first-birth unit control still applies. Mutate P_K by c prod_(n in I)(z-n). Same residues and loop values, but its divided polynomial contribution changes open paths; for I={1}, a_1=1, change by c(z-1), open integral changes by c(v-u). That disproves “same loop data determines open arithmetic evaluation.” Keep every terminal polynomial carry.

### CCa-07 — Paper XXIX Rosetta map, exact boundary versus outstanding proof (OPEN at indicated arrows)

Comparator: OpenAI Paper XXIX actual source blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f, https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex . Re-read ranges 61890–62010, 62209–62290, 62370–62460, 70520–70720, 71230–71330, 71740–71805. In particular it defines M using all actual Betti–de Rham comparisons with even unrelated systems included; no independence or transcendence claim is endorsed merely because the preprint claims it. It states rank by augmented rows (a+(-1)^d a',1_{d=1} tr a). It uses the self-dual elliptic curve E:y²=x³-x to isolate (0,2) with a Selmer/Kummer step: CCa-05 and prior CC reproduce analytic trace normalization, not that full arithmetic-categorical argument. Distinguish the *derivative rank* m of the present boundary split and Paper XXIX's coefficient size d; these are NOT equal by definition.

| Paper obligation | Native actual subdiagram now available | Still missing |
|---|---|---|
| Reflection and degree-one trace augmentation (61890 ff., 62209 ff.) | CC reflected zeta pair and elliptic self-dual analytic L reading; CCa-03 explicit boundary clocks and CCa-05 elliptic log-cusp reconstruction | Exact prescribed coefficient objects and full arithmetic coupon spanning incl. E(V)=0 in category; not an independent proof of Selmer/coupon |
| Include unrelated fixed period objects; clear denominators and maintain operand equations (70520–70618) | Exact matrices CCa-02 commute with every external map; CCa-04 rational-anchor relative periods, RC loops, CCa-06 finite rational open paths with known poles and denominator | Actual whole analytic reading as a bounded finite tensor comparison diagram, not merely convergent periods; arbitrary numerical relation in full coefficients |
| Exact eqns, successive scaled depth and precision (62370 ff.) | CCa-06 explicit cost, full endpoint convolution; RC cubical homotopy and signed remainder | Uniform paid estimate across genuine common source and actual equation witnesses on cofinal tails; factorial denominators and nonuniform r are explicit barriers |
| Numerical reading -> energy guard (70618 ff., proof 71740 ff.) | CCa-02 reconstructs terminal boundary once its actual finite equations are known; RC contraction turns exact relative augmentation into carry | Given numeric zero, lift it to actual operand cochain annihilation modulo arithmetic image and energy. This is not a consequence of the finite boundary inverse or analytic exactness |
| External coefficient indices, paired color transport and terminal pin (71230–71330) | RC/CCa-06 preserves original residue marks and external coefficient tensors; MC fixed-spectator Kummer annihilator and passive split | Genuine relative independent Frobenius colors and full middle positions, shared source/fees, matching conditions at actual comparison |
| Rank contradiction (71740–71805) | MC finite block identity; CCa-02 exact general-order rank recovery incl. denominators | Arithmetic-leading vs residue-leading equality on that actual block with enough independent switch directions, no assumption that analytic numeric zero already implies energy-zero |

**First concrete next probe:** fix rational r, finite I, two disjoint rational-ended paths and an arbitrary fixed external coefficient module W with declared maps. Enlarge along the Newton K filtration with residues and boundary values preserved as explicitly marked here. For a specified numerical relation of actual zeta/elliptic target values, require an exact arithmetic witness for the full open-path terminal residue, including analytic limit, B(0) and all flat terms (not just rational approximants). A valid witness must respect the same coefficient evaluation, finite operand equations and path order, and pay actual height, conductor, energy and cofinal precision. An exact relation among finite rational period representatives is not assumed to persist in the analytic target; conversely a limit-zero is not an arithmetic witness. Test first-birth unit, affine kernel omission, polynomial zero-residue/open-path mutation, duplicate hinges, and same-target nonzero precomparison vector with ev=0. Failure yields a finite precisely typed missing terminal class and cost ledger, not a theorem about transcendence.

Possible contribution beyond a literal reconstruction: the arbitrary differential order boundary recovery with *exact* dyadic denominator and the residue-preserving rational Newton family provide a reusable arithmetic precomparison basis for other source tapes. This is broader in THAT restricted direction, not evidence that we have matched or surpassed the rank theorem. Any future claim of the latter requires the unpaid arrows above.

### Validation and source state

Run python probe.py > receipt.json, compare repeat byte-for-byte, and python -m py_compile probe.py. See receipt for exact counts and 45-digit numerical diagnostics (not certified error intervals; errors at or below working precision are roundoff-limited); tests cover integral/quasimodular tape, universal boundary basis, binary denominator cost, fixed coefficient components, odd moduli, refinement duplicates, source Newton/rational polynomial operations, endpoint concatenation/reversal, mutation controls, Wallis-tail bounds derived above and observed numerical convergence, actual open-history convolution and Eisenstein integral. No full Git worktree in this session; no full test suite, provenance suite, Lean install/check or hosted CI claimed. Additive only on draft branch. No changes to main, imported mathematics or other research PRs.
