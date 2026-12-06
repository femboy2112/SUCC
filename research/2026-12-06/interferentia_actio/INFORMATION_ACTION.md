# ACTIO — potential information, action information, and boundary transfer

Authorial intuition (2026-12-06): knowing the state here now constrains a family of future actions elsewhere, while knowing what a system is currently doing specifies information about active dynamics. Information crosses a carrier through a process with computational duration. Treat this as a proposal for the SUCC observer calculus, not an assertion of an identity between joules and Shannon information.

Prior context: PC-01/04/07 in #696 (predictive quotient, null rank, conservative closure), UD-01–04 in #697 (causal observer header and prediction debt), CD-01–04 in #699 (arithmetic-to-observer information transfer), PI-01–07 in #702 (spectral exclusion). The new arithmetic weld is in CAPACITY.md.

## AC-01 — Typed state, prediction, and realized action

Fix a state space X, lawful actions a in A(x), a transition relation or stochastic kernel K_a, and a report map O. A transition event is a typed record (source state or fiber, chosen action, output event, destination state or fiber, clock/latency, provenance). Do not identify the current report O(x) with the full x, or an admissible future with a realized action. A computational step is an abstract declared causal operation, not necessarily physical elapsed seconds.

For a finite deterministic controlled carrier define the horizon-L predictive signature as the family of lawful future report/action transcripts indexed by control words of length <=L, with refusal/domain symbols retained. Two states agree at depth L if these indexed signatures agree. The equivalences refine with L; their intersection is the full predictive quotient in the admitted control family. This is the usual finite predictive-state construction (inherited PC-01, not a new computational-mechanics theorem). If the present observation fiber is F, its set of distinct horizon-L signatures is a possible-future family. Knowing a signature does not select a control or cause a transition. In stochastic settings replace individual future paths by their conditional laws, specify whether policies can adapt, and do not infer interventions from correlations.

For a declared joint probability law, current report O, background C, and future action transcript A_(1:L), define predictive information

    P_L = I(O; A_(1:L) | C).

This is a nonnegative information quantity in nats, not energy. Its increment is I(O; A_(L+1) | C,A_(1:L)). The conditional law of the transcript given (C,O) is the more complete predictive object; P_L alone discards which alternatives are constrained. Distinguish a realized action label (the kinetic-style port) from its surprise -log P(a | C,history), and both from the information it supplies about a fixed target Z. A known deterministic action may be active while yielding zero new Shannon information. A static report can carry predictive information while no transition occurs. There is no universal scalar potential-to-kinetic conversion law.

Classical precedents: Bialek, Nemenman and Tishby, Predictability, Complexity, and Learning (Neural Computation 2001, https://pubmed.ncbi.nlm.nih.gov/11674845/); Shalizi and Crutchfield, Computational Mechanics: Pattern and Prediction, Structure and Simplicity (https://arxiv.org/abs/cond-mat/9907176). Their predictive-information and causal-state definitions are related, not claims that all SUCC terminology is standard.

## AC-02 — Exact boundary information accounting

For a fixed finite random target Z, shared prior context C and sequential recorded events A_1,...,A_L, all under the same declared law, put C_j=(C,A_1,...,A_j). Define remaining uncertainty U_j=H(Z|C_j), averaged under the joint law. Then

    U_(j-1)-U_j = I(Z;A_j|C_(j-1)) >=0,
    H(Z|C)-H(Z|C_L) = sum_(j=1)^L I(Z;A_j|C_(j-1)).

This is the Shannon chain rule. The equivalent expected posterior-KL form is

    I(Z;A_j|C_(j-1)) =
       E D_KL(P(Z|C_j) || P(Z|C_(j-1))).

For an actual event, its self-information is not this expected conditional mutual information; a particular event may increase posterior entropy even though the expected decrease is nonnegative. The chain uses one fixed target, one prior, one nested retained transcript. It is not a universal conservation law for changing carriers, forgotten evidence, interventions, or moving targets.

For deterministic observation of an equally weighted finite admissible state set, nested surviving fibers F_j give the pathwise cardinality reduction log(|F_(j-1)|/|F_j|) and exactly telescoping sum log(|F_0|/|F_L|). Nonuniform priors require probability mass rather than cardinality. Re-reading an already retained report has conditional information zero, even if its unconditioned mutual information is large. Copying the same record into several E-tower layers does not create information about Z. Use a joint conditional receipt, not a sum of standalone scores.

## AC-03 — Causal duration versus prediction

On a synchronous directed graph with local updates, vertex v at time t+1 depends only on its prior state and its in-neighbors at t, plus explicitly admitted local inputs. By induction, v at t can be affected by an initial perturbation at u only if a directed path u->v of length <=t exists (include retention edges). This is a finite causal cone theorem for that carrier. It does not imply that statistical prediction is bounded by the cone: two disconnected sites initialized with the same fair bit have one bit of mutual information at time zero even though changing the first site's local state leaves the second unchanged. A law may also admit nonlocal updates, and then the locality hypothesis fails. The computational clock must be defined before declaring a boundary-crossing cost. No inference of physical superluminal signaling from shared information.

For an E-shell portfolio, store target, source/epoch, intervention/observation distinction, permitted transition, initial/final observation fibers, latency in declared steps, realized report, conditional gain, uncertainty, and provenance. The prediction family, actual transition and conditional gain are three different records. This design is proposed, not a change to canonical SUCC automata or a recovered historical definition of an E-Dyson sphere.

## AC-04 — A genuine thermodynamic special case, and a firewall

Classical mechanical potential energy V(q) and kinetic energy K(p)=p^2/(2m) are functions of mechanical state in the chosen Hamiltonian model. A harmonic oscillator has H(q,p)=p^2/(2m)+kq^2/2. States (q,p) and (q,-p) share both energy values but have opposite velocities when p!=0. Energy values do not in general identify the active direction or future trajectory; a fully specified moving trajectory can be known with zero conditional Shannon uncertainty. A static degenerate memory can store information with no translational kinetic energy. Thus neither information generally equals potential energy nor an active report generally equals kinetic energy.

There is an exact bridge in a finite canonical thermodynamic ensemble, with fixed energy levels E_i, temperature T>0, Gibbs law gamma_i=exp(-E_i/(k_B T))/Z, and p supported on the states. Set

    F(p)=sum_i p_i E_i + k_B T sum_i p_i log p_i.
    F(p)-F(gamma)=k_B T D_KL(p||gamma).

Proof: insert log gamma_i=-E_i/(k_B T)-log Z and F(gamma)=-k_B T log Z. Moreover, for an observation O of X with distribution p, conditioning in the same Hamiltonian and temperature gives

    E_O F(p_(X|O)) - F(p_X) = k_B T I(X;O),

because conditional mean energy averages to the unconditional mean while the entropy terms differ by mutual information. If all E_i are equal, gamma is uniform and the excess free energy is k_B T(log|X|-H(p)). This is a unit-correct, model-specific free-energy identity, not a statement that acquiring information automatically extracts that much work, that observing O is free, or that the quantity is mechanical potential energy. A physical work bound must include allowed protocols, memory/measurement, bath and feedback costs. Information in nats is dimensionless; the declared k_B T factor supplies joules. See Parrondo, Horowitz and Sagawa, Thermodynamics of information, Nature Physics 11, 131–139 (2015), https://doi.org/10.1038/nphys3230.

Status AC-01 proposed typed architecture with standard predictive formalism; AC-02/03/04 scoped classical deductions with explicit countercontrols. No physical energy or causal signal is attributed to the deterministic BBP arithmetic. The term "energy" in CAPACITY.md denotes dimensionless normalized collision concentration.
