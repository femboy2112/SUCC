# PRINCIPIA GANDALF III — the selected CUCC primitive coupling

2026-12-13. Additive continuation of [GA-01–07](README.md) and [GA-08–13](OILY_MACARONI_ACTION.md); parent f860d23c558dcbf2bef20cd45aa2fbef0b865caa, main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. PR #921 open draft at discovery. Author: "my intuitions say this is where CUCC is going to be loadbearing." The steelman is to identify and bound a **source-selected mixed observable**, rather than to import Haar, heat or a decoupled rail ensemble into the authentic orbit. AGENTS.md and METHOD.md govern. All work additive, no imported code modifications or canonical status changes.

## Donors and notation

Read directly on pinned main: [proof spine](../../../docs/principia/PROOF_SPINE.md), [source passport](../../../docs/principia/SOURCE_PASSPORT.md), [normality frontier](../../../docs/PI_NORMALITY_FRONTIER.md), [PS-01–05](../../2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md), [SO-07–09](../../2026-12-11/principia_societatis/NORMALITY.md), [selected pair estimate](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md), [literal source implementation](../../../observational_succ/duck_bbp.py). PS, VG-06, ST5–9 and GA-13 already give the fixed-width joint digit and Green criteria, so do not claim those equivalences as new. PE-06 gives an isolated prime-field component estimate; this packet inherits its stated uniform good-prime bound and source identity, NOT an independent recertification of the cited analytic-number-theory theorem. PE-07 smooth-complement antecedent is refuted in Main XXIX; do not revive it.

Use b=16 for BBP, general integer b>=2 for the following finite geometry. e(t)=exp(2pi i t), circle T=R/Z. For any finite real signed measure rho, use Fourier convention rhohat(h)=int e(hx) d rho(x), and define

$$
\mathcal E_b(\rho)=\sum_{h:\,b\nmid h}\frac{|\widehat\rho(h)|^2}{2\pi^2h^2}.
$$

This is a seminorm squared; nonzero b-divisible modes and the constant mode are invisible. For probability mu it is exactly the primitive Green energy of mu-Haar. Define H_b=(2I-S-S*)/2 on the finite b-cycle with counting inner product; chi_b=H_b^+=2 Delta_b^+, with constants removed, as in GA-03. Do not confuse this finite instrument Hamiltonian with the continuum H=-(1/2)partial_x^2. For a completed radix orbit, vanishing E_b on every shell is equivalent to normality by GA-13 / PS: fixed b-divisible frequencies reduce to primitive ones with a bounded clock shift, and prefix and all-shell limits transfer. This inherited equivalence assumes the actual chronology.

## GA-14 — exact CUCC branch-repair representation [PROVED LOCAL]

Let u be a single independent Haar origin, retained for the conditional report, and let X have law rho if rho is a probability. Define the signed branch vector

$$
d_j(u)=\rho\{x:\lfloor b\{u+x\}\rfloor=j\}-\rho(\mathbb T)/b,\qquad
|d(u)\rangle=\sum_{j=0}^{b-1}d_j(u)|j\rangle.
$$

For signed rho this means integration of signed mass, not a probability experiment. Always sum_j d_j=0. Then the new normalization identity is

$$
\boxed{\mathcal E_b(\rho)=\frac1b\int_0^1\langle d(u)|H_b^+|d(u)\rangle\,du.}
$$

Proof. For k=1,...,b-1, let g_k(t)=e(k floor(b{t})/b). Its Fourier coefficient at h is zero unless h=k mod b, and for such h it has magnitude b|sin(pi k/b)|/(pi |h|). This follows by integrating e(-ht) on each of the b intervals and summing the finite geometric progression. The kth unitary branch-DFT coefficient of d(u) has magnitude equal to b^(-1/2) times the magnitude of int g_k(u+x) d rho(x); the centering disappears. Parseval in u thus gives

$$
\int_0^1|\langle k|d(u)\rangle_F|^2du
=\frac{b\sin^2(\pi k/b)}{\pi^2}\sum_{h\equiv k\ (b)}\frac{|\widehat\rho(h)|^2}{h^2}.
$$

Use eigenvalue chi_k=1/(2 sin^2(pi k/b)) and sum over k. Reversing the Fourier sign just permutes conjugate k. The absolutely summable weights justify the identity also for measures with atoms; origin endpoints form a null set.

