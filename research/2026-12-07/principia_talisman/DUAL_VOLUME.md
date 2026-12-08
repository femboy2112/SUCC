# TA-04–09 — Native BBP dual volume, horizon-safe resolution and a randomized talisman

## TA-04. The local chart comes from the original form

Use the exact #743 HB-04 port at each actual every-tick state:
    y=frac(b x_n), A=floor(b x_n)=[-y]_b, b=16.
For j>=0 let q=b^j, V_j=floor(q y), and C=floor(b q y)-b V_j be the newly resolved digit. All are exact finite raw reports. For a word length L, y_L=frac(b^L x_n) and W_L=floor(b^L x_n) satisfy W_L=[-y_L]_(b^L), because the reduced denominator is odd. Thus the first digit A, intervening j digits V_j and new digit C can all be read from the single paid binary residue at depth L=j+2. This is a virtual multiplicative cut on the same state, not the actual future recurrence without its new forcing. Keep the distinction and the original tail bound.

The exact rational future y alone even identifies the predecessor if it is available at unbounded precision: on Q∩Z_2 the equation bx=A+y has only one binary-integral solution with 0<=A<b. All other virtual predecessor branches (y+a)/b fail binary integrality. At a common odd denominator L, T_b permutes the L-point rational lattice, and distinct futures are separated by at least 1/L. Across different reduced odd denominators D,D', two distinct rational futures have circular separation at least 1/(DD'). A comparison branch must therefore be treated as a coarse observation reference or a changed chart with an explicit precision/height/forcing cost. It is NOT an alternative exact execution of the original source. This complements #744 MH-05's fresh-force denominator obstruction; neither identifies a statistical defect with a changed source.

Hostile lattice control: put uniform weight on ALL L points of an odd-denominator lattice. At real bins of width 1/(bq), every joint cell count is floor(L/(bq)) or ceil(L/(bq)); their variation within a future cell is at most one. Thus the predecessor-versus-uniform TV below is <=bq/(2L) (also <=1-1/b). Yet exact y determines its unique predecessor, and at q>=L the TV is 1-1/b. Exact rational reconstruction and coarse reference mixing are different assertions. This uniform lattice ensemble is not the selected BBP orbit.

## TA-05. Three distinct dual fields on the same finite observation tower

Let P_B be the actual uniform chronological law. Put p^(j)_(a,v)=P_B(A=a,V_j=v), p_v=sum_a p_(a,v). The objective comparison reference is uniform on a CONDITIONAL ON the actual future cell, not a new independent source state. Set
    d^(j)_(a,v)=p_(a,v)-p_v/b,
    delta_j=(1/2) sum_(a,v)|d^(j)_(a,v)|,
    K_j=log b-H(A|V_j)=D(P_(A,V_j)||Uniform_b x P_(V_j)),
    E_j=b q sum_(a,v)|d^(j)_(a,v)|².
Natural logs except explicit receipt display bits. These are respectively total variation, KL and the #743 signed branch excess (quadratic norm with respect to the UNIFORM joint grid). They are not interchangeable: entropy and quadratic energy use different weights. In particular E_j may be enormous solely from finite occupancy. The exact identity E_j>=4 delta_j² follows from Cauchy-Schwarz; Pinsker gives K_j>=2 delta_j². Always delta_j<=1-1/b and K_j<=log b.

When V_(j+1)=b V_j+C, child deficits sum to their parent. Therefore delta_(j+1)>=delta_j. The entropy increment is exact:
    K_(j+1)-K_j=I(A;C|V_j)>=0.                       (TA-1)
For a fixed stationary limit law the missing conditional entropy grade is
    K_inf-K_j=I(A;complete future|V_j),
    K_inf=log b-h_mu.
This follows from conditional entropy convergence and stationary reverse conditional entropy. At finite B this limit in j is NOT the stationary entropy rate: see TA-07.

The quadratic innovation is the doubly centered field
    D_(a,v,c)=p_(a,v,c)-p_(v,c)/b-p_(a,v)/b+p_v/b².
Its a-sum and c-sum vanish on each parent. Equivalently D is the child deficit minus the uniform splitting of the parent deficit. Orthogonality in the uniform-grid L2 norm gives
    E_(j+1)=E_j+b²q sum_(a,v,c)|D_(a,v,c)|².            (TA-2)
Proof: expand the child squares around d_(a,v)/b and use the zero c-sum. This is a genuine dual knowledge tower of signed Haar-like innovations. It is not a statement that D=0 iff conditional independence of A and C under the actual nonuniform future marginal: density variation may change the quadratic norm even for a constant biased conditional branch law. TA-1 measures that information quantity separately. A "deficit" can increase on learning additional true information; it is not a monotone decrease of the structural pair potential of TA-02.

## TA-06. An exact signed distant-pair innovation on the literal source

