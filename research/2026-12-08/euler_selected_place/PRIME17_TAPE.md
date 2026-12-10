# A finite Euler factor that computes the chronological gcd

Fix an odd integer H, and keep all sixteen radix digits. On residues a modulo H draw one labeled edge for each digit j from a to 16a+j modulo H. Let M_H be the adjacency matrix with multiplicities. A path of length h has a unique digit word with integer value w in [0,16ʰ−1]. Write Q=16ʰ−1 and g=gcd(H,Q). Such a path closes precisely when Qa≡−w modulo H. Each multiple of g in that closed interval gives g starting vertices, hence

    tr(M_Hʰ)=g(Q/g+1)=Q+g.

The expanding circle map z↦16z has Q fixed points at time h. Its excess periodic-path count on the finite observation graph is therefore exactly g. In [the actual selected-numerator theorem](https://github.com/femboy2112/SUCC/blob/0fef4c27bd0191354959e0fa30a7808a6897d35f/research/2026-12-08/chronological_tent/SELECTED_NUMERATOR.md), take H=H_n and l=n+h. Multiplying this excess by H_l/H_n gives the full odd modulus d=(H_l/H_n)gcd(H_n,Q) dividing the difference between the selected pair numerator R and its future carry translation F. This agreement is algebraic on the literal chronological conductor.

With Z(z)=exp(Σ_{h≥1}tr(M_Hʰ)zʰ/h) for the graph, the ratio to the circle orbit zeta function equals

    Z_graph(z)/Z_circle(z) = ∏_{d|H} (1−z^{ord_d(16)})^{−φ(d)/ord_d(16)}.

The identity is formal at z=0 and converges there. Indeed Z_circle=(1−z)/(1−16z), and gcd(H,Q_h)=Σ_{d|H}φ(d) 1_{ord_d(16)|h}. With ord₁=1, inserting the indicator gives the product by the power series of −log(1−u). Geometrically the cut endpoints a/H are permuted by 16. Exactly φ(d) endpoints have reduced denominator d and each such orbit has length ord_d(16). Every endpoint cycle contributes one duplicate symbolic orbit, with left and right infinite codings. This is an Euler product indexed by primitive endpoint cycles. The joint cycle for coprime denominators uses the least common multiple of the component periods. The identity specifies the difference between that product and independence over place primes. It is a frozen-H formula; the actual chronological sieve supplies the explicit H_l/H_n correction when the conductor changes.

## Seventeen states with one excluded successor

At H=17, 16≡−1. From a there are exactly sixteen next states: all residues except −1−a. The adjacency matrix is the all-ones matrix minus the permutation a↦−1−a. The latter has one fixed point and eight transpositions. On the constant direction the adjacency eigenvalue is 16; on its orthogonal complement the eigenvalues are +1 and −1, each with multiplicity eight. It follows that det(I−zM₁₇)=(1−16z)(1−z²)⁸. The graph/circle zeta ratio is 1/[(1−z)(1−z²)⁸]. On the actual circle cuts a/17, the endpoint action a↦−a fixes zero and permutes the other sixteen cuts in eight opposite pairs. The periodic-path surplus is 1 for odd h and 17 for even h.

The Haar probability of each *allowed* vertex word of length m≥1 is 1/(17·16^{m−1}). To see this, use y∈[0,1) with a=floor(17y); the next state under ×16 is 16a+j modulo 17, with j uniquely in [0,15] for any allowed edge. Within each current interval, each digit branch maps onto a full next interval. Thus every permitted path gives exactly one cylinder of the stated length. The graph is strongly connected and its uniform stationary law takes every allowed exit with conditional probability 1/16.

## The original rational BBP tape nearly always respects the excluded edge

For the genuine recurrence U₀=0, U_{n+1}=16U_n+r(n+1), set

    b_n=floor(U_n) modulo 17,    x_n={U_n},    κ_{n+1}=floor(16 x_n+r(n+1)).

The four-tap force is positive and <1 for n≥1. Thus κ is in {0,…,16} and equals the ordinary representative of b_{n+1}+b_n modulo 17. The only edge outside the support above is κ=16. The raw labels require just the original finite rational computation; no tail or transcendental phase is needed to read a label. Obtaining the integer part modulo 17 from a 2-adic residue alone is a different task.

**Unconditional exclusion bound.** At an overflow one has x_n≥1−r(n+1)/16. Write S_n=U_n+T_n and z_n={S_n}. The true positive tails obey 16T_n=r(n+1)+T_{n+1}, decrease, and T_B≤1/(64B²) by the original Green kernel. For sufficiently late n overflow therefore implies

    T_{n+1}/16 ≤ z_n < T_n.

Take L_B=floor(log₁₆(1/(2T_B))). For j=1,…,L_B from such an n in [B,2B), the completed orbit has no wrap through the jth tick: 16ʲ z_n<1/2. It satisfies z_{n+j}≥16^{j−1}T_{n+1}≥T_{n+j}, excluding a further overflow there. Thus there are at most ceil(B/(L_B+1)) forbidden edges on each doubling shell. Since L_B≥2 log₁₆ B+O(1), their density is O(1/log B). This uses the original sign, scale and monotonicity of the forcing and works for every real seed. It is a proved support bound; relative weights among the allowed paths can still be strongly biased.

**Exact normality criterion on the selected rational tape.** π is normal in base 16 if and only if, for each fixed m, every allowed length-m word of the b_n has limiting frequency 1/(17·16^{m−1}). An equivalent statement uses all integer doubling shells. The forbidden-word mass vanishes by the previous bound and the union bound at fixed m.

Proof of necessity. With the literal zero seed S_n=16ⁿπ/16. If π/16 is normal, then so is π/(16·17). Indeed any weak limit of the orbit of this latter amplitude is ×16-invariant and pushes to Haar under ×17. The multiplication map carries Lebesgue null sets to null sets, so the limit is absolutely continuous. Fourier invariance and Riemann–Lebesgue then force all its nonconstant Fourier coefficients to vanish. Thus the completed labels a_n=floor(S_n) modulo 17, evaluated on the seventeen equal intervals, have the Haar frequencies above. The raw label can differ from the completed one only if 0≤z_n<T_n. Uniform distribution and T_n→0 give density zero for these clocks, preserving every fixed finite word frequency.

For sufficiency, telescope the true raw arithmetic to obtain for every n≥1

    S_n−floor(U_n)= Σ_{j≥1}16^{−j}κ_{n+j}.

The error after k terms is bounded by 16^{−k}(1+T_{n+k}), by canceling the future raw fractional part and tail in the finite recurrence. For each ordinary digit block of length k, exactly seventeen allowed length-(k+1) words yield it, one for each starting state. Hence those κ-blocks have limiting frequencies 16^(−k); the fraction with any 16 tends to zero. The finite weighted block then approaches the uniform radix grid in distribution for fixed k, with the unmodeled tail bounded uniformly by O(16^(−k)). Sending k to infinity gives equidistribution of z_n, equivalent to base-16 normality. Prefix frequencies and integer doubling-shell frequencies are interchangeable by subtraction in one direction and dyadic decomposition with O(log N) rounded endpoints in the other.

**Hostile test.** An Eulerian circuit of the seventeen-state graph traverses each of its 272 edges exactly once; the degrees balance and M² has all entries positive. Repeat its digit word periodically, choosing its initial real completed phase with those periodic digits and its integer part in the starting residue class. The completed labels traverse the same circuit forever. Its fractional phases stay a positive distance from the cuts, so the unchanged BBP forcing with the corresponding *changed* real seed has identical raw labels eventually. It passes every single-vertex and every edge frequency, yet realizes only 272 of the 4352 allowed length-three words. More generally the graph on allowed length-(m−1) words is balanced and connected, so a periodic Eulerian circuit realizes exactly the Haar frequencies at every length through any preassigned m. Support and any finitely prescribed frequency order alone leave genuine models on both sides of the normality criterion.

**Connection to the signed pair observable.** At even h, on every completed clock 17 divides Q_h, so J mod17 is a well-defined component of its nearest periodic address. The [balanced carry](PRIME_CARRY.md) is exactly the centered representative in [−8,8] of J_{n+1,h}+J_{n,h} mod17. Two consecutive prime readings therefore recover each signed carry, and the future carries approximate the signed tent uniformly to error 8·16^(−k). Even lags alone suffice for the signed test: twice the kernel energy restricted to same-parity pairs equals the full energy plus the energy with signs (−1)ⁿ attached to the empirical masses. The latter is nonnegative since the centered tent has nonnegative Fourier coefficients. For the converse, base-16 normality forces both clock-parity subsequences to be equidistributed: each subsequential limit is ×256-invariant and bounded by twice Haar since their average tends to Haar. Absolute continuity and Fourier invariance force Haar for both. The original far mask removes o(B²) pairs. The necessary same-parity upper bound remains open on the selected arithmetic. The single prime here measures actual rounded addresses; divisibility of Q_h by 17 carries none of their selected values.

[Exact source, forbidden-edge and graph controls](prime17_tape.py) · [Receipt](prime17_tape_receipt.json) · [Main XXVII source and tent](https://github.com/femboy2112/SUCC/blob/a050f794e65363fd52d619068240e853390bd98a/docs/principia/SELECTED_PAIR_ESTIMATE.md)
