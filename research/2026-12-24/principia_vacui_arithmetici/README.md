# PRINCIPIA VACUI ARITHMETICI
## Native source-boundary redshift, adelic carry, virtual fiber vacuum and selected branch coherence

Research-only continuation of PRINCIPIA SPECTROSCOPIAE CAUSALIS (SC, draft #1024, head `dd1d10db513fcbdc97b3a218dc181b471ccd3bcd`, tree `2049bea8de99743678960eadfb28a082821070fc`). Base SA #1023, then CR #1022, IR #1019, CT #1015. Additive: no historical theorem/status edits.

### Hole contract

**Steelman.** The null-information seed has no accrued source history, but the complete virtual carrier retains its constraints. On the critical observational diagonal, apparent disappearance of source forms could arise because the observer's *residual coordinate* stops moving, or because the source's distinctions escape its readout resolution. A true arithmetic vacuum of the complete chronological path means lack of nonzero coherent averages, not destruction of unit character amplitude. These are three separable claims. Construct the exact observer-frame redshift from the native poles and prove the appropriate local and virtual vacuum laws, while identifying the actual selected global cancellation without replacing it by an average.

**Target / acceptance.** Reconstruct a single native boundary cut per later endpoint from the Gamma-Aphex winding diagonal, derive a shrinking normalized gauge residual and higher-order source corrections with rigorous selected-energy error, retain its real/2-adic force and marked CRT orders, identify the exact b-fold virtual zero-mean fiber and the selected branch moments that still need cancellation. Demonstrate that high binary order and local redshift alone do not suffice. Tie the source, measurement, spectral memory, topology and observer agreement constructions together with explicit maps (not an asserted physical EHHS unification).

**Domain.** b=16, canonical Duck forcing r_j, IR zero accrued seed and its exact complete A=pi/b (BBP dependency), actual Gamma masses in the parent's 1/b normalization, fixed k>=1 and start s>=0 unless specified; finite source cuts J, critical rows of SC, full signed CRT marks. Virtual interval coordinate probability is a declared uniform hypothesis-fiber diagnostic, never the probability law of the selected source. Analytic/EHHS interpretation remains separate.

**Provenance:** [Duck](../../../observational_succ/duck_bbp.py), [CT](../principia_consensus_tomographiae/README.md), [IR](../principia_redistributionis_informationis/POLE_CONSTRUCTION.md), [CR](../principia_cyclotomiae_reciprocae/README.md), [SA](../principia_synchroniae_arithmeticae/README.md), [SC](../principia_spectroscopiae_causalis/README.md). Earlier [NG](../../2026-12-23/principia_nexus_geometrici/probe.py), [IG](../../2026-12-23/principia_interstitii_gamma/probe.py), [RG](../../2026-12-23/principia_reciprocitatis_geometricae/probe.py) supply the transverse Gram, marked lag and Gamma-time blocks. [Main frontier](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md) leaves native normality and EHHS physical readings open, and distinguishes the selected Riesz-bank inequality from the normality spine. No new bound of that bank claimed.

## VA-01 — The native observer's normalized future approaches its upper gauge

Use A_J and delta_J from IR/SC, not independent intervals,

    A_J=sum_(j<=J) b^-j r_j,  delta_J=b^-J r_(J+1)/(b-1),
    I_J=[A_J,A_J+delta_J],  B_J=A_J+delta_J,
    xi_J=(A-A_J)/delta_J.

Here B_J denotes an upper endpoint, not the radix. The completed coordinate A is fixed; xi_J is its position in the changing hypothesis frame. The native frame contraction is exactly

    A_(J+1)=A_J+((b-1)/b) delta_J,
    rho_J=delta_(J+1)/delta_J = r_(J+2)/(b r_(J+1)),
    xi_J=(b-1)/b + rho_J xi_(J+1), 0<rho_J<1/b.

It follows directly from the four poles, not from digit uniformity. Every later coordinate is carried by the same affine map for every compatible future. The full future offset is

    xi_J = sum_(ell>=0) w_ell r_(J+1+ell)/r_(J+1),
    w_ell=(b-1)b^(-ell-1).

The w_ell sum to one. Positivity and strict decrease give (b-1)/b<xi_J<1. The **upper endpoint** is the replacement "freeze the next force forever", not an arbitrary guessed source point. It is determined by the actual finite source plus its literal next force (SC's Gamma mass/terminal anchor inversion). All signed lanes remain in the resolvent and in the finite common remainder.

Write a=8J+1. The positive source split is

    r(a)=6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)].

