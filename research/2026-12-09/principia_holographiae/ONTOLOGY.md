# HG-01–03 — embedded reality, observer-relative screens, and the three-sector action

Additive child of #784 pinned 003f389870eb606c5c99d8d2fd41063d40c6d54f, with #783, #781 and #780 inherited/read-only as appropriate. Concurrent #785 and #786 inspected as read-only donors, not included in ancestry. The user's correction is load-bearing: reality-encoding is the actual system of objects in the carrier other than the observer and talisman. It is NOT their mutual information, a holographic record, or a field of ignorance. No physical quantum-gravity claim or pi-normality proof.

## HG-01. Ontology versus screen

Let a finite declared carrier state space C admit compatible coordinates (O,T,R), where O is the embedded observer (internal state, memory and policy), T the embedded talisman (source-authenticated instrument), and R all remaining carrier objects. Compatibility constraints may prevent C from being a Cartesian product. At a given initial O,T, take the corresponding admissible R fiber. A toolkit specifies a family of legal probes, permitted order, observation horizon, cost budget and readout alphabet. A read-only policy can depend on previously observed results but cannot alter the talisman's source. Its transcript is H(R); all possible legal transcripts together define a map H_Tools if a family rather than one policy is under study. For deterministic tools and fixed initial policy, the transcript is a deterministic function of the compatible global state. For randomized tools include the declared random seed or compare response distributions, not just one output.

The observer-relative equivalence relation is R~R' iff the specified transcripts agree. The quotient is the exact observable image, with no claim that the quotient reconstructs the underlying objects. Toolkit extension refines the equivalence partition if it retains all earlier probes. A target f(R) can be reconstructed exactly from this record iff f is constant on every fiber; necessity follows by equal records, sufficiency by defining f on the quotient. An unrestricted future predictive model additionally needs the partition stable under all legal updates, or a refinement that achieves that; consult the prior finite Moore horizon theorem in docs/principia_observatoris/04_horizons_completion.md. Do not identify current readout equality with future indistinguishability without that condition.

For a declared conditional ensemble with fixed O,T and deterministic H,
    H_Shannon(R|O,T)=H_Shannon(H|O,T)+H_Shannon(R|O,T,H).
The first term on the right measures accessible record information; the second measures the remaining ambiguity. The uniform conditional measure on a fiber with F states gives residual entropy log F, but the selected literal state is not sampled uniformly from that fiber. Any lossless code of all compatible R must distinguish them, whereas an observable-only code may represent the quotient. Neither count gives physical area or Bekenstein-Hawking entropy.

The subjective holographic presentation is the map from actual objects to the observer's admissible screen. The objects remain intrinsic to the carrier. This is operational holography in the declared sense, not the physical holographic principle, which imposes stronger relations between geometry and degrees of freedom. Classical physics context: R. Bousso, The holographic principle, Rev. Mod. Phys. 74 (2002), 825, DOI 10.1103/RevModPhys.74.825. No assertion of an area law, AdS/CFT dual, or quantum gravity.

## HG-02. Exact information and coarse-grained action ledgers

For a finite probability p on C, embed into a product reference q_O q_T q_R with support containing that of p. Chain rule gives
    D(p_OTR||q_O q_T q_R)
      = D(p_O||q_O)+D(p_T||q_T)+D(p_R||q_R)
        +I(O;T)+I(R;O,T).
Equivalently three conditional contributions are D(p_O||q_O), E_O D(p_(T|O)||q_T), E_(OT) D(p_(R|OT)||q_R). The second and third terms allocate the interaction costs by a chosen order. The marginal R term is not a correlation, and allocating correlations differently does not change the total. All quantities here are information in nats, not independent physical energies.

A distinct and exact action analogue uses a declared dimensionless cost s_R(r) on actual hidden objects compatible with O,T, and a deterministic screen H. For a nonempty finite fiber F_h=H^-1(h), define
    Z_R(h)=sum_(r in F_h) exp(-s_R(r)),  S_eff(h)=-log Z_R(h).
For every probability nu supported on that fiber, with p_h(r)=exp(-s_R(r))/Z_R(h),
    E_nu s_R - H_Shannon(nu) = S_eff(h)+D(nu||p_h).
Hence S_eff is the exact minimum of this free-energy functional, attained uniquely by the positive normalized weights when costs are finite. At equal s_R=s0 it reduces to s0-log |F_h|. This gives a precise origin for a hidden-volume entropy contribution when coarse-graining actual reality objects. The reference action/cost and ensemble must be declared. It is not legitimate to replace the distinguished zero-seed path by this equilibrium measure and infer selected cancellation. Both same-screen hidden aliases and same-forcing locked controls test this mistake.