By GA-08 each integrand is the exact minimum signed-current action 2||j||^2 subject to D_b j=d(u). Thus, for the actual source shell, its primitive Green energy is precisely 1/b times the average minimum correction cost of the conditional CUCC branch experiment. The same u must apply to all selected ticks. A per-tick arbitrary rephasing changes the experiment. Both marginals (u and digit) are Haar/uniform even for a locked tape; the conditional discrepancy is load-bearing. The action is a declared mathematical instrument, not a physical energetic claim or a native acquisition-cost calibration.

Quantitative comparison with the inherited primitive tent X_b=b int ||d(u)||^2 du (probability law): for chi_min,max the nonzero eigenvalue extrema,

$$
\frac{\chi_{\min}}{b^2}X_b\le \mathcal E_b\le\frac{\chi_{\max}}{b^2}X_b.
$$

The constants are sharp: take a probability density 1+epsilon cos(2pi h x) with 0<epsilon<=1 and h congruent to an extremal branch character. This comparison does not establish an upper decay estimate for the selected shell. It converts the existing unweighted joint digit statistic into a variational Gandalf instrument.

## GA-15 — a piecewise-linear signed Green kernel and exact source transport [PROVED LOCAL]

Write B2(t)=t^2-t+1/6 for t in [0,1), periodically continued, and K_b(t)=B2({t})-b^(-2) B2({bt}). The Fourier series of B2 follows by twice integrating by parts (nonzero coefficient 1/(2pi^2 h^2), mean zero). Hence

$$
\mathcal E_b(\rho)=\iint K_b(x-y)\,d\rho(x)d\rho(y).
$$

In the interval t in [k/b,(k+1)/b], k=0,...,b-1,

$$
K_b(t)=\frac{b^2-1-6k(k+1)}{6b^2}+\frac{2k+1-b}{b}t.
$$

The quadratics cancel. Consequently K_b is continuous, has circular Lipschitz constant L_b=(b-1)/b, and |K_b|<=K_b(0)=(1-b^(-2))/6 by the positive Fourier coefficients. This is a signed kernel (negative on parts of the circle). For a finite cloud, its full sum divided by B^2 is nonnegative; a masked sum is not necessarily nonnegative. Replacing each point by a bounded shift delta_n changes a fixed-mask energy by at most L_b B^(-2) sum_mask |delta_n-delta_l|. This direct signed estimate does not rely on hard-bin agreement.

On literal BBP I_B use the passport's r_n, U_0=0, U_n=16U_(n-1)+r_n, x_n={U_n}, z_n={U_n+T_n}, 0<T_n<=(8n+1)^(-2), and v_n=x_n-a_n with 0<=a_n<1/H_n and nondecreasing H_n. With the same fixed pair mask throughout,

$$
|\mathcal E_b^S(v)-\mathcal E_b^S(z)|
\le L_b[H_B^{-1}+(8B+1)^{-2}].
$$

Reason: a_n-a_l and T_n-T_l each have absolute value bounded by the corresponding positive upper bound (no factor 2). The wrap is paid in circular distance. A far-mask error is at most K_b(0) times the number of omitted ordered pairs divided by B^2. Inherited PS-03 mask satisfies that ratio ->0; hence the one-sided every-shell upper bound on the signed K_b far sum, limsup <=0, is **equivalent** to TARGET PS. This is an alternate fixed-width kernel, not a proof of the selected inequality. Positive kernel trace and literal seed authentication alone do not estimate the signed off-diagonal sum.

For an exact finite completion enclosure, use x_n+sum_(j=1)^L b^(-j)r_(n+j) at depth L (b=16). The remaining positive tail is <=16^(-L)/(8(B+L)+1)^2. Thus the full primitive-energy error is <=(15/16) times this bound. No pi digit oracle or floating-point cosine is required.

Exact finite computation: represent weighted atoms by (phase, integer multiplicity), common total scale s. Direct evaluate K_b(x-y) for each pair. Independently, integrate GA-14 by a branch-current sweep. On u in [0,1/b), set t=bu and process each rational event t=1-{b x}; atom mass moves from branch floor(bx) to its successor. Events at t=1 are omitted, simultaneous events have zero intervening width. The rest of the full u interval differs by cyclic permutation of branches. With current branch counts c_j, total W=sum c_j, let P_j=sum_(k<=j)(b c_k-W). The integrated quantity to sum on each t interval is

$$
\frac{2[b\sum_j P_j^2-(\sum_jP_j)^2]}{b^4 s^2}.
$$