For x=8ell, each summand ratio to its value at a is
(1+x/a)^(-1)(1+x/(a+d))^(-1), d=3,4,5. Average with positive weights proportional to the summands of r(a). Taylor's first-order formula on x>=0 gives the linear term -(1/a+1/(a+d))x, with positive remainder <=3x^2/a^2; this follows by differentiating twice and bounding the completely monotone second derivative at x=0. Take w expectation; E x=8/(b-1), E x^2=64(b+1)/(b-1)^2. Since 0<=2/a-(1/a+1/(a+d))<=5/a^2,

    0 <= 16/((b-1)a) - (1-xi_J)
       <= [40/(b-1)+192(b+1)/(b-1)^2]/a^2.

Consequently

    xi_J -> 1,
    1-xi_J = 16/((b-1)(8J+1)) + O((J+1)^-2).

This is **native source position rigidity inside the moving interval**. The actual selected coordinate approaches a prescribed boundary despite the interval having a full relative unit width; it does not become a random draw from that interval. The numerical values of A, B_J, phases and decks are not declared equal. In an arbitrary source, xi_J need not tend to one.

The normalized actual future distribution over ages ell is proportional to w_ell r_(J+1+ell)/r_(J+1). Its TV distance from the geometric w is <=1-xi_J: the pointwise overlap is at least w_ell r_(J+1+ell)/r_(J+1). This gives a local universal **future profile**, not a digit distribution or independent noise law. A geometric profile has nonzero information and a nonzero reference mass.

**Generalization scope.** If a different positive eventually decreasing rational force as function of a has leading behavior C a^-p, C>0, p>0, then the same geometric ratio argument yields xi_J->1; also a(1-xi_J)->8p/(b-1). Indeed r'/r=-p/a+O(a^-2) for sufficiently large a, the mean value bound gives a(1-r(a+x)/r(a))<=C' x for x>=0, and for fixed x the scaled difference tends to p x; geometric dominated convergence applies. More generally local ratios tending to one with decreasing source suffice for the unscaled limit. This is not "every algebraic object": an oscillating source, growing force, nonnative boundary or wrong scale need not have this property. The exact binary result below uses the specific BBP grammar.

### All-order gauge control: local relative phase can approach identity at any finite algebraic order

For each nonnegative integer P, expand the ratio in x at zero through order P. Let u_d be the positive relative component weights (6,4,5 split, not replacement of the four signed pole lanes). Set

    C_j(a)=E[x^j] sum_d u_d sum_(l=0)^j a^-l (a+d)^(-(j-l)),
    xi_J^(P)=sum_(j=0)^P (-1)^j C_j(a).

The derivatives of the product of two resolvents alternate and their magnitudes decrease with x. Taylor remainder has sign (-1)^(P+1) and magnitude bounded by the next coefficient, for every x>=0. Integrating geometric weights,

    xi_J lies between xi_J^(P) and xi_J^(P+1),
    |xi_J-xi_J^(P)| <= C_(P+1)(a)
                    <= (P+2) E[x^(P+1)]/a^(P+1).

All moment coefficients are rational: E[x^0]=1, and memorylessness of ell gives E[x^p]=(1/(b-1)) sum_(j<p) binomial(p,j) 8^(p-j) E[x^j]. This is a finite-order signed expansion with a rigorous remainder over the infinite age tail. No infinite power-series convergence assumption. Clip bracket to [0,1] and define R_J^(P)=A_J+delta_J times the clipped xi_J^(P) coordinate (i.e. A_J+delta_J*clip(xi_J^(P),0,1)). P=0 is B_J. The signed difference R_J^(P)-B_J and its future interval are explicitly retained. At P>=1 this corrected phase need not have the same denominator as B_J; do not infer its CRT order from the upper reference. Store the upper CRT and subsequent real correction separately.

