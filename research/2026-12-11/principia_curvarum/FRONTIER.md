# CU-05,07 — A finite-energy observer with a source-relative resistance

The user's prior proposal was that the talisman should work from any carrier location, but nonzero seeds encounter growing resistance because they fail to match the native causal path. Build on AN-18's sheet S_16, A[x,z]=[16x,16z], y_n(g)=A^n g+a_n, a_n=[U_n,U_n] (actual rational zero source). Reference-corrected coordinate T_n(y)=A^-n(y-a_n) is conserved and independent of starting clock. This is source authentication with a supplied passport, not selection of a statistical law. For p_k([x,z])=(x-[z]_(16^k))/16^k mod1, exact p_(n+k)(A^n g)=p_k(g). Full coordinate family separates points. Define finite mark

    a_j(g)=sum_(k=0)^j 2^(-k-1) sin²(pi p_k(g)),  a(g)=lim a_j(g).

a is continuous with a=0 iff g=0. Every fixed g!=0 has a_j->a>0; on compact subsets not containing zero convergence/positive lower floor is uniform. At fixed clock/depth ordinary phase-only observation misses [0,z] for z in Z_2; p0(A^n[0,z])=0 for all n. Growing transported depths are necessary. Physical cost of accessing/authenticating those coordinates is unproved. This is the structural zero-path defect, not p_B of the proof spine. Actual zero-seed finite p_B is generally nonzero.

An explicit autonomous comparison uses a real observer coordinate X>=1, velocity v=P/sqrt(M²+P²), fixed conserved label g, and ONE real unit-speed half-line wave phi with prescribed configuration-dependent boundary value F_g(X), not prescribed time drive. For intervals X in [j-1,j], j>=2, choose the smooth nonnegative damping profile

    gamma_g(X)=tau(j) a_j(g) h(X-j+1)^2,
    h(t)=sqrt(630) t²(1-t)² for 0<=t<=1,
    F'_g(X)=sqrt(tau(j) a_j(g)) h(X-j+1).

h and its first derivative vanish at endpoints; integral h²=1 by the beta integral. Thus F_g is at least C² across joins. The constrained action is

    S=int dt[-M sqrt(1-Xdot²) + (1/2) int_(0)^infty (phi_t²-phi_s²) ds],
    phi(t,0)=F_g(X(t)).

By boundary variation P'=F'_g(X) phi_s(t,0). Initially constant field and no incoming radiation give phi(t,s)=F_g(X(t-s)) behind front and constant ahead; for nonzero initial Xdot and F'_g this may be an energy solution with a corner at the wavefront (choose initial integer address for smooth first derivatives). Therefore

    P'=-gamma_g(X) v,
    E_out'=gamma_g(X) v²,
    sqrt(M²+P²)+E_out=constant,
    P(t)+int_(X0)^X(t) gamma_g(x) dx=P0.

This is an exact retarded dissipative reduction of a conservative action, not external friction or externally supplied energy. The conserved quantity in the last line is integrated impulse bookkeeping, not spatial translation Noether charge: the declared g-dependent profile is not spatially homogeneous. At P0>0, v>0 until stopping limit, and the finite core energy bounds speed. Smooth ODE uniqueness prevents crossing P=0 at a finite time; if g!=0, cumulative integral diverges as X->infinity and there is a finite first root X* of integral=P0. The monotone trajectory remains below it, and its limit is X* (otherwise P stays positive and cannot converge in X). For g=0, gamma=0, P=P0 and X advances indefinitely. This statement applies from every fixed finite X0>=1; there is no common finite stopping length for all punctured seeds. For a fixed nonzero label, sum_(j<=N) tau(j)a_j(g) ~ a(g) N log N by elementary divisor summatory estimate sum tau(j)=sum_(d<=N) floor(N/d)=N log N+O(N) and uniform convergence of a_j for that fixed label. This is the cumulative MOMENTUM resistance of a hypothetical continuing path, not pointwise monotonically rising friction (tau and the bump fluctuate). A slower clock cannot evade this integrated impulse law within this model. Total energy still remains finite and no actual path reaches infinite cumulative cost because it arrests. Contrast PP-04's energy/time cost; one cannot infer impulse from arbitrary energy bounds.

The crucial source-map debt: gamma_g is chosen to charge the transported reference defect. Its derivation from an actual moving talisman, arithmetic-local stress and Γ fields is OPEN. At zero the authentication channel is completely dark by construction, so it cannot impose normality. Indeed replacing a_n by ANY other declared reference trajectory yields exactly the same structural selection of its zero relative seed. A locked reference passes. If adding the winding-detail channel CU-04 alone, lock gives V=0 too. This is a rigorous failure of the implication structural authentication + compressed history cost => normality. A separate authenticated statistical readiness detector must be non-fading, with positive lower cost per late biased shell; its cofinal feasibility on the original-zero trajectory must be derived, not assumed. AN-22 and PP-04 formulate such conditional budgets. The actual selected carry TARGET PS remains OPEN.

Gedanken tests:
1. Can the arithmetic chart and the marked phase coupling arise from ONE independently varied action? Compare same endpoint with different marked chronology, both prime orders, and lost vs retained detail.
2. Does the nodal coordinate approaching 1 correspond to a physical null surface or merely a compactification? Compare invariant length, calibrated stress, and actual causal past.
3. Can a moving-depth talisman read g without being supplied the entire reference? Compare exact real alias, hidden adic alias, wrong seed, and globally conjugated reference.
4. Can a shortcut carry all skipped marks with unchanged joint spectrum, or does a local observer necessarily dissipate a positive cost? Measure escaped work and impulse separately; reversible compression is the hostile control.
5. Can the selected physical rail remain cofinal with non-fading statistical detection, while the lock cannot? If all paths stop or the detector is designed dark, no normality proof. A causal field coupling native to actual source, not a shifted origin or prescribed friction, is the next real barrier.
