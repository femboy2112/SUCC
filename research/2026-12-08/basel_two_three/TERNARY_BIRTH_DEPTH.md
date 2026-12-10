# Almost every chronological register reaches near-maximal ternary denominator depth

Use the exact original BBP recurrence U₀=0, U_n=16U_(n−1)+r(n), where r(n)=Σ_j w_j/[8(n−1)+j] on j=1,4,5,6 with weights 4,−2,−1,−1. The multiplier 15 is the projected phase from #758. Put

    d_n=max(0,−v₃(15U_n)),

with d=0 at zero. This is unchanged on replacing 15U_n by its real fractional part. For a uniform clock in any integer shell B≤n<2B, B≥1, write P_B for its empirical probability.

**Depth theorem.** For every a≥1 with q=3^(a+1)≤B,

    P_B[d_n<a] ≤ (9/2)(q/B)^κ,      κ=log(3/2)/(5 log3).

In particular the expected value of |d_n−log₃ B| is bounded by an absolute constant on all shells, and for any fixed 0<ε<1 the fraction with d_n<(1−ε)log₃ B is O(B^(−εκ)). This is a near-maximal finite-place order on actual rational states, proved without a random-residue model. It is permissible for the explicit finite bound to exceed one on short separations of scales.

## The four births at one resolution

Write c=8−j. Exactly when q divides some 8n−c the projected force 15r(n) has depth at least a; call this a birth at level q. Since q≥9 and the four c differ by at most five, at most one address is divisible by q. All weights are ternary units. The unique deepest term cannot cancel in its row. If no address is divisible by q all four valuations after multiplying by 15 exceed −a.

Multiplication by 16 preserves depth. Between births the indicator d_n≥a is constant; when a birth occurs, the indicators just before and after cannot both be zero. These assertions follow from the ultrametric inequality applied to the recurrence. Consecutive level-q birth times partition the clocks into half-open intervals from each birth up to the next. Deep intervals cover at least one interval on either side of each birth. The property uses no assumption on the incoming register.

There are four births per period q, with explicit gaps:

| q | Birth positions in order, modulo q | Following gaps, cyclically |
| --- | --- | --- |
| 8u+1 | 1+u, 1+4u, 1+5u, 1+6u | 3u, u, u, 3u+1 |
| 8u+3 | 2u+1, 3u+2, 4u+2, 7u+3 | u+1, u, 3u+1, 3u+1 |

Indeed put 8n=mq+c, so m≡j/q mod 8. The powers of three have precisely the two displayed residues mod 8. Pair the two short neighboring gaps and the two long neighboring gaps. Each pair shares a birth, hence includes at least the shorter gap's length of deep clocks. A suitable aligned block of four gaps therefore contains at least (q−1)/2 deep states. In an arbitrary interval J of positive clocks discard fewer than 2q endpoints to tile its interior with such aligned blocks. Its shallow fraction is at most (q+1)/(2q)+2q/|J|.

## Nested chronological passage

If Q=243q, every Q-birth also is a q-birth. Every complete Q-gap is a disjoint union of complete q-gaps and has length at least (Q−3)/8≥30q. The preceding interval bound implies the shallow q-gaps occupy a fraction at most 5/9+2/30<2/3 within any Q-gap, regardless of its starting state.

Start with q_0=q and q_j=243^j q up to K=⌊log_(243)(B/q)⌋. Cover [B,2B) by all complete q_K-gaps it meets. These start at positive clocks because B≥q_K and the first period has four positive births. The cover length is at most B+2q_K≤3B. For each descent, discard parent gaps already deep at the parent threshold (all their states are then deep at the lower threshold). On every remaining parent gap the total length of shallow child gaps is at most two thirds of its length. At level zero the surviving length is at most 3B(2/3)^K, which gives the claimed bound. This argument uses real chronological addresses and exact nested grids.

On a zero-seeded shell every injection comes from an integer address below 16B, and integer multipliers cannot enlarge the maximal ternary denominator. Thus d_n≤log₃(16B). Put m=⌊log₃B⌋. For j≥1 with m−j≥1 the theorem gives P_B[d_n<m−j]≤(9/2)3^(−κ(j−1)). Sum over j, bounding the first few terms by one, to bound the expected shortfall from m. The probability statement follows by rounding the depth threshold to an integer. At the first clock U₁=47/15 already exposes a ternary denominator. Projection by 15 removes this factor, then the address 9 at clock two reintroduces it at projected depth one.

## The finite-place tripling defect survives while the real one can vanish

For any finite sample of rational x_n={15U_n}, replacing x by {3x} lowers each positive d_n by exactly one. The mean drop is P_B[d_n≥1], which tends to one with an explicit power bound. Thus comparing the exact rational empirical measure to its own triple always detects a finite-place difference on sufficiently late shells. Escaping to large ternary depth occurs even at the selected source. The ternary size of these rational representatives is not a continuous real circle observable.

For comparison the continuous Bernoulli defect D₃(B) in [the two-place observer test](TWO_THREE_OBSERVER.md) necessarily satisfies

    D₃(B) ≥ P_B[d_n≥1]² / H²,

where H is any common integer denominator of the sample. For H divisible by 3, interpolate the depth linearly between adjacent H-grid points on the circle. Its grid values at r/H are e−min(e,v₃(r)), e=v₃(H), with the usual depth zero at r=0. The mean squared difference between neighboring heights is 2Σ_(a=1)^e (2a−1)3^(−a)≤2, by counting divisibility among the H residues (at most one of two neighbors is a multiple of 3). Thus the integral of the squared interpolating slope is at most 2H². If σ=(T₃)_*m_B−m_B, the squared integral of this interpolant against σ is at most D₃(B) times half of the slope integral by Fourier Cauchy–Schwarz. Its absolute integral against σ is exactly the mean drop in depth. For H prime to 3 the asserted bound reads D₃≥0. The H⁻² loss allows this continuous defect to tend to zero even while the mean ternary drop tends to one.

The [integer probe](ternary_birth_depth.py) computes the full depth sequence without forming enormous rationals, checks a separate exact rational recurrence on a prefix, verifies the gap words and nesting in both parity classes of q, and reports shell depth counts. The asymptotic estimates follow from the proof. No conclusion about foreign or coupled real frequencies follows from denominator growth alone.