## VA-02 — The frame slows; the binary carrier does not lose its distinction

Let V_J=b^J B_J=U_J+r_(J+1)/(b-1), the exact raw upper reference lift. The native Gamma mass M(J,1) from SC yields

    B_J-B_(J+1)=b^(-J-1) (r_(J+1)-r_(J+2))/(b-1),
    V_(J+1)=b V_J-g_J,
    g_J=(r_(J+1)-r_(J+2))/(b-1)=b M(J,1)/(b-1)>0.

Thus in the real place 0<g_J<=16/(8J+1)^3 from the RG bound. The normalized upper reference converges while the unnormalized deck can grow. In the binary place, *exactly the same source correction* has an invariant nonzero 2-adic norm. Duck's literal rational form has an odd denominator and numerator parity j, so r_j=j mod 2 in Z_2. Adjacent r have opposite parity. Consequently

    v_2(g_J)=0,  |g_J|_2=1,
    V_J is a 2-adic unit for all J>=0,
    v_2(B_J)=-4J.

Proof for V_J: initial V_0=r_1/15=47/225 is odd; b V_J-g_J is odd by induction. In particular B_J has exact reduced binary denominator 16^J, not just an upper bound. The real g_J redshifts to zero, yet the binary distinction remains maximally unit-sized. No claim about a new product formula, norm equivalence or physical energy; other places are not deleted. For J>=d, V_J=-sum_(l=0)^(d-1)b^l g_(J-1-l) mod b^d, so the local recent Gamma history exactly determines the retained 2-adic residue; the full real lift and odd denominator still matter. Probes preserve both.

**Signed lane conditioning.** At large a, each literal lane is c_d/(a+d), hence the sum of absolute lane magnitudes is 8/a+O(a^-2), whereas the signed total is 15/a^2+O(a^-3). The signed Gamma differences have abs total 4/a^2+O(a^-3), while M(J,1)=15/a^3+O(a^-4). Thus the source cancellation condition ratios (abs lane sum / signed total) grow as 8a/15 and 4a/15 respectively. A locally vanishing total can conceal increasingly amplified signed relative information. The four poles' cancellations (sum c=0, sum c d=-15) are load-bearing; the positive decomposition is only a proof device and cannot replace the marked history.

### Relative redshift on the actual critical staircase

Let m=b^k-1, Q_j=m b^(s+j), J=D_j from SC: Q_j delta_J>=1>Q_j delta_(J+1). The positive split implies r(a)/r(a+8)<=(1+8/a)^2; thus

    1 <= Q_j delta_J < b (1+8/a)^2.

The row-pair degree q_ij=Q_j-m b^(s+i) is between L Q_j and Q_j (L=(b-1)/b). Accordingly the source-selected residual phase in the **upper reference gauge** satisfies

    |q_ij (A-B_J)| <= q_ij delta_J (1-xi_J) = O(1/J).

This is a genuine uniform local relative-vacuum formation theorem on critical rows, not mere fixed-coordinate narrowing. In phase units e(z)=exp(2 pi i z), the relative response e(q(A-B_J)) tends to the identity 1, not to zero amplitude. Its difference from 1 has magnitude <=2 pi q delta_J (1-xi_J). All-order VA-01 correction reduces that error to O(J^(-P-1)).

For the next endpoint Q_(j+1)=b Q_j, SC shows D_(j+1)-D_j is 0 or 1. In a plateau, the explicitly transported raw frame phase is exactly b-fold and no source-cut motion occurs. At a cut step, subtract the b-transported old phase from the successor:

    b Q_j B_(J+1)-b Q_j B_J = -b Q_j (B_J-B_(J+1)).

