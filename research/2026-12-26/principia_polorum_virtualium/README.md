# PRINCIPIA POLORUM VIRTUALIUM
## Native virtual-pole transport, selected ternary stationarity, and bipolar height rigidity

Research-only child of PRINCIPIA RECIPROCITATIS CAUSALIS (#1109, cbfc1642a503536d80e01b450bc90b9b8a76a7ac). Positive odd accelerated Collatz, T(x)=(3x+1)/2^a, a=v2(3x+1); stop at 1 except when checking the fixed root. All exact computations below use the inherited carry, Gamma, branch and Talisman implementations. This is not a proof of Collatz, RH or pi normality.

### VP-01. Virtual pole chart and unique ternary inverse-rail anchor [PROVED]

Every output is a ternary unit. Multiples of 3 have no positive odd predecessors: 3x+1=2^a y is impossible modulo 3 if 3|y. The formal inverse for such y lies in -1/3+Z_3. This is an obstruction to integral admissibility, not a meromorphic singularity.

For each positive odd unit y, choose a_0=1 if y=-1 mod3 and a_0=2 otherwise. Exactly all its positive odd predecessors are

    X_y(k)=(2^a_0 y 4^k-1)/3, k=0,1,... .

The map k -> 4^k extends continuously to Z_3 and bijects Z_3 with 1+3Z_3. Indeed v3(4^e-1)=1+v3(e) for nonzero integer e by binomial lifting (for e=3^j times a unit, first cube and then raise to the unit); the orders modulo 3^(m+1) are exactly 3^m. The finite bijections are compatible, proving the inverse limit statement without analytic continuation assumptions. Denote the inverse by log_4.

    theta(y)=-log_4(2^a_0 y) in Z_3,
    X_y(theta)=0,
    v3(X_y(k)-X_y(l))=v3(k-l),
    v3(X_y(k))=v3(k-theta).

The formula follows by factoring 2^a_0 y 4^l, a ternary unit, out of 3(X_y(k)-X_y(l)); extend by continuity. Thus the completed inverse rail is a ternary isometry, with a unique zero (virtual pole address). Actual positive rails never hit zero. If theta is an ordinary signed integer, 2^a_0 y 4^theta=1 in Q_3 and hence in Q. Unique factorization gives y=1, a_0=2, theta=-1. The ordinary root branch is X_1(k)=(4^(k+1)-1)/3.

At depth h choose k_h in [0,3^h) equal to theta mod3^h. It is the unique least rail index whose predecessor is divisible by 3^h, and k_(h+1)=k_h+d_h 3^h, d_h in {0,1,2}. The anchors tend to zero in Z_3 and are unbounded in R: otherwise their nondecreasing indices stabilize to a nonnegative theta, which was just excluded. For 1 the first anchors are 21 and 87381 at h=1,2. They are inverse predecessors of 1, not new directed cycles.

### VP-02. Selected phase transport and the sister anchor [PROVED]

Let phi(x)=log_4(1+3x), also an isometry of Z_3. If T(x)=y, put k=(a-a_0(y))/2 (a nonnegative integer). The exact ping-pong balance is

    theta(y)=k-phi(x),    v3(k-theta(y))=v3(x).

Derive it from 1+3x=4^k 2^a_0(y)y. Once past the initial step, x is a unit: its winding k differs from the virtual pole digit theta(y) modulo 3. In contrast a predecessor divisible by 3^h has precisely the h anchored trits. Retain the actual exponent a, winding k, phi and theta residues, and signed wrap q defined by k-phi_m=theta_m+3^m q. No wrap may be dropped. At a fixed starting chart a_0(x) and fixed selected winding k,

    theta(y)=k-phi(2^(-a_0(x)) 4^(-theta(x))).

The valuation of the difference of two resulting phases is exactly 1+v3(theta(x)-theta(x')), because the x difference gains one ternary order and phi is an isometry. This is fixed-label contraction by 1/3, not contraction of the actual integer map across changing labels. The selected output chart depends on the binary exponent parity.

Sister CONNECTIVITATIS TERNARIAE uses the unique least multiple-of-three predecessor c=A_1(y), whose exponent a_*=a_0+2k_1 belongs to [1,6]. Since 9|3c and 64=4^3, xi=log_64((3c+1)/64) exists in Z_3 (log_4 divided by 3). Exact connection:

    theta(y)=k_1-3(xi+1),  c=(2^a_* y-1)/3.

The identity follows by taking log_4(3c+1)=k_1-theta=3(xi+1). Sister DISSIPATIONIS BIPOLARIS has the bounded anchor-clock coboundary B=V+a_*(initial)-a_*(final), hence differing clocks change cumulative depth by at most 5. It cannot buy asymptotic contraction. The chart x=1 gives c=21, xi=0 (the root backtrack).

### VP-03. Word-conditioned pole aperture and faithful Gamma/Talisman lift [PROVED]

In RC-01, for a nonempty word w of length n with A=sum(a_i), H=3^n, P=2^A and carry C, the common ball is x=x_w+2Pj, y=y_w+2Hj (j>=0). Both y,y_w have the same chart. Consequently

    theta(y)-theta(y_w)=-log_4(1+2Hj/y_w),
    v3(theta(y)-theta(y_w))=n-1+v3(j).

The first n-1 trits are prescribed by the *word*, not new information about j. At phase depth m, y mod3^(m+1) is exactly recoverable using 2^(-a_0)4^(-theta). If m+1>=n, subtract y_w, divide by 3^n and invert 2: the remaining phase is bijective with j mod3^(m+1-n); otherwise it exposes no extra trits. This gives the exact aperture dimension max(0,m+1-n). Conversely that many payload trits reconstruct the phase; proof by the displayed valuation, which also gives exact coset equivalence. Zero payload after RC-01 exhaustion is not integer termination. No smaller source can share the journal past exhaustion; apply causal rewind at an earlier departure cut.

For finite signed residue observations, select a physically present odd aperture d=3^(m+1) dividing the native Talisman conductor D on a chronological BBP row, and use the inherited exact masked_report(R,y,d). This extracts y mod d, hence the chart and theta. Combine its recovered j mod3^h with the binary residue j mod2^b and the declared signed height |j|<=L, where 2^b 3^h>2L. CRT plus signed_decode gives exact integer j. The alias j+3^h has the same phase and a distinct binary residue (b>=1). A born aperture and explicit bound are required; this is not a new oracle or a way to infer temporal correlations from BBP.

Native computational Gamma (CCa.order) acts on finite chronology with parameter q and order s; the inherited exact nilpotent convolution obeys G_s G_-s=I. Apply G_(1/2) with q=1/3 separately to the signed winding, phase residues, phi residues, signed wraps, selected exponents and source divisibility depths. Store raw rows and both vacuum carriers Q_i(x_i-1),Q_i(x_i+1), Q_i=2^A_i/4^i, their forcing and precisions. Inversion restores every component. At cuts use the exact PCP-02 (CONVOLUTIONIS PASCALIANAE) carry law C_uv=H_v C_u+P_u C_v; preserve child quotients, residues and the mixed overflow separately, using RC.cut_seam. A finite phase plot or norm is not faithful if it discards wraps, labels or source height. Sister CONVOLUTIONIS TERNARIAE gives the corresponding ternary carry representation; SCELETI ARITHMETICI provides branch skeleton motivation. These are reference links, not independent numerical witnesses.

### VP-04. Selected stationary-ball escape and convergence rigidity [PROVED]

Suppose successive x,y=T(x) belong to r mod3^h, h>=1. If a=1 then 2r=3r+1 mod3^h, forcing r=-1. In every other ball any internally confined edge has a>=2, hence

    0 <= y-1 <= (3/4)(x-1).

So a positive trajectory starting in such a ball must exit or reach 1 by any integer N with (3/4)^N(x-1)<2. An odd positive integer different from 1 is at least 3. This is a selected, pathwise finite statement, not an independent valuation assumption.

**Convergence dichotomy.** If a full positive odd orbit converges in Z_3, then it reaches 1 or its limit is -1. Indeed a nonterminating orbit must have infinitely many a=1: otherwise it eventually descends geometrically to 1. Along these edges take the 3-adic limit of 2x_(i+1)=3x_i+1. Both endpoints tend to L, giving L=-1. Thus any other 3-adic limit implies root termination. In particular no nonroot positive periodic orbit converges 3-adically; periodic points do not thereby become impossible. We do NOT prove all orbits converge.

### VP-05. Exceptional pole trap: exact order and doubly exponential height barrier [PROVED]

If x,y are both -1 mod3^h, then

    2^a(y+1)=3(x+1)+2^a-2
    a=1 mod M_h, M_h=2*3^(h-1).

This uses the exact order of 2 modulo 3^h. The growth pole x=-1 transports as x+1 -> 3(x+1)/2 under a=1; its ternary depth grows by one while the real positive amount grows by 3/2. A genuine finite positive start has r=v2(x+1), x=2^r b-1 (b odd). Its complete branch has r-1 consecutive a=1 steps, then a=t+1, where t=v2(3^r b-1)>=1; endpoint y=(3^r b-1)/2^t. That final letter is NOT optional. If both start and endpoint lie in the pole ball, all intermediate a=1 edges do so too, and t is a positive multiple of M_h.

The exact signed branch change is

    2^t(y-x)=(3^r-2^(r+t))b+2^t-1.

If y>=x, dividing by b>=1 yields the necessary strict inequality 3^r>(2^r-1)2^t. Define

    R_h=min {r>=1 : 3^r>(2^r-1)2^M_h},
    L_h=3^h 2^R_h.

Any nondecreasing confined complete branch has r>=R_h and x+1>=L_h (3^h divides b). Any positive entry satisfying x+1<L_h therefore cannot remain confined indefinitely: every completed confined branch strictly decreases, retains the height bound, and is finite. A positive orbit permanently confined at depth h necessarily has x+1>=L_h at EVERY entry time (apply the same argument with the current state as entry). Since r log2(3/2)>M_h-1 for every nondecreasing branch, log2 L_h grows at least on the order of 3^h. Height is at least doubly exponential in depth h.

Hostile control, valid at every h>=1: take t=M_h and r>=h with 3^r>2^(r+t). Choose a positive b divisible by 3^h and b=(1+2^t)3^(-r) mod2^(t+1) (CRT, odd). Then x=2^r b-1 has exactly the stated branch, y>x, and y=-1 mod3^h. Hence no fixed pole depth forbids expanding branches at unbounded real height. This is NOT an infinite trapped orbit. The receipt constructs these examples for h=1..5.

### VP-06. Necessary sparse pole regeneration [PROVED]

Assume a nonterminating positive orbit converges in Z_3 to -1. For each fixed h its sufficiently late exponents are 1 or at least 1+M_h, by VP-05. The exact logarithmic balance of the genuine integer orbit is

    A_N = N log2(3) + sum_{i<N} log2(1+1/(3x_i)) + log2(x_0/x_N).

The trajectory cannot repeat: otherwise deterministic periodicity plus 3-adic convergence would make it eventually constant at -1, impossible for positive integers. Thus x_i -> +infinity in R (all finite sets have only finitely many visits). The sum correction is o(N), and limsup A_N/N<=log2 3. If E_N counts a_i>1, then for sufficiently late i at fixed h, A_N>=N+M_h(E_N-O_h(1)). Hence

    limsup E_N/N <= (log2(3)-1)/M_h for every h,
    E_N/N -> 0.

There must nonetheless be infinitely many exits a_i>1: every all-a=1 positive rail ends after finitely many steps by its finite v2(x+1). Consequently sustained nonroot convergence requires unbounded a=1 run lengths, ever deeper 3-adic pole windows, exit valuations tending to infinity along exits, and the height barrier in VP-05. This is a necessary structure, not a contradiction. Sparse regeneration might still satisfy it, and the result says nothing about a nonconvergent trajectory.

The sister PINGPONG ARITHMETICI finite departure transducer gives separate least-counterexample exclusion certificates. RC-02 gives the complementary prefix constraint v3(x_i+1)<=i for a hypothetical least counterexample. Neither establishes all adaptive exit costs. Only merge witnesses with a strictly smaller legal source or actual descent resolve a candidate. A promising next probe is to relate the *selected* high exit winding to earliest causal departure cuts in the transducer; not to average away the correlation. See FRONTIER.md.

### Reproduce
From repo root:
```sh
python research/2026-12-26/principia_polorum_virtualium/poles.py > /tmp/poles.json
python -m unittest discover -s tests -p 'test_principia_*.py'
```
Exact receipt is included. Tooling uses Python standard library and inherited modules; no external solver or floating test for integer inequalities.
