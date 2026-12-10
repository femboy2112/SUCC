# Higher notation and future Gedanken.git compiler contract

## 1. Architecture

Gedanken.git is the future standalone compiler repository proposed by the author. Do not create it yet. This SUCC packet is the theoretical seed, with a small executable reference model, not a finished compiler or a commitment to implementation language. Future transfer should preserve intellectual provenance, actual licenses/permissions and versioned source links; do not copy frozen research blindly or add a license without maintainer authorization.

    narrative / structured thought experiment
          |
          v
    elaborator (ambiguities, explicit assumptions)
          |
    typed scenario IR + source/law passports
          |
    admissibility / type checker / effect checker
          |
    +------------------+---------------------+
    | proof obligations| model search / probes|
    +------------------+---------------------+
          |
    domain-specific readers / verified bridges
          |
    distillation certificate (proof, countermodel, unknown)

Separate trusted kernel from heuristics. Natural-language/LLM elaboration can propose terms, premises, candidate models and proof strategies; it is untrusted until checked. User narrative is never silently repaired. A premise is marked as author-supplied, background law, modeling assumption, idealization, observation-derived, or introduced by a repair. For ambiguities, expose alternate elaborations as branches or named missing constraints. The trusted core checks types, rule side conditions, witnesses and proof certificates; search, solver, simulation and diagrams produce candidates for checking. Formal derivations must be relative to explicit module laws. A simulation is not an external observation. Domain modules may include exact finite enumeration, SAT/SMT proof certificates, proof assistant adapters, symbolic algebra with domain checks, interval arithmetic, and physical numeric solvers with explicit errors. A solver's unverified answer does not promote authority.

## 2. Proposed intermediate representation

A versioned Experiment record:
- id, narrative, provenance, intended question, theory modules and versions, units, basis, source passport;
- ordered typed declarations for state/history/event, observer/clock, frames, instrument, causal contact, actions and preconditions;
- laws, premises, initial/boundary data, allowed model family and completeness scope;
- explicit observation/inference effects, access permissions and status (observed, derived, simulated, counterfactual);
- typed question and target scope; requested invariants, comparisons, admissible perturbations;
- proof DAG, model witnesses, inference-rule IDs, external evidence references, approximation budgets, unresolved obligations.

A certificate should be serializable and independently checkable. Every proof node has rule ID, premises, conclusion, context and obligations. A finite model witness includes assignments and checked laws. A countermodel satisfies premises and negates target. A necessity proof either has a checked derivation with nonempty setup or a certified exhaustive search. A distillation report records incomparable cores and deletion witnesses, not just one pretty explanation. An observation artifact must not be fabricated from model values. Record resource exhaustion and unsupported modules separately from falsehood.

## 3. Higher notation

Proposed expressions, not executable:

    experiment E : Gedanken
    E.assume(P)
    E.require(constructible(x))
    E.weaken(remove=P) -> E2 + obligation
    E.specialize(a := value)
    E.transport(chart) -> E' + equivalence_certificate
    E.intervene(do(X=a)) -> E' + mechanism_delta
    E.idealize(error_contract) -> E' + transfer_obligation
    E.compare(E', preserve=[source,clock,target])
    E.limit(parameter, filter) -> limit_obligation
    distill(E, Q) -> Certificate

Nested experiments can ask whether two experiment descriptions are equivalent on a declared observer class, whether an instrument is sufficient for a target, or whether the premises actually imply the intended conclusion. Quotienting descriptions is only sound under specified equivalence. Repeated syntactic variants are not independent witnesses or additional coherent branches. Universal statements over experiments need a declared domain and quantifier.

Use types for frame and units. A chart transformation transports all objects and readouts consistently. Distinguish equivalence of endpoint values, observation laws, actual histories, time-resolved transfer, source provenance, and causal intervention responses. A compiler must never substitute one for another without a certificate.

## 4. SUCC and Diagrammatica backends

- SUCC carrier laws/typed lambda: exact source, source passport, ordered events, observation atlas and no-ghost access. A requested unavailable report is an access gap.
- Principia Observatoris and Talisman: objective/subjective observer, knowledge volume, E-tower, dual deficit, admissible probe bank, target descent and lawful policy. An observer need not access the whole model. Do not average away the selected source.
- GENIE: state uncertainty and source-map uncertainty across rival dictionaries; calibration and adaptive invariance obstructions.
- Diagrammatica: typed finite contraction, Gamma inverse-cap versus dagger, arithmetic oscillatory path reader, and separately regulated Wick reader. A physical theory module supplies actual laws and propagators. A diagram-shaped derivation must pass evaluation and side conditions.
- Compressionis: timing/hidden memory and delay-series semantics; no static-to-retarded cast.
- Spectroscopia: weighted path continuation and shortest/MAP/Gibbs/coherent readers, unique segmentation and costs; do not treat a preferred proof route as true by heuristic weight.

The shared mathematical IR should emit bra-ket/LaTeX, typed graph, executable contraction or proof obligations. A valid graph contraction alone is not a physical derivation. For EHHS the module needs genuine matter/metric dynamics, local causal coupling, state and stress calibration, and the outstanding continuum/quantum obligations; no implicit physics through notation.

## 5. Development roadmap for future Gedanken.git

Phase 0 (SUCC now): theory, exact finite reference, benchmark scenarios, claim ledger and failure modes. Phase 1: parser for a small finite Boolean/many-sorted term language; type/units/source checker and deterministic certificates; finite solver with budget and completeness declaration. Phase 2: observer/report fibers, legal probes, model-source uncertainty, intervention/conditioning, exhaustive and bounded distillation; add proof DAG and negative controls. Phase 3: relativity/finite quantum/arithmetic modules, Diagrammatica reader and independently checked proofs; explicit symbolic/numeric boundaries. Phase 4: Lean or other proof-kernel bridge, solver certificate import, richer differential/causal modules, error/limit proof objects, nested experiment transformations. Phase 5: user-facing narrative elaborator with human-readable distillation and alternative formalizations. Production language, dependencies, licensing and distribution remain maintainer choices.

Acceptance: parse and certify train/lightning and headlights (invalid original + lawful limit as separate experiment); GENIE cross-dictionary ambiguity; Bell local versus joint access; causal-confounding model pair; BBP same-forcing lock; delayed-memory countermodel. Every false mutation must fail for the correct reason. Every finite exhaustive verdict must have checked scope; every unknown must remain unknown. No promise of general theorem discovery or exhaustive support for arbitrary human narrative.
