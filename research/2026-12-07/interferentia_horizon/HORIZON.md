# HB-01–03 — One carrier, different causal horizons

Parent #740 at 5b94defe64b976ec46d90cabc905388346d5f46c. Authorial direction: the observer's accessible causal region or model may change without changing intrinsic carrier topology. Information excluded by an observation can still be represented in the full carrier. Read #726 HISTORY and #737 OBJECTIVE_CLOCK for the reversible shared-history and stationary limit constructions. This is a classical probability/dynamical model, not a claim that the arithmetic system has a Lorentzian metric, quantum horizon, or physical energy.

## HB-01. The full carrier and its noninvertible report

Let b=16, Omega={0,...,b-1}^Z with its compact product topology and invertible left shift sigma. The future report pi_+ retains indices j>=0. The stable fibers are histories agreeing at every j>=0. Future-only reports after any nonnegative shift cannot distinguish histories in the same fiber, although the full record retains their differing past digits.

The two-sided digit coding into the established dyadic solenoid Sigma=(R x Z_2)/{(k,-k):k in Z} is given by the class of
    x=sum_(j>=0) a_j b^(-j-1),
    z=sum_(j>=1) a_(-j) b^(j-1) in Z_2.
It is continuous and surjective, and intertwines sigma and multiplication by b. At maximal digit tails one must use the quotient seam rather than identify two symbolic records pointwise. The real cut chart away from this ambiguity has
    (x,z)->({b x}, b z+floor(b x)).
For equal real future and distinct archive, their archive differences are contracted by b^-1 in the binary metric each tick; the underlying full map is invertible. The full topology has not changed. The restricted observer has a quotient rather than an inverse for its projected state.

For an explicit full-support singular control take iid two-sided digits with probabilities p_a>0 all a and p not uniform. Every cylinder has positive probability, so this law and the uniform iid law both have support Omega. Both are invariant/ergodic for the SAME shift. By the ergodic theorem their asymptotic digit-frequency reports are disjoint full-measure sets, so they are mutually singular. Their coding images also have full solenoid support; the ambiguous eventually constant future expansions are null for both, so their images are mutually singular as well. There need not be a topological break, loss of points from support, or different dynamics for a statistical singularity. This is a hostile control against proving Haar genericity just from fixed carrier topology, reversible transport, or full support. It is NOT a claim of full support or nonnormality of the actual pi orbit.

## HB-02. Exact horizon-patch theorem and strong order-of-limits failure

Let P be any stationary probability on Omega, and F_r=sigma(a_j:j>=-r) for integer r>=0. Define Q_r to have the exact P-law of the retained suffix j>=-r and independent uniform iid digits on j<-r. The product extension is a probability on the SAME carrier. It is not presumed stationary. The exact equality
    Q_r|F_r=P|F_r
includes every future-only report on that retained history, and Q_r converges weakly to P as r->infinity by agreement on each fixed cylinder. Also Q_r=sigma_*^r Q_0 by stationarity of the true suffix and the iid replacement.

Let G^- be the event that the infinitely remote past has uniform limiting frequencies for every finite digit word. This is a shift-invariant event. Under any Q_r it has probability one (only finitely many past digits have not been reset). Under stationary P let a=P(G^-). If a>0, the conditional law P|G^- is the uniform iid law H: integrate each empirical past word frequency under this invariant conditional law, using stationarity and bounded convergence. Thus P=a H+(1-a)P_s, with P_s(G^-)=0 when a<1. Linearity of the reset operation gives Q_r=a H+(1-a)Q_r^s. Consequently with TV defined as sup over measurable events,
    TV(P,Q_r)=1-a for EVERY finite r.                  (HB-1)
The lower bound is the probability difference on G^-, and the upper bound follows from cancellation of the common Haar component. In particular if P is ergodic and non-Haar, TV is one, even though Q_r converges to P on every fixed observable cylinder. This is a precise horizon-dependent strong distinction on the full history. The result is on the symbolic carrier, including possible seam atoms; do not transfer arbitrary singular laws through a noninjective coding map without charging those fibers.

There is an additional rigidity which is essential to the authorial interpretation: the stationary two-sided extension of a given stationary one-sided future law is UNIQUE. Any finite window can be shifted entirely into the known future, and stationarity fixes its joint law. The consistent finite-window laws construct that extension. Thus Q_r cannot be stationary for non-Haar P (otherwise its identical future law would imply Q_r=P, contradicting HB-1). Hidden past freedom relative to a restricted observation is not freedom to change the complete stationary source law. Neither P nor Q_r is constructed here as a new execution of the original BBP recurrence.

## HB-03. Exact cost of restoring an inaccessible archive

With the same notation let W be the L digits immediately preceding the retained suffix. Under Q_r, W is independent uniform given that suffix. The full record's finite-cut divergence is exactly
    D(P_(W,F_r)||Q_(r,W,F_r))
       = L log b - H_P(W|F_r)
       = L(log b-h_P).                              (HB-2)
The first step is the conditional KL chain rule on the common suffix law and finite alphabet W; the second is the reverse stationary entropy-rate identity from #740 FW-05. Use natural logs. The same formula at finite suffix length has H(W|finite suffix) in place of h_P L, with convergence as the suffix depth tends to infinity by martingale convergence for finite word probabilities. This is an exact cost of a particular incorrect gluing rule, not the production of physical entropy or the statement that inaccessible information influences every later future-only report.

The source-rooted and global-rooted observers must use the same authentic history law. Projection horizons, ambiguity of observational fibers, and topology of the intrinsic carrier are separate; the global law may encode correlations with a hidden part of that history. Without a separating port, two histories in the same complete future fiber really are indistinguishable by future-only reports. The real/2-adic branch port in BRANCH_EXCESS.md is a source-specific example of retained information beyond an ordinary real bin.

Status: HB-01–03 paper deductions and finite controls. Full-support and horizon-patch examples are model counterexamples; no claim that a physical black-hole horizon preserves every form of information or that pi has a non-Haar stationary law. In GR the event horizon is a causal boundary within the spacetime, not by itself an assertion that exterior events cease to exist. See NASA, Anatomy of a Black Hole, https://science.nasa.gov/universe/black-holes/anatomy/ . The mathematical deductions do not depend on that physical analogy.