Indeed center partial sums to solve the divergence with zero circulation, then divide the cost by b as in GA-14. This gives an O(M log M+bM) rational-operation algorithm for M distinct atoms (fixed b); not a bit-complexity bound. Signed atom weights are supported. The independent direct kernel provides exact regression checks.

## GA-16 — four binary aperture rails without hiding the subclock [PROVED LOCAL]

For b=16, every nondivisible harmonic h has unique v_2(h)=a in {0,1,2,3}. With T_2(x)=2x mod1,

$$
\mathcal E_{16}(\rho)=\sum_{a=0}^3 4^{-a}\mathcal E_2((T_2^a)_*\rho).
$$

Proof: write h=2^a k with k odd; the Fourier coefficient at k of the pushed measure is the original coefficient at h. This is an exact positive splitting of the 16-way primitive action into four binary branch-repair costs, each supplied by GA-14. For the source's hexadecimal shells keep the subclock label a. Do not treat the four laws as identically distributed or drop them into an unmarked mixed binary average. Vanishing of all four (at the fixed respective offsets) is equivalent to the selected primitive criterion. A single a=0 binary test on the hexadecimal subsequence is not sufficient in general (e.g. a measure with only an h=2 harmonic). No claim of independent arithmetic sources: these are projections of one marked source.

## GA-17 — source-selected prime/complement covariance criterion [PROVED LOCAL with inherited PE-06]

Use the *alternative* rational recurrence and clock from PE-06:

$$
V_0=0,\quad V_j=(1-i)V_{j-1}+1/j,\qquad y_N=\operatorname{Im}V_{8N}.
$$

Its inherited analytic transport is |y_N-16^N pi/4|<=3/(8N+1). Thus Y_N={4y_N} is within 12/(8N+1) of z_(N+1), not z_N; account for both tail and shift. On I_B, for p in (4B,8B] let R_p(N) be the p-primary component of y_N modulo one, and C_p(N)=y_N-R_p(N) mod1. For B large enough all relevant denominators have p-exponent at most 1; if p does not divide the reduced denominator, R_p=0. PE-06's explicit rational formula uses [16^N (-1)^((p-1)/2) a_floor(8N/p)]_p/p, with a_1=1/2, a_2=3/4, a_3=5/6. For the joint experiment define A_N={4R_p(N)}, C_N={4C_p(N)} (the symbol C_N includes the factor four). Then A_N+C_N mod1=Y_N at each actual clock.

Let lambda_p=B^(-1) sum_N delta_(A_N,C_N) be the marked empirical joint law; alpha_p and beta_p its marginals. Let s(a,c)=a+c mod1. Define

$$
\mu_Y=s_*\lambda_p,\quad \nu_p=\alpha_p*\beta_p=s_*(\alpha_p\otimes\beta_p),\quad
d_p=\mu_Y-\nu_p.
$$

The product is a counterfactual recombination of independently chosen *actual clock* rails, not another source or an allowed replacement of the source. The sum map is fixed, with sign and clock transport declared. In particular mu_Y is independent of p. The crucial mixed harmonic is

$$
\widehat d_p(h)=\frac1B\sum_N e(h A_N)e(h C_N)
-\left(\frac1B\sum_N e(h A_N)\right)\left(\frac1B\sum_N e(h C_N)\right).
$$

This is a bilinear complex covariance (not a Hermitian covariance; equivalently use the conjugate of the second variable in that convention). It uses the same actual N in the first term. Define coupling energy C_(B,p)=E_16(d_p). The Hilbert seminorm triangle inequality and convolution give

$$
\left|\sqrt{\mathcal E_{16}(\mu_Y)}-\sqrt{C_{B,p}}\right|
\le\sqrt{\mathcal E_{16}(\nu_p)}
\le\sqrt{\mathcal E_{16}(\alpha_p)}.
$$

Proof: Fourier product, |betahat|<=1, and mu_Y=d_p+nu_p. In this model the actual source cannot be replaced by the convolution. That replacement would delete exactly the term we need.

The inherited PE-06 bound is, for each fixed integer k!=0 and good primes with ord_p(16)>=p^(1/3), sum_N e(k R_p(N))=O_k(B^(1-epsilon_k)), uniformly across those primes on the shell (use k=4h, not h). The PNT and PE-06 bad-prime count give a nonempty good set eventually. Therefore uniformly on all good primes, E_16(alpha_p)->0: for any fixed H split the sum at |h|<=H, use the stated finite-frequency bound there, then bound the rest by 1/(pi^2 H). No moving frequency uniformity is asserted.