With q=b^j, original physical clocks n,m in I_B, the increment in TA-2 is
    E_(j+1)-E_j
      = q/B² sum_(n,m) 1_{V_j(n)=V_j(m)}
            (b 1_{A(n)=A(m)}-1)(b 1_{C(n)=C(m)}-1).  (TA-3)
Subtract HB-05 at the two successive resolutions; this proves the identity for exact raw source, arbitrary bin seams and duplicate states. Both endpoint digits and the intervening word can be decoded from the same odd rational residue as in TA-04. This is not an independent random bit hypothesis. The diagonal is exactly q(b-1)²/B. Restrict |n-m|<=R: its absolute contribution <=q(b-1)²(2R+1)/B.

Use J_B=floor(log_b(sqrt B)), q_J=b^J_B. With R=floor(B^(1/4)), total nearby-pair contribution over j<J_B is O(B^-1/4) by the geometric sum of q_j. The base E_0 is bounded by b-1. The whole growing-scale branch energy is therefore a bounded base plus the signed DUAL increments from genuinely distant pairs, with the stated small short-lag cost. Under #743 HB-06/07 (which imports #741's sparse single-residue lower bound), if pi is nonnormal and epsilon is its fixed primitive-mode witness, then on witnessing shells
    E_(J_B) >= B^(13 epsilon²/(96 log b)-o(1)).
Thus at least one refinement increment satisfies
    max_(0<=j<J_B)(E_(j+1)-E_j)
       >= B^(13 epsilon²/(96 log b)-o(1)).
The logarithmic number of grades costs only a subpower factor. A source-specific uniform subpolynomial upper bound on those signed distant-pair innovations, or a polynomial-in-j upper bound independent of B, would imply the actual HB gate and base16 normality. This is a sharper localization of the arithmetic obstruction, not a proved saving and not a claim that it is logically weaker than HB. The probe checks explicit double-centered pair loops on small genuine source shells. Do not turn a positive centered quadratic norm into a statement of independent physical energy.

## TA-07. The compact compass with the correct limit order

Define lambda_j=2^(-j-1), and the bounded, completely specified objective defect score
    C_B=sum_(j>=0) lambda_j delta_(B,j).
The partial sum through j=J has remaining error <=(1-1/b)2^(-J-1), uniformly in B. Exact finite source bins suffice for any requested fixed tolerance. No circular reliance on pi digits or unknown h in the score.

For the actual zero-seeded BBP source,
    pi is normal in base16 iff C_B -> 0
as B runs through all sufficiently large integer shells. Proof: normality gives Haar completed phase, and raw circle error tends to zero. At every fixed bq bin the limiting boundaries have Haar mass zero, so the raw joint bin probabilities converge to uniform; delta_(B,j)->0 for each fixed j. Summable weights pay the limit of the infinite hierarchy.

Conversely let h be fixed with b not dividing h, and W_B(h)=B^-1 sum e(h x_n), e(t)=exp(2 pi i t). Approximating y by v/q in the character e(h(A+y)/b) costs <=2 pi |h|/(bq), and the uniform-branch reference's character is exactly zero at that primitive frequency. Hence
    |W_B(h)| <= 2 delta_(B,j)+2 pi |h|/(bq).           (TA-4)
If C_B->0, every fixed delta_(B,j)->0. First let B->infinity with j fixed, then j->infinity. All primitive raw modes vanish. Raw-to-completed transport at fixed h costs O_h(B^-2); completed radix shifts remove all powers of b from any remaining mode, charging a fixed number of shell endpoints. The resulting Weyl shell criterion gives ordinary base16 normality by geometric subdivision of prefix intervals. This is a necessary AND sufficient bounded compass, unlike a prescribed growing-depth collision-energy upper bound.

Quantitatively, if a fixed primitive raw h has |W_B(h)|>=epsilon, choose the FIRST j>=0 with b^j>=4 pi |h|/(b epsilon). Then delta_(B,j)>=epsilon/4 and C_B>=lambda_j epsilon/4 on that shell. A true persistent completed witness gives such a raw witness after decreasing epsilon and paying the source tail. There is a fixed finite-depth distinction, uniformly over the actual witnessing shells. We have not shown that those shells exist. The depth bound can be made an elementary integer bound using pi<4 if a numerical pi constant is not desired.

The order of limits is essential. At every fixed finite B the exact rational y determines A, and only finitely many distinct y occur. Eventually q is large enough that distinct y occupy distinct bins, so
    lim_(j->infinity) delta_(B,j)=1-1/b,
    lim_(j->infinity) K_(B,j)=log b.
This is true even for the full uniform lattice control or an arbitrarily long normal-looking finite source block. Thus "Full Yoneda" at a finite shell must NOT be used to demand zero conditional deficit after conditioning on its exact state or on an index that identifies each clock. C_B uses summable weights so no fine-scale occupancy dominates all coarser witnesses. This theorem also does NOT certify a uniform finite cutoff for all nonnormality witnesses; a de Bruijn rival can postpone a detectable defect past any preassigned depth.

