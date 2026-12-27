# PRINCIPIA ANCORAE RELATIVAE
## Self-synchronizing native Gamma gyroscope, relational reference and exact origin-fibre rigidity

**Research-only finite exact mathematics, 2026-12-25.** Child of GEOMETRIAE INVARIANTIS (#1055), commit `56762d4481e0de4b5dc3d44e25c25c1274ab0d1d`, tree `8fce2600f46bebe10b06521a43f3dc2ca03dcf4f`. No imported source modified.

### 0. Steelman, source contract and the actual problem

The proposed “gyroscopic talisman” is an internal transported reference with an origin and an oriented scale, rather than a chosen absolute coordinate. GI-06 constructed gauge-invariant relative operators conditional on such a reference, but GI-09 found an exact-force wrong-origin family. We solve a finite mathematical part of the reference problem: recover the **canonical source reference, its hidden cut, observer level and clock origin from suitably marked exact rational comparisons**; then characterize precisely what _additional live report_ authenticates the observer relative to it. Neither a calculated prediction nor its deterministic duplicate constitutes new contact. A gauge choice is not a physical gauge principle.

Native AP notation: b=16, k>=1, m=b^k-1, absolute tick j>=0, maximal eligible cut J>=0 with

    m b^(j-J) g(J+1) >= b-1,
    m b^(j-J-1) g(J+2) < b-1,

and g(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2). Within authentic AP windows the next cut either stays or advances by one. Define

    E_J=g(J+1)-g(J+2),  H_J=E_J-E_(J+1),
    d_J=b^(-J) E_J.
    C_J=(b-1) Σ_(n=1)^J b^(-n)g(n)+b^(-J)g(J+1).

The authentic upper-reference state Ω_(k,j)=m b^j C_J, force f_j=m b^(j-J) E_J on a cut advance and zero otherwise, and signed recurrence Ω_(j+1)=bΩ_j-f_j. These are AP's exact raw state, not the original BBP prefix without its upper-tail correction. C_0=g(1)=47/15 is a literal pole boundary; the raw BBP prefix at cut zero is zero, not Ω=0. Preserve exact raw Ω, W=floor Ω, Gamma=Ω-W, signed w, and four signed lane data. See DLG-02 and GI-09. We use exact rational oriented loops, not arbitrary real digit measurements or imaginary external positions. Distinguish them from their reduced odd-deck residues.

CUCC contract (docs/CUCC.md, CNJ-01, GA-40–42, UC-02, ANULI): pair reports of one marked carrier/event, not an arbitrary Cartesian product of two histories. FUCC is the reciprocal relation/adjoint on the declared domain. A reference predicted by the pole history is a lawful computed coordinate. Testing it against a live source state additionally requires a registered paired report. No independent contact follows from algebraic reconstruction alone.

Cross-branch provenance, inspected read-only: RESONANTIAE TALISMANIS at `62d8d0bcb50444533a1154139d06daad229dd312`, RT-04–06 (actual P/Q conductor, orientation, common-null shadow); COHAERENTIAE PRIMARIAE at `53fe8e54c5a49ec87fd8121f2f48e8ac4959bcf5`, CP-12–14 (fractional primary crossover, retained integer coordinate and zero-origin replay); GAMMAE COMPUTATIONALIS at `ef86a16cd33af2ef38854164ae42fe9308bcd4ed`, GC-01 (both endpoint order operators, correct upper reference); these use other source charts and are not silently identified with AP's observer cut. AR's new contribution is the *inverse synchronization from exact oriented impulse comparisons* and the exact residual/live-measurement sieve. Finite moment, affine frame, CRT and Green arguments below are elementary classical tools, not priority claims.

## AR-01 — Positive moment rigidity of the actual four signed lanes

**DISCLOSED.** For every J>=0,

    g(J+1)=∫_0^1 u^(8J) p(u) du,
    p(u)=4-2u^3-u^4-u^5=(1-u)(4+4u+4u²+2u³+u⁴).

Apply the elementary monomial integral to each of the four original signed taps (no absolute-value alteration). p(u)>0 for 0<u<1. Therefore

    E_J=∫_0^1 u^(8J)(1-u^8)p(u)du >0,
    H_J=∫_0^1 u^(8J)(1-u^8)^2 p(u)du >0.

E and H strictly decrease. Write d_J as moments of X=u^8/b against the positive E measure, and H_J as moments of Y=u^8 against the positive H measure. Both measures have nonconstant support, arbitrarily near their respective upper endpoints. For any such sequence M_J, the ratio R_J=M_(J+1)/M_J strictly increases, because

    R_(J+1)-R_J= Var_J(X)/E_J[X] >0

where the subscript signifies the probability law proportional to X^J times the original positive measure (expectation here, not the force E_J). This follows by dividing the first two moments; equivalently strict Cauchy-Schwarz. R_J tends to the top of the support: ratios increase and are bounded above by it; for any a below the top, a positive-mass tail gives liminf M_J^(1/J)>=a, and M_J=M_0 prod_(i<J)R_i forces the limit of the ratios to equal the same upper endpoint. Thus d_(J+1)/d_J increases strictly to 1/b, H_(J+1)/H_J increases strictly to 1, and d_J strictly decreases to zero. All are exactly rational and computable from the original signed lanes. Inverse lookup is a terminating exact monotone search below the respective limiting value; an intermediate value not equal to any term is rejected. No finite experimental monotonicity assumption.

In an aperture containing J, the adjacent ratio gap is exactly positive; errors contained in half the smaller neighboring gap identify that cut uniquely among the monotone ratios. This is a local stability certificate, not a uniform precision bound: the gaps tend to zero. The exact implementation avoids floating precision and rejects values between source labels.

## AR-02 — The source clock can synchronize from a pair of impulses

**DISCLOSED, conditional on exact full marked forces.** Given a nonnegative finite ordered force word f_0,...,f_(t-1) (relative indices) with at least two nonzero entries, recorded without skipping intermediate ticks, let r<s be the first two nonzero entries. If it is a native window of unknown k,j,J_0, their source cut labels are J=J_0 and J+1, since the first nonzero impulse advances exactly one cut and intervening zeros do not. Then

    f_s / (b^(s-r) f_r) = d_(J+1)/d_J.

AR-01 recovers J without knowing k,j or the raw state. Now A=f_r/(b^r d_J)=m b^j, a positive integer. The radix valuation of A equals j because m=b^k-1 is odd (v_2(A)=4j); after removing b^j, m+1=b^k uniquely determines k. The recovered label must satisfy maximal eligibility at every tick and replay the entire input, including all zero entries. Reject if any fails. Thus exact full native force words with two nonzero events uniquely determine their *native* (k,j,J_0). With a known scale A, one nonzero impulse suffices by strict decrease of d_J; no such result is claimed for an unlabeled all-zero plateau.

**Single signed-lane alternative.** At one nonzero impulse at relative offset r, take the native four lanes a_1,a_4,a_5,a_6 with signs +---, the common factor m b^(j+r-J) times c(1/(8J+l)-1/(8J+8+l)). In particular

    a_1/(-4 a_5) =
    (1+4/(8J+1))(1+4/(8J+9)),

strictly decreases to 1. This solves J solely from a signed pair; their full four-lane sum yields A as before, and exact replay checks all four lanes. No use of the true cutoff as decoder input. The other two lanes are retained for validation and carry. A sign-scrambled or rescaled word not in the source label class is rejected; a deterministic imitation can reproduce the same source marks, so this identifies source model labels, not an independent witness of the live origin.

## AR-03 — The stronger gyroscope: self-synchronization from oriented rational holonomy

**DISCLOSED, exact rational comparison domain.** On the rational raw deck let F_r(x)=b x-f_r and W_r=(F_r F_(r+1))^(-1)(F_(r+1) F_r), composition rightmost first. In this domain W_r is translation by

    δ_r=(b-1)b^(-2)(f_(r+1)-f_r).

Give the decoder only the ordered exact rational δ word. If for some r there are three strictly negative adjacent δ entries δ_r, δ_(r+1), δ_(r+2), then by f>=0 the first three forces f_r,f_(r+1),f_(r+2) are all positive (the fourth may be zero). Their cuts are J,J+1,J+2 and their unnormalized scale S=m b^(j+r-J) is constant across these consecutive impulses. Hence

    δ_r=-(b-1)b^(-2) S H_J,
    δ_(r+1)/δ_r=H_(J+1)/H_J.

AR-01 inversely determines J. Then S=-b²δ_r/((b-1)H_J), A=S b^(J-r)=m b^j. AR-02's integer factor test recovers the actual observer level and starting clock. The start cut lies between max(0,J-r) and J, and maximal eligibility (strictly decreasing in J) determines at most one of them. Replay the entire cut, lane and oriented comparison word. For authentic input all checks succeed, and any other native labels producing the same word must equal these. QED.

Ratios are invariant under a common nonzero scaling once signs and base-chart transport are aligned (negative scaling reverses the three-negative test), but recovering A, k, j uses the marked native rational unit. Independent untransported chart scalings are not comparable. This is a *counterfactual order comparison* on the affine marked arrows, not evidence that the observer literally traverses the reversed chronology. Relative offset r is recorded, never inferred from discarded ordering. If a zero force is separately certified, a weaker exact loop decoder integrates the differences and subtracts the minimum, then applies AR-02; without the plateau certificate this normalization may shift the whole force word falsely. A run of only two negative differences may end at zero and is not a self-certifying three-pulse run. Other apertures are not claimed.

**Reduction debt.** GI-03 uses modular δ on a joint protected old/fresh conductor Q. With clearing denominator D these measure D(f_(r+1)-f_r) modulo Q after multiplying by b²/(b-1), for Q coprime to b(b-1). If a *prior certified* height bound |DΔf|<=H is available and Q>2H, signed reconstruction is unique; otherwise this interval argument is not justified. Even the twice-actual-height comparison fails in all seven native windows in the probe. No inference that the rational-height lifting argument runs directly on GI's finite quotient. The following different finite-domain sieve does not lift arbitrary rational impulses. The full exact rational comparison is an explicit additional mark/instrument; it can be constructed algebraically from complete exact kicks, whose operational acquisition remains to be justified in a partial observer. Finite CRT bits have not become an unbounded exact rational sensor. GI-03's two-hit fresh-CRT result is independently recertified in every tested window.

## AR-03B — Native finite-deck label rigidity without rational holonomy access

**DISCLOSED finite exhaustive inverse, conditional on certified GI-03/DLG-05 birth domain and carried unit-cut flags.** Here the decoder receives only Q=qP, D (clearing chart), the labeled fresh primes, the finite oriented loop residues and the recorded binary cut advance word e_r. The actual input does not contain the pole lane, individual birth positions, absolute clock, level, start cut, raw state or rational forces. GI-03 reconstructs a_r=D f_r mod Q and hence the two-hit relative positions r<s for each p; the primitive residues v_r=[p f_r]_p are a_r(D/p)^(-1) mod p. D has valuation one at these p. The assumptions are precisely the fresh single-pole law from DLG's first_birth_packets and the chronological advance marks AP records; a bare unlabelled Wilson trace is insufficient.

Put u_r=Σ_(i<r)e_i, so J_r=J+u_r if the initial cut is J. The single-pole certificate means among all four literal lanes n=1,...,J+u_t+1 there is exactly one denominator divisible by p; its valuation is one. If J+u_t+1>=p, each lane has at least one hit because 8 is invertible mod p. Contradiction. Thus

    0 <= J < min(p in S)-1-u_t.

This **intrinsic finite bound** comes from the certified prime birth itself, not a supplied hidden clock limit. Enumerate J in that range. For each p solve n-1 ≡ -lane/8 mod p for the first positive n in each of the four lanes. Since the cut bound is below p, these give all possible hits; require exactly one, n=J+u_r+2, denominator d_p=8(n-1)+lane not divisible by p². Require both recorded positions are cut advances, u_s=u_r+1. The new pole's signed coefficient c in (4,-2,-1,-1) occurs with opposite sign at the earlier/later kick. Thus, with A=m b^j,

    v_r = - A b^(r-J-u_r) c/(d_p/p) (mod p),
    v_s = + A b^(s-J-u_s) c/(d_p/p) (mod p).

Every factor except A is known once a candidate J is given; solve the first equation for A mod p, check the second and nonzero amplitude. CRT returns A mod P. This is only a residue, not unbounded rational force reconstruction.

Now literal maximal eligibility pins A to a closed-open interval

    (b-1)b^J/g(J+1) <= A < (b-1)b^(J+1)/g(J+2).

Write s_*=j+k>=1, A=b^(s_*)-b^j, 0<=j<s_*. Then (1-1/b)b^(s_*)<=A<b^(s_*). Only finitely many s_* pass these interval inequalities. For each such exponent and j in [0,s_*), test the interval and CRT residue, calculate k=s_*-j, and replay the cut flags and GI projected force word. Check declared D clears the canonical model reference and forces. The output is all compatible native model labels under these hypotheses. Necessity follows from the marked pole equations and eligibility; sufficiency follows by constructing the candidate native source and checking its full projected observations. An empty list is a contradiction, not authorization to select a nearby source. Physically admissible live states with a different origin may produce exactly the same marks; AR-07 still applies.

A useful injectivity certificate: if the cut sieve has one J, the eligibility filter one s_*, and ord_P(b)>=s_*, there is at most one j in its range satisfying b^j≡b^(s_*)-A (mod P). Indeed two such j would differ by a nonzero multiple of ord_P(b) but have absolute difference less than s_*. For all seven tested windows the cut and exponent sieves are singletons and this order bound holds (orders from lcm of exact prime orders). This establishes label uniqueness in those windows before any comparison of raw rational source states; the final projected replay validates the survivor. The actual code enumerates the small admissible j range rather than assuming a fast discrete logarithm. No universal singleton claim: short or insufficiently separating fresh-prime sets may leave multiple cut/exponent/clock candidates, and without the carried cut flags or certified single-pole domain the proof of this bound does not authorize the same decoder.

This is the direct finite-deck answer to the previous section's height problem: the native arithmetic source law greatly restricts the candidate labels even where Q is nowhere near the full rational numerator height. Once a label is recovered, AR-04 constructs its canonical predicted reference. It is not rational signal recovery on an unrestricted domain or a measurement of the live origin. The exact rational comparison route AR-03 is an independent algebraic check of the finite-deck label reconstruction, on shared source provenance rather than independent experimental witnesses.

## AR-04 — The canonical gyroscopic frame and its reciprocal boundary

**DISCLOSED, native source reference conditional on exact labels.** The synchronized source boundary obeys

    C_(J+1)-C_J=-b^(-J-1)E_J.

This follows by cancelling all prefix terms and the two boundary taps. Thus R_r=A b^r C_(J_r) is predicted directly from the pole prefix and cut, without access to the observed Ω, W, Gamma, or floor of the live state. Equivalently compute one R_0=A C_(J_0), then transport by the replayed literal f. These two independent decompositions of the finite formula agree exactly. A source reference does not require knowing ordinary digits of π or taking an infinite analytic limit. It uses J_0 pole summands and the marked source boundary, not a free abstract zero.

Choose the oriented scale h_r=A b^r (nonzero) and coordinate map

    ξ_r=(x_r-R_r)/h_r,  x_r=R_r+h_r ξ_r.

For any live candidate obeying the same f, SUCC transports R and h by the same affine map and its derivative, so ξ_(r+1)=ξ_r. FUCC uses the exact inverse over rationals, with the same mark. For a time-dependent affine chart x'_r=s_r x_r+t_r, s_r nonzero, carry the whole frame R'_r=s_r R_r+t_r, h'_r=s_r h_r; ξ' equals ξ exactly. The transformed arrow is the conjugated source arrow between charts. Arbitrary chart rotation or resetting only one reference is not a lawful common gauge change. This is the precise finite meaning of a gyroscope: it holds both an origin reference and a transported oriented unit. It is not an ER bridge, physical spin, or a preferred spacetime connection.

If a candidate instead follows f'_r, its frame defect is

    ξ_(r+1)-ξ_r=-(f'_r-f_r)/h_(r+1).

All signed differences telescope. This supplies a direct exact audit of force/seed errors without replacing them by a scalar coherence score. It also explains GI-06's common-mode cancellation: the cancellation is desirable for a stable error-coordinate **provided the origin is anchored**; it cannot create new origin information.

DLG-02/GC-01 connection. With R_- the nilpotent past shift on a length-(t+1) raw error vector X=x-R and T_s=(I-bR_-)^(-s), a same-force defect has X_r=b^r X_0 and innovation T_-1 X=(X_0,0,...,0). Therefore

    (T_s X)_r = X_0 b^r (s+1)_r/r!,

by applying T_(s+1) to that boundary innovation. The complete reciprocal report similarly carries the terminal error X_t and returns it by b^(-r) transport; do not reset it. At analytic order -1 the defect is a single historical boundary impulse, not absent. Any analytic-order force-only observable discards exactly that mode. Changing analytic order cannot authenticate a missing origin. All raw windings remain supplied separately; these signed linear operations are on rational lifts, not fractional phases.

## AR-05 — Cross-observer cut seams and the common-mode null space

**DISCLOSED.** Take any list of native AP observers (k,j) with possibly different cut J. Normalize x/(m_k b^j). The reference C_J is independent of k,j. At two cuts J,J' the deterministic seam is

    C_(J')-C_J=-Σ_(i=J)^(J'-1) b^(-i-1)E_i   (J' >= J),

and the negative of the reverse sum otherwise. It composes by cancellation. Thus a paired test of two live normalized states after subtracting their source seam reads ξ_v-ξ_u, where ξ is AR-04. This is a flat source-cut connection; GI's nonzero counterfactual chronology comparison holonomy is on a *different* graph and is not forced flat. Same-source cut coincidences give independent consistency checks of formulas, not independent physical source observations. Three actual observer levels were paired at 135 shared cuts in the certificate.

Consider a finite undirected comparison graph (keep each edge's signed orientation) on such observers/marks. Edge values ξ_v-ξ_u are realizable iff every oriented cycle sum is zero. Proof: choose a root, define all vertices by path integration; independence of path exactly says cycle sums vanish; conversely true differences telescope. On each connected component all solutions differ by one free common additive constant. A single pinned vertex value per connected component is necessary and sufficient to fix all ξ, and further pins must agree. This characterizes the common-mode null space exactly. A joint shifted family x_v'=R_v+h_v c passes all exact edge comparisons with arbitrary c; one independent pin or a restrictive source state admissibility law is indispensable.

With positive declared edge conductances and Laplacian L_C, discrepancy energy E=Σ_e c_e|ξ_v-ξ_u|²=ξ*L_C ξ. On a connected component, for vertices a,v,

    |ξ_v-ξ_a|² <= R_C(a,v) E

by Cauchy-Schwarz on mean-zero space using L_C^(1/2) and its pseudoinverse. The GI resistance formula applies if this particular graph is its marked comparison graph (not automatically). This shows the exact difference between an internal consistency geometry and an anchored estimate; the zero mode is not controlled by positive energy. An arbitrary nonzero common mode has E=0.

## AR-06 — Sharp joint aperture for authentic live-state reconstruction

**DISCLOSED, finite grid and actual marked measurements.** Fix the synchronized reference and the full rational force word (length t). Let A_r=Σ_(i<r) b^(r-1-i)f_i, A_0=0. Use a declared common positive integer D clearing the reference and forces, and assume the live seed x_0 is in the D-grid, z=D x_0 integer. This assumption is a **source/admissibility restriction**, not deduced from equality of the forces. It can be justified by a restricted native candidate model or an actual denominator-support audit. D computed from the predicted reference and forces is available without reading the candidate. For any candidate in this grid, x_r=b^r z/D-A_r.

Suppose the live measurement supplies some pairs (r,W_r) observing floor x_r and triples (r,m_r,a_r) observing D x_r mod m_r. All obtained in declared same-carrier contexts, not copied from reference. Then the entire seed fibre is exactly

    L <= z < U,  z ≡ c (mod M),

or empty, with integer endpoints
    L=max_r ceil(D(W_r+A_r)/b^r),
    U=min_r ceil(D(W_r+1+A_r)/b^r).
If there are no floors, take the whole unbounded integer lattice before modular restrictions. Each modular reading yields

    b^r z ≡ a_r+D A_r (mod m_r).

Set g_r=gcd(b^r,m_r). If RHS is not divisible by g_r reject; otherwise invert b^r/g_r mod m_r/g_r. Combine all residues by generalized CRT: compatible iff paired residues agree modulo the gcd of their moduli (or via sequential merge), and M=lcm_r(m_r/g_r). The full solution z=c+M n follows. The first integer in [L,U) in that class is z_min=c+M ceil((L-c)/M); count max(0,ceil((U-z_min)/M)). These are all compatible states, not merely an upper estimate. Proof follows by equivalence of every measured inequality and congruence with its seed condition; CRT merges precisely those conditions; forward replay gives back every report. QED.

For any late fixed floor at r, the real interval for z has width D/b^r. Universal uniqueness when M b^r>=D is sufficient, sharp as a uniform condition over arbitrary half-open intervals of that width; in a specific interval uniqueness may occur earlier (count it). Multiple floors intersect and can help. No floor bounds means an entire infinite congruence class. A late modulus b^e contributes only b^max(e-r,0) to M; the missing bits cannot be recovered by the adjoint of a fixed-width noninvertible dyadic map. A late odd conductor Q contributes its full Q. For Q odd, both together contribute Q b^max(e-r,0). An explicit sufficient late measurement schedule is e=r+max(0,ceil(log_b(D/(Q b^r)))) with one floor and a live Q residue; if the dyadic part is unnecessary it can be omitted. Our probe uses exact integer inequalities, not logarithms. One may choose all earlier marks instead: the exact lcm formula is time-independent after transport.

This is a constructive SUCC/FUCC/CUCC test: SUCC supplies a live marked floor/residue, FUCC pulls the predicates back to the seed, CUCC is their intersection with the native source domain, and the gyroscope supplies the candidate reference. It neither presumes all tests accessible nor permits setting the live measurement to the predicted value. A unique fibre may be wrong relative to the reference; check equality with D R_0. If not unique, retain all candidates (congruence class plus bounds), not the most plausible one. Gauge-coordinate shifts must transport both reference and measured predicates; a floor is not itself invariant under arbitrary shifts.

Equivalently a paired character (with legal D-grid) exp(2π i D(x_r-R_r)/m_r) is invariant under the simultaneous additive shift of candidate and reference, with both chart/domain marks carried. Its exact label reduces to the same residue constraint. This realizes a finite set of relational character tests of GI-06, not free access to a physical observable algebra. Orientation of the character matters; its magnitude is always one and cannot test the seed.

## AR-07 — The hard barrier: finite marks do not authenticate an unrestricted rational origin

**DISCLOSED negative.** DLG-08 constructs exact-force lock x'_r=R_r+b^r δ with all selected floors zero, same current primaries and any prescribed finite dyadic marks. AR-03 predicts the same native labels and canonical reference on the lock; the gyroscopic defect ξ=δ/A is nonzero and constant. The lock's extra denominator is outside the native D-grid, and an actual floor reading distinguishes it wherever the true floor is nonzero. The probe verifies four finite locks (69 differing floors) without changing their force polynomial. The reference decoder alone cannot tell which live state supplied those force marks. A denominator audit is a separate admission test, not inferred from the holonomy equality.

Stronger **near-clone control**: even live finite floors and finite modular readings cannot identify arbitrary rational raw origins. Fix a finite native reference window R_r and clearing D. For any finite family of rational modular readings (on D*x_r, with denominators required coprime to readout moduli), let M be a multiple of all moduli and native denominator primes (and b). Choose N coprime to M arbitrarily large, δ=M/N>0. Then b^rδ has no old primary or modular effect, and for N large enough b^tδ< min_r(1-frac R_r), all floors are unchanged. The shared force word stays identical; the defect is nonzero. If N>1 and chosen coprime to D,M, the perturbation leaves the grid. No observed winding interval or old prime mark can substitute for the grid assumption. This control is not an alternative authenticated literal zero-origin history. With exact raw interval observations having nonzero upper room the same density argument applies; exact point observations or a boundary that fixes the point are different. Finite claims do not make all unknown-unknown support bounded.

## AR-08 — Constructible finite instrument, explicit information price and asymptotic boundary

**DISCLOSED finite certificate / CONJECTURED preferred physical anchor.** Protocol:
1. Obtain the finite GI reduced comparison word, labeled certified single-pole conductor, D and cut flags (AR-03B); alternatively use exact rational loops with certified pulse run, or exact full force/paired signed-lane marks with appropriate domain. Preserve CRT residuals and all sign/clock/cut information.
2. AR-01–03B recover label, source replay and reference. Validate against literal eligibility and **all** input marks; reject inconsistency. Report no synchronization if required mark unavailable.
3. AR-04 transport reference and scale; AR-05 compare another actual marked observer at a shared cut or across exact seams, preserving common-mode error.
4. AR-06 test on *live* same-mark floor/residue or admitted source support, return complete seed fibre. Reject lock if tested floor differs or denominator audit excludes it. Preserve reference and alternative fibre even if inconvenient.
5. Track exact raw/joint/reciprocal reports and their access independently. AR-07 defeats every assertion of finite unconditional origin recovery using only those finite projection tests.

Exact meromorphic/Gamma-order coefficients, source poles, fresh prime-resolved holonomy and residues, common-cut pairings and grid sieve are constructed without using π digits as decoder answers. Computational work includes rational comparison access, inverse searches (logarithmic comparisons after exponential bracketing in cutoff, not polynomial bit-cost claims), a finite J-term pole prefix, arithmetic of its large denominators, and actual paired readout bits. The late-floor-plus-dyadic schedules in the certificate are deliberately sufficient rather than optimally cheap; adding a live Q mark reduces dyadic width while charging the Q mark itself. No hidden denominator acquisition or free independent reference is assumed.

**The remaining mountain.** This supplies a source-derived finite reference and a sharp conditional live acquisition rule; it does not supply a universal low-cost physical readout, cofinal compatible aperture with controlled bit cost, an independent relational state preparation, a calibrated time/metric, or signed cancellation against selected chronological BBP floors. Uniformly over unrestricted origins the live anchor is impossible under the finite tested observation family; on the lawful source grid it is exactly characterized. If the source constraint is assumed from the outset, replay is a proof about the presented deterministic arithmetic model and cannot independently validate how the observer contacts it. For physical vacuum geometry the missing instrument is an operational realization of the paired tests, source selection and calibration. For π normality the remaining problem is the asymptotic selected correlation estimate (cf. GC-06 and CP-15), not merely removal of a particular finite wrong seed. No GR/QFT/ER=EPR, RH, Collatz or normality breakthrough claimed.

### Reproducibility

The standalone decoder does not import candidate raw data; the encoder uses AP Native for test generation. Running probe.py builds exact rational comparisons by actual composition, then the decoder receives only their ordered deltas; replay is compared to AP's raw recurrence, its four original lane marks, cut labels and source denominator grid. The finite-deck label decoder independently accepts GI's old/fresh conductor, clearing chart, cut flags and reduced comparison word only; it reconstructs labels without the rational comparison, and validates projected replay. Both routes then predict the same reference. GI's reduced loops are separately checked against the exact kicks. The native tests include two added windows, finite lock and near-clone controls, cross-observer cut triplets, and independent small exact fibre enumeration in tests. See CLAIMS.md, RESULTS.json, receipt.json.gz, VALIDATION.md.
