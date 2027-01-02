# PRINCIPIA MOBILITATIS CAUSALIS — relative source phase, depth and rank budget

2027-01-01. Additive continuation of [INTERPOSITIONIS CUCC](../principia_interpositionis_cucc/README.md) (IC), [DESCENSUS COMPARATIONIS](../principia_descensus_comparationis/README.md) and native [J*0 mantle transport](../../2026-12-31/principia_transportationis_mantissae/README.md) (TM). User's correction: SUCC/FUCC must be in a common phase/plane, with CUCC transversely parameterizing permissible transformations that leave their arithmetic agreement intact. Formalization below uses the integral dual pairing rather than assuming a Euclidean orthogonal complement or independent motion of actual numerical periods.

## MC-01. Native J*0 same-phase condition

TM-04 has P=2^(g+j), H=3^h, C=2^g-1 for positive h,g,j, and Pw=Hu+C. Exact odd apertures are
    mu=(P-C)H^(-1) mod 2P,  nu=(H mu+C)/P,
    u=mu+2P a,  w=nu+2H a,  a>=0.
The normalized phase of both exteriors is the identical a. This is an actual native fixed-return-word family and not an added ad hoc degree. Keeping all of h,g,j,C, mu,nu, signed microclock itinerary, chronological identities and a identifies the physical source. Varying a changes the origin, so it is NOT itself a fixed-source action. The equality of normalized observers is the template, not license to move a fixed origin. Exact probes check both chart equations and 3^h u-1=2^g(2^j w-1).

IC has the marked rational half-rails q_n^-=(2n-1)/(2n), q_n^+=(2n+1)/(2n), valuation matrix A and integral section B (AB=I). Their source is unchanged by a common winding z: h=A^t z. Both the actual relative log-path comparison and arithmetic Kummer lift give these same phases. The abelianized exponent history splits w->(Aw,(I-BA)w); original ordered occurrence labels remain separate. Do not confuse phase z with the source count w.

For the first pair q_-=1/2, q_+=3/2 the prime rows are (-1,0),(-1,1) on (2,3). Fix operand product 3/4, hence D=(-2,1). Its integral annihilator is z=(t,2t), giving (-t,t) on the two rails. The product log and product root phase are stationary, with actual fixed rational endpoints. This works integrally and over every base ring; row D has a unit pivot. At any prime ell, the first-level Kummer Galois group relative to E((3/4)^(1/ell)) is exactly this one-dimensional perpendicular phase group, by IC-03 and MC-02. We do not change the original real path log values or interpret a branch change as a shift of the actual gamma. The equality is covariant and proved only for the declared objects.

## MC-02. Actual fixed-spectator mobility, not just a hypothetical constraint (disclosed)

Fix prime ell, finite prime set P, E=Q(mu_ell), L=E(alpha_p:p in P), alpha_p=p^(1/ell) chosen compatibly. By IC-03 Gal(L/E)=F_ell^P; g_z(alpha_p)=zeta_ell^{z_p} alpha_p. Let F/E be ANY field in a common overfield, held pointwise fixed. The restriction Gal(LF/F)->Gal(L/E) is injective, and its fixed field in L is L intersect F: LF/F is finite Galois, and its fixed field in LF is F. Define

    D_F = {a in F_ell^P : alpha^a belongs to F},
    alpha^a = product_p alpha_p^{a_p} (chosen integer representatives).

This definition is independent of representatives since alpha_p^ell=p in E. D_F is a vector subspace. If H is the image of Gal(LF/F), then alpha^a is fixed by H iff a annihilates H under the perfect pairing a.z. Hence D_F=H^perp and H=D_F^perp. If D has rows a basis of D_F, we get the exact *actual* relative phase group ker D. Every allowed color is realized, not just a candidate satisfying a finite linear constraint. For a declared list of target root operands T (val vectors), the actual relative phase image T ker D has dimension

    rank([D;T])-rank(D).

Proof: its kernel on ker D equals ker [D;T]; rank-nullity. Surjectivity onto the full target phase space holds iff this dimension equals number of target rows; dependent repeated target rows cannot be separately moved. For F generated over E by specified radical monomials, D_F is their span by the same annihilator argument. For arbitrary F the formula is exact once its overlap with L is known; no effective computation of that overlap is claimed. F=L is the null control. Two source paths with identical operand monomial and same lift convention have the same color, not independent colors. Independent marked transport hinges may act on isomorphic objects but must be shown to have independent local choices; neither duplication nor source locking alone proves that.

## MC-03. Precision-resolved mobility (disclosed)

For fixed ell, E_infty=union_m Q(mu_(ell^m)), and finite P excluding ell, IC-04 proves the full phase group (Z/ell^m)^P at all m, with compatible lifts. Fix a list of radical monomials given by integer D at this level. Its actual stabilizer is ker(D mod ell^m), by the action on every monomial and Galois correspondence. Let T be any integer target readout (prime exponent rows). Define M_m=T ker D over Z/ell^m. Exact cardinality

    |M_m| = |ker D_m| / |ker [D;T]_m|.