By GA-15, the Y energy differs from the completed BBP shell energy by at most 2 L_16*12/(8B+1)+4 K_16(0)/B (transport all phase pairs, then replace the one shifted endpoint; the last constant is a sufficient bound). Thus

$$
\sup_{p\ {\rm good}}\left|\sqrt{\mathcal E_{16}(\mu_{z,B})}
-\sqrt{C_{B,p}}\right|\longrightarrow0.
$$

All shells, not just good subsequences. In particular, subject to PE-06 as stated, pi is base-16 normal iff there exists a selection p(B) good on every sufficiently late shell with C_(B,p(B))->0; equivalently for every such selection, or for the mean across good primes, or the infimum. A persistent fixed primitive mode h forces a nonvanishing bilinear covariance for **every** good prime along that witnessing subsequence, since the product-of-marginals term tends uniformly to zero and the selected sum is independent of p. This is a source-conditioned obstruction and a new precise target. Averaging over prime labels cannot itself give cancellation because the reconstructed joint phase is shared. The bound C_(B,p)->0 is OPEN.

This moves the existing isolated-prime theorem into the CUCC ledger without asking for slow complement variation (already refuted) or total rail independence (unnecessary). It does not pay the mixed estimate: proving it needs actual arithmetic of the synchronized complement, not another marginal theorem. No independent evidence from merely changing p on the same source.

## GA-18 — finite mixed diagonal criterion and sharp countermodels [PROVED LOCAL]

For q>=2, bin each of A_N,C_N into q equal half-open intervals and represent each bin by its midpoint. With P_ij the actual joint frequency table and P_i,P'_j its marginal frequencies, set M_ij=P_ij-P_i P'_j. The signed pushforward of this table through addition is

$$
d_{p,q}=\sum_{k=0}^{q-1}\left(\sum_{i+j+1\equiv k\ (q)} M_{ij}\right)\delta_{k/q}.
$$

Only these cyclic diagonal sums of the mixed table enter the criterion; its entire matrix need not tend to zero. In the marked (A,C) and product records, midpoint addition shifts each sum by <=1/q in circular distance. Their difference is represented by two paired probability clouds of opposing sign, with absolute mass <=2, so GA-15 applied to the four pair types gives

$$
|\mathcal E_b(d_p)-\mathcal E_b(d_{p,q})|\le 8L_b/q.
$$

This is uniform in p,B and no limiting table regularity is required. Hence the selected target in GA-17 is equivalent to lim_(q->infinity) limsup_(B->infinity) E_16(d_(p(B),q))=0, or with inf over good p on each shell. The inner limit is taken at fixed q. A fixed q alone is not necessarily sufficient. Table and product reference use exact rational clock counts, signed diagonal mass sums and the kernel/sweep of GA-15. No random resampling needed, no need to assume asynchronous rails independent. This is a finite, dimension-controlled CUCC target with explicit aperture error.

Hostile controls:
1. A uniform on the b-grid, C=-A. Both marginals have E_b=0, product sum uniform on b-grid, but actual sum locked at zero. E_b(d_p)=K_b(0)>0 (maximal relative to this zero-reference control). Isolated phase cancellation therefore does not bound the signed recombination. Continuous Haar gives the same phenomenon with all harmonics of marginals zero.
2. A uniform on an odd grid of order 17, C=A. Sum 2A permutes that grid; product convolution is also uniform, so d_p=0, although the joint determines each rail from the other. Analogously continuous A Haar, C=A has sum Haar and product Haar. Full mutual information or total variation of the joint from product is not necessary; only the signed addition direction matters. This is a reason not to insist on impossible complete decorrelation.
3. Fixed b-grid alone gives E_b=0 without normality, because primitive projection has a kernel. For an actual completed radix orbit, the all-shell shift law pays the other modes; do not remove the chronology.
4. Wrong seed -pi/16 produces a locked completed orbit with the same forcing (prior SP3 control). Replay the literal zero seed and clock, and do not use a simulated random or locked complement as source evidence.