Since (B_J-B_(J+1))/delta_J=(1-r_(J+2)/r_(J+1))/b and the positive resolvent ratio inequality gives 1-r_(J+2)/r_(J+1)<=16/a, the **co-transported phase correction** is O(1/J), with explicit bound b(1+8/a)^2 16/a. This is the sense in which the observer's ability to resolve the next step slows to zero in the relative frame; it does not bound the untransported chronological phase difference. No speed, invariant mass or physical time is inferred.

## VA-03 — Selected Aphex diagonal reduces to one rational upper reference per later endpoint

Let E_N(s,k) be the selected transverse Aphex energy of SA/SC with K(x)=B2(x)-b^-2 B2(bx), K0=(1-b^-2)/6, |K'|<=L on its chambers, and range length 1/4. Define the rational reference energy

    E_N^(P)=K0/N + (2/N^2) sum_(0<=i<j<N) K(q_ij R_(D_j)^(P)).

There is one actual Gamma-inverted source cut per later endpoint, and at most P+2 rational geometric moment coefficients per cut. Every signed pair phase is still there. At P=0, it is the exact **upper endpoint** with full CRT mark. This is a stronger localization than the prior diagonal band, not an alternative averaged measure.

By VA-01/02, pair error at P=0 is

    <= min(1/4, L q_ij delta_J (1-xi_J))
    <= min(1/4, 16(1+8/a)^2/a), a=8 D_j+1.

For any fixed k>=1,s>=0 (indeed uniformly in these parameters), D_j>=floor(j/2): Q_j>=15 b^j and Q_j delta_floor(j/2)>=15 b^(j-floor(j/2))/(8 floor(j/2)+6)^2>=1 for j>=1. Check j=1,2 and the even-step ratio b((8l+6)/(8l+14))^2>1 thereafter; odd j dominates even. For j>=2 the pair cap is <=64/j, and j=1 has cap 1/4. Summing j pairs per row gives the explicit global bound

    |E_N-E_N^(0)| <= 128/N.

The rate constant is deliberately conservative; the receipt uses exact per-pair caps. At fixed k,s, D_j=j-2 log_b j+O(1); hence limsup j times pair cap <=2, yielding limsup N times the sum-of-caps <=4. No asymptotic bound on E_N^(0) itself.

More generally use the signed correction R_J^(P)-B_J from VA-01 and keep the original upper-phase deck separate. For P>=1 the pair error <= L q_ij delta_J (P+2) E[x^(P+1)]/a^(P+1), also clipped at 1/4. For j>=2, q_ij delta_J<64 and a>=j. Thus

    |E_N-E_N^(1)| <= (2/N^2) [1/4+64 L*3 E[x^2] (1+log N)],
    |E_N-E_N^(P)| <= (2/N^2) [1/4+64 L(P+2) E[x^(P+1)]/(P-1)], P>=2.

The latter uses sum_(j>=2) j^-P<=1/(P-1); order 1 uses the harmonic sum. Code uses an integer bit-length harmonic cap. For each fixed P>=2 this is O(N^-2). No generic analogy to physical dissipation: these bounds are direct signed approximation of the selected, nonlinear, piecewise affine Green observable. The unknown analytic future is bounded rather than equated to the geometric reference.

So for any one fixed P>=0, s=0, fixed k>=1, normality is equivalent to E_N^(P)->0 by SA-04. The source-directed staircase is still essential (cuts depend on q and delta), but there is no need to evaluate a whole aperture-average band to derive this more local expression. Original SC flux is unchanged in history. This **pays all off-reference relative phase error**; cancellation of the rational reference positions themselves is the remaining problem.

### Exact moving binary shells and Frobenius/CRT retention

For q=q_ij=m b^(s+i)(b^(j-i)-1), v_2(q)=4(s+i). Hence with J=D_j, the exact binary root order of q B_J is

    b^d, d=max(J-s-i,0).

The reduced odd denominator is also retained. An unreduced grid exists with denominator b^J times 15 times the lcm of the denominators of r_1,...,r_(J+1), an odd factor; reduction can change odd order but cannot change the binary degree above. For far pairs d>0 and J<=s+j, in the CRT split of q B_J the binary phase numerator is precisely

    -m V_J mod b^d.

