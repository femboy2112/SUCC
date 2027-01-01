# Principia Grupporum Topologicorum

The current [Ascensio V campaign](ASCENSIO_V.md) brings the selected BBP, Collatz, signed Weil, observer and prepared-geometry questions together. Follow the [five frontier routes](../frontiers/README.md) and use the [pinned claim locators](../integration/ascensio_v/CLAIM_ROUTE.md) when local labels repeat.

**Which arrows survive a change of observer, and which of them were actually performed?** Start with a lawful operation. Keep its domain, the record of its use and every correction needed to compose it. Choose a representation only after stating which arrows and observations it must preserve.

Leah intends to build mathematics categorically from above. Her intuition often starts in $\mathbb N$, causal degrees of freedom and constructive arithmetic. Treat analogies, sketches and finger-paint mathematics as probes. Recover the strongest faithful universal statement, return to the original arithmetic and either prove the statement there or identify the failed map. [Maintainer orientation](../../AGENTS.md) · [proof discipline](../METHOD.md) · [claim and research queue](LEDGER.md).

| Stage | Construction | Decisive test |
|---|---|---|
| 1 | Lawful marked transformations, below | Does a record have the right source, epoch and domain? |
| 2 | Directed histories and their realized occurrences | Can the two occurrences actually be sewn? |
| 3 | Marked converses, localization and groupoid completion | Does the target invert exactly the arrows it claims to invert? |
| 4 | [The affine model and three-place lift](AFFINE.md) | Which equations, carries and translations survive the quotient? |
| 5 | [CUCC, Gamma and Talisman](OBSERVERS.md) | Can one witness supply every requested coordinate? |
| 6 | [Unitary representations and spectra](SPECTRUM.md) | Which measure, domains and degrees of freedom support the operator? |
| 7 | [Least exceptional seeds and the BBP deck](FRONTIERS.md) | Which comparison can the selected source actually pay for? |

**Pinned π campaign.** [OPERATION TALISMAN](OPERATION_TALISMAN.md) fixes a prescribed moving-scale entropy route, builds the common overlap carry chart, and identifies the still-open selected upper charge bound. Preserve TARGET PS as the canonical endpoint.

**Next results on the selected paths.** The [twelve-step exclusion](SUFFIX.md) leaves exactly 602 locally resistant valuation words. On the BBP side, compare [an obstruction across nested blocks](DECK.md), [a cost at every depth](JETS.md) and [a faster mixing construction](MIXING.md). All three concern the translation prescribed by the native binary clock on a complete block. They leave other matchings available.

Two extensions use extra information from the same source. [The spectral window](WINDOW.md) prices how large a prime bank must be to see a moving operator. [Ternary contact](PREFIX.md) bounds how far a proposed late suffix can imitate a trajectory reaching 1. The [locator audit](../integration/ascensio/LOCATORS.md) recovers the four historical registry sources and identifies the 28 graph destinations requiring review.

## AG-1. Law, chronology and occurrence

**Definition, specializing [OC-01](../../research/2026-12-21/principia_categoriae_originis/CATEGORIA.md).** Choose a small directed graph of presentations. An object records a source identity, version or preparation epoch, clock context and a state space. A generating operation records source and target, instrument, ordered outcome or branch, a domain and its state transition. Source or epoch changes require an explicit authorized transport. A tick internal to a fixed preparation need not change its epoch. A carrier index is a name, never an attestation.

A deterministic partial operation is a span $X\leftarrow L\to Y$ with injective left leg. For outcomes with multiple witnesses use general spans with witness marks. Two successive apices compose by $L\times_Y M$, whose universal comparison sends a pair of maps with equal middle readout to their unique pointwise pairing. In spaces give this set the subspace topology of the product. Pullback associativity is the canonical rebracketing of triples. Take isomorphism classes over both endpoints for a strict ordinary span category, retaining the generator tags separately. Identities are diagonal spans. In sets a partial injection has an inverse on its image. For a continuous inverse require an embedding on that domain. The continuous identity from discrete to usual real numbers has a discontinuous inverse. Exchanging the legs always makes a marked converse, even for a many-to-one map. Erasing witnesses yields a relation. Its converse need not be a function.

