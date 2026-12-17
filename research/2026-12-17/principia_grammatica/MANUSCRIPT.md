# PRINCIPIA GRAMMATICA
## The grounded grammar, spectral computation and the cost of a coupled observer

### 0. Steelman and correspondence

The author uses Norm Macdonald's moth joke as a motivating example of preserving a generative structure while adapting a performance to a situation. This is the author's reading of the craft, not a verified claim about what a performer remembered, the script, or what was improvised. The important distinction is between a history that actually happened and a lawfully constructible alternative history with the same relevant invariant.

A forward computation records chronological transitions, a reciprocal representation expresses relationships across those transitions, and a grounded observer must certify that both refer to one realized carrier. Turing/von Neumann and Shannon/Fourier suggest the two descriptions; Newton/Archimedes and Maxwell are analogies in organization, not identities of mathematical theories. We ask for a minimum-cost observer under explicitly declared tasks, languages, information sources and execution budgets, not for a new universal constant or a shortest universal program.

Classical anchors (not priority claims): Turing, [On Computable Numbers (1936)](https://cs.stanford.edu/people/trevisan/cs172-07/turing36.pdf); Shannon, [A Mathematical Theory of Communication (1948)](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf); Witsenhausen, [The zero-error side information problem and chromatic numbers (1976)](https://doi.org/10.1109/TIT.1976.1055607); Donoho and Stark, [Uncertainty Principles and Signal Recovery (1989)](https://doi.org/10.1137/0149053). The finite support proof below is self-contained. The novelty question concerns the particular joint observer and operational cost contract, not these classical methods.

### I. Typed carrier and grounded generation

Let $W$ be a finite set of marked source states or complete traces, $C$ a finite set of operational contexts with legal domains $W_c$, and $L_c$ a finite language of candidate expressions or actions. For each $w\in W_c$, define a nonempty acceptance set $A_c(w)\subseteq L_c$. This is the independently specified *grounding* contract: meaning, correctness, action effectiveness or an invariant under alternative histories, depending on the task. It is not inferred just from the grammar generating an expression. An empty acceptance set is a separate infeasibility verdict. A missing physical probe is not an empty set.

An encoder $m:W\to M$ is the retained grammar state (including parameters and any residual). A lawful contact $z_c:W_c\to Z_c$ is actually acquired in context $c$, possibly constant. A decoder $d_c:M\times Z_c\to L_c$ may use the declared language and shared toolkit. The grammar alone is not knowledge; the object of study is the successful coupling

```math
d_c(m(w),z_c(w))\in A_c(w) \qquad (w\in W_c).
```

When a generator is stochastic, a zero-error contract requires every output it assigns positive probability to lie in the allowed set. We use deterministic encoders and decoders here. If a user demands replay of a literal historical artefact, $A_c(w)$ is singleton (or a separately declared exact serialization class); if the user demands an invariant such as a valid proof with stated hypotheses, it can have many elements. Do not confuse the latter with exact historical recovery.

The corresponding SUCC report is the actual marked sequence of observations, generator steps and outputs; FUCC is a declared reciprocal relation or decoder on that **same** mark, not a second independent sample. At the encoding aperture take $s_c(w)=(c,z_c(w))$ and $f_c(w)=m(w)$ (a retained code obtained through the specified history). CUCC is the realized image $\{(s_c(w),f_c(w)):w\in W_c\}$ with honest acquisition times and legal domains. No off-support combination of code from one world and contact from another is warranted. A decoder is a constructed converse, not automatically an inverse of the raw history.

An objective observer relative to the declared tests can recover their entire joint quotient; the least stored code for the next task may exploit contacts not yet acquired. These are separate objects. A grammar accessed by formerly unavailable tools may become more useful without its resident bytes changing. Pricing this requires the tool and fresh observation, not a claim of free information.

### GRAT-01 · Grounded fiber theorem (PROVED LOCAL)

For a fixed encoder $m$ and contact $z_c$, a decoder meeting the above contract exists for all lawful states iff every realized fiber has common acceptance:

```math
\bigcap_{w\in W_c:\ m(w)=a,\ z_c(w)=b} A_c(w)\ne\varnothing.
```

**Proof.** Necessity: the one decoder output on $(a,b)$ must belong to every acceptance set. Sufficiency: select any member of each nonempty finite intersection; define the decoder arbitrarily on unrealized pairs. For singleton targets $t_c(w)$ this says the target must be constant on each realized fiber, the familiar factorization condition. The proof is not a complexity guarantee; the selection can be expensive.

**GRAT-02 · Optimal memory alphabet (PROVED LOCAL; Witsenhausen-type specialization).** Assume all $A_c(w)=\{t_c(w)\}$. Put an edge between two source states if there exists a context legal for both in which their $z_c$ agree and their $t_c$ differ. A common memory encoding is feasible iff it properly colors this conflict graph. Thus the minimum number of possible stored states is its chromatic number and the minimum common fixed-width binary memory length is the ceiling of its base-2 logarithm (for a nonempty finite source).

Proof: an edge cannot share a color by GRAT-01. Conversely a proper coloring makes every target constant on every realized color/contact fiber, so GRAT-01 constructs decoders. This minimizes alphabet size, **not** the sum of decoder description lengths, computational cost, entropy under a source law, or variable-length codes. Color search itself can be hard.

For general acceptance sets, the correct obstruction is a hypergraph: for each shared context/contact take every inclusion-minimal nonempty collection of states with empty acceptance intersection. A memory assignment is feasible iff no such hyperedge is monochromatic. The proof is the same finite intersection argument. Pairwise compatibility is insufficient: the sets {a,b}, {b,c}, {a,c} intersect pairwise yet have empty total intersection. A graph-only test would incorrectly certify a one-state grammar.

### GRAT-03 · An exact contact-assisted arithmetic code (PROVED LOCAL)

Let $W=(\mathbb Z/q\mathbb Z)^2$, $q\ge2$, with two alternative contexts. In context one, the contact is $v$ and target $u$; in context two contact is $u$ and target $v$. Define the grammar state $m=u+v\pmod q$.

Each target is recovered by subtraction of the actual contact. There are exactly $q$ memory states, and fewer are impossible: fix $v$, vary $u$, and all $q$ states must have different codes. With both contacts erased, both targets must be recoverable solely from $m$; $q^2$ distinct source states require $q^2$ different codes. The conditional memory saving is exact. The erased bit of information was acquired via a context, not conjured out of the grammar.

A wrong-source contact changes the reconstructed coordinate despite the valid algebra. E.g. $q=3,(u,v)=(1,2)$ gives code 0; feeding $v'=1$ yields 2 instead of 1. The CUCC source mark is load-bearing. The same construction works in any finite group by retaining the ordered product; the operation need not be commutative, but left and right decoding must respect orientation.

### II. Chronology and spectrum: conservation before compression

Let the complete finite chronological representation be $|x\rangle\in\mathbb C^N$, a vector of authenticated samples of a declared observable on one execution. The samples alone need not identify the full trace: two programs can share their outputs. If exact history is required, include each required state, transition and clock in the mark. Let $U$ be a specified unitary representation change with a fixed encoding and inverse, here the normalized discrete Fourier transform on $\mathbb Z/N\mathbb Z$.

```math
\widehat x_k=(Ux)_k=N^{-1/2}\sum_{n=0}^{N-1}x_n\exp(-2\pi i kn/N).
```

Take $S(w)=x$ and $F(w)=Ux$. The realized CUCC image is the graph of $U$ on realized source reports. For finite-support source laws, Shannon entropy of the complete labels $X$ and $UX$ is identical because a bijection permutes their probabilities. Also $I(X;UX\mid X)=0$. These are label entropies of discrete random variables (not differential entropy, not sums of marginal coordinate entropies). If the same description language has a fixed computable forward and inverse compiler on exact finite serializations, shortest self-delimiting description lengths differ by at most fixed compiler overhead: append the fixed translation to a shortest source description, and prove the reverse bound similarly. No computable optimizer for arbitrary programs is supplied.

**GRAT-04 (PROVED LOCAL).** Exact invertible recoding creates no intrinsic source information; it can nevertheless change sparsity, computational cost, precision, routing, or the code length achieved by a *restricted* encoder. A complete exact Fourier representation cannot be said to compress arbitrary traces simply because it is a spectrum. If the spectral report is instead a lossy correlation (e.g. magnitude or autocorrelation), its inverse fibers must be checked: a shifted impulse has the same Fourier magnitudes as the original. Phase alone may also omit relevant marks. A fresh correctly coupled reciprocal measurement can split an alias class, whereas a deterministic recoding of the same incomplete report cannot.

### GRAT-05 · Cyclic spectral uncertainty and sharp extremal families (PROVED LOCAL, classical)

Write $s$ and $f$ for the number of nonzero coefficients of a nonzero vector in the chronological and normalized DFT bases respectively. Then

```math
sf\ge N.
```

Proof: by the triangle inequality and Cauchy–Schwarz, every spectral coefficient has magnitude at most $\sqrt{s/N}\|x\|_2$. Unitarity then gives $\|x\|_2^2=\|Ux\|_2^2\le fs\|x\|_2^2/N$. Divide by the nonzero norm. If $H$ is a subgroup of $\mathbb Z/N\mathbb Z$ of size $d$, the indicator has support $d$ and its transform is zero outside the annihilator of size $N/d$: sum the geometric series over the generator. It saturates the bound. Multiplication by a character or translation preserves the two support counts.

The roots of unity here are forced by the **declared cyclic transport** $T|n\rangle=|n+1\pmod N\rangle$. The characters are eigenvectors, and $T^N=I$ forces every eigenvalue's $N$th power to equal one. In a truncated causal chain with absorbing zero-vector boundary, $T^N=0$, every eigenvalue is zero; no cyclic conclusion follows. For arbitrary computation even this finite clock may be only an externally chosen window, not its intrinsic recurrence. Roots of unity do not by themselves imply cheap descriptions.

Two extreme vectors: impulse $(1,0,\ldots)$ has $(s,f)=(1,N)$; constant nonzero vector has $(N,1)$. A dense rational vector can have $(N,N)$, e.g. for any $N\ge2$, $x=\mathbf1+e_0$. In the prime case $p>2$, the chirp $x_n=\exp(2\pi i n^2/p)$ has $(p,p)$ as well, with all original coefficients unit modulus and normalized Fourier coefficients unit modulus. Indeed for the unnormalized sum $G_k$, compute

```math
|G_k|^2=\sum_{h=0}^{p-1}\exp(2\pi i(h^2-kh)/p)
\sum_{m=0}^{p-1}\exp(2\pi i(2hm)/p)=p.
```

The inner sum vanishes for $h\ne0$ because 2 is invertible modulo $p$. This is symmetry and full support, not an incompressibility proof: the chirp has a short arithmetic generator.

### GRAT-06 · Mixed dictionary can beat both pure bases (PROVED LOCAL)

Take $N\ge3$ and let $D$ be the union of the standard basis and normalized Fourier basis, with sides tagged. For $x=\mathbf1+e_0$, $s=f=N$: Fourier coefficient at zero is $(N+1)/\sqrt N$, and at every other frequency is $1/\sqrt N$. Yet

```math
|x\rangle=|0\rangle+\sqrt N\,|\widehat0\rangle.
```

Here $|\widehat0\rangle=N^{-1/2}\mathbf1$ denotes the zero-frequency basis vector *in chronology space* (not the transformed coefficient vector). Exactly two dictionary atoms suffice and one cannot: a standard atom has support one; any nonzero multiple of a Fourier atom has constant magnitude across coordinates, but $x$ has magnitudes 2 and 1. Hence the mixed atom cost strictly beats the pure support costs. At $N=2$ the two atom count merely ties them. This supplies the author's proposed joint improvement in one precise coding model.

The dictionary and generator are pre-shared. If addresses, coefficients, codebook, value precision and execution are charged, the bit or wall-time ranking can change. E.g. under a cost of one per chronological atom and five per spectral atom, for $N=3$ the all-chronological description costs three while the displayed mixed description costs six. A universal cost reduction is REFUTED by this declared rival. For arbitrary models the perfect compression may be a short imperative program, not a sparse vector. Counting complexity types is not interchangeable.

### GRAT-14 · Explicit optimal bit code on a root-of-unity family (PROVED LOCAL)

The preceding mixed dictionary results use atom counts. Here is a separate finite model with actual exact bit lengths, a pre-shared decoder, and a cardinality lower bound.

Work over $\mathbb F_{17}$ on a 16-tick clock. The element 3 has order 16: $3^8=-1$ and $3^{16}=1$ in this field. Thus $\zeta=3$ supplies exact roots of unity and the unnormalized DFT with entries $\zeta^{-jk}$ is invertible; the inverse uses $16^{-1}$ and opposite powers, as follows from the finite geometric sum. This is a different field from the complex Hilbert DFT; no metric unitarity is asserted here.

Take the source family $x=c\mathbf1+a e_i$, with $i\in\{0,\dots,15\}$, $c\in\mathbb F_{17}^*$, and $a\notin\{0,c,-c\}$. There are $16\cdot16\cdot14=3584$ distinct sources: the repeated background identifies $c$, the unique differing address identifies $i$, and the difference identifies $a$.

All 16 chronological coefficients are nonzero; all 16 spectral coefficients are nonzero, because the zero mode is $a+16c=a-c$ and each nonzero mode is $a\zeta^{-ki}$. A declared raw dense serialization costs 80 bits (16 slots of five bits for the 17 field elements), in either pure basis.

Encode the marked family by three four-bit digits: $i$, the index of $c$ among its sixteen positive residues, and the index of $a$ among the fourteen allowed residues for that $c$. The decoder regenerates the background and exceptional coordinate, rejecting the two unused indices at every $c$. The cost is twelve bits. No fixed-width lossless family code can use eleven because $3584>2^{11}$. Hence twelve is **optimal** under the declared pre-shared family and fixed-width contract. If supporting all possible vectors with a raw fallback, a separate one-bit mode mark yields a 13-bit family branch and an 81-bit raw branch.

This is a literal exact bit saving over the unstructured dense formats, not just a count of coefficients. An efficient chronological program or spectral encoder may exploit the same family and attain the same twelve-bit bound; it would be wrong to claim that only a mixed dictionary can do so. The family/decoder/compiler, field and clock are part of the shared contract and must be charged if not already available. Outside this source family the code is not complete. This is a realized optimal family, not a universal compression algorithm.

### GRAT-10 · A computation's temporal and relational spectra (PROVED LOCAL)

The DFT of an output vector is not yet the relational representation of the *entire* computation. To make the stronger intuition precise, fix a marked finite execution of length $N$ and a declared feature map from each event/state to a vector $h_t$ in a finite-dimensional complex inner-product space $H$ of dimension $d$. The feature map must preserve the observations demanded by the grounding contract. Store the chronology as the column matrix $A=(h_0,\ldots,h_{N-1})$, or equivalently the history vector

```math
|\Psi\rangle=\sum_{t=0}^{N-1}|t\rangle\otimes|h_t\rangle.
```

This is a mathematical representation, not a physical quantum history state. SUCC reads the time-indexed columns; FUCC can read the all-time coupling kernel $G=A^*A$, with $G_{st}=\langle h_s,h_t\rangle$. The corresponding feature-side kernel is $K=AA^*$. Both are PSD, and their nonzero spectra agree including multiplicity. Proof: for $Gv=\lambda v$ with $\lambda>0$, $Av\ne0$ and $KAv=\lambda Av$; the inverse between the eigenspaces is $A^*/\lambda$. Diagonalization yields orthonormal singular frames. Writing $A=\sum_{j=1}^r\sigma_j u_jv_j^*$, the occupied temporal and feature sectors have the same rank $r$ and the squared singular values are their shared nonzero spectral intensities.

A time basis rotation $U$ sends $A$ to $AU$, $G$ to $U^*GU$, leaves $K$ unchanged, and preserves the nonzero spectra. The spectrum is an invariant of the declared feature decomposition under such rotations; its numerical eigenvalues do not specify the temporal frame.

**Sharp information boundary.** If $A^*A=B^*B$, the assignment $Ax\mapsto Bx$ is a well-defined isometry of their image spaces: a zero difference has norm squared $x^*A^*Ax=x^*B^*Bx$, and inner products are preserved by the same identity. Thus the full Gram kernel recovers the embedded vectors only up to an isometry unless the feature frame is independently anchored. For instance, two histories with onehot feature columns for states a,b,a,b and b,a,b,a have identical Gram kernels but opposite semantic labels. Even the full Gram can miss a source distinction. More drastically a,b,a,b and a,a,b,b have different Gram kernels and equal spectra (each state occurs twice, giving two nonzero eigenvalues of 2). Eigenvalues alone forget the arrangement of couplings. In a physical/logical carrier the allowable isometries may be much smaller than the entire unitary group.

**Exact best rank cost (classical finite SVD).** Sort the singular values $\sigma_1\ge\cdots\ge\sigma_r>0$. Every matrix $B$ of rank at most $k$ obeys

```math
\|A-B\|_{\rm F}^2\ge\sum_{j>k}\sigma_j^2,
```

with equality for the truncated sum through $k$. To see this, let $P$ project onto the image of $B$. The residual norm squared is at least $\|(I-P)A\|_{\rm F}^2=\mathrm{Tr}(K)-\mathrm{Tr}(PK)$. In the eigenbasis of $K$, $\mathrm{Tr}(PK)=\sum_j\sigma_j^2\langle u_j,Pu_j\rangle$. The weights lie in $[0,1]$ and their sum is at most $k$ over the nonzero sector. Moving mass to the largest singular values upper bounds the trace by their sum. The truncated singular matrix attains the bound. This proof also covers $k\ge r$ with zero residual.

Consequently the optimum rank for a specified Frobenius error budget is determined by spectral tail energy. For exact recovery it is rank $r$. A factorization with $r(d+N)$ complex scalars instead of $dN$ may save dense storage if the inequality is favorable, but orthonormal frames, precision, sparse/program alternatives, and compression of the actual marks must all be charged. Continuous-valued vectors may need infinite exact bit descriptions. A minimum-rank approximation can violate a discrete transition, erase a rare event with low amplitude, or break a critical semantic constraint; legality and task validation must be separately enforced. The feature kernel is not automatically a model of causal influence rather than similarity. Derive the feature map and lawful time transport from the carrier before assigning physical meaning.

This is the strongest current literal version of the author's “spectra of computation”: a paired time-feature description of the same marked history, with a provably invariant shared spectral ledger and an explicitly paid loss for ranked compression. The CUCC observer must retain the frames and grounding marks needed for the actual task. Its optimum depends on the spectrum **and** on the information those frames carry.

### III. What can actually follow the energy–momentum shape?

Relativistic mass shells are not imported. The proposal is to derive an operational cost geometry and then ask what shape its admissible family has. We distinguish three types of geometry, because they answer different questions.

**GRAT-07 · Discrete description frontier (PROVED LOCAL).** Fix a task and a finite nonempty family $D$ of *verified* descriptions, with comparable nonnegative costs $(a_d,b_d)$ (e.g. chronology storage/decoding vs reciprocal contact/decoding, independently metered). Let $J_\lambda(d)=(1-\lambda)a_d+\lambda b_d$, $0\le\lambda\le1$. The minimum over $D$ is a concave piecewise-linear function of $\lambda$, because affine functions have a concave lower envelope. For positive weights all minimizers are nondominated; if one description is cheaper in both, it wins against the dominated one. Equal costs may tie all weights. Some Pareto descriptions are unsupported: $(1,5),(4,4),(5,1)$ are all nondominated but the middle always costs four, while one endpoint costs at most three. Thus no prescribed one-parameter interpolation can recover every optimal description for every operational objective. Convexifying corresponds to an explicitly allowed mixture of descriptions and their average costs, not a new realized trace.

Define the CUCC cost envelope as the nondominated *authenticated* descriptions, not a mere midpoint on a line. An optimization instance needs its codebook, source marks, grammar/residual storage, new contact, reconstruction and validation cost, and stopping/error tolerance. Distinct units must not be combined without a declared calibration. Minimization over all unbounded Turing programs need not be decidable; the finite family theorem does not address that search.

**GRAT-08 · Correlated reconstruction and the quadratic ledger (PROVED LOCAL).** Let two scalar unbiased estimators of the *same marked target* have centered errors $e_S,e_F$, finite second moments $a=E[e_S^2], b=E[e_F^2], c=E[e_Se_F]$. Their covariance matrix is PSD; in particular $c^2\le ab$. For the mixed report with weight $t$ on F, its error is

```math
Q(t)=a(1-t)^2+2ct(1-t)+bt^2.
```

Set $D=a+b-2c=E[(e_S-e_F)^2]\ge0$. For $D>0$, completing the square gives

```math
t_*=(a-c)/D,\qquad
Q(t)= (ab-c^2)/D+D(t-t_*)^2.
```

The constrained minimizer on $[0,1]$ is $t_*$ clipped to that interval. Strict interior occurs iff $c<\min(a,b)$; then the minimum is strictly cheaper in this variance metric than either endpoint. For $D=0$ the errors coincide almost surely and all weights tie. With independent unit-variance errors the equal blend has variance $1/2$; identical errors give no gain; opposite equal errors cancel; if $a=1,b=4,c=2$, the optimum on the interval is the SUCC endpoint. All four cases are compatible with PSD. This accounts exactly for the user's intuition that the optimal family responds to the *coupling*, not merely to the isolated sides.

The apparent mass-shell shape comes from completing the square; the irreducible residual is the Schur complement of the relative-error mode on its nonzero sector. It is a variance ledger under unbiasedness and authenticated pairing, **not** a storage-length formula, causal Lorentzian law, or physical mass. If the two reports carry bias, the mean squared error contains an additional squared mean. If sourced from different targets, $c$ is not the required covariance. No information improvement over a fully observed deterministic invertible representation follows: this experiment concerns imperfect reports.

For general linear weights $(u,v)$ the quadratic form $a u^2+2cuv+bv^2=r^2$ is an ellipse if $a>0$ and $ab>c^2$ and $r>0$; for rank one it is a pair of parallel lines, and for rank zero a nonzero level has no solutions. The principal stiffnesses are

```math
\lambda_\pm=\frac{a+b\pm\sqrt{(a-b)^2+4c^2}}2.
```

In the orthonormal rotated coordinates $z_+,z_-$ the level becomes $\lambda_+z_+^2+\lambda_-z_-^2=r^2$; semiaxes for the positive definite case are $r/\sqrt{\lambda_\pm}$. The trace $a+b$ and determinant $ab-c^2$ are unchanged by orthogonal changes of observer coordinates; the off-diagonal coupling rotates the principal directions. For a fixed covariance matrix the latter determinant controls the ellipse area $\pi r^2/\sqrt{ab-c^2}$. This is a metric on the two scalar reconstruction weights, not a spacetime metric. A Lorentzian hyperbola would need a justified indefinite form, not a covariance renamed as spacetime.

**GRAT-09 · Two-report expectation ellipse (PROVED LOCAL).** A different ellipse arises in a two-dimensional complex Hilbert sector. Let $A=a_0I+\mathbf a\cdot\boldsymbol\sigma$ and $B=b_0I+\mathbf b\cdot\boldsymbol\sigma$ be Hermitian reports. Here the Pauli matrices are the standard traceless Hermitian basis, satisfying $\sigma_i\sigma_j+\sigma_j\sigma_i=2\delta_{ij}I$. Every density matrix has $\rho=(I+\mathbf r\cdot\boldsymbol\sigma)/2$ for $\|\mathbf r\|\le1$: its eigenvalues are $(1\pm\|\mathbf r\|)/2$. Pure states satisfy equality.

Set $y=(\mathrm{Tr}(\rho A)-a_0,\mathrm{Tr}(\rho B)-b_0)^t$ and let $M$ have rows $\mathbf a^t,\mathbf b^t$. Then $y=M\mathbf r$. If $M$ has rank two, the exact attainable set is

```math
y^t(MM^t)^{-1}y\le1.
```

Proof: the minimum-norm solution is $\mathbf r_0=M^t(MM^t)^{-1}y$; every solution is this vector plus a kernel vector orthogonal to it. Its squared norm is the displayed form. Since the kernel is nonzero, even a pure state can realize each point of the filled ellipse by adding a kernel component of the requisite length. Rank one gives a segment, rank zero a point. The ellipse orientation and axes are determined by the eigenvectors and positive square roots of eigenvalues of the two-by-two Gram matrix; its off-diagonal entry is $\mathbf a\cdot\mathbf b$. For $A=\sigma_z, B=\sigma_z+\sigma_x$ the explicit region is $y_1^2+(y_2-y_1)^2\le1$.

This is a joint expectation range on a single state, not necessarily simultaneous samples of noncommuting effects. A preparation and report family must be declared. It is an ellipse (a degree-two conic), **not an elliptic curve** of genus one. No genus-one curve follows from these hypotheses. A genuine elliptic-curve direction would need a source-derived cubic relation and nonzero discriminant plus lawful transition/cost interpretation; a randomly fitted cubic is not evidence.

### GRAT-11 · Native arithmetic carrier: equal spectrum is not equal source (PROVED LOCAL)

Use the shortened Collatz arrow $T(n)=(3^bn+b)/2$, $b=n\bmod2$, on positive integers, as in the [marked carrier](../../../docs/CUCC.md#succ-and-fucc-as-adjoint-marked-operators). At depth three the actual histories

```math
4\to2\to1\to2,\qquad 5\to8\to4\to2
```

have the same endpoint 2, and parity words 001 and 100. The two words are cyclic translations, so their DFT magnitudes (and cyclic autocorrelation) coincide. The parity onehot history Gram has nonzero spectrum $(2,1)$ in both cases. Yet the source states differ.

The full ordered, zero-anchored parity word and endpoint, by contrast, determine the predecessor uniquely if legal. For each reverse step the prior integer must be $2y$ for even parity or $(2y-1)/3$ for odd parity; reject a nonpositive, noninteger or parity-mismatched result. Repeating from the endpoint reconstructs the unique compatible source, or rejects the pair. This is the finite reciprocal reconstruction already implicit in the marked contract. The collision proves that dropping the spectral phase/order is not a harmless compression even **when the endpoint is retained**. A chosen cyclic reordering of the aperture is not licensed to change the authenticated history. This is a concrete instance of GRAT-04 and GRAT-10 on the repository's own arithmetic carrier, not an argument that Collatz terminates.

The probe compares direct integer replay and inverse word decoding over 3,072 finite seed/depth pairs. No trajectory is used as evidence of universal convergence.

### GRAT-12 · Causal residual and returning memory (PROVED LOCAL)

Author's follow-up: discarded computer information may be treated as thermodynamic heat in the engineering model, but for an incomplete observer the discarded directions may still perturb the carrier. We formalize **observer-relative omitted causal influence**, not actual thermodynamic heat. No microscopic irreversibility, entropy production, temperature or gravitational stress identification follows.

Let $P$ be an orthogonal projection on a finite complex Hilbert carrier, and $Q=I-P$. Let $U$ be a fixed lawful linear update (not necessarily unitary; any extension to non-linear or stochastic carriers needs its own proof). Set $p_t=P\psi_t$, $q_t=Q\psi_t$ for $\psi_{t+1}=U\psi_t$. Write blocks $A=PUP$, $B=PUQ$, $C=QUP$, $D=QUQ$, viewed between their actual domains. Then

```math
p_{t+1}=Ap_t+Bq_t,\quad q_{t+1}=Cp_t+Dq_t.
```

A reduced deterministic update for all full states exists iff $B=0$: if two initial states have the same $p$ and differ by an arbitrary hidden vector, their next visible discrepancy is $B$ applied to that difference. On a restricted source support the appropriate condition is constancy across the realized fibers, not the stronger whole-space zero condition.

By induction, eliminate the hidden sector to obtain the exact chronological memory law:

```math
p_{t+1}=Ap_t+BD^tq_0+\sum_{j=0}^{t-1}BD^{t-1-j}Cp_j.
```

The empty sum at $t=0$ is zero. This distinguishes two hidden sources: a retained but unreported initial condition, and information emitted into the hidden sector by earlier visible states that later returns through the kernel $BD^k C$. There need not be dissipation; this equation is equally valid for reversible updates. It is a finite linear memory-kernel identity akin to projection-based reduction, not a novelty claim about that classical method.

Example: take $U$ the swap on two coordinates and $P$ the first. The full state norm is conserved, but $p_0=0,q_0=1$ produces $p_1=1$; setting the hidden state to zero predicts 0. Here $A=D=0$, $B=C=1$, so $p_{t+1}=p_{t-1}$ for $t\ge1$. What disappeared from one frame reappears later. Conversely $U=I$ yields $B=0$: a large hidden residual can be causally invisible to this selected readout at all future times.

For a declared random law of initial hidden vectors with finite second moment $\Sigma=E[qq^*]$ (not necessarily centered) the mean square one-step omitted effect equals $\mathrm{Tr}(B\Sigma B^*)$. This nonnegative diagnostic prices only the omitted contribution's norm; signed effects can interfere with the visible term. A large hidden norm does not prove a large visible perturbation without a transport bound or contrast. A physical heat or stress interpretation remains OPEN.

### GRAT-13 · The future-observation weighted spectrum (PROVED LOCAL)

For a finite horizon $T$, define the licensed future-report map $L$ taking a state to the direct sum of its observed futures, e.g. $Lx=(PUx,PU^2x,\ldots,PU^Tx)$, with any declared weights. The omitted future effect of a hidden residual $q$ is

```math
\|Lq\|^2=\langle q,L^*Lq\rangle.
```

The kernel consists precisely of states invisible to this finite report family. It does not prove disappearance from the source, nor that other contexts cannot observe them. In this model the future-observation Gramian $L^*L$ is the positive cost of unaccounted perturbation; when tests include the required source distinctions it becomes an operational compression distortion metric.

For a matrix $A$ of marked features as in GRAT-10, use the reconstruction loss $\|L(A-B)\|_{\rm F}^2$ rather than raw storage error. Then

```math
\min_{\mathrm{rank}(B)\le k}\|L(A-B)\|_{\rm F}^2
=\sum_{j>k}\sigma_j(LA)^2.
```

Proof: every $LB$ has rank at most $k$, so GRAT-10 applied to $LA$ supplies the lower bound. Let $(LA)_k$ be its truncated SVD. Its columns are in the image of $L$. A linear right inverse on the image, for example $L^+$ (pseudoinverse), lifts it to $B=L^+(LA)_k$ of rank at most $k$ with $LB=(LA)_k$. This attains equality. The minimizer is a model-linear approximation, not automatically a legal discrete trace. If exact recovery of omitted states is required, $L$ must separate those states or a preserved residual must be charged.

Concrete countermodel: let $A=\mathrm{diag}(10,1)$ and the demanded report be $L=(0,1)$. The ordinary rank-one truncation retains the 10 and destroys the entire demanded answer, with weighted squared loss 1. Retaining only the smaller feature gives weighted loss 0. Thus raw spectral power is not the measure of causal significance. Rare low-power modes can be load-bearing; the **source-sensitive coupling and future observation family** select the relevant spectral compression. This is the candidate bridge to the author's arithmetic residual-stress and virtual-field intuition. It is neither a bound on those actual arithmetic residuals nor a physical heat law.

### IV. What the observer actually knows

The memory alphabet theorem and the spectral tradeoff answer complementary questions. An expressive grammar can be inexpensive while its realizability or verification is expensive. A deterministic generator can faithfully emit a wrong model. The grounded object is not the text, not the grammar alone, not the posterior confidence, but the tested ability to solve tasks on the declared carrier, under legal contact and explicit budget. In the finite model define

```math
\mathcal K(m,\mathcal T,B)=\{c:\text{there exists a licensed decoder for }c
\text{ with cost at most }B\}.
```

The grounding contract and context domain are implicit parameters; for finite candidate decoders with exact finite checks this set is decidable, for arbitrary program spaces it is only a specification. Enlarging licensed tools or budgets nests these sets if old tools remain available. This does not mean every generated sentence is knowledge, nor prove an empirical account of human cognition. Whether enabling a new context changes the correct response is itself testable.

One can reconstruct a joke, a multiplication rule, a proof within fixed axioms, or a signal from a mixed dictionary. These share a pattern only once their invariant, grounding contract and costs are separately typed. A bystander may memorize one expression, know a generator, or possess the context-sensitive skill to reconstruct it. A grammatical falsehood is coherent string construction without grounded correspondence.

### V. Verdict and next mountains

* **Refuted universal compression by spectral recoding:** invertible record entropy conservation and impulse/constant countermodels.
* **Survives conditional mixed compression:** GRAT-06, a strict two-atom success with honest cost boundary; GRAT-03, exact information reduction in retained state with actual side contact.
* **Survives conditional ellipse and root-of-unity structure:** GRAT-05, GRAT-08 and GRAT-09. They have distinct hypotheses, so a single universal geometry does not follow.
* **OPEN source-derived optimum:** construct from actual legal SUCC arrows a computation family, derive its trace observables and causal coupling, then calibrate chronological/resonant dictionary costs without fitting to selected examples. Compare identical held-out computation tasks across direct program, transform-only, and mixed codes. Charge decoder/model overhead, group/clock marks, coefficient bits, reconstruction time and verification. Require exact replay or a declared distortion bound in every cell. Preserve fresh counterexamples, including incomparable Pareto costs.
* **OPEN true intrinsic spectrum:** a finite DFT on a window is not necessarily the spectrum of the computation's transition operator. Derive a cyclic or semigroup action on marked states, restrict to its invariant sectors and compare with a noncyclic mutation. For a stochastic carrier compare transition/effect spectra and observed intensities; hidden states can be spectrally aliased. Objective observability remains relative to legal tests.
* **OPEN Turing–Shannon analogue of a mass shell:** an empirical or source-derived cost metric, a physically or operationally motivated transformation group, and a nontrivial invariant must all be established before promoting the analogy. The quadratic ledger is a first exact local candidate, not the final law.

No new claim about RH, Collatz, pi normality, physical ER=EPR, cognition or AGI follows from this packet.
