# PRINCIPIA DIAGRAMMATUM VIRTUALIUM
## Native arithmetic Ward identities, moving virtual poles, finite Feynman rules and the paid seven seam

**Research only · 2026-12-27.** Direct mathematical and Git continuation of [PRINCIPIA COERCIVITATIS QUARTICAE #1150](https://github.com/femboy2112/SUCC/pull/1150) at 61ad633498eef9f91140d938247fdfa2faf1c008, itself stacked on #1147. Read-only sister branches [OCCUPATIONIS SINGULARIS #1148](https://github.com/femboy2112/SUCC/pull/1148), head a046da6b503a246647bf15f46e8495451b0b5b64, and [EXCLUSIONIS UMBRARUM #1149](https://github.com/femboy2112/SUCC/pull/1149), head a8bd58cc6daeec89eb11cb98bb94e6acedfec042. No source merging, historical edit, release or priority claim. [Ledger](CLAIMS.md) · [Validation](VALIDATION.md) · [Machine receipt](receipt.json) · [Diagram](worldline.svg) · [Evaluator](../../../observational_succ/virtual_diagrams.py) · [Tests](../../../tests/test_principia_diagrammatum_virtualium.py). See SOURCE_BLOBS.txt for exact read-only source identity.

**Question (Leah).** The actual integer propagating through Collatz exchanges virtual particles with the virtual poles; can we make real Feynman diagrams, derive arithmetic Ward identities, and allow the virtual poles to emerge relative to an observer's frame?

**Verdict.** Yes as a finite directed arithmetic contraction calculus, exact at the source and at paid finite conductor reports. The exact frame-change Ward identity includes boundary phase, transported covectors and full ordered carry. The virtual pole insertions are chart-dependent (not invariant matter), and a *moving coarse pullback of a terminal origin* gives a new genuine observer-relative pole trajectory. The binary and ternary places have opposite contact behavior. Two terminal anchors give an exact affine triangulation of the actual endpoint. These laws sharpen the interface between the geometric tilt charge and raw chronology but do not force their asymptotic equivalence. There is no physical quantum field claim, quantum speedup, selected-source statistical assumption, BBP normality, RH or Collatz proof.

## DV-01 · The lawful marked path and its retarded Feynman vertex (PROVED LOCAL)

Start with AG-1/AO-1: the objects are marked occurrences with original source, actual clock, cut and full state; edges are the explicit partial deterministic arrows of the accelerated positive odd map. The generator with label a≥1 has domain v₂(3x+1)=a and transition T_a(x)=(3x+1)/2^a. Composition uses the common marked middle occurrence, not just an equal residue or coincident integer from a different source. A word is chronological (a_0,...,a_(n−1)). Its full matrix is

    K_w = [[A,C],[0,B]],   A=3^n, B=2^V, V=Σa_i,
    C_0=0, C_(i+1)=3C_i+B_i, B_i=2^V_i,
    B_i x_i = A_i x_0+C_i.

A cut followed by a cut has C_(wv)=A_v C_w+B_w C_v. The authentic KQC shortcut expansion is one 1 then a−1 zeros for every accelerated label. Each word acts through the Klein modular tower as the corresponding V-level sequence of marked rational-matrix maps, not as a global automorphism of the compact quartic. On a fixed x, only its actual word is admissible.

Choose a rational time-dependent observer frame c_i (origin at each cut) and put u_i=x_i−c_i. With g_i=3/2^a_i, b_i=1/2^a_i,

    u_(i+1) = g_i u_i+j_i^c,
    j_i^c=b_i+g_i c_i−c_(i+1).

For a constant c=−1, j_i^c=κ_i=1−2^(1−a_i). Exactly every valuation-one step propagates freely in this coordinate. Every discharge (a>1) inserts a positive kick. The center c=−1/3 instead gives j_i^c=1/3 for every finite a. The zero of the original numerator 3x+1 is −1/3; it is not the real fixed point of a regular branch, and no finite positive x hits it. The constant frame making any single branch free is its affine fixed point 1/(2^a−3), not lumped with the numerator zero.

Define the retarded propagator R(n,j)=∏_(j≤l<n)g_l (R(j,j)=1) for j≤n. Sequential gluing gives

    x_n-c_n=R(n,0)(x_0-c_0)+Σ_(i<n) R(n,i+1) j_i^c.

Every term is an explicit diagram consisting of a source line and a localized insertion propagated to the final cut. This is a directed affine Dyson-like sum, not a perturbation approximation. The full integer carry in the chosen frame is C^c=C+A c_0−B c_n. Adjacent marked frame-change maps compose and give a natural isomorphism of the underlying rational affine realizations; if restricting to an integer lattice, transport the actual domain/legality gate as well.

**Frame Ward identity (boundary form).** If the frame changes by d_i, the insertion changes by g_i d_i−d_(i+1), and

    Σ_(i<n) R(n,i+1)(g_i d_i−d_(i+1)) = R(n,0)d_0−d_n.

This telescopes term by term; adding the source and terminal frame terms gives precisely the same x_n. On every subinterval the same relation holds, so the equivalence respects gluing. Dropping either boundary changes the evaluated history. This is a discrete coboundary Ward identity from covariance, not a Ward identity of a quantum gauge field with an assumed action or measure.

**Hostile control.** Choose c_i=x_i along an actual path: every frame state and insertion is zero; original source, complete word and moving frame still contain all the information. The free diagram does not imply that the arithmetic history was trivial or that virtual charge is a physical invariant. Changing only the claimed origin without the force, domain or boundary is NOT a gauge change. This follows the older AR-04 transported-origin-and-unit construction and DG-01 source-mark firewall; their BBP carrier is not identified with this Collatz carrier.

Example actual positive path 7→11→17→13→5→1, word (1,1,2,3,4). In c=−1 the source contribution is 243/256 and the three nonzero propagated insertions are 9/256, 9/64, 7/8. Sum 2, subtract one to recover actual endpoint 1. Ordinary ordered C=347. The generated SVG is an actual marked diagram for this example with both frames, not a simulation of particles.

## DV-02 · Current Ward identity, sign cone and localized charge transport (PROVED LOCAL)

Use the QC-01 marked height h_i=A_i x_0/B_i, ordinary tilt L_i=x_i/h_i=1+C_i/(A_i x_0), and shifted tilt L_i^c=(x_i−c_i)/h_i. At the same actual cut set

    J_i=ΔL_i=1/(3h_i),
    J_i^c=Δ L_i^c = (b_i+g_i c_i−c_(i+1))/h_(i+1),
    t_i=c_i/h_i.

Then the exact current Ward identity is

    J_i^c−J_i = t_i−t_(i+1).

For a local test function f_i on executed arrows (a residue-cell indicator, charge test, or any declared rational tape), sum by parts:

    Σ_(i<N) f_i (J_i^c−J_i)
     = f_0 t_0 − f_(N−1)t_N
       + Σ_(1≤i<N)(f_i−f_(i−1))t_i.

This retains boundary charges AND the flux through boundaries of probe cells. It is the appropriate localized observer-frame Ward relation, not an equality of occupation measures. For an empty history both sides are zero. Test masks may depend on the realized occurrence; comparing different actual sources remains invalid.

For constant c,

    J_i^c = [1+(3−2^a_i)c]/(3h_i).
    J_i^(-1)=(2^a_i−2)/(3h_i),
    J_i^(-1/3)=1/(3h_(i+1)).

**Classify positive frames.** Nonnegativity at every legal valuation a requires c≥−1 from a=1, and c≤0 from unbounded a. Both are necessary even for actual positive sources: a=1 is realized and every prescribed a is realized by choosing the binary class. They are sufficient because 1+(3−2^a)c≥0 on the interval for all a. Hence c∈[−1,0] is the exact cone section (an interval in the fixed unit chart). Its extreme currents are ordinary and expansion-pole charge:

    J^c=(1+c)J^0+(-c)J^(-1).

This is a nonnegative mixture of unnormalized currents, not automatically of normalized probability measures with those same coefficients. The unique constant frame where every valuation-one vertex vanishes is −1. Changing c outside the interval makes some currents negative. Positive and null controls are necessary; a finite all-one run has identically zero J^(-1) even though J^0 is positive.

**Injective branch.** For an injective positive orbit, inherited RC-07b / OS03–04 give Σ 1/x_i<∞, L_i→L_inf finite, and h_i=x_i/L_i→∞. Thus ΣJ_i<∞ and 0≤J_i^(-1)≤1/h_(i+1); the latter is summable. Every constant positive-frame charge with nonzero total has a finite normalized limiting distribution on actual occurrences, with no atom at a virtual center such as −1 or −1/3 in a p-adic readout. Proof: for each actual state distinct from the center, its deep-cell indicator eventually vanishes; dominated convergence for the summable current. For an eventually periodic positive orbit, the finite state support likewise avoids those virtual points in sufficiently deep cells; this holds for any finite normalized positive-frame occupation measure where defined. This extends the source-relative charge-sector exclusion to the whole declared frame interval, but gives no rate for arbitrary raw-time occupation. The raw-time law may still concentrate at virtual points despite summable charge; a finite source family at growing height and OS05–08 are hostile controls. The Ward identity has a boundary flux term and the RN ratio for time is 3h_i relative to J_i, potentially unbounded. Do not replace charge by time.

On the injective branch the unnormalized totals obey

    Σ J^c − Σ J^0 = c/x_0,
    Σ J^(-1)=L_inf−1−1/x_0 ≥0.

This is an exact source-relative boundary budget, not a strict contradiction. For an actual periodic tail L_i can grow, so first-lap correction ceilings are not reused indefinitely.

**Finite raw-time bridge (inherited OS08, exponentiated).** At a completed discharge horizon with J actual odd steps, N discharge blocks, R=Σ(a_i−1), let β_N=1−2N/J, η_N=(R−2N)/J. Define g_N=log₂(x_J/x_0)/J and e_N=log₂(A_J)/J. Then

    β_N−η_N−g_N = log₂(4/3)−e_N,
    2^(J−R) (x_0/x_J) A_J = (4/3)^J.

The second equality is exact rational arithmetic; the implementation executes it. Finite β_N and η_N can be negative, and are proxies, not atom masses. Only under the specific injective/escape and reference macro-marginal hypotheses in OS08 do the asymptotic proxies become the singular occupation and impulse masses and yield β=log₂(4/3)+g+η. Nothing here establishes those marginal conditions or forbids raw singular occupation. The next bridge must control weighted boundary crossings and the height distribution on actual histories, not assume the reference law.

## DV-03 · Emergent virtual poles, binary source balls and two-anchor triangulation (PROVED LOCAL)

Here *pole* means an exact pullback of a boundary readout zero (a pole of the reciprocal of that affine coordinate). It is not a spectral propagator pole, and not the inverse-rail exponent θ(y) in VP-01; that older construction uses another coordinate and retains its inverse winding. We connect the notions via their shared requirement to keep the selected affine word and observer origin. The earlier VA-01 moving source frame and AR-04 transported origin are motivation, not a Collatz/BBP identification.

At a nonempty prefix w of length n and ticks V, pull back the observer's terminal origin c:

    p_(w,c)=(B c−C)/A,       A=3^n, B=2^V.
    x_0−p_(w,c)=(B/A)(x_n−c).

In the input shifted coordinate u_0=x_0−c_0 the virtual zero is p_(w,c)−c_0; under a general oriented input scale s it is s(p_(w,c)−c_0). The observer pole changes with the word and chosen origin, and the distance covaries by the same scale. This is literally the affine inverse of the terminal zero, not a postulated new particle.

For c=0 write p_n=−C_n/3^n. Along a single actual positive odd source,

    p_(n+1)−p_n = −2^V_n/3^(n+1),
    v₂(x_0−p_n)=V_n,
    v₃(p_n)=v₃(x_0−p_n)=−n      (n≥1),
    |x_0−p_n|∞ = x_0 L_n.

Proof: the first is the full carry recurrence; for n≥1, the output is a ternary unit and C_n≡2^V_(n−1) mod3. The output is odd, so the second valuation is exact. Thus p_n→x_0 in Z₂; its ternary norm grows as 3^n. In the real place p_n is always negative and decreases; if an injective source has the inherited bounded tilt, it converges to −x_0(L_inf−1), not to x_0. There is no common rational limit across these places. Even the root orbit has binary contact with its emergent pullback zero; contact in one place is not a termination test.

**Exact binary legality of the coarse zero.** For a formal word and any positive integer source X, X executes that complete word ending odd iff v₂(X−p_n)=V. Necessity is the affine endpoint equation. Conversely the condition makes its formal terminal value a positive odd integer. Every intermediate formal value is dyadic (from the start) and has odd denominator (from the end by reversal); it is therefore integral. Backward induction proves oddness and exact valuations. The unique source cylinder is the ball X≡(B−C)A^(-1) mod 2B. For an odd 2-adic terminal origin c, all legal X have v₂(X−p_(w,c))≥V+1; more precisely V+v₂(x_n−c) (with infinity at genuine equality). This explains the extra source digit retained at a paid finite vertex. Erasing it admits an even output.

For any two distinct fixed rational terminal origins c,d,

    p_(w,d)−p_(w,c)=(B/A)(d−c).
    v₂(separation)=V+v₂(d−c),
    v₃(separation)=−n+v₃(d−c),
    separation = (x_0/h_n)(d−c) in R.

**The observer-dual anchor pair.** Use c=−1, d=−1/3, the actual growth and discharge centers. Their pullbacks P_E,P_D satisfy

    P_E=−(C+B)/A,      P_D=−(3C+B)/(3A),
    P_D−P_E=2B/(3A),
    v₂(P_D−P_E)=V+1,  v₃(P_D−P_E)=−n−1.

Thus the two virtual poles become indistinguishable at fixed binary depth but separate without bound in ternary norm. Their *real* separation is 2x_0/(3h_n). It tends to zero on an injective orbit by RC-07b/QC-01. On an eventually periodic orbit it tends to infinity: one period has gain A/B<1 because C>0 and its actual positive endpoint equals its start; repeating decreases h geometrically, and the finitely many intermediate gains do not change that limit. This is a genuine real two-anchor coalescence/dispersion dichotomy for a full positive orbit, conditional on the inherited injective occupation theorem for that arm. It does not distinguish a nonroot periodic orbit from the root, or prove either arm absent. At any finite horizon, a large or small separation alone is not a classification.

The common origin and unit yield the exact affine ratio:

    (x_0−P_E)/(P_D−P_E)=3(x_n+1)/2,
    x_n = −1+(2/3)(x_0−P_E)/(P_D−P_E).

This is invariant under any common nondegenerate affine change of the **input** frame, as both displacement and separation multiply by the transported unit. It is a genuine relational anchor coordinate analogous to AR-04. The residue version needs unit scale and separation and cannot divide by a nonunit at inadequate precision. In the good-prime bank (5,7,11) all factors 2,3,A,B are units, so triangulation works exactly at every declared depth.

**Adelic Ward seam.** For the zero-origin displacement d_n=x_0−p_n, the restricted product identity is

    |d_n|∞ |d_n|₂ |d_n|₃ = x_n.

All remaining good-prime absolute values multiply to 1/x_n (ordinary positive integer factorization). In particular v_p(d_n)=v_p(x_n) at every p>3. Define σ_p(t)=χ_p(p^(-v_p(t)) t) on the normalized p-unit, not χ_p(0). At 5,7,11,

    ε_p = σ_p(d_n) σ_p(x_n) = χ_p(B/A),
    ε₇=ε₅ ε₁₁.

This is KQC-06 on the actual pole displacement rather than only the abstract slope; it remains meaningful when the output is divisible by a bank prime. We retain both valuations and both signs. The triple is a common-word constraint, not independence of three copies. The seven seam does not distinguish different carries of the same rank without the translation or endpoint marks.

## DV-04 · Exact finite arithmetic Feynman calculus (PROVED LOCAL)

Retain the actual source or declare a possible-source class. For an odd bank M and a **fixed public word**, unit division by 2 gives the (column deterministic) vertex tensor

    K_a(y,x)=δ_M(2^a y−3x−1)
            =δ_M(y−g x−b).

At good primes this is an affine permutation; at p=3 it need not be. This is a tensor kernel for a declared affine branch, not a legality rule over integers. Pay the binary gate separately: initial canonical residue modulo 2^(V+1) M, spend a_i binary digits at each vertex, and insist 3r_i+1≡2^a_i mod 2^(a_i+1) before division. The resulting canonical residue at depth i is mod 2^(V−V_i+1) M. The unique initial binary class is in DV-03, and every declared odd-bank initial residue sews with it by CRT. The resulting class has a positive integer witness (canonical odd representative); actual source attestation additionally demands the literal source. The implementation has a MarkedSegment envelope using the native CUCC Context and one validated literal tape; sequential sewing checks the same original source, declared context, complete tape, chronological endpoint and boundary origin. It rejects coincident states at noncontiguous times and different run contexts; it conservatively requires the same complete tape rather than automatically identifying separately supplied extensions. This is an exact finite marked path functor, not three independent valuation choices.

Let e_M(t)=exp(2πi t/M). Put external integer character probes J_i at each cut and sum over the internal state labels u_1,...,u_n and n Fourier labels k_i in Z/M, with fixed u_0=x_0−c_0. The finite directed Feynman evaluation is

    M^(-n) Σ_(u,k) e_M(
           Σ_i k_i(u_(i+1)−g_i u_i−j_i^c)
                + Σ_i J_i(u_i+c_i)).

All rational frame denominators must be units mod M. Sum k first gives the unique declared affine path in the odd bank, with phase Σ J_i x_i. The binary gate and original source remain part of the data (not extra summed paths). Sum u first gives the exact character/covector propagation

    ℓ_n=J_n,
    ℓ_i=J_i+g_i ℓ_(i+1) mod M,
    phase=ℓ_0(x_0−c_0)
           +Σ_i ℓ_(i+1) j_i^c+Σ_i J_i c_i mod M.

This is the arithmetic propagator and vertex conservation rule; the Fourier labels are constrained, not freely chosen independent virtual particles. Local momentum conservation follows by orthogonality at every summed state. Basis changes and algebraic cuts compose by finite contraction. If c changes, the difference between the displayed phases is zero by discrete covector summation by parts; the boundary Ward term is essential even with no internal J. The code checks both the direct forward kernel and the adjoint/backward expression. For <=2 arrows at each prime 5,7,11 it also literally sums all state/momentum labels and reduces the exact integer histogram in Z[z]/(1+z+...+z^(p−1)); no complex floating phase equality.

**Full affine observer covariance.** Let u'_i=s_i(x_i−c_i) with nonzero oriented rational units s_i at the bank. Then

    g'_i=s_(i+1) g_i/s_i,     j'_i=s_(i+1) j_i^c,
    J'_i=J_i/s_i,             ℓ'_i=ℓ_i/s_i.

The source, vertex and external terms of the full phase agree exactly after transport; the extra external frame phase Σ J_i c_i is unchanged. The real oriented altitude also scales by s_i in the corresponding input chart, so the dimensionless relative coordinate remains invariant. A nonunit scale may lose modular distinctions and is rejected. This is a finite algebraic Ward identity for coordinate change, not an assumed continuous physical gauge symmetry or a path-integral measure on an infinite field.

**Seven seam at the amplitude level.** M=m_5 m_7 m_11 (prime powers) and t_p=(M/m_p)^(-1) mod m_p. Evaluation of e_M(Jx) factors as product e_(m_p)(t_p J x_p); the CRT dual weight t_p is indispensable. Thus all backward covectors transport in each sector with the same g_i and initial source mark; the factorized turn sum exactly equals the whole turn. The common history enforces the relative character sign in DV-03. Independent prime-side label choices would produce the larger independent affine group previously rejected in KQC-06. Wrong dual weight or omitted external frame phase is a real detector-visible mutation.

## DV-05 · Closed diagrams, cyclic denominator, and false frame closure (PROVED LOCAL / inherited EU)

A trace at the odd bank with a nonempty word w requires the PHYSICAL final state x_n=x_0. Writing D=B−A (nonzero, odd and prime to 3), the loop constraint is D x_0=C. Let d=gcd(D,M). There are exactly d residue solutions when d|C, otherwise zero. The loop amplitude with no character probe is this integer count. At general external insertions the DV-04 phase takes the form ℓ_0 x_0+θ. If solutions exist, they are x_*+(M/d)j (j=0,...,d−1); their character sum is zero unless d|ℓ_0, in which case it equals d e_M(ℓ_0 x_*+θ). This follows by the finite geometric series, and preserves the distinction between number of loops and a destructively cancelled amplitude. Literal residue traces verify this over both prime and composite banks.

The rational affine fixed point is C/D, the carried cyclic obstruction has odd order |D|/gcd(D,C) as in EU-01. The denominator is not the pole location c in DV-03. A general integer or dyadic frame translation c changes the centered numerator to C−D c, which has the same ideal/gcd class in Z[1/2] modulo D. The odd denominator is invariant. Arbitrary rational c may erase that denominator in coordinates, but the translated physical integer lattice must be transported (u∈Z−c). E.g. word (2,3) has A=9, B=32, C=7, D=23: rational two-cycle 7/23→11/23→7/23. Center at 7/23 and the cyclic coordinate becomes zero; it is not a positive integer cycle. At conductor 23 this frame is not a modular unit and cannot be silently reduced. The finite trace at 23 is zero.

**False closure control.** If c_n≠c_0, correct closure is u_n=u_0+c_0−c_n, not u_n=u_0. Naively tracing the latter imposes physical x_n−x_0=c_n−c_0, or D x_0=C−B(c_n−c_0). On the same (2,3) word at M=23 choose c_0=0,c_n=11. Then C−32·11=−345=−15·23. The false trace sees 23 residue loops while the physical trace sees none. This is an exact frame-boundary counterexample to casual diagrammatic isotopy. Even a correctly nonzero finite trace is not a legal integer cycle; EU-07 finite ghost obstructions survive any fixed bank. Nothing in this paper proves q=1 nonroot cycle exclusion.

## DV-06 · Native Gamma/Talisman dressing and paid pole-pair readback (PROVED LOCAL)

Select an integral frame-clearing scale d (lcm of denominators c_i), not the cyclic d above. Define U_i=d(x_i−c_i), F_i=d+3d c_i−2^a_i d c_(i+1). The rectangular marked residual operator D_w has row i equal to 2^a_i U_(i+1)−3U_i. The exact physical equation becomes D_w U=F.

Use authentic AO-2 native Gamma G_s=(I−16 L_-)^(-s), integer order s, finite nilpotent shift. G_s is an integral triangular automorphism with inverse G_(−s), also at constant finite modulus. Separate state length n+1 and residual length n:

    D_s = G_(s,n) D_w G_(-s,n+1),
    D_s (G_(s,n+1) U)=G_(s,n) F.

This exact commuting square is the Gamma-dressed vertex law; one may not assume the bare recurrence coefficients commute with a variable valuation tape. Store original state, C tape, scaled frame states, frame origins and forcing as full unwrapped integer lanes. Read native Talisman paired turns of their Gamma-dressed integer values at one actually admitted epoch, sew by CRT, and invert at constant paid bank. Test the recovered frame, every local residual and every prefix carry relation modulo M. A signed residual zero modulo a finite bank does not prove integer zero without a bound or literal source replay. Scaling nonunit at the paid bank is rejected for the full frame observation. This uses the native functions (not a replacement reader); AO-4 varying precision still needs its source-dependent schedule, and raw BBP chronology is not Collatz time.

**Paid two-pole readout (new).** At cut n clear P_E,P_D by L=3A:

    N_E=−3(C+B),   N_D=−3C−B,
    N_D−N_E=2B.

Paired integer Talisman ports are appropriate after this clearing, not naive multiplication of a rational turn with a nonunit denominator. These two signed integer tapes with their ranks/source marks can be transported by the same Gamma and paid bank protocol. The bank M=5^a7^b11^c has unit separation 2B and unit 3. If recovered residues are r_E,r_D then

    x_n mod M = −1+(2/3)(L x_0−r_E)/(r_D−r_E) mod M.

This decoder receives two pole-numerator lanes, not a copied endpoint lane; the code independently checks against the actual states. It still requires the supplied pole numerators (which themselves contain the complete carry), rank information and original source. It is not a new way to predict an unknown future or to cheaply obtain its payload. With QC-02's full paid band criterion and rank, this reconstructs the complete carry and parity word: actual 165 at cut 17, V=27, endpoint 167, C=1106233681 is recovered from the 385 bank at native epoch 4. The earlier 165→31 descent is explicitly retained and precludes least-source inference. The frame/gluing work does not create independent observation about the same source; it implements exact relational transport of given reads.

## DV-07 · Remaining frontier and falsification target (OPEN)

The finite exact contraction calculus has genuine diagrams, propagators, constrained character labels, affine interaction strengths, loop denominators, current identities, explicit full carry and a lawful arithmetic aperture. The *physical* statement of virtual particle exchange, a Wick/Gaussian interacting theory of actual Collatz dynamics, a local Lagrangian with a genuine dynamical gauge symmetry, or a Lorentzian propagator is not established. Earlier DG-06's declared finite Euclidean Gaussian model has its own different scope. The present Ward identities are algebraic covariance and summation-by-parts identities. They do not require that model, and do not provide its physical conclusion.

A genuine proof of source-relative raw occupation or universal descent would need to constrain the actual high-altitude tail and the local Ward boundary flux after reweighting to raw chronology. The anchor coalescence identity is exact but says an injective escape has smaller separation; it does not rule such escape out. A false argument would call coalescence a proof of reaching the origin, call a finite residue loop a legal cycle, or identify the disappearance of insertion in a co-moving chart with absence of accumulated historical information.

Next discriminator: on a fixed positive source and increasing *paid* prime bank, keep the marked anchor separation, complex of local frame-current coboundaries, raw time and actual height separately. Seek a source-relative bound on high-altitude flux at cells where both binary anchor resolution and ternary separation grow, retaining the reset mechanism and all unwrapped carries. Test both the OS varying-source raw/charge countermodel and EU arbitrary-bank ghost family. Passing a finite bank test is not proof of cofinal source rigidity. A uniform tail bound plus an actual recurrence claim could exclude the injective arm, while periodic cycles still need the carried integral-lattice exclusion. This is the remaining pathway/probe gap.