The **history category** $H$ is the free path category of these generators. An assignment on vertices and edges with the right endpoints extends uniquely to a functor by taking products in order. The empty word maps to identity, cutting verifies composition and induction proves uniqueness. Sending each generator to its span is such a functor. In the category of possible elements, arrows include a witness for every step, so a path with empty domain cannot start at a state. A section from a specified initial state with actual receipts is an additional input. In an event log use occurrence IDs including run and time as objects, and contiguous recorded segments as arrows. The forgetful functor to possible elements can identify different occurrences. Composing across runs merely because their numerical middle states agree fabricates evidence.

**Indexed description.** For total deterministic transitions $X:H\to\mathbf{Set}$, the element category has arrows $(a,x)\to(b,X(h)x)$ over $h:a\to b$. For each source element and arrow there is a unique lift. Conversely these unique lifts in a discrete opfibration define $X(h)$ and functoriality follows from unique lifting. This is the Grothendieck construction in the covariant convention. For partial maps either restrict the lifting assertion to defined elements or adjoin a distinguished undefined value preserved by all maps. Removing the undefined objects recovers the partial histories. Sending a missing event to an ordinary zero would merge it with the BBP origin. For witness spans use the apex description above, since unique lifting would erase branching.

For an observation $q_a:X_a\twoheadrightarrow C_a$ and total action $h$, a lower arrow exists exactly when the top composite is constant on the left fibers.

$$
\begin{array}{ccc}
X_a&\xrightarrow{X(h)}&X_b\\
\downarrow q_a&&\downarrow q_b\\
C_a&\xrightarrow{\bar h}&C_b
\end{array}
\qquad
q_a x=q_a y\Rightarrow q_bX(h)x=q_bX(h)y.
$$

For spaces use quotient maps on the left to infer continuity. For partial maps include definedness in this demand and require the corresponding quotient on the defined domain. Define the lower map on representatives. Surjectivity gives uniqueness and therefore identity and composition. These are the naturality squares of a quotient. Observations on lawful states and the alternate rows of these squares can be arranged as a double category with horizontal histories and vertical changes of report. Pasting functions satisfies interchange by associativity. It supplies no additional witnesses. In particular an empty corner of the parity example in [AO-1](OBSERVERS.md) remains empty. We use the element construction where lifting is unique and the existing path/spans elsewhere. A product of time with an independent report category would accept that false corner.

## AG-2. Reciprocal arrows and topology

**CLASSICAL, with a native implementation.** For a chosen set $W$ of arrows formally adjoin inverses and impose the old equations and the two inverse equations. Quotient paths by the least composition-stable equivalence containing these equations. Precomposition gives a bijection of functors out of $H[W^{-1}]$ with functors out of $H$ that invert $W$. Existence follows by evaluating inverses, uniqueness by generation. Natural transformations extend with their original components because the square for an invertible arrow implies the inverse square by multiplying on both sides. Thus the statement also holds on functor categories. Inverting every arrow gives the groupoid completion. On free paths its normal form cancels adjacent inverse pairs. Cancellation terminates and the only overlaps are $aa^{-1}a$ and its reverse, each with identical outcomes. Disjoint cancellations commute. Equivalently one may process the word with a stack.

The [implementation](../../observational_succ/reciprocal_paths.py) works directly over [ObservationPathCategory](../../observational_succ/operational_yoneda_descent.py). `Zigzag` checks every raw token before reduction. `then` preserves the tape, and `reduced` gives the representative used for equality in the localization. `forward` only accepts the original positive tape. `natural` checks all generators, which suffices by pasting and inversion. Keep the original marked path. A bare Arrow can be reinterpreted in a different chart, and a reduced path can look positive after cancellation. Neither authenticates the original occurrence. The [tests](../../tests/test_reciprocal_paths.py) use [FiniteFunctor](../../observational_succ/yoneda.py) verification and two distinct operational paths with one endpoint. Their difference is a nontrivial loop in the completion, even when a thin report sees identity.

