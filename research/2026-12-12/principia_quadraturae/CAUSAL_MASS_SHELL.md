# PRINCIPIA MASSAE CAUSALIS — coupled Gram mass, marked affine Lorentz transport and the native kernel dispersion

**Additive research packet, 2026-12-13.** Author cues: recover the energy–momentum relation (SUCC rest square, FUCC momentum square, CUCC total causal square), and consider whether physical relativity is a realization of a more general formal structure. The strong faithful reading is a source-attested realization of a Lorentzian quadratic structure, not a claim that the historical discovery of Lorentz geometry has been superseded or that every causal system is relativistic. The common carrier and actual histories are unchanged. Active draft PR #915, base for this packet 0ca3aaa8dd3ea49f9d7f70b35fa763928bfa5f41. Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md and docs/METHOD.md read at the predecessor.

## Source passport and physics boundary

Recovered original [AR-EM-01–07, October 30 arithmetic energy–momentum](https://github.com/femboy2112/SUCC/blob/3d9c16063e7a0ec69f9713065f5007375ea3a917/research/2026-10-30/arithmetic_energy_momentum/OPERATION_ARITHMETIC_ENERGY_MOMENTUM.md), PR #394, blob ec074a8644e9eb53fefec4239dbfddaf0db69bce. It already gives the golden norm v²-uv-u², its exact golden boost, a positive-source BBP rest parameter M(a)=-a d(log R(a))/da, shared-source covariance mass shell, and the fixed-total-clock versus Lorentz-boost obstruction. It explicitly does not identify the original zero-seeded BBP phase process with the Lorentz action. Read [MA-01–03](https://github.com/femboy2112/SUCC/blob/ac549ef3ee83104654c86c4ace22a9eafffa547d/research/2026-12-11/principia_massae/MASS.md) (#876): true rest mass, coordinate inertia, oscillator dressed inertia and calibrated inverse-resolvent load are different. Read [RV-09](https://github.com/femboy2112/SUCC/blob/5f02a4eb69fbef51e788fdaea178c21b1dc80593/research/2026-12-09/principia_relativitatis/OILY_BOOST.md) (#778): transport of a source exponent under a light-cone boost, paid finite-source density defect. Other PRs #865, #870, #828, #829, #919 inspected via metadata and file inventories, not their complete proofs; do not attribute new results to them. Direct load-bearing recent donors at the packet base: QD-01–03 arithmetic Gram square and signed forcing, QD-22–28 actual cones and two-clock cocycle, CD-01–03 cross-grade affine ray compiler, CL-01/03 logarithmic boosts, R4-01–04 radix-four resolvent, aperture pressure and counterpackets, NZ-01/02 reversible rail conversion. All are read-only. No imported-source, canonical ledger or core code modification.

Classical comparison: in physical SR, E²=m²c⁴+c²|p|²; the invariant is E²-c²|p|², not E² alone. This relation also holds in a local orthonormal frame in GR, without implying globally conserved energy on an arbitrary curved spacetime. The determinant representation of the Lorentz group by SL(2,C) acting by congruence on Hermitian matrices and its real 2+1 subcase are standard mathematics (e.g. R. E. Borcherds, Berkeley Math 261, lecture 18, https://math.berkeley.edu/~reb/courses/261/18.pdf, discussion of SL2(C) action on Hermitian matrices; for related classical Lie algebra isomorphisms see https://academic.oup.com/imrn/article/2020/9/2698/4998816 section 2.6). No priority claim for these structures, Gram determinants, matrix transport or elementary spectral calculus. We derive particular arithmetic realizations from the retained source. Set all new arithmetic quantities dimensionless; c=1 is a convention, not a measured causal speed. No gravitational stress tensor, spacetime metric, physical dispersion law, physical heat, Einstein field equation, universal Collatz, BBP normality, RH or independent Tao theorem follows.

## CM-01 — the general coupled causal square (CLASSICAL algebra, PROVED LOCAL realization)

Let S,F be two kets in the same complex Hilbert space with a declared identification of their carrier coordinates. Form K=[|S>,|F>] and the Hermitian positive semidefinite Gram Q=K^dag K. Write a=||S||²,d=||F||²,b=<S|F>. Define E=(a+d)/2, P1=(a-d)/2, P2=Re b, P3=Im b. The sign convention for the third coordinate is declared here. Then
    M²=det Q=ad-|b|² >=0,
    E²=M²+P1²+P2²+P3².
The first inequality is Cauchy–Schwarz; direct expansion proves the identity. E>=0 and E>=|P|. The mass is the Gram area: positive iff the two states are linearly independent, zero iff dependent (including the zero vector cases). This is not an entropy or physical rest mass theorem.

A simultaneous unitary on the common carrier leaves all of Q unchanged. Changing the pair description by K -> K G^dag with det G=1 gives Q -> G Q G^dag and preserves M², rank and positivity, while generally changing E and P. More generally det Q is multiplied by |det G|². This is exactly the classical Hermitian representation, not a new Lorentz group. In the real symmetric subspace P3=0, the real SL2 subgroup preserves the 2+1 cone.

The invariant is a property of the coupled pair, not automatically of SUCC alone. In particular if F is proportional to S, the two can have nonzero norms and nonzero total E while M=0. If Q=M I with M>0, both rails are orthogonal and equally weighted and the momentum vanishes. At that reference a diagonal G=diag(exp(eta/2),exp(-eta/2)) gives E=M cosh eta, P1=M sinh eta. Renormalizing Q to the original trace would instead change the mass, exactly the distinction in AR-EM-06. Erasing the off-diagonal b from a correlated Q would increase the inferred determinant by |b|²; it is not an innocent phase rotation. An independently reset or unaligned reciprocal report cannot be asserted to represent the same Gram.

Interpretation: the positive CUCC Gram, the Minkowski invariant extracted from it, and the SUCC/FUCC source roles are three different typed objects. The author's proposed direct rest-plus-momentum identification is realized more literally for the specified R4 kernel in CM-05. The general Gram identity alone is no argument that all actual arithmetic dynamics are Lorentz covariant.

## CM-02 — native affine word transport is a determinant-one causal connection (PROVED LOCAL)

Use the authentic shortened map T. A legal marked word w of length m, weight s, literal carry B gives on its actual residue cylinder
    T^m(n)=(G n+B)/X, X=2^m, G=3^s.
Write F_w(x)=a_w x+b_w with a_w=G/X>0, b_w=B/X. The affine polynomial extends outside its cylinder as an algebraic chart only; not every such evaluation is a legal Collatz history. Homogeneous coordinates v(x)=(x,1)^T give a native projective lift
    L_w=1/sqrt(GX) [[G,B],[0,X]]
       = [[sqrt(a_w), b_w/sqrt(a_w)],[0,1/sqrt(a_w)]],
    det L_w=1,
    L_w v(n)=v(T^m(n))/sqrt(a_w)
on the actual cylinder. This normalization is fixed by the affine slope, not fitted to a desired energy. For any positive-slope affine F the lift L_F defined by that formula is the unique positive-diagonal triangular determinant-one representative of its projective map. Direct multiplication proves L_(V composed U)=L_V L_U. Hence all legal chronological concatenations respect it, and formal inverse maps have the inverse lift. Inverse certificates still need their literal guards.

For nonnegative weights w_i on actual distinct cylinder sources n_i, let Q=sum_i w_i v(n_i)v(n_i)^T. It is a two-coordinate Gram. The transported form is
    Q'=L_w Q L_w^T=(1/a_w) sum_i w_i v(T^m(n_i))v(T^m(n_i))^T,
    det Q'=det Q.
Thus a true arithmetic forward word with known branch marks induces a Lorentzian congruence on a declared frame of source moments. For example take the actual pair n and n+X; Q with weights1,1 has det=X². Their endpoints y and y+G give the raw endpoint Gram determinant G²; the required common scalar 1/a_w=X/G restores det=X². This is an explicit measure/calibration obligation, not automatic equality of raw counting or probability moments.

For general real observations x_i with total weight W>0, weighted mean mu and variance sigma², Q=W[[mu²+sigma²,mu],[mu,1]], so M²=W² sigma²=sum_(i<j)w_i w_j (x_i-x_j)². The invariant quantifies paired source spread including the normalization weight. When sigma>0 the positive-affine change x -> (x-mu)/sigma, with the corresponding determinant-one lift and weights scaled by sigma, makes Q'=W sigma I; this is the unique positive-slope affine chart making Q isotropic. To see uniqueness set the new offdiagonal to zero, forcing b=-a mu; equality of the two diagonal entries forces a=1/sigma. Thus E>=M is sharp and this declared chart attains rest. The chart need not be a lawful Collatz word or a permitted physical operation. One deterministic source (or repeated copies of it) gives rank one, not a physical massless particle.

Write L_F=U(b)D(a), U(b)=[[1,b],[0,1]], D(a)=diag(sqrt(a),1/sqrt(a)). In the real (E,P1,P2) coordinates of CM-01, D(a) is a boost of rapidity log a in the E,P1 plane, leaving P2 unchanged. U(b) is a determinant-preserving null shear:
    E'=E+b P2+(b²/2)(E-P1),
    P1'=P1+b P2+(b²/2)(E-P1),
    P2'=P2+b(E-P1).
This follows by congruence on Q. It is essential to retain the carry shear, not just the clock multiplier. A common rescaling of physical units has not been supplied; these are dimensionless chart transformations. Different source scales and choices of moment weights yield different numerical masses.

## CM-03 — cross-grade CUCC rapidity and exact common-future holonomy (PROVED LOCAL)

Let two actual histories u,v take n,z respectively to the same actual y. Define their chart transport
    H_(z<-n)=L_v^-1 L_u,
    F_v^-1 F_u(x)=alpha x+tau,
    alpha=a_u/a_v=3^(s_u-s_v) 2^(-(m_u-m_v)),
    tau=(b_u-b_v)/a_v.
The projective map takes n to z. For a fixed compatible pair of affine source rays, it takes every paired source in that family to its certified companion. The rapidity of its diagonal factor is the actual grade character
    eta=log alpha=(s_u-s_v)log3-(m_u-m_v)log2.
Equal clock and count make alpha=1; then tau=(B_u-B_v)/G, precisely the QD-23 ordered carry displacement with its orientation. Thus balanced descent is a pure shear, cross-grade descent a shear combined with a boost. Both are authenticated by the source-specific affine history; neither can be inferred from the scalar determinant alone.

Example CD-02: T^8(63)=T^10(27)=182. Counts6 and8 give alpha=4/9 and tau=-1. The exact family n=63+6912j -> z=27+3072j is represented by x -> 4x/9-1, for all j>=0 in that declared family. The original source grows along the first history, but the cospan supplies a smaller source. The boost is not the criterion for a descent without the affine intercept and legality constraints.

Append the same realized forward suffix w to both meeting histories. The new lift is (L_w L_v)^-1 (L_w L_u)=H. If composing two cospans sharing an intermediate source, align the two intermediate clocks by appending the actual intervening history to the earlier meeting. Cancellation of the common intermediate lift proves that the composed affine lift is the product of the individual H's. This is ordinary causal path composition, not independent selection of inverse branches.

Holonomy classification at a fixed positive source n:
- If its common-future orbit is nonperiodic, any two cospans between the same sources give the same transport. Indeed extend to the same source-side clock. The target-side clocks must agree, otherwise a repeated state implies eventual periodicity. Once the clocks agree the actual words agree, and suffix cancellation proves equality. Thus transport around any glued loop is identity.
- If the component is eventually periodic with least shortened period p and k odd events per cycle, put a_c=3^k/2^p. Every loop at n fixes n and has slope a_c^j, j an integer. Align the source clocks of two certificates; their target clocks differ by an integer multiple of p when unequal. The extra cycle turns have the multiplier a_c per turn, and so the possible slope ratios are exactly its integer powers. Conversely an actual path from n to its cycle followed by an extra full turn on one side of a cospan realizes slope a_c or its inverse; composition realizes every integer power. Because an affine map fixing n is determined by its slope, the exact group is
    x -> n+a_c^j (x-n), j in Z.
It is infinite cyclic since 2^p cannot equal 3^k for p>0. This is the affine realization of QD-26's cycle quotient, with no need to adjoin new integer sources. In the trivial cycle at n=1 the word10 gives x -> (3x+1)/4, a nonidentity loop fixing 1. Its determinant-one lift has squared trace 49/12, an exact frame-invariant holonomy diagnostic. It is not a physical closed timelike curve or proof of a nontrivial positive Collatz cycle.

Under changes of the local homogeneous frames S_x in SL2(R), an edge lift changes to S_y L_(y<-x) S_x^-1; loop products are conjugated. This is the usual gauge covariance of a specified discrete connection. General relativity would additionally require a physical metric, calibrated observer/proper-time relation, a compatible spacetime connection and stress dynamics; neither a loop product nor its determinant constitutes an Einstein curvature source. No physical connection or spacetime identification asserted.

## CM-04 — ordering/normalization controls (PROVED LOCAL)

The two formal affine branch charts E(x)=x/2, O(x)=(3x+1)/2 have E O(x)=(3x+1)/4 and O E(x)=(3x+2)/4. Same clock counts, same slope, different carries. Their relative commutator E O (O E)^-1 is x -> x-1/4. The two chronological words have distinct legal parity cylinders, so this algebraic commutator does NOT imply two different legal forward paths from one source. It proves that the clock grade alone omits chronological forcing; retaining the mark is essential. The Gram determinant is constant under the resulting shear, while the observed momentum/energy generally change. Thus even a fully covariant quadratic norm is not sufficient for recovering word legality.

Likewise a raw endpoint probability moment law has det scaled by alpha² when paired sources are sent through a common affine chart. Normalizing to a fixed total mass of labels discards the frame factor; it does not preserve the mass shell unless the slope has modulus one (or the determinant was zero). The simultaneous requirements of preserving arbitrary nonzero mass, arbitrary fixed trace, and nonzero boost from rest are inconsistent. These are exact countercontrols, not evidence that information itself was destroyed.

## CM-05 — the native radix-four operator dispersion (PROVED LOCAL)

Use exactly the finite R4-01 Hilbert space H_m=C^(3^m) with normalized counting inner product. U=U_R, R(t)=4t+1, is unitary; A=3U(4I-U)^-1 is the actual reference reciprocal resolvent. Define
    D=(2/3)(U-I),
    P_abs=(D^dag D)^(1/2),
    H=(I+D^dag D)^(1/2).
These definitions are based on the exact coefficients of A, not a chosen lattice dispersion. Expanding A^-1=(4U^-1-I)/3 gives
    (A^-1)^dag A^-1=I+D^dag D,
    H²-P_abs²=I.
The relation holds on the entire finite Hilbert space. A is normal and invertible, so its polar decomposition has a unitary phase and positive factor H^-1; A^dag A=H^-2. For the literal relaxed state g=A f,
    <f|f>=<g|g>+<Dg|Dg>
          =<g|H²|g>.
This is a precise kernel-specific realization of the author's proposed SUCC(rest) plus FUCC(reciprocal momentum) equals CUCC(total squared cost), with dimensionless unit rest operator and declared assignment. It is distinct from the general coupled Gram mass of CM-01 and the BBP running rest parameter in AR-EM-02.

In the oriented R-cycle Fourier basis choose principal theta_h in (-pi,pi) (N=3^m odd), define signed P on that basis by p_h=(4/3)sin(theta_h/2), and H by e_h=sqrt(1+p_h²). Then P is self-adjoint, P²=D^dag D, and H²-P²=I. Orientation reversal reverses P, not its square. Choosing this branch/orientation is explicit; no continuous translation-invariant physical Noether momentum has been derived.

A first-order self-adjoint linearization on H_m direct sum H_m is
    K=[[I,D^dag],[D,-I]],
    K²=diag(I+D^dag D,I+D D^dag).
Since D is normal, both diagonal blocks equal H². This is a finite Dirac-type factorization, not a relativistic quantum field or a new measured hbar. The gap of H is at least1; its eigenvalues are bounded by5/3, and do not constitute a continuous unbounded momentum continuum.

## CM-06 — the species split is an exact momentum-selective filter (PROVED LOCAL)

With the R4 embedding B and transfer L=B A, normalized counting inner products give B^dag B=(5/3)I (the adjoint is (B^dag v)(t)=[v(3t+1)+2v(2(3t+1))]/3). Hence
    L^dag L=(5/3) H^-2
and the complete squared singular values are
    sigma_h²=(5/3)/(1+(16/9)sin²(theta_h/2)).
The source-side singular vectors are the R-cycle Fourier modes; target vectors are their actual B A images, not the same-basis modes on the larger space. The transfer amplifies a mode's L2 energy iff p_h²<2/3, equivalently cos theta_h>1/4. It attenuates iff the reverse strict inequality holds. At equality it preserves that energy. For arbitrary g=A f the corresponding balance is
    ||L f||²-||f||²=(2/3)||g||²-||Dg||².
Thus pressure release has an exact momentum threshold; the constant mode and sufficiently small oriented phases are amplified by the change of counting aperture. No probability mass creation is implied (R4 L preserves normalized L1 on nonnegative profiles).

On the top-detail space of R4-03 the R-cycle modes have h not divisible by3, since reduction along the R orbit is reduction of the cyclic index mod3^(m-1). For m>=1 the h=1 mode is a top detail; as m grows its sigma_h² tends to5/3, giving an explicit one-step obstruction on arbitrary fine input. The fraction of top-detail modes with amplification tends to arccos(1/4)/pi by equally spaced phase counting with every third index removed. This does not assert that the actual source-generated detail distribution populates those modes with a fixed positive fraction of its energy. R4-04 separately gives a persistent multi-step obstruction even on already species-embedded profiles.

One can formally boost the commuting pair (H,P):
    H_eta=cosh(eta) H+sinh(eta) P,
    P_eta=sinh(eta) H+cosh(eta) P.
The algebra preserves H_eta²-P_eta²=I and H_eta>0. But this is NOT a nontrivial unitary symmetry of the same finite arithmetic Hamiltonian: the symmetric signed Fourier spectrum gives Tr P=0, Tr H>0, so Tr H_eta=cosh(eta) Tr H differs from Tr H for every nonzero real eta. Unitary conjugacy preserves trace. Thus the formal mass-shell family does not establish boost covariance of the fixed arithmetic dynamics. For actual observer transformations one must transport the aperture, state preparation, unit normalization and source, and verify the intertwiner. This directly discriminates the abstract invariant from the author's stronger possible interpretation of an already generalized physical law.

## CM-07 — exact validation and research verdict

Actual executed JS causal_mass_shell_probe.mjs, connector isolate, then committed at 7f1306835a2d7acd04da69dd6d2d5ba2f340c8e8: 8191 complete native-shell source-cylinder checks across m=0..12 with literal translated companion n+2^m, 24573 Gram/reset/dispersion comparisons, 4883 balanced carry shears, 5210 actual cospans for n,z<=64 through clocks0..6 (each checked with two appended shared suffix lengths), 28591 chronological and glued composition comparisons, 1076 source-stabilizing loop controls, 256 actual two-branch replays; 48 exact rational operator pressure/mass cases on moduli1..243, 96 species-adjoint comparisons, 48 Dirac-square comparisons. Initial test harness used too short a history array for a composed clock and failed with undefined endpoint; extended to20 entries and reran the entire final function successfully. Counts refer only to the successful run. Not a claimed failure of the mathematical identities.

Actual executed second JS causal_mass_shell_independent.mjs, then committed at beba43561c0d28c80333f36b37bb94d8325f7131: independent decoder reconstructs G,B from TWO literal source endpoints (rather than the carry recurrence), uses integral homogeneous matrices with projective comparison (rather than rational normalized congruence), validates 2047 source-pair determinant/endpoint cases, 8316 cospans (n,z<=48, clocks0..8), 7030 pairs of cospans including 4182 identical aligned holonomies and 2848 nonzero periodic-clock differences, each checked against an actual first-return cycle multiplier. Also 400 complex integer SL2 transformations of two explicit C^3 kets and 800 exact Hermitian Gram square evaluations including rank-one controls. All passed. Both methods authored by same model; not independent human review. Exact BigInt arithmetic; no numerical extrapolation or floating point spectral certification. The spectral formulas and unbounded holonomy classification are proved algebraically, not from the finite checks.

**Disclosed within scope:** CM-01's classical Gram identity and declared realization; CM-02 actual affine determinant-one lifts; CM-03 source-preserving grade rapidity, gluing and holonomy classification; CM-04 controls; CM-05/06 native spectral square, exact singular spectrum and trace obstruction. **Refuted:** a universal identification of the two individual state norms with invariant rest and motion; lossless deletion of Gram cross terms; unnormalized moment transport preserving mass for every nontrivial slope; the existence of a nontrivial boost acting by unitary conjugation of the same finite positive kernel Hamiltonian. **Open:** a source-attested intertwiner linking CM-02/03's affine history boosts to CM-05's reciprocal spectral momentum on the ACTUAL conditioned native histories (rather than unrelated formal representations); an invariant normalization of the shared states across all observers; control of the marked momentum distribution under increasing apertures, and quantitative harmonic Hall/collar transport. Need show what the actual selected source populates, not merely that every formal mode has a mass shell. Next falsifier: compute the joint clock/carry and R-cycle spectral report at fixed total gap cost; test covariance after transporting BOTH the probe and the source, with changed carry, unweighted species, dependent-state and periodic-loop controls. A GR identification additionally requires genuinely source-derived metric/stress dynamics and their consistency, not just local Lorentz kinematics. Collatz and the independent Tao-scale goal remain open.

Full repository checkout, required root/provenance/observer/ordinal/Lean suites not run locally. Hosted CI checked separately. Additive draft files only; no main/core/archive/canonical-ledger edits, merges, releases, tags or manual CI dispatch.
