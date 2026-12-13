# BF-14–16 — Braided reunion: source-phase monodromy and coherent endpoint discrimination

2026-12-12 America/New_York. Author cue: "the reunion does not erase the distinction, in the same way a categorical braid does." Additive continuation of BF-11–13 on #920, pinned efd8d7305e7653d7e2c4954d72a8fe766da78137; Main XXIX observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. Read AGENTS.md, SIGNED_UNIT.md, PAIRED_HORIZONS.md, TD-02–03 in research/2026-12-12/principia_transductionis_bbp/README.md, ANGUSTIAE AN-30–32 in research/2026-12-11/principia_angustiae/POINTED_BRAID.md, and the definitions of the earlier observational_succ/fucc_braid_resonance_capsules.py. The existing pointed Alexander-quandle braid of AN-30 is not rediscovered or identified with the graded construction below. Standard bicharacter braidings and monodromy: nLab braided monoidal category, https://ncatlab.org/nlab/show/braided+monoidal+category (consulted); independent definition and hexagon discussion https://1lab.dev/Cat.Monoidal.Braided.html (consulted). Classical ingredients: graded linear categories, elementary Weyl relations, endpoint dominated convergence and two-pure-state trace distance. New local assembly: the original BBP echo as a specific graded double crossing; exact monodromy conductor and paired-endpoint Hilbert affinity. No claim of academic priority, physical braiding, anyonic statistics, quantum speedup, ER=EPR, RH, or pi-normality proof. No main, old source, archive, ledger, or sibling modifications.

## BF-14 — the chart reunion itself is not proof of nontrivial braiding (PROVED LOCAL)

Use BF-11's common coordinate u in [0,1], with t(u)=sqrt(2-2^(1-u)) and s(u)=1-sqrt(2^(1-u)-1). The two coordinate maps are strictly increasing continuous bijections. Their transport is tau=s∘t^-1, its reverse tau^-1. Therefore their composed round trip is the identity. On a product of two independently marked charts, the transported ordinary exchange is

    R(t1,s2)=(tau^-1(s2),tau(t1)), R²=I.

For a finite family of charts, conjugating adjacent coordinate swaps by their common-coordinate maps gives an action of the symmetric group: adjacent exchanges square to the identity, distant exchanges commute, and the Yang–Baxter relation follows from the usual swaps. This is only a symmetric braid representation, not a nontrivial pure-braid detector. On the paired source graph s2=tau(t1), R is the identity in the fixed chart slots. The geometric paths coalesce at their endpoints; treating that coalescence as a topological braid would require a noncolliding lift and its homotopy data. No such lift follows from the quarter-circle coordinates alone.

The user's useful distinction is instead that an endpoint or an unordered marginal does not record the complete marked transport. BF-12–13 already give a concrete asymptotic discrimination despite endpoint equality. To obtain actual nontrivial monodromy one must supply an additional, coherent transport operation. TD-02 gives one explicit source-conditioned operation.

## BF-15 — a source-conditioned graded braid whose elementary monodromy is the BBP echo (PROVED LOCAL MODEL)

Let a in R/Z be a declared circle phase and e(x)=exp(2pi i x). On the two-rotor space TD-02 defines D(a) translation in the field coordinate and K_h multiplication by e(h(y-x)), h integer. They satisfy

    D(a)K_h=e(ah) K_h D(a).

For g=(m,n) in Z² define the ordered operator W_g=K_n D(am). For k=(r,s),

    W_g W_k = e(a m s) W_(g+k).

Thus the scalar ordering cocycle is beta_a(g,k)=e(a m s). It is a bicharacter: additive in each argument before exponentiation. Take the ordinary category of Z²-graded complex vector spaces, grade-preserving linear morphisms, tensor grading by addition, usual associativity and degree-zero unit. On homogeneous vectors of degrees g,k define the particular braiding

    c_a(v_g tensor w_k)=beta_a(g,k) w_k tensor v_g.