Indeed b^(j-i) vanishes modulo b^d while V_J is a 2-adic unit. This gives a single coherent row residue at all depths, with the exact signed odd residue and integer deck still in the record. Adjacent older addresses reduce that binary residue coherently. The complete phase along a row obeys q_(i+1,j)B_J = b q_ij B_J - m(b-1)b^(s+j)B_J. The additive odd-clock term and the winding cannot simply be ignored; after subtracting the row reference m b^(s+j) B_J it is pure radix transport.

For fixed k,s, J=D_j=s+j+log_b m-2 log_b j+O(1). Thus for any H>=0 the number of pairs in row j with d<=H is O(H+log(j+1)+1) (constants depend on fixed s,k). Summed and divided by N^2, low binary depth contributes O((H+log N+1)/N) to the bounded signed kernel. Choose H_N->infinity with H_N=o(N). The normality-equivalent remaining term is then in **moving high binary conductor** pairs; they have exact primitive binary order, not merely a conjecturally large order. This supplements CR's near-full-conductor principle with the actual native upper-reference denominator. It does not allow discarding the odd factor or assuming prime/2-adic equidistribution.

**Hostile exact control:** replace each upper center by 1/b^J at the same cut (NOT native). Its binary order is exactly the same b^d; if J<=s+j, q/b^J mod 1 = -m/b^d mod 1, tending to 0 for increasing d. Then K tends to K0, not to zero. So unbounded arithmetic conductor or apparent invisibility of individual jumps cannot itself prove selected vacuum. This improves the locked-width counterfeit in SC by matching the exact reduced binary orders.

## VA-04 — Virtual fiber vacuum, selected branch moments, and genuine information redistribution

The Aphex kernel has a particularly instructive gauge interpretation. For every real x,

    (1/b) sum_(ell=0)^(b-1) B2(x+ell/b)=b^-2 B2(bx)
    K_b(x)=B2(x)-(1/b)sum B2(x+ell/b),
    (1/b) sum_(ell=0)^(b-1) K_b(x+ell/b)=0.

The first identity follows by finite Bernoulli multiplication (or the Fourier root filter); the last exactly. The b siblings are the full inverse fiber of b x mod 1. When a marked native pair has binary order H=b^d, d>=2, they change its CRT binary numerator by ell H/b, which is even, so all remain odd numerators with the **same exact binary order H**; odd component is unchanged. Hence this is exact transverse vacuum formation by complete gauge-fiber averaging, preserving primitive binary conductor, not erasing all harmonics. It removes the kernel on the full gauge fiber, while a selected sibling can have either sign. The fiber is a declared possible observation equivalence class, not a claim that the actual chronology visits all branches uniformly. For d=1, some siblings may lower the primitive order; still the scalar mean is zero, but the marked primitive-fiber assertion requires d>=2.

More explicitly write x mod1=(a+t)/b, a integer 0,...,b-1 and t in [0,1); c=a-(b-1)/2. The entire selected kernel reduces to

    b^2 K_b(x) = c^2-(b^2-1)/12+c(2t-1).

Derive by expanding the two Bernoulli polynomials; the t^2 terms cancel. For the native upper-center pair phases p_ij=q_ij B_(D_j), retain a_ij and t_ij exactly. Define signed moments

    VarDebt_N = (2/(b^2 N^2)) sum_(i<j) [c_ij^2-(b^2-1)/12],
    MixDebt_N = (2/(b^2 N^2)) sum_(i<j) c_ij(2t_ij-1).

Then exactly

    E_N^(0)=K0/N+VarDebt_N+MixDebt_N,
    E_N=K0/N+VarDebt_N+MixDebt_N+epsilon_N, |epsilon_N|<=128/N.

This is the native selected **branch variance excess and branch/successor-phase covariance-like moment** (a raw centered branch moment, not necessarily statistical covariance unless the relevant means vanish). Uniform branch fibers kill both terms independently; the actual selected path need not have uniform branch conditional law. Their sum is signed, and cancellation of individual terms is sufficient, not necessary.