Give the free discrete source and its zigzags the discrete topology. The same extension is continuous into every topological groupoid. This is universal **for this topology and generators**. In general a topological groupoid has continuous object and arrow structure maps, including multiplication on the composable pullback. A realization is a continuous functor. A continuous natural transformation has a continuous component map from objects into target arrows over the two functors, with $\eta_y F(h)=G(h)\eta_x$. For actions, a continuous group homomorphism $\phi$ and continuous map $f$ give the action functor $(g,x)\mapsto(\phi g,fx)$ precisely under $f(gx)=\phi(g)f(x)$. AX2 supplies the locally compact étale model. No universal locally compact Hausdorff completion of arbitrary data is assumed. Even an orbit quotient can fail to be Hausdorff, as for a dense irrational rotation orbit.

A functor is faithful or full when each hom map is injective or surjective respectively. It is conservative when it reflects isomorphisms. A fully faithful functor is conservative by lifting both inverse equations. A faithful inclusion of the forward ray into its completion need not be conservative. Any functor **from** a groupoid is conservative even if it erases all loops. For a discrete groupoid functor, on a fixed connected component every nonempty hom set is a torsor under a vertex group by precomposition. Thus checking faithfulness reduces to injectivity on vertex groups. Fullness requires surjectivity there and that distinct components stay disconnected in the target. Translate a chosen arrow by all vertex loops to prove both statements. Topological reconstruction also needs inverse continuity. Object loss must be tracked separately, e.g. collapsing a pair groupoid to a point is fully faithful.

