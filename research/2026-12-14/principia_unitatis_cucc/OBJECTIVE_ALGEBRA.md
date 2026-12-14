# Objective algebra, retained memory and a finite test for the center

**Conclusion.** In a scalar marked graph, the objective algebra recovers exactly the weak causal sectors. A memory transported along the very same edges can split a sector or leave an entire matrix algebra inaccessible. And even when every finite observer has one connected graph, a missing connection of two actual seeds leaves a quantitative signature in the finite inverse actions.

Read [UC-01–03](CUCC_FOUNDATIONS.md), [GANDALF GA-45–49](https://github.com/femboy2112/SUCC/blob/4045a42531935e2a241469dacc722cfac2da7f68/research/2026-12-13/principia_gandalf/OBJECTIVE_CUCC_LIMIT.md), [RECIPROCA RCX-03–05](../../2026-12-11/principia_reciproca_collatz/README.md) and [NEXUUM NX-02–05](https://github.com/femboy2112/SUCC/blob/75666b5b387e74ad40cff807497a024f7afaae4b/research/2026-12-13/principia_modulationis/nexuum/README.md). The scalar graph proof specializes the classical matrix-unit argument of GA-46. The pinned capacity comparison, full-support weights, parity bijection and nonuniformity warnings have predecessors in these packets. Here the main additional tests are UA-02–03 on transported memory and UA-05–06 on parity **quotients** with every actual edge retained. DISCLOSED locally under the hypotheses below. No universal connectivity assertion.

## UA-01. Exactly when the scalar argument works

On counting $\ell^2(X)$ for countable $X$, let $\mathcal A=W^*(\mathcal D,T_j)$ use bounded scalar diagonal reports and bounded admissible transports. Connect $x,y$ weakly whenever some $\langle y|T_j|x\rangle\ne0$, irrespective of its phase. Write $\Gamma$ for a component. Then
$$
\mathcal A=\prod_\Gamma B(\ell^2\Gamma)
\quad\Longleftrightarrow\quad
\mathcal A\text{ contains all one-point projections }E_x.
$$
The product has a uniform norm bound. The reverse implication follows from
$E_y T_j E_x=\langle y|T_j|x\rangle |y\rangle\langle x|$.
Take adjoints and concatenate along finite paths. Finite compressions of an arbitrary bounded block operator then converge strongly to it, and no generator crosses components. The other direction is immediate. In this case
$$
\mathcal A'=Z(\mathcal A)=\ell^\infty(\{\Gamma\}),
$$
since commuting with all $E_x$ forces diagonality and each edge forces equality. This describes the completed algebra of a **specified presentation**. The abstract block product alone forgets direction, edge weights and even many choices of adjacency. Keep marked matrix entries as generators to recover those data.

A sufficient condition is any separating set of diagonal reports already in $\mathcal A$. Their spectral level projections intersect down to each singleton, using at most one report for each competing point and strong convergence by dominated convergence. Conversely the diagonal part separates iff it contains all $E_x$. A cyclic permutation alone on three points generates a commutative algebra with a three-dimensional center although its support graph is connected. A diagonal beacon on any one vertex suffices to repair that example.

**How to get the diagonal from sparse observations.** Suppose partial injective branch transports $F_j$ are available, each a bounded weighted basis map with nonzero admitted coefficients. Products $F_w$ remain partial weighted injections. The support projection of $F_w^*F_w$ records path legality even if weights are arbitrarily small. Pulling a downstream diagonal projection back inside that sandwich and taking support records a marked visit. If the resulting legal languages and tests separate inputs, UA-01 applies. This sufficient criterion also works for reversible maps and stochastic instruments split into such branches. On a countable stochastic graph the edge operators $\sqrt{p(y\mid x)}|y\rangle\langle x|$ are individually bounded, and availability of each gives all source projections by products. This is more access than an unlabelled channel. A deterministic map with unbounded predecessor counts may fail boundedness for its counting pushforward. Use bounded branches or supply a new weighted proof.

**Recovery of GA-46.** For $C(x)=(3^b x+b)/2$, $b=x\bmod2$, $P|x\rangle=|C(x)\rangle$ and $Q_0$ even, $\|P\|=\sqrt2$ by grouping at most two preimages and using $3,10\to5$. The branches $P Q_b$ are injective. A length $m$ word has endpoint $2^m y=3^s x+c_w$ by composition and determines one residue modulo $2^m$. Every residue has a word since the first $m$ parities depend only on that residue. Equal residues and words thus correspond bijectively by counting. The resulting projections decrease along a fixed source to $E_x$ strongly, with norm error one for every finite $m$. Hence $W^*(P,Q_0)$ has the asserted component decomposition. The central support of $E_1$ equals the basin of 1 because hitting is preserved in both directions along each legal edge. Its being the identity remains open. Finite words are operational reports, the von Neumann closure uses strong or weak operator limits, and the inverse limit of word labels also admits formal nonpositive states such as the all-ones address of $-1$. These three objects answer different questions.

## UA-02. Memory on the same arrows changes the answer

Give each vertex a finite-dimensional memory $K_x$ of equal dimension within each component. Allow the vertex projections $E_x\otimes I$, oriented edge maps $|y\rangle\langle x|\otimes U_e$ with unitary $U_e:K_x\to K_y$, and optionally local memory tests $D_{x,i}$. Keep parallel edges distinguishable. The arrows used backwards in the algebra are adjoints, without a claim of backward causal implementability. An aggregate transport with those compressions works too. In particular $\widetilde P(|x\rangle\otimes v)=|C(x)\rangle\otimes U_xv$ remains bounded by $\sqrt2$, and its parity-word supports still give $E_x\otimes I$.

Choose a root and a spanning tree in each component. Write $V_x$ for the ordered product from the root to $x$ along the tree, reversing with adjoints. On the root fiber put
$$
\mathcal B_\Gamma=W^*\!\left(
V_y^*U_e V_x,\ V_x^* D_{x,i} V_x
\right).
$$
The first generators are the **holonomies**, or memory operations accumulated around closed walks. In tree coordinates,
$$
\mathcal A\simeq\prod_\Gamma B(\ell^2\Gamma)\,\overline{\otimes}\,\mathcal B_\Gamma,
\qquad
\mathcal A'\simeq\prod_\Gamma I\otimes\mathcal B_\Gamma',
\qquad Z(\mathcal A)\simeq\prod_\Gamma I\otimes Z(\mathcal B_\Gamma).
$$
**Proof.** The block change of frame by $V_x^*$ turns every tree edge into a matrix unit tensored with identity, giving all such units by concatenation. Sandwich every remaining generator between tree paths to the root to obtain its displayed root matrix in the root corner. Multiplication and finite compressions yield exactly the stated product, since every transformed generator lies in it. Commuting with the tree units forces one constant diagonal memory block per component, which must commute with every root matrix. Taking the intersection gives the center. Changing tree uses closed walks inside the old root algebra, and changing root gives conjugate answers.

Thus within a connected component the unresolved symmetry is the root commutant. Full observability requires it to be scalar. A scalar **center** by itself is weaker. With trivial holonomy and no local tests the center on a connected component is scalar but its commutant is the whole memory matrix algebra. A commutant is a symmetry algebra. For two density matrices the actual criterion of invisibility is annihilating every allowed operator under their trace difference. For example coherences between central blocks are invisible although the corresponding off-diagonal operators need not commute with either block.

**Deterministic obstruction.** With one declared unitary per directed edge of a total function and no local tests, each weak component has at most one independent cycle, counting self-loops and antiparallel edges. A finite connected subgraph with two independent cycles would have more edges than vertices, impossible with outdegree at most one. Two chords of an infinite spanning tree would give such a finite witness by adjoining their connecting tree paths. Hence $\mathcal B_\Gamma$ is generated by at most one unitary, so is abelian. At memory rank $r>1$, full matrix access is impossible even when every vertex has been identified and the causal graph is connected. On a cyclic component with holonomy eigenvalue multiplicities $m_j$, the center there has dimension the number of distinct eigenvalues and the commutant has dimension $\sum_j m_j^2$ by diagonalization.

For the **actual** $1\leftrightarrow2$ basin, two-way products with the second arrow are crucial. With rank two put $U_1=I$, $U_2=Z=\operatorname{diag}(1,-1)$ and all other edges identity. The basin splits into two algebraic sectors. One extra local test swapping the two memory coordinates generates $M_2$ together with $Z$ and removes the obstruction there. This is a model of a retained register on actual arrows. No such memory was part of GA-46. The same control shows why a rank-two qubit or an added arithmetic successor cannot silently enter a scalar-center proof.

## UA-03. A weighted energy detecting the full commutant

Take constant rank $r$, a full-support vertex probability $\omega$ and strictly positive edge weights $a_e$ with incoming plus outgoing weight at $x$ at most $c\omega_x$. With no local tests define on $\ell^2(\omega;M_r)$ in Hilbert–Schmidt norm
$$
\mathcal E(B)=\sum_{e:x\to y} a_e\|B_y-U_eB_xU_e^*\|_{\rm HS}^2 .
$$
The form is bounded by $2c\|B\|^2$. Its positive operator $L$ has nullspace exactly the **weighted Hilbert completion** of the commutant in UA-02. Indeed zero means transport on every edge. The root values must commute with all holonomies and can be chosen independently with $\sum_\Gamma\omega(\Gamma)\|B_{\Gamma}\|_{\rm HS}^2<\infty$. The bounded families are dense by truncation. With local tests require commutation with each test and its adjoint at that vertex, e.g. add positively weighted squared commutators with summably controlled norm. The same argument applies.

The zero-mode projection transports each $B_x$ to the root, takes the $\omega$-conditional average within the component, projects in Hilbert–Schmidt norm onto $\mathcal B_\Gamma'$, and transports back. This follows by least squares on each constant-root subspace. It equals the strong limit of $\exp(-tL)$ by the spectral theorem. At rank one this is GA-47. For the weighted positive Collatz graph take $a_x=\omega_x=1/[x(x+1)]$. Each of at most two predecessors of $y$ is at least $y/3$, giving $c\le19$. The adjoint action here detects operators commuting with memory transport. On vectors the corresponding vector Laplacian would only detect fixed vectors. A scalar loop $-I$ has no fixed vector yet fixes **every** memory operator by conjugation.

Classical context includes [Bandeira, Singer and Spielman, graph connection Laplacian](https://arxiv.org/abs/1204.3873) and [Holbrook, Kribs and Laflamme, noise commutants](https://arxiv.org/abs/quant-ph/0402056). No spectral gap or quantum error-correction protocol is assumed.

## UA-04. Two boundaries of the graph theorem

On $L^2(X,\mu)$ for a probability space with all bounded multipliers and a measure-preserving map $T$, form $W^*(L^\infty,U_T)$ with $U_T f=f\circ T$. Anything commuting with the multipliers is itself multiplication by its value on $1$, first on bounded test functions and then by density. The multiplier is essentially bounded by testing indicators. Commutation with $U_T$ forces $g=g\circ T$ a.e. by evaluation on $1$. Conversely the equality also holds for $\bar g$, so gives commutation with the adjoint. Thus commutant and center equal the invariant measurable algebra. For an irrational rotation the nonconstant Fourier coefficients of such a function vanish by the rotation phases. The algebra acts irreducibly by the bicommutant theorem even though every point orbit is countable in an uncountable circle. Orbit counting fails here.

On a finite-dimensional system with unital Heisenberg channel $\Phi(A)=\sum K_i^* A K_i$ and a faithful invariant state, the fixed operators equal $\{K_i,K_i^*\}'$. Indeed for fixed $A$,
$$
\sum_i(AK_i-K_iA)^*(AK_i-K_iA)=\Phi(A^*A)-A^*A.
$$
Its expectation is zero and faithfulness kills every summand. Use $A^*$ too. The converse follows by unitality. This is a fixed-observable statement, separate from giving an observer operational access to each Kraus label. Without faithfulness use a classical chain with states 0,1 absorbing and 2 jumping equally to them. Implement edges by $K_{y x}=\sqrt{p(y\mid x)}|y\rangle\langle x|$. The fixed diagonal $(0,1,1/2)$ fails to commute with the edge from 2 to 0. The support graph is connected. Thus even scalar harmonic observables can exceed edgewise constants.

## UA-05. An arithmetic test on connected observers

Here is a quantitative bridge between GA-46 and GA-47 with a different aperture from the Dirichlet and Neumann height cutoffs of RCX-04. Let $T_a(n)=n/2$ on even inputs and $(a n+1)/2$ on odd ones, odd $a\ge3$. Use $a=3$ for the source and $5$ only as mutation. Put $\omega_n=1/[n(n+1)]$ and $M=2^m$, $m\ge1$. Keep the actual one-edge law pushed onto the residues $[n]_M$ (use representatives $1,\ldots,M$). Its quadratic form on tests and the unnormalized dipole cost for $1<x\le M$ are
$$
E_m(f)=\sum_{n\ge1}\omega_n|f([n]_M)-f([T_a n]_M)|^2,\quad
R_m(x)=\left(\min_{f(x)=1,\, f(1)=0} E_m(f)\right)^{-1}.
$$
Use real tests throughout. If $H_m$ is the matrix of $E_m$, this is $J_{H_m}(|x\rangle-|1\rangle)$ by UC-03 duality, shifting and scaling the test. No factor $1/2$ here. A finer matrix pushes to the coarser one by summing residues on both legs, because pulling back the coarse test gives identical edge differences for each actual input. The coarse apparatus has no right to choose a preferred inverse branch. The matrix describes the paired edge law, not a claim that the actual projected orbit is Markov.

**Every one of these graphs is strongly connected.** The proof of the parity bijection in UA-01 uses only oddness of $a$. An edge on length-$m$ words removes the first bit and appends either new bit, both realized by a positive input through length $m+1$. Appending any target word produces a path. The consecutive edges of a quotient path need not be the consecutive edges of the selected $x$.

**Yet a disconnected source is expensive.** Define
$$
h=\left\lfloor(2M-1)/a\right\rfloor,\qquad
\kappa(x)=\inf_{0\le f\le1,\ f(x)=1,\ f(1)=0}
\sum_{n\ge1}\omega_n |f(n)-f(T_a n)|^2 .
$$
Then for every $M\ge x$,
$$
0\le R_m(x)^{-1}-\kappa(x)\le \frac1{h+1},\qquad
R_m(x)<h+1\ \Longrightarrow\
x\ \text{and }1\ \text{are connected within }[1,M].
$$
**Proof.** Lifting a residue test gives a true test. Clipping to $[0,1]$ does not increase energy. Conversely restrict a true clipped test to $1,\ldots,M$ and extend periodically. Edges with $n\le h$ are untouched since $T_a n\le M$. The remaining energy can increase by at most $\sum_{n>h}\omega_n=1/(h+1)$. Take infima. If the induced graph on $[1,M]$ disconnects $x$ from 1, extend the indicator of the induced component of $x$ periodically. Its energy is at most the same tail, proving the strict certificate.

If a true finite path connects the points, weighted Cauchy–Schwarz along a simple path gives $\kappa(x)\ge1/\sum_{e\text{ on path}}\omega_e^{-1}>0$. Otherwise the component indicator costs zero. Nested tests imply $R_m\uparrow1/\kappa$ in the extended sense. Thus for each fixed source there is a dichotomy, **bounded** or **at least $h+1$ at every aperture containing it**. For $a=3$ the bounded case is exactly capture, since the component of 1 is its basin. Equivalently a subsequence $R_m(x)=o(2^m)$ suffices. A single strict certificate is enough, and all captured sources eventually have one. For the full functional graph an induced path to the cycle also certifies that the trajectory stays in that height range until capture, by following orientations toward the cycle. The argument needs the cycle present in the range for that extra interpretation, automatic here for $a=3$.

This produces an exact series of nonnegative joint costs. With dipoles $d_j$ at each level and $L_j$ the UC-03 lift from $j$ to $j+1$,
$$
R_k(x)=R_m(x)+\sum_{j=m}^{k-1}
  J_{H_{j+1}}(d_{j+1}-L_j d_j).
$$
This is the inverse-action counterpart of a nested Haar ledger. Each lift uses the actual joint conductances. A putative disconnected source must accumulate at least $h_k+1-R_m(x)$ over those refinements despite finite-level connectivity. This is different from a normalized fair-word law or the geometric time averaging of NX-03. It is still an equivalent obstruction. There is no derived estimate suppressing that accumulation for every positive $x$.

## UA-06. Finite evaluation without a favorable tail assumption

To compute rational brackets, sum $E_m$ only through $2MK$ inputs, integer $K\ge1$, obtaining $E_{m,K}$ and $R_{m,K}$. Both endpoints of an edge repeat modulo $M$ with period $2M$, so the first period already gives all transitions. Each residue $r=1,\ldots,2M$ loses weight at most
$$
\sum_{k\ge K}\omega_{r+2Mk}\le
\frac{1}{4M^2}\left(\frac1{K^2}+\frac1K\right).
$$
Compare to $\omega_r\ge1/[2M(2M+1)]$ in the first period. With $\eta=(1+1/(2M))(K^{-2}+K^{-1})$ this gives
$$
E_{m,K}\le E_m\le(1+\eta)E_{m,K},\qquad
R_{m,K}/(1+\eta)\le R_m\le R_{m,K}.
$$
There is also the additive reciprocal bracket $0\le 1/R_m-1/R_{m,K}\le1/(2MK+1)$ by clipping. The strict height certificate works with the rational **upper** bound $R_{m,K}$. A failed certificate at finite height is ambiguous. This test is not advertised as a faster iteration algorithm.

**An explicit scale after capture.** For $a=3$ and $x>1$ reaching the cycle, let $b$ be its first vertex there. Put
$$
S_x=\sum_{n\text{ before }b} n(n+1)+\frac32\mathbf 1_{b=2}.
$$
The sum is along the actual path. Once $M$ contains the path, the unit current along that path to $b$, splitting over the two oppositely directed root edges in proportion to their conductances if $b=2$, has energy $S_x$. Here $1/(\omega_1+\omega_2)=3/2$. More directly, write $f(x)-f(1)$ as the telescoping sum through $b$ and use weighted Cauchy–Schwarz with that parallel conductance. All these terms already occur in the first $2M$ inputs. Thus $R_{m,K}\le S_x$ for **every** $K\ge1$ at such a height. The strict certificate is guaranteed once $h+1>S_x$. For $x=4$ this costs $20+3/2$, below 22 at $M=32$. This bound depends on a known path and cannot serve as the missing prior estimate.

**Executed exact checks.** Python with SymPy on $M=2,4,8,16,32$, $K=1,2,4$, both multipliers, all $2\le x\le M$ gave 114 finite comparisons. All 13 strict $K=4$ certificates had an independent induced-graph connection. The rational upper bound for $x=3$ at $M=8$ lies between 25 and 26 despite an actual connection there, displaying the deliberate one-sidedness. For $x=27$ at $M=32$ it lies between 513 and 514. At the same aperture the $5x+1$ control $13$ gives a value between 129 and 130. These numbers are about the finite truncations. Matrix word closure, commutant equations and zero energy were computed separately for the two-vertex memory controls. The commutant dimensions were 4 for flat and scalar-minus, 2 for split and 1 for repaired. They share input data and are consistency tests.

**Hostile controls and next probe.** The $5x+1$ cycle $13,33,83,208,104,52,26$ is disjoint from $1,3,8,4,2$. Every parity quotient is connected for both multipliers. A criterion based only on finite connectivity gives a false positive. The cost bound instead rejects that mutation for every $M\ge13$. Declaring $x=M+1$ equal to the root by its residue would fail the stipulated aperture. The [probe](probes/unitatis_observer.py) checks exact rational matrices, bracket direction, finite reachability, holonomy and observer controls. [Raw output](probes/unitatis_observer.json) records finite cases. A sufficiently cheap feasible unit flow from the **literal** residue of each fixed seed to 1, including sources with arbitrarily long rising words, would change the verdict. No construction of such flows below threshold for all seeds is claimed.

