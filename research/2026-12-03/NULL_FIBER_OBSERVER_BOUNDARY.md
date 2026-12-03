# Observer-relative zero, null fibers, curvature and boundary refinement

Date: 2026-12-03. Status: research note; additive, not a change to canonical foundations or arithmetic claims. Authorial motivation: a zero in an observer's description may denote either intrinsic absence or the shadow of a higher-dimensional null-information object. The question is when this ambiguity is intrinsic to the present observation contract and when a new lawful probe can expose it.

## 1. Steelman and precise distinctions

The earlier physical-boundary wording is too strong. For the plane field F(x,y)=(-y,x), F(0,0)=0, but scalar curl is 2 everywhere. The unit disk is invariant. A vector-field zero is not a curl zero; neither requires motion of a physical boundary. On any circle about the origin the normalized field has degree +1, which is observable from loop data, not from the center alone. Index is not evidence of hidden dimensions.

The author's useful revision is epistemic: an observed zero need not be an intrinsic zero. Distinguish:
- zero of a report; zero of a source quantity; equilibrium of the full dynamics; stationary observed report; zero derivative/curl/holonomy; and cancellation under a particular aggregation;
- the geometric boundary of a domain, the observation partition, the permitted experiment family, and a choice of state representation;
- a nontrivial fiber of source states from a nontrivial kernel of a linear map. The latter requires a linear structure; the former does not.

### Proposition Z1 (DISCLOSED, set-theoretic, scoped)

Let X be an admitted source set, O:X -> Y an observation record map, with designated 0 in Y, and T:X -> Z a target. Put N=O^{-1}(0). For nonempty N, the target at a null record is identifiable iff T is constant on N. Globally T factors through O on im(O) iff it is constant on each fiber.

Proof: if T=g composed with O, equal reports imply equal targets. Conversely define g(y)=T(x) for any x in O^{-1}(y); fiber constancy gives well-definedness. In the zero fiber, if two admissible states have distinct T, any decision based only on the report gives the same answer for both and cannot be correct for both. No probability measure or smoothness is necessary.

Corollary: if O is linear, O^{-1}(0)=ker O; a linear target L factors iff ker O is contained in ker L. For a finite-dimensional linear observation matrix this is equivalent to row(L) being contained in row(O). Merely knowing a zero report does not identify the dimension, topology or dynamics of the fiber unless source assumptions impose them. A singleton null fiber is an important countermodel to automatic higher-dimensionality.

## 2. Explicit carrier witnesses

### Z2a: identical complete visible histories, distinct hidden curvature

Use X=R^4 with coordinates (x,y,u,v), q=(x,y), and visible output q. Compare two smooth vector fields on the same X:

- A: all four derivatives zero.
- B: dx=dy=0, du=-v, dv=u.

Initialize x=y=0; any u,v. Both generate identical all-time zero visible histories. A has no curvature of its Euclidean metric-dual one-form. B's one-form is -v du + u dv, with exterior derivative 2 du wedge dv, and hidden nonzero orbits when (u,v) is nonzero. The projected visible vector field and its observed curl are zero for both. The source dimension is the same; hidden curl is different. A hidden-plane probe (e.g. observing u and its successive derivatives, or measuring a calibrated circulation in that plane) distinguishes them. A visible-history-only probe cannot, even with unbounded duration. Status DISCLOSED by explicit solutions; no claim about real physical substrates.

### Z2b: cancellation in a common readout

Let two hidden planes rotate at identical angular speed, q=(u1+u2,v1+v2). If (u2,v2)=-(u1,v1), q(t)=0 identically while each plane has nonzero circulation on nonzero orbits. Observing one plane or imposing a permitted perturbation that breaks the symmetry can reveal it. Equal weights and identical frequencies are essential to this specific cancellation. A single nonzero component probe distinguishes the zero source from a nonzero cancellation state. Near-cancellation under finite precision requires error bars, not exact zero.

### Z2c: zero order versus delayed witness

For xdot=h, hdot=-omega^2 x, report x(0)=0. The equilibrium (0,0) and (0,h0 != 0) agree at that report, but xdot(0)=h0 distinguishes them. For omega != 0, x(t)=h0 sin(omega t)/omega. A time sample with sin(omega t) != 0 is sufficient given the model; an unfortunate sample at a node is not. Unlike Z2a, this is a probe-gap rather than permanent equivalence under all visible histories.

### Z2d: topology control

On the punctured plane the one-form (-y dx+x dy)/(x^2+y^2) is closed but has integral 2*pi around the unit circle. Local curl zero does not imply global exactness. A nonzero loop integral is an obstruction to a globally single-valued scalar potential; it does not identify a hidden dimension or force a changing physical boundary. Do not confuse the puncture with an unobserved physical object.

## 3. A — when projection forces memory

Hidden variables do not automatically force nonlocality. For the linear split xdot=A x+B h, hdot=C x+D h, variation of constants gives exactly

    xdot(t)=A x(t)+B exp(tD) h(0)
             + integral_0^t B exp((t-s)D) C x(s) ds.

The memory kernel K(t)=B exp(tD) C and the initial hidden-state forcing are distinct. If B=0, the visible dynamics are closed regardless of hidden dynamics. If K=0, an initial-state term may still remain. For finite-dimensional D, K is identically zero iff B D^k C=0 for k=0,...,dim(h)-1 (power series and Cayley-Hamilton). A nonzero kernel in this elimination is not a theorem that every representation needs temporal memory: a sufficient predictive lift can restore Markov dynamics. Conversely a common instantaneous visible state with distinct visible derivatives rules out any deterministic autonomous vector field of that visible state valid on both admitted starts.