**Descent to integers.** In a one-object monoid freely generated by successor, group completion gives $B\mathbb Z$ by the universal power map. The ray $0\to1\to\cdots$ instead gives a pair groupoid with trivial isotropy, since its underlying graph is a tree. The set $\mathbb N$ with zero and successor has the recursion property by induction. Adding ring structure and inverting 2 and 3 gives $R$ with the unique extension $a/6^k\mapsto f(a)f(6)^{-k}$ whenever both images are units in a commutative target ring. Cross multiplication checks independence. Real and $p$-adic completions require chosen absolute values. Compare [#127 EC-01–07](../CLAIM_SUPPLEMENT_EDGE_CARRIER_RECONSTRUCTION.md). A group completion, a localization of a ring and a metric completion have different test objects.

## AG-3. Colimits, detection and the actual causal quotient

**CLASSICAL and PROVED LOCAL.** In sets the limit of a small diagram consists of compatible tuples in the product. The colimit is the disjoint union modulo the equivalence generated by $(i,x)\sim(j,D(h)x)$ for each $h:i\to j$. A cone picks exactly one tuple per input. A cocone assigns equal values across every generating pair, hence factors uniquely. Use initial subspace and final quotient topologies for these constructions in spaces. In particular the colimit of increasing prefix histories by inclusion consists of finite histories, whereas the inverse limit under truncation can include endless paths. Neither construction pays an infinite execution cost. The directed union of the character labels in AX4 is dual to the inverse tower there.

For a lawful graph of sets $E\rightrightarrows X$ the coequalizer $q:X\to Q$ of source and target gives weak components. Work here with sets or the discrete topology. A proposed contact $p:X\to Z$ equalizing these edges induces $\bar p:Q\to Z$. It detects components iff every equal-$p$ pair admits an actual finite zigzag. If detection fails, the indicator of one component is a lawful invariant distinguishing a missed pair. A deterministic map $S$ descends to $Q$ iff $qS$ agrees on every generating pair. These statements and joint quotient equality are [checked in Lean](../../formal/Ascensio.lean). The invariant detector is an existence proof and need not be computable.

For shortened Collatz $C$ on positive integers take only edges $x\to Cx$. Two points are weakly connected iff their forward orbits meet. Common future is an equivalence since two meetings along the same middle orbit can be advanced to the later meeting. Each edge has it, and a meeting supplies a zigzag. Since $2\to1$, descent of ordinary successor through $q$ would propagate $q(1)=q(2)$ to every neighboring pair. Conversely connectivity implies descent. The Lean theorem `ray` uses zero-based addresses for this propagation. This recovers [#980 OC-05](../../research/2026-12-21/principia_categoriae_originis/CLAIMS.md). Adding successor to the lawful graph would assume the desired filling.

With point projectors and nonzero isolated edge matrix units on $\ell^2(X)$, products and adjoints give every matrix unit inside a component. Finite compressions converge strongly to every bounded block operator, and the generators never cross components. The von Neumann algebra is the bounded block product, its center the functions on $Q$. With weight $1/(x(x+1))$ the pullback $Kf=f\circ C$ has squared norm at most 18 by grouping at most two preimages with weight ratio at most 9. The kernel of $(I-K)^*(I-K)$ consists exactly of component constants, all indicators now integrable. Thus scalar center, one-dimensional weighted kernel and Collatz capture are equivalent. A single three-cycle permutation without the diagonal projections generates a commutative algebra despite connectivity. See [UA-01–06](../CUCC.md#unitatis-ua-0106-objective-algebra-edge-memory-and-green-cost) for memory, Green cost and other counterexamples.

## AG-4. A common finite obstruction with a checkable witness

**CLASSICAL Hall deficiency, applied to source realization.** Take two copies of $N$ event IDs. A row $i$ contains precisely the right IDs certified by a specified comparison grammar. No closure by agreement of labels. Write $\Gamma(S)$ for the union of those rows over $S$ and $\delta=N-\nu$, where $\nu$ is the maximum partial bijection size. Then
$$
 \delta=\max_S(|S|-|\Gamma(S)|).
$$
Each matching misses at least the displayed excess. From every unmatched request follow allowed edges, returning along matched edges. Reaching an unused right vertex augments the matching by one. At termination every neighbor of the reached requests has a distinct matched owner among those requests. The reached requests are exactly these owners plus all unmatched requests. Thus this reached set attains equality. `best_lift` returns both the injection and the optimizing cut. The tests exhaust every relation through size three. Even full row and column coverage fails for rows $\{0\},\{0\},\{1,2\}$.

For $N\ge1$ write $\mu_N=N^{-1}\sum_i\delta_{f(i)}$. For a proposed translation $D$ on a metric observation space, admit pairs only when $d(f(j),Df(i))\le\epsilon$ and all required marks commute. A bounded Lipschitz test $\psi$ then satisfies
$$
 |\mu_N(\psi)-\mu_N(\psi\circ D)|\le
 \mathrm{Lip}(\psi)\epsilon + \mathrm{osc}(\psi)\delta/N.
$$
Pair the matched terms and bound unmatched averages by the range. This supplies a quantitative **sufficient** route to the [BBP first cover](FRONTIERS.md). Conversely a large discrepancy gives a lower bound on the missed fraction. If the grammar is unconstrained readout matching, proving small deficiency can cost the entire conjecture. On the Collatz side one meeting can serve multiple seeds. Use capacity one only on the injective shifts proved in ASC-F1. Requiring an injection of *all* predecessors into their successors would reject $3,10\to5$ even though they meet. Here connectivity needs exact coverage of **every** source, whereas BBP tolerates a vanishing proportion but charges repeated witnesses. This difference blocks a common shortcut.

The length-one translation on the radix solenoid is the precise change of sheets suggested by a shortcut across arithmetic frames. For $i(t)_j=t/16^j\bmod1$, $M x=16x$ and $D x=x+i(1)$, direct evaluation gives $MDM^{-1}=D^{16}$. On the three-place lift a lattice translation instead changes the gauge while fixing the entire solenoid point. Neither arrow supplies a chronological transport. The [binary displacement law and real dispersion estimate](FRONTIERS.md) test that missing implication on the original zero-seeded source.

**Native merger measurement (Talisman).**
[PRINCIPIA COERCIVITATIS SELECTORIS](../../research/2026-12-30/principia_coercivitatis_selectoris/MANUSCRIPT.md)
provides a word-independent regularized circular rank-volume,
an exact coercivity law for all translated apertures, and a literal
four-pole completion drift bound. RO-R and OT-08 remain open.