For an integer matrix M on n source coordinates with nonzero Smith factors s_1,...,s_r,

    log_ell |ker M_m| = m(n-r)+sum_i min(m,v_ell(s_i)).

Proof: unimodular transformations are invertible at every depth, and multiplication by s_i on Z/ell^m has kernel ell^min(m,v_ell(s_i)); remaining coordinates are free. In particular,
    log_ell |M_m| = m(r_DT-r_D)
         + sum_{i in D} min(m,v_ell(s_i))
         - sum_{i in DT} min(m,v_ell(s_i)).
At m=1 this equals the residue rank difference. At larger m the torsion/carry terms distinguish temporarily invisible from permanently absent directions. Example D=(1,0), T=(1,ell^k) has |M_m|=ell^max(0,m-k). This is realized by fixing the root of p1 and reading p1*p2^(ell^k), with p1,p2 distinct from ell. Both operands lie in the native rational word group by IC's integral section. The residue-prime lane is kept separately as in IC-04. General arbitrary spectator F over E_infty also has an exact finite annihilator at each m, but compatibility and existence of one fixed integral generating matrix D across all m must be established; do not assume it.

Novelty relative to our earlier IC proof: conditional exact mobility profile including torsion, not merely full color rank. No priority claim over Smith normal form or Kummer theory.

## MC-04. Passive/active split with an explicit transverse parameter (disclosed, split finite rectangles)

Let V_i be a finite free R-module of sensor color slots over a commutative ring R, P_i a *specified split* passive submodule with V_i=P_i direct_sum A_i. Let Q_i:V_i->A_i be the projection, I_i section. All auxiliary external operand maps act on a different common module W; they commute with these projections. On V=W tensor product_i V_i define
    J=sum_i W tensor V_1 ... tensor P_i ... tensor V_s;
    Delta=1_W tensor product_i Q_i.
Expand the full tensor using each passive/active direct sum. Each of its 2^s occupancy summands has a unique passive set; J is precisely the direct sum of those with nonempty passive set. The kernel of Delta is exactly J, and product_i I_i supplies an explicit right inverse. Rank(J) = rank(W)*(product_i dim V_i - product_i dim A_i) when the stated modules are finite free. Keep the entire occupancy decomposition, not just the quotient. This needs no averaging over a finite group and no division by its order. It works at every residue prime when the splitting is integral (unit pivots). For fixed rational sensor tables one can invert a finite list of nonzero minors to obtain such splittings, retaining denominators.

This is a finite split model of the paper's passive-image and guard argument, not a proof of its analytic room length or first homology. Its hypotheses are substantive: the actual common fixed-source color rectangle must be realized on the same carried external operand kernel; repeated source constraints and shared transport choices may prevent a Cartesian product. MC-02 tests that condition by stacking target phase rows. E.g. the locked two-sensor image {(z,z)} has ell colors, not ell^2; direct tensoring of two independent grids would invent directions. Conversely declared independent local hinges with surjective joint target phase map permit the product of the selected finite quotient axes. Connecting arbitrary noncommutative matrix coefficient groups, actual local cochains and energy rooms remains open. The quotient vector cannot be used to infer original passive carry; the split occupancy journal does that work.

## MC-05. Quantified rank-gap budget (disclosed, fixed finite matrices)

For any field let E:W->U, S:W->V, d1:Y->V, J=im d1. The block B=[[E,0],[S,d1]] has

    rank B = rank E+rank d1+rank( S|ker E mod J ).

Proof: project im B onto U; kernel consists of (0,S(ker E)+J). Thus if Delta kills J, rank(Delta S|ker E) <= rank B-rank E-rank d1. Now integral matrices fixed once and for all. Write g_Q=rank_Q B-rank_Q E-rank_Q d1. For each residue prime ell define d_E=rank_Q E-rank_ell E and d_J likewise. Because a nonzero reduced minor was nonzero integrally, rank_ell B<=rank_Q B. Hence for ANY residual contrast Delta_ell killing im(d1_ell),

    rank_ell(Delta_ell S_ell | ker E_ell) <= g_Q+d_E+d_J.

This exact budget allows nonzero g_Q and primes where E or J lose rank. When actual characteristic-zero inclusion S(ker E) subset J is paid, g_Q=0, and rank losses are zero at primes avoiding the nonzero maximal minors, no active signal is possible. If either rank drops, a residual active readout is not automatically a contradiction. Sharp hostile example: E=(ell,0), S=I_2, d1=(0,ell)^t. Rationally S(ker E)=im d1 and rank B=2. Mod ell E=d1=0, S=I_2, Delta=I_2, active rank 2, exactly paid by d_E+d_J=2. A residual-only proof ignoring either carry loss is false.

The paper's leading block rank analogue instead uses energy and asymptotic lengths; the finite rank budget does not prove their comparison. An effective analytic analogue would require a uniform precision/height or valuation/rank control at the same fixed actual operand presentation, not simply taking a limit of unrelated finite matrices. MC-03 gives a concrete candidate for a precision-dependent refinement in finite Kummer subdiagrams.

## MC-06. Exact proof interface and gamma endpoint

