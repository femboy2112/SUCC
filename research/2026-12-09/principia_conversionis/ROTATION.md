# CV-02 — A unimodular knowledge/state-volume rotation and actual arithmetic refinement

## Complete finite journal

Fix a source aperture N>=1. Label the chronological row n=1,...,N and divisor columns d=1,...,N; composite columns are derived divisor labels, not new primitive FUCC generators. Let
    L_(n,k)=1_(k<=n), Z_(k,d)=1_(d divides k), K_(n,d)=floor(n/d).
Then K=LZ by counting multiples in the actual chronological prefix. Both factors are unit lower-triangular, det K=1, so the complete journal is unimodular and invertible over Z at every finite aperture. The actual factorial weights satisfy
    log Gamma(n+1)=sum_(prime p, k>=1, p^k<=N) K_(n,p^k) log p,
because every exponent of p in the product 1...n is the sum of the prime-power counts. Equivalently the multiplicative identity is n!=product p^K(n,p^k). This retains the full address journal behind the scalar Gamma evaluation. In particular K is not a sample fitted to an unknown analytic continuation.

Declare the Euclidean pairing on the finite labelled coordinate spaces, or its Hermitian version after complexification. The opposite history volume is the transposed linear map
    K^T=Z^T L^T,
    (K^T a)_d=sum_(k<=N,d|k) sum_(n=k)^N a_n.
L^T transports chronological amplitudes to future tail sums; Z^T is a sum of actual division-image adjoints. More explicitly if V_d|j>=|dj> on its finite allowed source, the d-component is the sum of the entries of V_d^* L^T a. Hence this is a literal SUCC-to-FUCC opposite-order transport, not a replacement by a reverse stochastic process. No observer is given an oracle for its future: K^T acts on the supplied finite entire history with explicit terminal boundary. During forward evolution only already recorded parts can be evaluated. On the opposite category it is an algebraic backwards boundary representation, not an extra physical signal.

For exact inverse let y_d=(K^T a)_d and b_k=sum_(n=k)^N a_n. Then
    b_d=sum_(m<=N/d) mu(m) y_(dm),
    a_n=b_n-b_(n+1), b_(N+1)=0.
Proof: substitute y and use sum_(m|j) mu(m)=1_(j=1), or invert Z^T and L^T. This is an explicit finite proof of no information loss in the complete rotation. It is not an infinite bounded inversion theorem.

The prime-power projection alone is not the same object. Its columns are independent as a subset of the invertible K but can have rank <N even with d=1 retained. At N=6 use
    a=(2,0,-1,0,-1,1).
Then K^T a=(0,0,0,0,0,1). Keeping d=1,2,3,4,5 (unit and prime powers) erases this distinction. Mixed composite-address records are necessary for an arbitrary chronological volume, though the factorial endpoint itself uses only prime powers. This is an explicit mutation against the tempting single-prime tower rotation. No source-generated BBP identity is refuted by the abstract amplitude counterexample.

## Quantum tensor rotation

The normalized pure bipartite volume |K>=||K||_F^(-1) sum K_(n,d)|n,d> has reductions KK^T/||K||_F^2 and K^T K/||K||_F^2. Their nonzero spectra agree by the singular-value decomposition (here all N singular values are positive). Swapping the two labelled factors produces the transposed volume with the identical Schmidt spectrum and preserves the full complex amplitude geometry. This is an exact rotation as a tensor-factor exchange and an opposite linear map; it is not an orthogonal transformation of K's rows alone and does not equate the individual S and V_p operators. A selected initial basis or history amplitude must be transported too. No negative probability or energy arises from reversing the arrows. A reduced density alone does not recover all phases of K.

## Prime refinement

For a genuine prime p let I_p:R^N->R^(pN) be the isometric address injection e_n->e_(pn). For the full divisor chart,
    I_p^T K_(pN) I_p=K_N,
because floor(pn/(pd))=floor(n/d). Transpose gives the same compression relation for the opposite volumes. Composition I_q I_p=I_(pq) with domains explicitly adjusted, so the finite compatible refinement is not approximate. The p-step edge law on node addresses is exactly V_p S=S^p V_p, and every fine edge keeps its actual p-residue address.

For a fixed prime tower, K_(pn,p^k)=K_(n,p^(k-1)) for k>=1 (with k=0 equal to n). Across other divisor labels the exact carry correction is essential: with g=gcd(p,d), r=p/g, q=d/g,
    floor(pn/d)= r floor(n/q)+floor(r {n/q}).
Ignoring the final term generally breaks transport. The Gamma cocycle in OPERATORS.md is the factorial sum of the same carry information. The mesh-address refinement used in CONTINUUM.md is an exact representation of this S,V_p arithmetic braid; its geometric coordinate and measured metric scale are separate inputs. Compression of K does not itself prove convergence to a metric, nor does it give an isometry of all normalized |K> at different sizes (normalization changes and a compression is not a state-preserving unitary).

Tests: 268320 exact compression entries across p=2,3,5 and N<=64, 10400 inversion entries, 2080 factorial reconstruction checks, the N=6 discarded-composite collision, and exact Gamma nesting/mirror probes. These support the paper identities on the stated finite domains.
