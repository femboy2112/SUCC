# Gedanken kernel — formal specification v0.1

## 1. What a thought experiment denotes

An experiment is a first-class specification G=(C,L,B,A,O,Q). C supplies sorts and candidate state/history structures, L laws, B boundary/initial constraints, A interventions/actions, O observer/instrument protocols, Q questions. Include a theory/source passport (theory/version, units, clock, basis, source family, evidence and approximation regime). A model is an interpretation of these structures satisfying all declared laws and constraints, not merely a verbal narrative. Let U be the declared model universe and Gamma the premises; M(Gamma)={m in U: m satisfies Gamma}. A world can include a whole history, latent state, unknown dictionary, apparatus calibration or model/law parameters. A chosen finite candidate catalogue is not the actual external world unless independently authenticated.

The syntax is open-ended through domain modules, not untyped. A module declares its sorts, dependent refinements, predicates, maps, admissibility, evidence, supported reasoning rules, semantic reader, and error/limit contracts. Its laws remain explicit hypotheses. There is no universal ontology forced by a Boolean core. Quantum processes, relativistic geometry, arithmetic, classical stochastic processes, counterfactual causal models and purely mathematical structures can use different readers. Cross-reader casts require explicit bridges. A verbal thought experiment can be retained as a partially elaborated specification with named missing obligations, not silently completed.

Suggested types (notation, not finished parser):

    Theory, World<Theory>, State<World>, History<World>, Event<World>
    Frame<World, Chart, Units>, Quantity<Dimension, Frame>
    Observer<World, Access, Clock>, Instrument<World, In, Out>
    Action<World, Preconditions, Effect>, Channel<World, Event, Observer>
    Report<Observer, Source, Epoch, Type, Status>
    ObservationReceipt<Report, Contact, Provenance>
    Prediction<Theory, Scenario, ReportType>
    Proposition<Context>, Proof<Context, Proposition>
    Countermodel<Context, Proposition>
    Experiment<ModuleSet>, Distillation<Experiment, Question>

Use separate judgments for well-formedness, mathematical derivability, model satisfiability, operational accessibility and external model adequacy. Source-map sigma is not inferred from internal coherence; identity coupling rho is not evidence; tool closure and probe availability remain separate diagnostics. The objective narrator may compute from a declared model, while a subjective observer must reason from its own record and available laws/actions. A simulated report is not an actual observation receipt.

## 2. Base syntax and reasoning rules

    experiment NAME {
        carrier TYPE
        import THEORY@VERSION
        parameter x : SORT
        assume LABEL : PROPOSITION
        construct a : TYPE where CONDITION
        observer O : OBSERVER_TYPE
        instrument I : SIGNATURE
        evolve HISTORY by LAW
        observe O EVENT via I over CHANNEL
        intervene ACTION with PARAMS
        transform OBJECT by CHART_MAP
        compare SCENARIO_1 SCENARIO_2 via IDENTIFICATION
        idealize MODEL with ERROR_CONTRACT
        limit FAMILY along FILTER
        ask PROPOSITION
        distill QUESTION preserving MARKS
    }

Each command expands into typed terms, proof obligations and/or explicit effect records. No natural-language conclusion is treated as a theorem without elaboration. A construct declaration is a requested witness, not an existence proof. An assume is a hypothesis, not evidence. Observation is an effect with authorization/contact and source mark, not arbitrary lookup. A prediction from a model creates predicted rather than observed evidence. A frame transformation is not an intervention. An intervention creates a new scenario and records exactly which mechanisms are replaced. An idealization creates a related model, not permission to transfer a conclusion without an error bound.

Example core inference rules (schematic):

    Gamma |- x:X       Gamma |- f:X->Y
    ----------------------------------
               Gamma |- f(x):Y

    Gamma |- e:Event<W>    Gamma |- o:Observer<W,A>
    Gamma |- k:Channel<W,e,o>    Gamma |- i:Instrument<...>
    Gamma |- preconditions(k,i)   valid contact/receipt
    --------------------------------------------------
               Gamma |- observe(o,e,k,i):Report<o,...>

Without actual contact the same well-typed setup may produce a prediction, never an observed receipt. Lack of a channel certificate yields ACCESS GAP or unresolved, not proof of nonexistence.

    Gamma |- f is isomorphism    Gamma |- Q' o f = Q
    Gamma |- x:X
    -------------------------------------------------
               Gamma |- Q'(f(x)) = Q(x)

