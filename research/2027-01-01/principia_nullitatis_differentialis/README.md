# PRINCIPIA NULLITATIS DIFFERENTIALIS — neutral anchors and one-rank transport

2027-01-01. Same draft branch as LOCALIZATIONIS HILBERTIANAE (#1259), starting at 620c6393aace4c946af05e2ab7101582327135cd. Author's new constructional instruction: null-information rather than numerical zero; use the multiplicative unit when appropriate; locate the first unseen differential and lift one rank so that one computational step transports it into the visible jet. Her three preceding leads are causal boundary/hidden coupling, Gamma finite-continuum memory, and shared actualized neutral anchor. Distinguish the new results from the classical identities and from unanswered arithmetic comparison obligations. No claim of third-party access to earlier research.

## ND-01 — exact unit-neutral Newton transport

Let R be a commutative ring, A an abelian multiplicative group, B_d(n)=binom(n,d) for nonnegative integer n (zero for n<d). Declare the forward orientation. Pascal gives ΔB_d=B_(d-1) for d≥1. For fixed a in R, h(n)=a B_(r+1)(n) has Δ^i h(0)=0 for i≤r, Δ^(r+1) h(0)=a. Its primitive is normalized at the original anchor h(0)=0. The one-step rule for the whole paid jet j_i(n)=Δ^i h(n) is

    j_i(n+1)=j_i(n)+j_(i+1)(n).

Thus the first hidden rank r+1 feeds visible rank r after one clock step. If it is nonzero the previously equal visible r-jets at n=0 become unequal at n=1. If one requests a primitive of the already hidden rank r+1, it is rank r+2 and requires two differences to reach r; do not confuse these two conventions. For group element g in A, G(n)=g^B_(r+1)(n), set D G(n)=G(n+1)G(n)^(-1). Then

    D^i G(n)=g^B_(r+1-i)(n), i≤r+1;
    D^i G(0)=1 for i≤r;
    D^(r+1)G(0)=g;
    D^i G(n+1)=D^i G(n) D^(i+1) G(n).

The unit is a null-information report, not proof that g=1. Integer-valued divided-power basis is evaluated before base change: no division by (r+1)! in R. For formal arbitrary coefficient c in R use the square-zero unit 1+ηc in R[η]/(η²). The injective coefficient law (1+ηc)(1+ηd)=1+η(c+d) gives the identical construction without exponent ambiguity. This is a local model for attaching a coefficient at a common neutral anchor, NOT an arithmetic specialization of arbitrary actual periods. If r is only a visible readout level, exposing the hidden jet requires a paid evolution which does not preserve the observation kernel. A perpetually blind kernel (VN-01) cannot be exposed by any factored readout. One computational tick on the paid differential state is not one scalar observation with no history.

For fixed maximal degree d, Newton jet evaluation f ↦ (Δ^i f(0))_(0≤i≤d) has triangular unit pivots (B_i(n)=0 for n<i, B_i(i)=1); it is invertible over every R on the declared binomial-word module. Rank grows by one when appending one independent coefficient direction, without identifying the successive quotient with an independent arithmetic source. Two such directions can have different formal coefficients but the same observed endpoint.

## ND-02 — native BBP neutral-fiber primitive and period holonomy

Pinned source: [VN-04](https://github.com/femboy2112/SUCC/blob/babf293290bf6a9c14457e9b2d999e960f3a11bc/research/2027-01-01/principia_vestigiorum_nullorum/README.md), blob 54561912defd9b70866debb1c5e5a2f4e8aa7f6c. It uses U_0=0, U_n=16U_(n-1)+r(n), r(n)=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2). Reduced denominator is odd. Its pinned BC isometry F:Z_2→Z_2 has F(0)=0, F(n)=U_n. Consequently R_k(n)=U_n mod 2^k=0 iff n=j2^k. At those marked returns the next-level character equals χ(j)=(-1)^j by valuation equality. This is an actual finer report of the old source.

Construct Ψ(j)=(-1)^B_2(j), so Ψ(0)=1 and DΨ(j)=χ(j). Both remain on the original source (the new primitive is a derived return-address reading, not a new U_n). On j mod 4, (χ,Ψ)=(+,+),(−,+),(+,−),(−,−). All four cells occur. Proof: Pascal and the values at j=0,1,2,3; B_2(j+4)−B_2(j)=4j+6 is even. A period-two primitive is impossible: product χ over a period is -1. More generally a multiplicative signal g_j of exact period L in an abelian group has its unique anchored integral f_0=1, f_(j+1)=f_j g_j. Then f_(j+L)=P f_j, P=product over the period. If P has order q, the primitive has exact period Lq (any period of f is also a period of g, hence a multiple of L); if P has infinite order, there is no finite period. This is boundary holonomy, not arbitrary hidden information injected into a fixed deterministic recurrence.

At larger depth define ψ_b(j)=(-1)^B_(2^b)(j); for binary j these are its b-th bit characters. Over F_2, (1+x)^j=product_(b:bit_b(j)=1)(1+x^(2^b)); only the b-th bit supplies the exponent 2^b. Hence a d-character cube is completed on all 2^d return addresses in a single full block. The authentic map j↦R_(k+d)(j2^k) is bijective onto the residue fiber by the BC isometry. Conjugate bit flips j↦j XOR 2^b by this bijection, giving commuting involutions and all joint cells. This is a lawful permutation of the MARKED finite source set, not a deformation at the same full n. The final boundary is restored after inverse switches, the intermediate full marks are not held fixed. VN-04 uniqueness remains in force: equal seed and forcing imply no arbitrary hidden value edits. Full carrier/observer comparison preservation needs a separate theorem.

## ND-03 — Lorentz boundary rail and full-factorial controls

In the declared null coordinates take q(u,x,v)=uv−x² and null rotation B_a(u,x,v)=(u,x+au,v+2ax+a²u). Direct expansion over a commutative ring proves q∘B_a=q, B_b B_a=B_(a+b), inverse B_(-a). On observable horizon u=0 this keeps x, q and u fixed while changes v by 2ax. For two marked lanes sharing the projected u, start at (u,x1,v1,x2,v2)=(0,1,0,1,0); let B_a act on lane one and B_b on lane two. They commute, fix the visible endpoint, and after inverse switches the full endpoint is restored. The intermediate hidden readings (2a,2b) with a,b in {0,1} have all four joint cells at odd primes. At p=2 the cells collapse, so retain the integer carry; this is the adverse control. On the true real null ray q=u=0 we also have x=0 and this rotation does not shift v. Therefore a zero observable is not necessarily a metric null ray; two independent lanes require actual extra geometric structure. This is a model of the proposed boundary rail, not physical evidence of hidden coupling or a proof of actual arithmetic period access. The gamma Lorentz factor and Euler's constant are distinct objects.

Source context: [Nov 3 causal Lorentz gluing](https://github.com/femboy2112/SUCC/blob/620c6393aace4c946af05e2ab7101582327135cd/research/2026-11-03/causal_lorentz_gluing/PROOFS.md), [Dec 17 radial Lorentz rigidity](https://github.com/femboy2112/SUCC/blob/620c6393aace4c946af05e2ab7101582327135cd/research/2026-12-17/principia_rigiditatis_lorentz_radialis/MANUSCRIPT.md). These have different specific domains; do not identify this null rotation with their frame without a transport map. Same endpoints do not imply zero holonomy (e.g. integral dz/z around origin). Need actual common-cochain transport, not just same coarse value.

## ND-04 — Euler–Mascheroni as exact logarithmic memory centering

The parent [determinant reconstruction](../principia_localizationis_hilbertianae/DETERMINANTIUM_REFLEXORUM.md) uses positive-integer carrier D e_n=n^(-1)e_n. Let E_n be independent exponentials of rate n in a mathematical model using those same spectral labels, Y_N=sum_(n≤N) E_n, X_N=Y_N−H_N, H_N=sum 1/n. Laplace transforms give

    E exp(−z X_N)=exp(z H_N) product_(n≤N)(1+z/n)^(-1)=F_N(z)^(-1),
    F_N(z)=det₂(I+z D_N).

For real z≥0 the law of Y_N equals that of maximum of N independent rate-one exponentials: maximum CDF (1−exp(−y))^N for y≥0, transform N integral_0^1 u^z(1−u)^(N−1) du=product n/(n+z) by elementary beta recurrence. Uniqueness of Laplace transform proves the law; equivalently independent exponential spacings yield it. Finite transform extends to Re z>−1. X_N is centered, with independent mean-zero increments of variance 1/n². Therefore X_N is Cauchy in L², and E|X_infty−X_N|²=sum_(n>N)1/n²≤1/N. Since Y_N−log N converges in law to −log T for T standard exponential (CDF exp(−exp(−y))), and H_N−log N→γ, the limit law is

    X_infty =_law −log T−γ,
    E exp(−z X_infty)=exp(γ z) Gamma(1+z)=F(z)^(-1)
                       (Re z>−1).

This is the exact reciprocal regularized determinant with Euler–Mascheroni as the finite-to-continuum centering offset. E log T=−γ follows from Gamma'(1)=−γ. For |z|<1 the log transform has Taylor coefficients (-1)^m ζ(m)/m for m≥2 and no linear term. Gamma is precisely the correction discarded in centering relative to log N. A finite visible bank of orders through K can stream H_N and sum_(n≤N)n^-m (2≤m≤K) with K accumulator registers plus clock, and one finite part H_N−log N; register count is fixed, bit size not bounded, no lossless arbitrary history compression or proof of uniqueness. The variance error O(1/N) implies L² norm O(N^-1/2); alone does not yield LH-03's precision-vs-height-and-rank growth. The model is not a stochastic alteration of the BBP source.

## ND-05 — identify the exact two missing linear jets and lift them to one common unit

Write ℓ=log(2π), F(s)=det₂(I+sD)=exp(−γs)/Gamma(1+s). In a simply connected neighborhood of (0,0) use the analytic logarithm fixed by A(0,0)=1. The actual archimedean two-coordinate germ

    A(s,t) = Gamma(1+s)^(-1) (2π)^t
           = exp(γs+ℓt) F(s)

has ∂s log A(0,0)=γ, ∂t log A(0,0)=ℓ. Removing its degree-one log part yields exactly F(s); the normalization deletes both unknown first-order coefficients and leaves every higher log coefficient unchanged. On the original diagonal s=t=z, the deleted jet is γ+ℓ, equal to the reflected logarithmic-zeta sum from the October 30 donor (parent scoreboard). Observing normalized higher log derivatives alone cannot resolve these two linear gauges. On the diagonal even the unnormalized derivative sees only their sum.

A native higher primitive with a shared multiplicative anchor is

    Q(s,t)=exp( integral_0^s log(Gamma(1+x)^(-1)) dx + ℓ t²/2 ).

Then Q(0,0)=1, d log Q(0,0)=0, D² log Q(0,0)=diag(γ,ℓ), ∂s log Q=log A(s,0), ∂t log Q=log A(0,t). Also (∂s+∂t) log Q=log A(s,t), so one declared computational derivative reconstructs the entire two-coordinate lower germ. Taking the diagonal first gives (d/dz) log Q(z,z)=log A(z,z); only γ+ℓ survives as second derivative. The two-axis differential before projection retains the two coefficients at a shared neutral anchor without making them independently changeable actual numbers. Both constant and first-order jets of Q are neutral, and the second-order jet is where the two coefficients are now stored. Iterated primitives can move them to any paid higher rank. For finite Taylor truncations, use formal-power-series integration over Q or divided powers (integer indexing) with anchor fixed; do not invert bad-prime factorials. Analytic integration and arithmetic base change are not identical operations.

Rank distinction: the actual numerical Hessian of this constructed Q has two nonzero diagonal entries (γ>0, ℓ>0), but this is not algebraic independence of those entries. Formal two-variable coefficient slots, independent directions in an analytic chart, and two-dimensional arithmetic comparison/Galois access are different statements. A relation on a diagonal does not imply a relation across product charts (counterexample s−t). Nor do identical normalized higher jets identify the missing affine coefficients. Even e^(a s + b t) F(s) for arbitrary a,b has the identical normalized log jet. To match Paper XXIX, lift the ACTUAL comparison under its permitted period coefficient category to a common integral/cochain witness, prove the two switches lawful at fixed full source and relation, and derive enough precision vs paid height/rank volume. No polynomial independence is inferred from this construction.

## Frontier / claim ledger

Disclosed local formulas: ND-01; ND-02 conditional on pinned BC theorem; ND-03 exact algebraic model; ND-04 stochastic identity and norm bound; ND-05 analytic germ and differential identity. Observed finite controls: run python probe.py; receipt.json. The probe uses exact Fraction arithmetic, unreset signed BBP lanes, composite and prime characteristic Newton tests, all finite cube composition cells, exact finite maximum beta integrals and variance controls; no full SUCC/Lean suite. The two-coordinate germs are proved by differentiation, not claimed independently tested by a CAS.

Conjectured route: original neutral source → next-depth bit → derived primitive/holonomy → paid two-lane common-cochain product → actual comparison-preserving mixed differences, then leading-rank contradiction. Access/route gap: product of authentic different marks is not independent variation at a fixed marked comparison. Adverse controls: (a) fixed n+forcing gives singleton actual lift, (b) characteristic-two null rotation collapses, (c) same coarse anchor or same diagonal sum permits arbitrary missing jets, (d) reciprocal Lorentz shrink pays inverse expansion; full-height norm cannot simply be declared small, (e) determinant tail/variance alone does not meet LH-03. Probe sought: explicit legal source-preserving comparison diagram with separately based axes, null flag, derivative lowering, and paid height; compare full factorial cells against a deliberately mutated comparison. For an arbitrary coefficient, formal neutral attachment is possible but actual period comparison lifting remains unproved. Do not promote these local correspondences into a proof of Euler's constant's transcendence, simultaneous independence, physical hidden coupling, or proof provenance.