Next discriminator: try to derive an actual arithmetic upper bound on the diagonal sums at fixed q (or on the weighted signed addition spectrum). Declare the source-specific allowed p family and predeclared q; distinguish a wrong complement chart or lost clock label from a truly persistent covariance. A single good p per late shell suffices. An upper bound on the average of the positive coupling energies suffices too, but an average of isolated cancellations or an argument that the complements are independently sampled does not. If attempting conditional-factorization, a control using A=C must not be rejected just because its total joint MI is large. If claiming a new decay rate, test hostile locked complement, held-out actual shell starts, opposite clock phase/one-tick errors, and product-vs-joint ablations; any finite agreement still leaves every-shell proof unpaid. TLICA: source-map authenticity, pair discrimination, probe availability, independence and actual mixed coherence remain distinct. No phase without the explicit common sum transport above.

## Validation — exact executed receipts, no full-repository certificate

[verify_cucc.py](verify_cucc.py), Python standard library, exact Fraction arithmetic only. Locally executed final version; local Git blob hash 045663865f2b62ddadf2aed76051e4df22f205fa, verified equal to remote blob at 58cd98130e2b56e245056e1b8ad53c93cd689e76. The program reconstructs literal four-pole source from zero and checks the simplified rational forcing at each of 255 ticks; does not import unverified stored digits. It executes 20 exact grid/lock/signed/translation controls across b=2,3,4,8,16, direct vs sweep for actual raw/cofactor/completion clouds at B=31,67,127, all three transport bounds, depth-12 tail enclosure, and two prime components at each B=23,47,89 selected as smallest/largest good prime on the band. The Gaussian recurrence is evaluated separately using exact rational real/imaginary registers; primary components from reduced denominators checked against PE-06's modular formula for every selected tick, and 4y vs literal raw next clock checked against inherited analytic error. Each prime case tests product energy <= rail energy, squared Hilbert triangle bound and exact signed-table diagonal cost at q=32,64 (with direct vs sweep and midpoint error). Both hostile coupling controls passed. No claim of independent source provenance or universal theorem from these runs.

All entries below are outward-rounded interval endpoints in units 10^(-9), **not** approximate floating-point certificates.

| B | raw E_16 | cofactor E_16 | actual completed E_16 (enclosed) |
|---:|---:|---:|---:|
|31|[3932995,3932996]|[3932995,3932996]|[3932742,3932743]|
|67|[961970,961971]|[961970,961971]|[961974,961975]|
|127|[1327244,1327245]|[1327244,1327245]|[1327242,1327243]|

The following are for the alternative rational Y clock, not exactly the completed shell, and must not be substituted without the error above. In each cell [a,a+1] is written as a to save space.

| B | p | ord_p(16) | joint E(Y) | independent product E(nu) | prime rail E(alpha) | signed CUCC E(d) |
|---:|---:|---:|---:|---:|---:|---:|
|23|97|12|15225247|58296|1896639|15556542|
|23|181|45|15225247|60868|4167655|14917043|
|47|191|95|1382548|40187|1791493|1431789|
|47|373|93|1382548|47785|2195524|1216569|
|89|359|179|3783274|20915|680660|3890195|
|89|709|177|3783274|11327|2313155|3540493|

In all six fixtures the independent-product energy is much smaller than the actual joint energy, and the signed coupling is comparable to the actual joint. This is an OBSERVED finite diagnosis, not a monotone trend, source asymptotic, or evidence that pi is abnormal. These are calibration shells chosen before execution in this session, not a blind held-out statistical validation. The exact source tail bounds are included; the alternative-clock transfer is too loose on these small shells to infer their precise completed-shell values from Y alone.

## Local claim ledger / verdict

| ID | Status | Boundary / next debt |
|---|---|---|
| GA-14 | PROVED LOCAL / DISCLOSED | exact inverse-cycle-Laplacian CUCC branch action; native acquisition cost separate |
| GA-15 | PROVED LOCAL / DISCLOSED | piecewise-linear primitive kernel, exact rational sweep and source error; signed selected far bound OPEN |
| GA-16 | PROVED LOCAL / DISCLOSED | four 2-adic aperture components, retain offsets |
| GA-17 | PROVED LOCAL conditional on inherited PE-06 | exact residual and uniform equivalence; selected mixed covariance decay OPEN |
| GA-18 | PROVED LOCAL / DISCLOSED | finite diagonal approximation with explicit error and countermodels; no required full independence |
| finite receipts | OBSERVED | exact run with stated fixtures |
| selected signed coupling estimate, pi normality | OPEN | actual every-shell arithmetic needed |

Full AGENTS-required provenance/unittest/observer-foundations/ordinal-report commands not run; no local repository checkout was available, connector write path plus standalone local execution. No CI status asserted. Main untouched; draft-only integration.