This is a valid representation rewrite; arbitrary noninvertible projections require target descent, not identity. Coordinate time, proper time, emitted signal, received signal and inferred event time should have different refinements. Units and signs must travel with every coordinate. For counterfactuals use a declared intervention semantics, not ordinary implication or conditioning by default.

An admissible limit family requires each member be lawful on its parameter domain, a specified limiting operation and convergence proof. The limit of readouts need not provide a lawful object at the boundary. Transferring properties through a limit requires a closure/continuity theorem. Interchanging limits, integrals, expectations and nonlinear operations requires their own hypotheses.

## 3. GC-01. Nonvacuous scoped semantics

Classical semantic entailment Gamma |= Q means all models in M(Gamma) satisfy Q; an inconsistent context entails everything vacuously. For a reality-respecting verdict require a separate nonemptiness certificate. Define sat+ = exists m in M(Gamma) with Q, sat- = exists m with not Q. An exhaustive solver or proof can certify absence as well as existence.

| sat+ | sat- | Scenario verdict |
|---|---|---|
| yes | no | NECESSARY |
| no | yes | REFUTED (necessary negation) |
| yes | yes | CONTINGENT |
| no | no | INCONSISTENT setup, no physical verdict |

POSSIBLE means a positive witness exists; it is compatible with NECESSARY or CONTINGENT and not a mutually exclusive final category. IMPOSSIBLE(Q) means a certified absence of positive witnesses under a consistent setup; IMPOSSIBLE_SETUP means certified empty M. UNKNOWN for either sat bit preserves UNRESOLVED unless a narrower fact is already proved. A pair of opposing witnesses establishes contingency even under incomplete enumeration. Failure to find a witness does not prove its absence. An ill-typed formula has not received a truth verdict. A budget timeout is not a refutation; missing evidence is not logical inconsistency. An out-of-model report may indicate faulty source map, instrument, model class or data, not that reality is impossible.

Proof of finite checker soundness: enumerate every assignment to a fixed finite Boolean schema exactly once; recursively evaluate the well-typed finite AST with ordinary Boolean truth tables; retain exactly the assignments satisfying Gamma. Each emitted witness is checked directly. If complete, both existence tests are exact. If interrupted, positive witnesses remain valid but absences do not follow. Nonvacuity is tested before NECESSARY or REFUTED. The executable prototype implements this finite Boolean sublanguage; it is not a universal solver. It caps schema at 12 Boolean variables. Minimal-core demo uses small premise lists; production must bound/charge subset enumeration explicitly. No closed-world assumption for domains not certified exhaustive.

Verdicts live on independent axes: well-typedness, satisfiability and entailment, accessibility/identifiability, provenance/model adequacy, computational budget, approximation/convergence. Do not compress into a scalar truth score.

## 4. GC-02. Observation fibers and knowledge

For total deterministic report map O:M->R and target Q:M->X on a nonempty declared model class M, let C_r={m:O(m)=r}. For a reachable r, Q is identified iff constant on C_r. For Boolean Q, K_o Q iff every m in C_r satisfies Q; this is knowledge relative to the admitted source/law/record, not absolute omniscience. If C_r empty, emit OUT_OF_MODEL. If two candidates share r and disagree on Q, return that pair. If report is a stochastic measurement, model histories must include possible outcomes, or use likelihood support with a declared admissibility/uncertainty convention. A probability-one claim is not automatically pointwise logical necessity; zero-measure exceptions need handling.

**Uniform factorization theorem (inherited SUCC/GENIE).** There exists a decoder q:O(M)->X with Q=q o O iff O(m)=O(m') implies Q(m)=Q(m'). Proof: necessity by substitution; sufficiency define q on each attained report by the unique common value. Decoder is unique on the attained image; no values on unreachable reports. This is a quotient/universal factorization, not proof that an embedded observer can compute q within its budget.

If report map is R=(O_1,O_2), the joint fibers refine either marginal's fibers. Dropping marks can enlarge fibers and destroy knowledge. Model identity may remain ambiguous even when target is identified. Per-model decoders are insufficient across rival dictionaries: the same report can mean different things under different source maps. See GENIE #57. Tool-generated reports and adaptive policies must preserve actual acquisition, calibration and source epoch. Merely adding a label for the inaccessible target is not a legal separating probe.

## 5. GC-03. Distinguishing probes