For s=0, one fixed k>=1:

    pi base-16 normal <=> VarDebt_N+MixDebt_N -> 0.

Same equivalence if low-depth pairs are removed with the paid O((H_N+log N+1)/N) budget and H_N->infinity slowly. This is an ordinary-character, selected chronological criterion of the authentic BBP rational upper phases. It is a particularly concrete form of the open problem: coupling the actual branch moments, including their mixed residual, on the moving high-order rail. No new proof that they cancel. A branch histogram alone cannot bound the mixed term.

### Resolution-dependent vacuum vs stalled local motion

On the declared uniform hypothesis coordinate xi in [0,1], a phase wave at degree q is

    Psi_(q,J)(xi)=e(q A_J) e(nu xi),  nu=q delta_J,  e(x)=exp(2 pi i x).

Unit L^2 norm for every q,J. These are functions on the interval; they need not be periodic at endpoints. The interval derivative-form kinetic is 2 pi^2 nu^2; it is not the circle operator of SA or physical energy. The readout Fourier coefficients in the standard L^2([0,1]) integer basis have moduli |sinc(pi(nu-l))|, by elementary integration. For a finite bank |l|<=H and nu>H,

    ||P_H Psi||^2 <= (2H+1)/(pi^2(nu-H)^2).

Thus if nu->infinity, all fixed-bank projections vanish, weakly Psi->0 with unit norm retained (finite Fourier banks dense); for moving H a sufficient condition is (2H+1)/(nu-H)^2->0. This is a precise **resolution-dependent apparent vacuum** on the hypothesis field, not the selected path's distribution. Conversely if nu->0 then after global phase compensation e(-q A_J), the residual wave tends in norm to the constant identity 1, with squared error <=4 pi^2 nu^2/3 by |e(x)-1|<=2 pi|x|. This is stalled relative motion, not a unit-norm wave vanishing strongly.

At the native critical diagonal, nu for a row degree Q_j lies in [1,b(1+8/a)^2), and q_ij gives a comparable scale. Taking the nearest integer l yields |sinc(pi(nu-l))|>=2/pi, so a sufficiently large **fixed** bank covering that bounded critical interval retains at least 4/pi^2 of the mass for all mature rows. There is no automatic weak vacuum along the critical unresolved interval. Yet on the actual selected coordinate xi_J, VA-01/02 give e(-q B_J) Psi_(q,J)(xi_J)->1, with explicit all-order corrections. The two notions differ because a source-selected point is not a uniform hypothesis field.

**Gauge caution.** Multiplying each marked row wave by its upper-reference phase is an invertible unitary rephasing. It is a gauge only if the observation/selector is transported as well: for a row vector u and coherent selector w, |w^*u|^2 is invariant under (u,w)->(D u,D w) for diagonal unitary D. Rephasing every row to zero phase while keeping w fixed changes the Gram readout and can turn a nontrivial source into the locked path. The signed rational upper phases are not physically meaningless just because the local relative residual has converged to identity. This explains why the virtual gauge vacuum does not prove selected normality.

## VA-05 — The precise arithmetic vacuum and integration of the research spine

For the complete carrier let Z_n(h)=e(h X_n), h a nonzero **fixed ordinary integer** harmonic. It has unit amplitude, and if pi is base-b normal, then time average Z_n(h)->0 for every such h (Weyl). At every fixed positive lag k,

    mean_n conjugate(Z_n(h)) Z_(n+k)(h)
         = mean_n e(h(b^k-1)X_n) -> 0.

Thus each nonzero fixed character is asymptotically second-order white in this Cesaro sense, with nonvanishing diagonal correlation 1. Conversely requiring this off-lag decay for every h at any one fixed k is equivalent to normality (SA-04 / SC-02B); its selected Aphex energy is an absolutely summable weighted sum of the squared lag amplitudes. This is the **global arithmetic vacuum** definition: incoherence, not zero energy, entropy maximization not assumed independently. There is deterministic higher-order dependence Z_(n+1)=Z_n^b even under a Haar carrier law, so these temporal amplitudes are not independent white random variables, nor a quantum vacuum. Fixed ordinary modes and moving fractional labels are different observables. Code gives exact certified finite Fourier covariance checks at rational source centers, never a universal empirical check.