It is natural for grade-preserving maps; its inverse is reverse swap with inverse factor. The two hexagons follow from beta(g+k,l)=beta(g,l)beta(k,l) and beta(g,k+l)=beta(g,k)beta(g,l). On a triple the two adjacent-crossing words give the same reversed tensor order and the same product beta(g,k)beta(g,l)beta(k,l), proving Yang–Baxter directly. This is an explicit standard graded-bicharacter construction using the TD ordering factor; not a theorem that the kernel geometry uniquely requires this braiding.

The double crossing, or monodromy, preserves the order of the strands and acts as

    M_a(g,k)=beta_a(g,k)beta_a(k,g) I=e(a(ms+rn)) I.

In contrast the Weyl group commutator of W_g,W_k is e(a(ms-rn)) I. These differ in general; do not identify arbitrary monodromy with an arbitrary operator commutator. For the particular elementary pair S=(1,0), F_h=(0,h), the reverse beta factor is one, and

    M_a(S,F_h)=e(ah) I=D(a)K_hD(a)^†K_h^†.

This equality uses the declared crossing convention and the TD-02 interaction. Its phase can be detected by a controlled comparison with a coherent reference; it is unobservable as the global phase of an isolated single state. At a=0 all phases vanish and the braiding is symmetric. At generic a the elementary double exchange is nonidentity. Forgetting the scalar factors in the one-dimensional homogeneous braid representation leaves the usual strand permutation; its return permutation cannot recover the discarded monodromy. This does not claim a functor sending arbitrary complex linear maps to permutations.

**Actual arithmetic clocks.** Take a=x_j={U_j} from the literal original zero-seeded four-pole recurrence, with the canonical odd reduced denominator q_j and numerator A_j coprime to q_j (q_j=1 for an integral phase). This uses the raw source, not a chosen random reference. On the finite grade group (Z/q_j Z)^2 the bicharacter is well-defined. Its symmetric monodromy pairing is nondegenerate: testing with grades (1,0),(0,1) forces both components of a transparent grade to vanish modulo q_j, since A_j is a unit. The elementary harmonic monodromy has exact order

    ord M_(x_j)(S,F_h)=q_j/gcd(q_j,h),

including order one for h=0. Thus the harmonic-one monodromy records the actual reduced rational phase conductor. The particular finite-graded braid can be nontrivial even when all classical strand labels return. Nondegeneracy concerns this pairing on finite grades, not physical quantum error correction or a claim about the Drinfeld center of all categories. It cannot replace the actual phase with its order, since many different primitive roots have the same order.

Define M_j(h)=e(h x_j). The native phase evolution is

    M_j(h)=M_(j-1)(h)^16 e(h r(j)), M_0(h)=1.

The BF-01 signed half-clock likewise has monodromy M^half_k(h)=e(h V_k), satisfying M^half_k=(M^half_(k-1))^4 e(h a_k) and M^half_(2j)=M_j. These are exact marked chronological cocycles, not an independent solution for the actual phases. The raw a=x_j can be changed by the wrong-origin comparisons of TD-07; the hexagons still hold. Hence the categorical law alone cannot select the origin or prove cancellation. The original seed is indispensable.

For a uniform coherent finite chronological clock of B elements, controlled elementary double crossings have normalized return amplitude

    <+| diag(M_j(h)) |+> = B^-1 sum_(j=B)^(2B-1) e(h x_j) = W_B(h).

Here a varies with the marked clock: it is a family of braided models and a block-controlled gate, not one fixed braiding acting between arbitrary different a sectors. No free coherent clock preparation or source access is asserted. At a fixed completed phase z_j the same formal complex bicharacter works on the integer grading, without claiming a finite conductor. The completion costs at most 2pi |h|/(8B+1)^2 in this shell amplitude, as in the proof spine. Vanishing of the selected monodromy averages for every fixed nonzero h on all integer shell starts is precisely the existing Weyl target. This is a re-expression of the original proof debt, not its solution. HB's phase-blind entropy controls remain compatible.

## BF-16 — a common endpoint with asymptotically orthogonal coherent representatives (PROVED LOCAL)

