# CR-05–06. A fractal atlas of the carrier and its hidden transition dynamics

## CR-05 — Solenoid charts, address coverage, and a real causal sweep

Use the inherited real/2-adic carrier Sigma=(R × Q_2)/diag Z[1/2], with same-sign quotient. Every point has a unique representative (x,z) in [0,1) × Z_2, with the appropriate boundary gluing. Haar in this chart is Lebesgue × normalized 2-adic Haar. For L=2^k define C_(i,j)=[i/L,(i+1)/L) × (j+L Z_2), 0<=i,j<L. Each cell has mass L^-2. Refining from L to 2L, real addresses become 2i or 2i+1 and 2-adic addresses j or j+L. These are genuine nested partitions, increasing to the measurable carrier algebra. To draw the address square with nested Euclidean subdivisions, use the bit-reversal of the k low bits of j as the vertical coordinate. It is the *digits* that refine coherently, not the ordinary integer ordering of 2-adic residues.

Hilbert traversal of these finite labels visits every cell; its Euclidean edge count is not a metric length in the solenoid. In particular, there is **no continuous interval curve onto Sigma**. A continuous path starting in one path component stays in it. In a local product chart of the solenoid the 2-adic coordinate of a continuous path is constant, since Z_2 is totally disconnected. A finite chain of such charts along a compact parameter interval allows changes of the canonical z only by integers at crossings of the real seam. Thus every path stays on a real leaf whose canonical z values belong to z_0+Z, a countable subset of Z_2. There are uncountably many leaves. Equivalently lift the path along the real coordinate to a continuous real parameter with fixed transverse label. The finite Hilbert atlas does not make a continuous physical Peano curve in this carrier.

There is, however, a completely explicit **exhaustive finite leaf sweep**. On the real leaf [t,0], t=(d+1/2)/L for d=0,...,L²-1, write d=nL+i. The canonical representative is ((i+1/2)/L,-n). Its coarse cell is (i,-n mod L). Every cell occurs exactly once; time increments in the declared real-leaf parameter are 1/L and the total excursion approaches L. This is a native real-flow reference scan with exact finite Haar quadrature of cell functions. It is not the actual forced BBP orbit or a physical observer traveling in a known metric. A continuous leaf walk that visits all L residue labels at a prescribed fixed real coordinate needs real excursion at least L-1, because the L corresponding integer shifts must be distinct. Thus changing the transverse resolution carries a real leaf-excursion cost in this specific probe model, despite a compact carrier. The reference trajectory becomes dense; coverage of cells is not proof of access to all hidden dynamics.

## CR-06 — Exact transition tomography from the same forced source

The BBP rational r is 2-integral (combined denominator odd). The source map is the inherited affine automorphism

\[
F_r([x,z])=[b x+r,b z+r],\quad b=16,
\]
\[
x'=b x+r-c,\quad z'=b z+r-c,\quad c=\lfloor b x+r\rfloor.
\]

It preserves Haar: multiplication by 2^4 is an automorphism of the diagonal quotient with inverse multiplication by 2^-4; translation preserves Haar. A product of actual source steps has multiplier b^s and literal affine forcing sum, so this also holds for longer fixed paths.

For a cell at resolution L, assume initial state distributed uniformly within that cell, with source chart fixed. Let r=a/d in lowest terms, d odd, and B=16^s for a fixed s-step affine path. Scale the real coordinate to y=L(Bx+r). It is uniform on [B i+L r,B i+L r+B). For each integer v intersecting this interval, the target cell is

\[
i'=v\bmod L,\qquad j'=(Bj+r\bmod L-\lfloor v/L\rfloor)\bmod L .
\]

The notation r mod L means a d^-1 mod L, not an integer approximation. The exact transition weight is

\[
\frac{\big[\min(Bid+La+Bd,(v+1)d)-\max(Bid+La,vd)\big]_+}{Bd}.
\]

Sum weights if several v give the same target. This directly constructs the finite Markov matrix of the Haar-conditional carrier response, using *no selected phase samples*. Rows sum to one from interval length; columns sum to one by Haar preservation and equal-mass cells. The displayed formula applies with arbitrary integer B=16^s and rational 2-integral path forcing. It is a conditional response kernel, not a claim the deterministic orbit is a stochastic Markov chain at every finite resolution.

A complete reference atlas plus repeated lawful cell-conditional input/output probes (or exact mathematical evaluation of F_r) determines these matrix elements. Since nested cells generate the measurable algebra, let P_k be conditional expectation onto cell functions, U_r f=f∘F_r the Koopman unitary on L²(Haar). P_k->I strongly. Thus P_k U_r P_k->U_r strongly by boundedness and triangle inequality, and for any fixed finite word the product of compressed operators converges strongly to the full ordered product. The use of a fixed word before taking k to infinity is essential. It proves a precise *operator reconstruction* from the cofinal atlas, not uniform accuracy for unbounded time, and not physical access to conditional Haar states. Refinement of the joint input-output law is exact: a coarse input cell is the disjoint equal-mass union of four fine cells; sum fine output probabilities and average the four rows. Our exact probe verifies this identity.

### Round-trip loss and apparent holonomy

For any unitary U, projection P, and psi in ran P,

\[
\langle\psi,(I-PU^*PUP)\psi\rangle
=\|(I-P)U\psi\|^2.
\]

Here I denotes identity on ran P. This is nonnegative: forward propagation then an intermediate finite-resolution observation then backward propagation is an incomplete categorical return. The positive defect is exactly the energy in the deleted part, not new fundamental curvature. For two unitaries U,V on the same marked carrier,

\[
P U V P-P U P V P=P U(I-P)V P.
\]

Its matrix elements are hidden inter-step paths. If UV=VU, the compressed commutator equals PV(I-P)UP-PU(I-P)VP. In particular two true commuting routes can appear not to commute after projection. For general noncommuting routes compare against P(UV-VU)P before attributing a defect to actual dynamics. Each term converges strongly to zero for fixed routes under cofinal refinement. The analogous finite-dimensional density-map statement requires an explicitly declared instrument, not identification of conditional expectation with arbitrary physical collapse.

The conditional-energy ledger is E_k=||P_k f||² with E_(k+1)-E_k=||(P_(k+1)-P_k)f||² and E_infty=||f||². This measures where a chosen observable becomes accessible. For an infinite family of f_N, strong convergence for each fixed f_N gives no uniform control of E_k in N; high-frequency states provide counterexamples. The true selected signed phase needs its own estimate.

### Exact source countercontrol

Using literal r(1),r(2), compare direct two-step affine transition with the product of the two one-step coarse matrices. For L=4,8,16 the exact matrices agree in this finite test. At L=32 every one of the 1,024 rows differs, with maximum row L¹ difference approximately 0.04642348392348392 (rational mismatch tested exactly; decimal diagnostic only). It is not a proof of persistent defect at every larger k, and in particular does not contradict strong operator convergence on a fixed test vector. It demonstrates the cost of forgetting intra-cell information in an actual source-dependent composition.

This is the clean distinction for a Susskind-style ER=EPR extension: complete coordinate transport is flat as a change of basis; reduction across computational seams can have a measurable positive return defect even without underlying curvature; an intrinsic geometric effect requires an independently derived interaction law and stress/metric response. A graph of compressed knowledge states can be a legitimate information geometry without being an Einstein spacetime. PONTIS has a native two-sided classical geometry and compatible fixed-background field state; identification with the above operator ledger remains OPEN. No extra causal path is supplied by entanglement alone.