## TA-08. Constructive probe probabilities: unknown signed orientation

At a chosen depth j, independently choose signs sigma_(a,v) in {-1,1} uniformly over the finite cell bank. Define
    G_sigma(a,v)=sigma_(a,v)-(1/b)sum_c sigma_(c,v).
This is an actual local probe minus its explicitly synthesized uniform predecessor reference. The reference does not intervene in the actual source. |G|<=2. Its authentic clock mean m_sigma=sum sigma d satisfies, with S=sum d²,
    E_sigma m_sigma²=S,
    E_sigma m_sigma^4=3 S²-2 sum d^4<=3 S².
These identities follow by expanding and retaining even occurrences of independent signs. If S>0, apply the second moment bound to X=m_sigma²: E[X 1_{X>=S/2}]>=S/2 and Cauchy-Schwarz imply
    Pr_sigma(|m_sigma|>=sqrt(S/2))>=1/12.             (TA-5)
The zero-deficit case has m_sigma=0 for every choice; do not count zero thresholds as detection.

At the witness depth selected in TA-07, S>=4 delta_j²/(bq) so tau=epsilon/(2 sqrt(2 bq)) is a valid positive signal threshold. Choose the probe depth by lambda_j and then the independent sign bank. Probability >=lambda_j/12 that the actual global mean has absolute value >=tau. This is the talisman's constructive probability of coupling to a direction of an EXISTING witness, not a probability that the number is nonnormal. A replay experiment may take r independent uniform clock indices with replacement from that same fixed shell after freezing the signs. Conditional variance of its signed sample mean <=4/r. With r>=32/tau², conditional probability at least 1/2 of error <tau/2 (endpoints can be handled by non-strict detection). Thus the chance of detecting a signal of size at least tau/2 with that design is >=lambda_j/24. A finite budget must be chosen for the scale being tested; the unknown h/epsilon prevents a universal fixed-depth/fixed-budget guarantee. False positives from finite sampling require a separate confidence budget. If only sequential lawful access is available, TA-03 gives a different paid design. No free retrospective sampling. Independent signs are mathematical random choices; using a pseudorandom generator does not prove that distribution without calibration.

The same random-sign construction estimates the true dual innovation: assign signs to (a,v,c) and apply both uniform a- and uniform c-centering projections to its readout, with norm bound 4. Its mean is the signed contraction against D in TA-2. Its second sign moment is (E_(j+1)-E_j)/(b²q). Using two independent uniform clock-index draws and the SAME frozen sign bank, the product of the two readouts has expectation equal to that sign second moment. The analogous single-center estimate is E_j/(bq). Thus these give unbiased finite design estimators of the actual quadratic quantities with the known normalization, but their variance/cost may grow with resolution. This is not a subpolynomial upper bound. The actual source is deterministic throughout.

The maximizing sign test at a given empirical table is sign(d), giving m=2 delta_j. It must NOT be fitted on the same table and interpreted as independent evidence of a persistent true bias. source_probe.js checks the exact in-sample equality, then freezes the first half's sign and measures the disjoint second half. Several negative scores are retained. Neither half is an independent number-theoretic realization; these are chronological holdouts and finite diagnostics. The sign moments and the double-centered formula are independently calibrated in signs_probe.js by integer enumeration.

## TA-09. Selected-source proof objective

The objective clock observer must keep separate the existence of finite witness detectors (proved), the availability of their actual source measurements (exact raw finite-state and replay construction; other tool access separately declared), and a quantitative bound on what the genuine source can produce (open).

Best next arithmetic experiment: invoke the talisman on the authentic signed distant-pair term TA-3 across its logarithmic scale band. The knowledge plane records the literal same-word constraints and binary first/last digits; the dual plane records the two centered contrasts and their remaining off-diagonal Gram contributions. Use the actual four lanes and complementary conductor/CRT/fresh-prime partition, not an average of arbitrary seed or virtual inverse branches. Compare correlations with/without each exact mixed-history and fresh-injection guard; test whether the remaining signs can be bounded per scale by a polynomial in j, or uniformly subpolynomial in B. The #744 MH-04 enlarged-source rivals preserve all-order mixed valuations and leading asymptotic denominator budgets despite opposite truths, and MH-05 forces a new denominator cost for exponentially small altered injections. Any argument turning a nonnormality witness into a changed-source correction must construct that lift and pay its actual denominator height. Statistical nonnormality does not assert such a correction exists. This is a source-sensitivity control, not a solution.

The strongest new ingredients are a bounded compact normality-equivalent compass, exact cross-grade signed innovation, and a quantitative probe-selection theorem. The unknown remains an original-source asymptotic bound on C_B, or the sufficient signed energy gate. Neither a universal library of detectors nor reconstruction of the whole source grammar proves its arithmetic cancellation. No R0, pi normality or RH proof.