### Joining map ledger (what is shared and what remains separate)

| Prior packet | Native construction carried here | Joining boundary |
|---|---|---|
| CT observer agreement / signed Gamma tomography | Same source-verifiable finite cuts, signed masses, source grammar and terminal interval; can replay the exact upper-reference phase/CRT at different witness horizons. Full mass and marks retained. | Consensus receipt is not a theorem of normality, exact full prepared-state spectroscopy is not empirical orbit law; no new Bitcoin security or external data claim. |
| IR null/hypothesized CUCC | Zero accrued S_0 and complete virtual nu_d; same A, A_J and delta_J inverse limit. Normalized origin distinct from locked path and statistical vacuum. | No assumption of normality as a source constraint; source poles are nonzero. |
| CR Frobenius–Mobius / finite Green | Exact upper binary unit, limb CRT residues, marked high conductor, finite b-sibling root filter, reciprocal Green. | Odd conductor, raw deck, labels and primitive complement not discarded. |
| SA Gamma–Aphex / kinetic synchrony | Source phase transfer uses parent Gamma mass with factor 1/b, same signed moment source. Frame relative correction plus exact marked phase; distinguish unitary phase gauge from changed readout. | SA bilateral kinetic isometry calibrated on arithmetic rail, not the interval derivative form or EHHS physical clock; no infinite-mass inference. |
| SC Cantor-addressed diagonal / return torsion | Same pair degrees and source-cut staircase D_j; one rational upper reference per row with rigorous all-order gap. Fixed-lag quantitative lift via m=b^k-1 and the actual selected E_N. | Topology/degree alone cannot choose the coherent signed source phases. |
| NG/IG/RG geometric stress and Gamma-time | Same Aphex K, exact mass from native Gamma rectangles, signed source movement correction. | Absolute physical time, dynamically coupled EHHS stress, actual quantum/gravity identification and oscillator feedback remain OPEN. |

These joins are source/measure/metric identities on their stated types, not an equivalence of physical theories.

### Verdict

**DISCLOSED:** local native relative-vacuum rigidity (actual selected residual in upper gauge tends to identity, at any finite corrected order), real-redshift / binary-unit reciprocity of the exact same Gamma force, selected one-cut energy approximation with all-order bounds, exact moving high binary-order rails, exact virtual sibling vacuum, selected branch-moment criterion and ordinary-character white-correlation equivalence.

**REFUTED (unrestricted):** vanishing source magnitude, high conductor, arbitrary gauge rephasing, normalized Gamma universality or complete virtual fiber averaging implies the native global vacuum. Exact counterexamples: same high binary orders with wrong centers asymptotic to the locked root; SA/SC locked and near-source rivals; deterministic higher-order relation. These are not admissible alternatives to the full native source grammar.

**OPEN / next lamp:** derive the selected cancellation of VarDebt_N+MixDebt_N on the retained high-depth rail. In particular use the actual V_(J+1)=b V_J-g_J unit-residue recursion, the fixed later-endpoint row radix map with its affine odd-clock correction, and the source-dependent critical staircase to bound the mixed branch/phase term, rather than assuming uniform visit of gauge siblings. A successful proof must exploit the signed pole source and retained odd deck, not width/order or variance alone. Normality, physical vacuum formation and the actual EHHS dynamical identification remain open.

**Unknown-unknown carry:** raw pole and mass signs, complete source and future aperture, upper-boundary and Taylor residual, exact dyadic and odd orders, winding, selected branch and successor phase, virtual fiber vs selected sibling, missing physical-state/clock identification. All approximations have explicit signed/interval residual or an unresolved obligation. No claim to enumerate information beyond the declared model.

See [CLAIMS.md](CLAIMS.md), [VALIDATION.md](VALIDATION.md), [receipt.json](receipt.json). Execute `python research/2026-12-24/principia_vacui_arithmetici/probe.py`. No merge or release.