The original triangle has two different hidden counts (EX-01): address count k and full word count binom(k+j,j+1). They lead to different effective actions and, if separately modeled as proper lengths, to different gravitational couplings. Conditional posterior normalization loses these counts; the global description does not. This is why an observer's image does not automatically specify the carrier's action. The arithmetic screen in SCREEN.md supplies a second, independent exact fiber volume with a different scale.

## HG-03. The three-sector Einstein-Hilbert action has a genuine matter obstruction

In the parent EX-03 count-as-length warped realization,
    d shat^2 = g_ab dx^a dx^b + Phi(a)^2 dtheta^2,
where g is the fixed-rank limiting Gamma Hessian in affine coordinates (a,x):
    g=[[r/a^2,1],[1,(r-1)/x^2]], r=j+2>=2, y=ax.
The declaration Phi(a)>0 is either (a+7)/8 or the word-count polynomial prod_(i=0)^j((a+7)/8+i)/(j+1)!. Both satisfy Phi'>0 and Phi''>=0 for a>0. The Einstein-Hilbert reduction gives Phi R; #784 proves no constant-Lambda vacuum solution for any positive warp of the nonconstant Oily base. #786 separately obtains a wider vacuum-lift obstruction with twist; not silently imported here.

NEW NULL-STRESS OBSTRUCTION. At the regular fixed-rank horizon y_H=r-1/2, take a base null vector L=(da,dx)=(1,-r*y_H/((r-1)*a^2)), with dtheta=0. Direct substitution gives g(L,L)=0. Put Delta=1-r(r-1)/y^2, so Delta_H=1/(4 y_H^2). Only Gamma^a_aa=r(r-1)/(a^3 x^2 Delta) and Gamma^a_xx=-(r-1)/(x^3 Delta) enter this contraction. Consequently
    Gamma^a_(LL)|_H = -2 r(3r-2)/((r-1)a).
The warped Einstein tensor from EX-04 gives on this lifted null vector
    G_hat(L,L) = -Phi^-1 Hess_g Phi(L,L)
       = -Phi^-1 [Phi''+2r(3r-2)Phi'/((r-1)a)] < 0.      (HG-NULL)
The cosmological term vanishes on null contraction. Thus for either original count volume the declared metric cannot be supported by ordinary matter satisfying the null energy condition, if it is required to solve 2+1 Einstein equations with positive gravitational coupling. This is stricter than the parent vacuum test for these particular volume functions. It is not an assertion about all possible warps, the grade-active ambient metric, finite-clock corrections globally, or physical negative energy in arithmetic. The proof uses the regular horizon, not the signature seam. An independent symbolic Christoffel calculation and exact polynomial checks agree.

For a candidate three-field model let fields phi^A=(phi_O,phi_T,phi_R) represent actual sectors, with a positive semidefinite target-space kinetic matrix K_AB and arbitrary interaction potential V. A standard minimally coupled scalar action -int sqrt(|g_hat|)[K_AB grad phi^A grad phi^B/2+V] yields T(L,L)=K_AB(L phi^A)(L phi^B)>=0. No choice of potential or three independently nonnegative kinetic energies repairs HG-NULL. To match this particular lift one would need a different metric/volume prescription, nonminimal coupling, or a justified effective theory not subject to that classical positive-kinetic restriction. Do not invent negative energy as an assumption to save an analogy.

A source-selected variational principle may be written as S_grav+S_O+S_T+S_R, with the last three depending jointly on fields if the interaction is allocated among them; a fully separable sum cannot encode nontrivial dynamical coupling. Defining T retrospectively from the required Einstein tensor is not a derivation. For a diffeomorphism-invariant matter action with variational derivatives E_A=(1/sqrt(|g|))delta S_m/delta phi^A, and stress T_ab=-2/sqrt(|g|) delta S_m/delta g^ab, infinitesimal diffeomorphism variation gives
    nabla_a T^a_b = sum_A E_A partial_b phi^A
plus E_Phi partial_b Phi if matter depends on a prescribed dilaton. Total conservation on the relevant field equations is not independent conservation of the three subsystem stresses. Holding a talisman field external and off-shell leaves a source-exchange term; it cannot be dropped because the instrument is read-only. This is a necessary consistency test, not a physical action derived from BBP.

The new arithmetic bound in APERTURE.md uses actual source charges without assuming any such matter model. Any proposed interaction action must reproduce that bound, the screen fiber theorem and the selected signed residual with the literal seed. All full selected PS/normality bounds remain OPEN.