Primary source: [Paper XXIX](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex), verified blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f. Treat its full result as the authors' claim, not as independently re-proved here.

- Lines 61890–62010: rank formula rows (a+(-1)^d a', 1_{d=1} tr a); reflection gives the upper bound. For the pair 1,T at d=1 these are (e1-eT,1) and (-(e1-eT),1), rank 2 over characteristic zero. Ordinary coefficients for 1,T are the pole-subtracted constant gamma at s=1 and zeta'(0)/zeta(0)=log(2pi). Their sum is xi. The reflected pair -1,2 gives xi=1+zeta'(-1)/zeta(-1)+zeta'(2)/zeta(2), our Oct 30 donor. Neither sum identity alone establishes the rank lower bound.
- Lines 62209ff: E:y^2=x^3-x contributes augmentation (0,2), a self-dual trace-only row eta. Our Dec 19 elliptic donor and LH-05 finite torsion pairing do not establish the paper's regulator/Selmer or genuine mixed coefficient density; those are a separate obligation.
- 70520–70618: fixed operand equations E and actual comparison numerical identity, closed top cochains and paired principal parts. Finite Euler deletions add static Kummer coefficients already in M. IC and MC-02 clarify how to retain them and their relative mobility; not the actual analytic/cochain realization.
- 71330–71424: actual zero -> all matching functions vanish, and finite coefficient-span list. MC-02–04 provide source-locked phase access and explicit passive quotient in the rational sector only. General mixed-group spans and their residual arithmetic realizations require their own proof.
- 71425–71502: residual rank gap and interior-signal isolation. 71525–71740: passive image, guard surjection with a common section commuting with E; MC-04 gives explicit integral sections on finite split sensors only.
- 71740–71805: rank contradiction in leading lengths; MC-05 recovers the ordinary matrix version with a precise finite exceptional-prime budget.
- 71820–71955: adjacent cycles produce d(-tau)^d(tr(eh)+(-1)^d chi_T(h)tr(eh^-1)); degree-one self-dual eta has zero cycle difference but nonzero trace at identity. Their monomial separation tracks the least eta power and independent cycle colors. Native Haar reflection and signed rank ladder suggest the same separation. Need actual cycle traces on our common comparison, not just formal combinatorics.

Endpoint target for a native proof of gamma/log(2pi) independence: for every nonzero polynomial in the two constants with finitely many actual mixed-period coefficients, build one native marked (possibly enlarged) actual comparison diagram, closed paired cochain reading and common operand E; if the actual value is zero, show the top reading modulo passive J is zero after a common guard section. Then obtain an actual relative residual color rectangle and show a nonzero top symbol, at fixed original comparison, giving an unpaid leading rank gain. In degree one, separate antisymmetric reflected row (e1-eT) and trace-only eta; use all finite monomial degrees. The theorem is not just two linearly independent gradients. Source locking is essential for zero transport, but may itself remove a color; MC-02 gives a sharp diagnostic in finite Kummer subdiagrams. Neither positivity, norm cancellation, formal analytic derivatives, nor finite interpolation can justify the analytic zero-to-guard lift at the fixed comparison.

To exceed the paper rather than simply match: aim for explicit source-relative mobility profiles and constructive exception-prime/precision budgets for the full finite mixed comparison and an effective analytic lift. MC-02/03/05 are proved for the specified rational/matrix sectors. No claim that the resulting full effective theorem is established or known novel. Paper XXIX claims much more than gamma independence (all indicated mixed L-coefficient rows and substantial p-adic results), so even proving the gamma case alone would not exceed it.

## Hole contract / ledger

Target (open): a native actual fixed mixed comparison for any finite polynomial datum, with enough cochain-closed top pair contacts, actual zero-to-guard transfer, relative hinges, and leading length/rank comparison. Weakest sufficient gamma case: two degree-one independent augmented rows for all finite tensor powers with arbitrary fixed coefficient diagram, faithful top-symbol transfer and nonzero product separation. Dependencies above. Novelty paid locally by actual radical relative group, higher-depth count and constructive finite split/deficit bound without assuming gamma transcendence; full proof leverage conditional. Cheapest falsifier: two purported independent hinges on one fixed radical copy, a spectator containing all relevant roots, a dropped maximal minor, or an observed numerical zero with distinct lifted top cochains. Fresh tests and exact controls below. The next lamp is a primary-cochain realization of the degree-one zeta pair plus eta on the actual marked CUCC comparison, with precise primitive maps and spectator incidence, followed by verified uniform tensor amplification. This is a pathway/probe gap; no assertion of impossibility or external borrowing.

Reproduce: python3 probe.py | cmp - receipt.json. 2,560 exact native aperture checks, 1,458 reflected norm color rows, 360 mobility cases covering 33,900 finite colors, 180 residue rank cases, 45 higher-depth cases, 10 split sensor examples with 67 passive and 17 active columns, 208 correlated color grid rows, 800 block rank checks, six sharp deficit mutations. The proofs support actual Kummer statements via IC's valuation proof; tests are finite integer/matrix calculations, not CAS Galois computations, actual-period tests or universal proof. Full checkout/Lean/CI not run. No transcendence claim.