In BF-12 let P_m^u and Q_m^u have positive densities f_m(u)=κ t(u)^m/p_m and g_m(u)=κ s(u)^m/q_m relative to du on [0,1]. These are the two original marked radial kernel moment laws in their common transported basis. Define positive square-root amplitude representatives in the declared Hilbert space L²([0,1],du):

    |S_m>=sqrt(f_m), |F_m>=sqrt(g_m).

They have unit norm. They are a mathematical preparation convention (zero relative phase), not an automatic physical coherent preparation of the radial measures. For m>0 their inner product equals the Hellinger/Bhattacharyya affinity:

    A_m=<S_m|F_m>=I_m/sqrt(p_m q_m),
    I_m=∫(t s)^(m/2) P(t)dt.

Using the actual transport s=1-sqrt(1-t²) and y=1-s gives

    I_m=(1/4)∫_0^1 (1-y²)^(m/4)(1-y)^(m/2) y/(1+y²) dy.

On x=m y, the rescaled integrand of m² I_m is bounded by x exp(-x/2)/4 on x>=0 (set it to zero outside [0,m]); it converges pointwise to that same function. Its integral is 1, so m² I_m→1 by dominated convergence. BF-12 proved p_m~1/(4m), q_m~1/(4m²). Consequently

    A_m ~ 4/sqrt(m),
    |<S_m|F_m>|² ~ 16/m.

Both probability measures converge weakly to δ_1, yet these normalized amplitude kets become asymptotically orthogonal. Neither weak convergence nor equality of the limiting endpoint is an identification of Hilbert states. In fact an arbitrary pair of depth-dependent phases multiplying the two amplitudes can only reduce the modulus of this overlap, by the triangle inequality. The equality above uses the chosen positive representatives.

For equal-prior discrimination of these two *prepared pure states*, trace distance equals sqrt(1-A_m²): in their at-most-two-dimensional span the difference of their density operators has trace zero and eigenvalues ±sqrt(1-A_m²), by direct expansion. Maximizing the success of a two-outcome effect is achieved by projection onto the positive eigenspace, so minimum error is (1-sqrt(1-A_m²))/2~4/m. This is a distinct coherent instrument from direct measurement of u; BF-13's optimal classical common-coordinate error is ~(log m)²/(4m). The two comparisons use different access to the prepared state, and no claim of a free advantage on actual BBP arithmetic follows. If the SAME filter w(u) were applied to both transported radial laws, their positive amplitude representatives would instead be identical, with affinity one. This supplies the hostile control for claiming automatic distinction at every depth.

The relationship to braiding is precise but scoped: BF-15 gives a coherent source-dependent return phase with unchanged strand ordering; BF-16 gives a separate quantitative persistence of distinguishability at a shared endpoint. The two results are not a theorem equating the radial square-root overlap with the BBP monodromy or Weyl decay. No canonical functor between the radial moment model and the phase-graded category has been derived. That is the next interface to investigate, preserving the four signed poles, zero seed, source clock, basis and actual joint-law resource.

## Validation

- Exact committed braid_probe.mjs executed on the first 64 genuine rational BBP phases: 400,000 hexagon equalities, 200,000 Yang–Baxter checks, 40,000 Weyl/double-crossing cases, 448 exact harmonic monodromy-order checks. Also 270 small finite grade models, 119,835 radical checks. This is exact modular arithmetic and not an experiment on physical particles.
- Independently executed local Python affinity_probe.py at 55 decimal digits (blob fe2d7ad10217ae3a5ea91a214778f2c4599f6ce3). Eight numerical depth cases m=4..65536, and three cross-integral comparisons against the angular-coordinate representation at m<=64. At m=65536 the observed affinity was 0.01562297395801381, scaled sqrt(m) A_m/4=0.999870333312884, and equal-prior error approximately 6.102305263614747e-5. The numerical integrals truncate the endpoint scale at x=300 for large m and are smoke tests, not interval certificates. The leading constants are proved independently above by dominated convergence. No independent reasoner claim.
- Run node braid_probe.mjs and python affinity_probe.py (mpmath). Full root/provenance/observer/ordinal/Lean and hosted CI not certified here. BF-14–16 are scoped local derivations. Physical and selected-source decay claims remain OPEN.