On finite current candidate set C with positive fixed design weights w_i (not truth probabilities), target tau, define

    D(C)=sum_(unordered i,j in C, tau_i!=tau_j) w_i w_j
    s_p(C)=sum_(same pairs with p(i)!=p(j)) w_i w_j.

For every attainable response a to a legal total deterministic probe p, C'=C intersect p^-1(a), hence D(C')<=D(C)-s_p(C): all split pairs disappear and no new pairs arise. D=0 iff target constant (with nonempty C). With finite bank covering all disagreeing pairs, max score >=D/J where J is bank size; greedy achieves worst-case decrease at least D/J in one step. Repeated refinement terminates for a finite catalogue when coverage persists. These are inherited TA-02, not a new probability model of truth. If no legal probe splits surviving disagreeing pair, record PROBE/ACCESS GAP. This is closure-relative indistinguishability, not universal unknowability. Costs, resource limits, source drift and noisy responses require separate semantics. The exact checker uses unit weights and exhaustive small cases.

For model comparisons in which observations change the world, use full controlled history or an explicit action transition to a new candidate set, preserving exogenous identity where justified. Do not apply monotonicity of set filtering across changes of source or law; it is a theorem for refinement of one fixed class.

## 6. GC-04. Distillation and minimal assumption cores

Given a fixed declared law base L, a finite ordered optional premise list P, target Q and a consistent full setup L+P entailing Q, define a sufficient core S subset P iff L+S satisfiable and L+S entails Q. Inclusion minimal means no proper subset sufficient. There need not be a unique core, and minimal does not mean smallest cost or physically fundamental.

**Deletion witness theorem.** For this consistent full setup, all subsets remain satisfiable. S is inclusion-minimal sufficient iff it is sufficient and for each p in S there exists a model of L+(S minus p)+not Q. Proof: necessity from non-sufficiency of every one-element deletion and nonemptiness; sufficiency because any smaller sufficient subset would imply sufficiency of a one-element deletion containing it, by monotonicity. The cores form an antichain. Enumerate every subset and retain exactly those satisfying this test under a complete decision procedure; finite termination and completeness follow. The empty core is permitted for a theorem already following from L. Without consistency or full decision authority, produce only certified cores/countermodels plus unresolved obligations; do not equate greedy deletion with all-minimal enumeration. Exponential cost is explicit.

Example P=[F,G,H], Q=(F or G) and H. Two minimal cores {F,H} and {G,H}. Deleting F or G allows both false and H true; deleting H allows the retained alternative true and H false. The reference probe returns all four deletion witnesses. This gives exact provenance of why assumptions are load-bearing within the chosen core; not causal necessity or a unique explanation.

A distillation certificate records: original narrative, elaborated typed scenario, law/source versions, admissibility proof/witness, question, verified verdict and its scope, premise cores and deletion witnesses where available, invariant versus frame-relative claims, observation-access/fiber countermodels, transformations and what was lost, external model adequacy, uncertainty/remaining debt. A limit or empirical conclusion also records regime and errors. Distillation should expose multiple surviving rival frames rather than collapse them.

## 7. Interventions, higher-order experiments and representation

In a deterministic structural causal module, variables X_i=f_i(parents,U_i) and a shared exogenous state U define histories (acyclic or with separately proved solution semantics). do(X=a) replaces the structural equation for X while leaving the other laws and U fixed. Conditioning on X=a merely filters natural histories. Neither is inherently the same as material experimentation. A comparison between counterfactual worlds must declare what is coupled, what changes, and the admissible reference.

Higher syntax treats Experiment, Derivation and Certificate as values. An operation derive, weaken, strengthen, abstract, specialize, transport, branch, repair or minimize maps specifications to specifications with explicit obligations. A repair changes the premise and obtains a new experiment; never use its result as a proof of the original ill-typed configuration. For a weakening map M1 subset M2, an invariant Q on M2 stays invariant on M1 (nonempty), not conversely. Model equivalence requires matched target and lawful report/action transport. Diagrammatic rewrites may preserve tensor value yet fail to preserve timing, accessibility or provenance.

The proposed language admits arbitrary expressible mathematical models through module interfaces, including recursive computation, so no general terminating correct and complete entailment engine exists for all such models (e.g. a program-halting predicate would decide halting). Even a complete formal proof within a theory does not establish that theory as actual physical reality. The proper output is a scoped certificate or explicit unresolved debt, not fabricated certainty.