Laplace transform of K is B(sI-D)^{-1}C where convergent. Its poles/residues expose only the input-output-visible part of hidden dynamics; unobservable/uncontrollable modes and pole cancellations can hide structure. Minimal realizations are identified only within their model class, up to appropriate similarity. Spectral type is therefore a conditional signature, not an intrinsic identity certificate. Compare Mori-Zwanzig projection, generalized Langevin equations, Kalman observability/realization and Koopman theory before proposing novelty.

## 4. Curvature and the epistemic boundary

For a declared graph/simplicial complex, oriented edges, linear cochains and inner products, use d0:C0->C1, d1:C1->C2 with d1 d0=0. Hodge decomposition of an edge flow f into im(d0), im(d1*) and harmonic ker(d0*) intersect ker(d1) separates globally potential-like contributions, local curl and global cycles. Zero d1 f does not eliminate harmonic components. Zero measured d1 f may also be a projection cancellation. Need calibrated edge measurements, declared transport and a tested comparison map; differentiation need not commute with arbitrary coarse graining. Nonabelian path transport needs its own holonomy/composition law, not scalar Hodge arithmetic by analogy.

Conjecture Z3: for a specified SUCC representation class that demands path independence, a certified nontrivial holonomy/curvature residual can establish a representation obstruction; an admissible extension (state lift, atlas, memory, path-dependent transport, or probe refinement) may resolve it. It does not imply a unique extension or any physical-boundary motion. A residual may also be noise, model error or a source-map defect; use controls.

## 5. Recursive observers and knowledge volume

For permitted future controlled tests T and histories h, define h~_T h' iff every t in T has equal predicted outcome law under the declared source model. This is an equivalence relation. If T subset T', then ~_T' refines ~_T (immediate from universal quantification). The observation map can be an actual transcript or an ideal test-response vector; do not conflate the two. Prediction equivalence is not source identity.

Connect to Principia Observatoris factorization/descent. For an action quotient, require preserved successor/output law on each fiber per allowed action before calling it an autonomous sufficient state. For recursive SUCC automata / E-Towers / E-Dyson-Sphere / knowledge-plane and knowledge-volume constructions, propose:
- at each level bind source/model, observable family, quotient, error model, unresolved zero fibers and allowed test extensions;
- record actual refinement or transport maps between levels and check compositions; a projection's null fiber can be the next observer's explicit research target;
- use rank/singular-value bounds in finite linear cases; distinguish dimension of an uncertainty subspace from physical dimension; under finite precision record near-null directions and threshold uncertainty;
- when an admissible probe partitions a fiber, measure eliminated candidate pairs, cost and residual; if no available probe splits it, mark contextually saturated relative to the declared closure, not resolved globally;
- a higher-level observer may enlarge, rather than refine, its model class; nesting theorem then does not apply without a common admitted source space and maps. Distinguish quotient change from source-map change.

A zero's lift is a possible object, not automatically an existent hidden object. Aim for a precise epistemic boundary theorem: given target, admitted source class and test family, characterize necessary refinements or minimal predictive lifts. A necessary enlargement relative to a restricted representation class is not a physical domain change.

## 6. Discriminating experiment specification (UNVERIFIED; no run claimed)

Create exact finite/linear examples for singleton zero, decoupled hidden modes, symmetric cancellation, delayed visible divergence, noisy near-zero, curl-free/nontrivial harmonic cycle, and source-map mutation. Predeclare outcomes and permitted probes. Recover rank/observability and residual loop integrals by independently coded routes; compare predictive-state partition refinement with full source search, then a finite SUCC automaton. Hold out new carrier dimensions, noise and action sequences. Positive = known distinguishing probe separates predicted rivals; negative = decoupled modes stay equivalent under visible tests; ambiguous = error intervals overlap; mutation = wrong map/probe basis fails. Score uncertainty reduction per probe cost and out-of-family prediction, not new terminology.

## 7. Arithmetic firewall and imported mathematics

This note does not imply signed BBP cancellation, pi normality or RH. CURVATURA III/IV (#698-700) report fixed-scale normality gate and remaining source-selected cross-block flux/complementary carry obligations. Keep those debts explicit: each new round should pay/reduce a named debt, eliminate a mechanism by counterexample, or label itself representation-only. No promotion from finite collision statistics, ensemble laws, null-fiber intuition or a new equivalent criterion alone.

Prior art comparators:
- Littman, Sutton and Singh, Predictive Representations of State (2001), https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html
- Shalizi and Crutchfield, Computational Mechanics: Pattern and Prediction, Structure and Simplicity, https://arxiv.org/abs/cond-mat/9907176
- Jiang, Lim, Yao and Ye, Statistical ranking and combinatorial Hodge theory, https://doi.org/10.1007/s10107-010-0419-x
- Further import audit: Mori-Zwanzig, observability/realization, Koopman, sheaf consistency, information bottleneck and abstract interpretation. No equivalence or novelty asserted without source-specific comparison.

Internal basis: docs/principia_observatoris/SYNTHESIS.md; docs/PI_NORMALITY_FRONTIER.md; current CURVATURA stack. Additive review note only; exact source derivations above are paper arguments, no scripts or CI executed, no existing claim ledger or release changed.
