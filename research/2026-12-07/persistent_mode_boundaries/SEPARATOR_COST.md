# How many shared states let two observers work independently?

**Theorem (conditional on the stated observer).** Take a stationary limiting law μ of the base-16 orbit. On a successful [common-mask computation](../scalar_twins/PAIRED_NORMAL_STREAMS.md), the joint phase law is exactly (X,R)=(S−R mod 1,R), where S has law μ and R is independent uniform on the circle. Each port is individually uniform. Define a *static separator of size k* for two L-digit words to be a probability table Q expressible as a mixture of k product laws. The two port laws and all mixture weights may vary with L. This specifies precisely which model is being asked to explain the records.

### A one-bit carry gives the entire word table

Write M=16^L, MS=A+V and MR=J+U with integer parts A,J and fractional parts V,U. Then J is uniform and independent of (S,U), and U is uniform. Set C=1{U>V}, K=(A−C) mod M, and w(a)=Pr(K=a). For I=floor(MX), the exact identity I+J=K modulo M gives

    P(i,j)=w((i+j) mod M)/M,      I(I;J)=log₂ M−H(w).

Here I(I;J) denotes word mutual information. Given A there are at most two choices of K and conversely. Hence |H(w)−H(A)|≤1. With d=4−h(μ), where h is the stationary base-16 digit entropy rate in bits, I(I;J)=Ld+o(L). Invariance is only needed to identify this rate. Even the endpoint S=0 is handled correctly by C, since U=0 has measure zero.

### Quadratic error and information cost

The singular values of MP are |ŵ(a)|, for a mod M, using the unnormalized discrete Fourier transform. Indeed MP is convolution by w composed with the permutation j↦−j. Therefore its squared Frobenius norm E is M∑w(a)², every singular value is ≤1, and E≥2^I(I;J) by Jensen applied to log w under w. By the singular-value approximation theorem, any rank-k matrix with relative Frobenius error at most ε<1 requires k≥(1−ε²)E. This includes every static separator fitted to the normalized table, and holds for nonergodic laws as well.

There is a separate Shannon cost. For an actual joint extension by a message Z, the chain rule gives I(I;J)≤H(Z)+I(I;J|Z). A model that makes the ports conditionally independent must supply at least Ld+o(L) bits of shared message entropy. A new copy of all those bits need not arrive at each observation.

### Strong converse in total variation for ergodic sources

Suppose μ is ergodic and d>0. For each ε>0, every family of static separators with k≤2^((d−ε)L) has total variation distance from P tending to one. No calibration of the fitted marginals is required. Here and below bounds with k<1 are vacuous.

Proof. For 0<δ<ε, the Shannon–McMillan–Breiman theorem yields a set of A-words of cardinality ≤2^((h+δ)L) with probability tending to one. Enlarge it by its translate by −1 to obtain a set T of at most twice this cardinality containing K with probability tending to one. Let G={i:Q_I(i)≤D/M}. Since P_I is uniform, P(I outside G)≤1/D. For each product component λ p(i)q(j), the inequality λ p(i)≤D/M holds on G. Its contribution to {i in G, i+j in T} is at most D|T|/M by summing over j. Over all components the bound is kD|T|/M. Taking D=2^((ε−δ)L/2) produces an event with P-probability tending to one and Q-probability tending to zero, proving the claim. The same proof gives the finite bound TV≥Pr(K in T)−1/D−kD|T|/M for arbitrary T,D. [Finite-alphabet entropy ergodic theorem, Robert Gray, chapter 3](https://ee.stanford.edu/~gray/it.pdf)

### A sharp control with a one-gate coupled explanation

At S=0, the digits of X are the digitwise complements 15−j of R almost surely. One synchronous rule explains both ports for every word length. Yet P has weight 1/M on each cell of an anti-diagonal, so for any k-component static separator its overlap with P is at most √(k/M). Indeed min(1/M,Q(i,M−1−i))≤√(Q(i,M−1−i)/M); expand the square root subadditively across components, use Cauchy–Schwarz inside each component, then ∑√λ≤√k. When M=k t² this is sharp. Use k disjoint t-by-t squares paired across the anti-diagonal, each with weight 1/k and uniform product entries. The kt covered diagonal cells match exactly. At M=16 the optimal TV errors for k=1,4,16 are 3/4,1/2,0. This is an observer restriction with a measurable price even for a completely specified deterministic coupling.

Ergodicity matters for the strong converse. At μ=(1−p)Haar+pδ₀, the independent product table has TV p(1−1/M) from P. The joint deficit rate is 4p, while the quadratic energy is exactly 1+p²(M−1). Small stationary component mass can dominate collision energy. For π, every assertion about a positive deficit is conditional on selecting a non-Haar stationary prefix limit. A finite word table cannot by itself establish such a limit.

[Exact controls](separator_cost.py) · [Receipt](separator_cost_receipt.json)
