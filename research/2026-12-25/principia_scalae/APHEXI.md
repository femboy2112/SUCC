# PRINCIPIA APHEXI ARITHMETICI

**Research only — marked binary–ternary normalization, seven-adic fulcrum, and a witness-preserving Yoneda equivalence.** Exact parent `22ea61cbaa3b3e71afeebd129d172476db402b4e`, Claude's `research/principia-scalae-2026-12-25`, draft PR #1061. Sister input: HOROLOGIORUM GEMINORUM (commit `dc3f3ac2fd775ebb72c5ef7a1ef95052a3e53679`, HG-01–06); [AUREAE](AUREAE.md) AU-04–09; [TRANSDUCTIONIS](TRANSDUCTIONIS.md); [GENESIS](GENESIS.md). No isogeny, cross-characteristic field isomorphism, or normality claim.

The fulcrum is not a fourth clock arbitrarily grafted onto three previous clocks. It is a place at which the two relative multiplicative windows have an invertible simultaneous principal-unit Jacobian. The right category retains the common source, torsion, denominator and winding instead of trying to make completed local fields themselves equivalent. We derive a genuine representable equivalence, a singular-place resolution, actual dynamically conjugated prime births and a growing finite-depth selected cancellation corollary. The full nonlinear cofactor remains open.

## AP-01. Two arithmetic windows; one marked source [PROVED LOCAL]

Put L=Z², with signed coordinates (a,b). Its two multiplicative windows are

    W(a,b)=2^a 3^b,       V(a,b)=5^a 11^b.                 (AP-1)

They are injective maps to positive rationals (unique factorization), and on N₀² they give isomorphisms onto the respective smooth multiplicative submonoids of N_{>0}. Componentwise advance/divisibility on these marked monoids gives isomorphic poset categories; every source point is distinguished by its representable hom-functor. A signed difference is not a nonnegative ordinal, and neither submonoid is all N. These are different embedded integers, not an equality W=V. One can recover each window from the valuation witnesses of the other exactly: v₂(W)=v₅(V)=a, v₃(W)=v₁₁(V)=b. This recovery already uses the prime-resolved source, not discarded local unit phases.

HG-04 maps W forward into the **units** at 5/11: log base 2 gives (a+c₅ b mod 4·5^(k−1), a+c₁₁ b mod 10·11^(l−1)); CRT/kernel give the legal finite reports, not an inverse on the unmarked clock. Our simultaneous reports below use *both* windows at each place. They do not assume the two separately completed windows are independent.

The user's four seven identities have maximum common quotient exactly 7: 2³−1=3²−2=11−2²=(5²−11)/2=7. The last equality involves division by 2, a unit at 7. This gives 2³=1, 3²=2, 11=4, 25=11 mod 7. The nontrivial new statement is a full-depth invertibility result, not merely these equalities.

## AP-02. Literal normalized local unit charts [PROVED LOCAL]

For a prime p strip the valuation from each window and retain it as a mark. At 2 additionally strip its sign in {±1}; at odd p raise the unit to p−1, retaining its original residue/torsion separately (at 3 equivalently remove its sign). Let ell_p denote the exponent of the indicated generator in the principal unit group:

| p | generator g | principal depth c |
|---|---|---|
| 2 | 5 | 2 |
| 3 | 4 | 1 |
| 5 | 16 | 1 |
| 7 | 729=3⁶ | 1 |
| 11 | 1024=2¹⁰ | 1 |

For every k≥1, exponent mod p^k is in bijection with the group 1+p^c Z modulo p^(k+c). Indeed v_p(g−1)=c, and binomial induction gives v_p(g^(p^j)−1)=c+j (at 2 use c≥2). The generator has exact order p^k in a group of size p^k. The digit lifting is exact, unique and reduction compatible. Thus ell_p extends as an additive coordinate on the full principal group, with no real branch logarithm. Negative exponents are legal units; denominators of the original windows are retained. All matrices below are over Z_p, and their entries are these literal normalized local exponents.

At 2, remove powers of 2 and signs, then

    F=ell₂((-3)^b)=mu b,
    G=ell₂(5^a(-11)^b)=a+lambda b,
    M₂=[0 mu; 1 lambda] == [0 1; 1 1] mod 2.

Both mu,lambda odd because −3 and −11 are 5 mod 8. In particular b is recovered from F and a from G−lambda b. At 3, remove powers of 3 and signs:

    F=ell₃((-2)^a)=a/2,
    G=ell₃((-5)^a(-11)^b)=alpha a+beta b,
    M₃=[1/2 0; alpha beta] == [2 0; 1 2] mod 3.

Here (−2)²=4, and alpha=1,beta=2 modulo 3 by direct reduction modulo 9. At 5, fourth powers give

    M₅=[1 ell₅(3⁴); 0 ell₅(11⁴)] == [1 2; 0 1] mod 5.

The first window is a unit; the second has valuation a. All three determinants are units, hence inversion holds at every depth, compatibly. Original torsion and valuation marks are never silently identified with their principal projection.

## AP-03. Seven as an exact full-depth fulcrum [PROVED LOCAL]

Both windows are units at 7. Their simultaneous sixth-power logarithmic map is

    (F,G)^t = M₇ (a,b)^t,
    M₇=[ell₇(2⁶) 1; ell₇(5⁶) ell₇(11⁶)]
       == [5 1; 1 5] mod 7,
    det M₇ == 3 mod 7,    M₇^(-1) == [4 2; 2 4] mod 7.   (AP-2)

Proof: the first digit of ell_p(u) is ((u−1)/p^c)/((g−1)/p^c) mod p. At 7 the denominator is 6; the numerators for 2⁶,3⁶,5⁶,11⁶ are 2,6,6,2 mod 7. Thus (AP-2) is nonsingular, and the adjugate gives the unique inverse in Z₇ and at every finite depth. Neither principal window alone is an injective two-coordinate report. Seven is a *simultaneous* full-depth fulcrum, not a universal unique prime (the other nonsingular charts above are also exact).

Original residues at 7, written multiplicatively in generator 3, have exponents 2a+b and 5a+4b mod 6; the two agree mod 3, and their parities give b and a respectively. Exactly 12 of 36 pairs occur: the determinant of the torsion matrix is 3, and its kernel on (Z/6)² has size three. Retain this constraint and the original torsion, do not replace the full sixfold law by a seven-power report.

## AP-04. Eleven's missing digit, and its universal witness repair [PROVED LOCAL]

At 11 the raw simultaneous principal report is

    F=a+c b, G=d a,
    c=ell₁₁(3¹⁰), d=ell₁₁(5¹⁰).                       (AP-3)

Since 3⁵−1=242=2·11² and 3⁵+1 is a unit, v₁₁(c)=1; directly 5¹⁰−1 has valuation one, hence d is a unit. The determinant −dc has valuation exactly one. The image over Z₁₁ is precisely F−d^(-1)G ∈11 Z₁₁; the map is injective over Z₁₁ but not surjective onto arbitrary pairs. At raw finite depth k, every legal pair has exactly eleven aliases b mod 11^k (b determined mod 11^(k−1)). In particular at k=1 the missing coordinate disappears entirely. The repair is the *carried witness*

    H=(F−d^(-1)G)/11=(c/11)b,
    (a,b) -> (d^(-1)G,H),    c/11 == 3 mod 11.           (AP-4)

Use k+1 raw digits to recover k full normalized digits, or retain H at depth k as an explicit witness. Dividing arbitrary finite residue representatives by 11 is not well-defined; AP-4 specifies the lift or witness. In particular a quotient calculated after truncating F,G to k digits cannot restore that loss. The rectified matrix is diag(1,c/11), a unit determinant. The delay at HG-04 is the same literal 3-clock ramification, not a free unobserved digit.

## AP-05. The actual Yoneda statement and integral realization [PROVED LOCAL]

For each p in S={2,3,5,7,11}, let R vary functorially over commutative unital Z_p-algebras. The source functor A_p(R)=R² is represented by Spec Z_p[A,B]. We extend the coefficient matrices of AP-02–04 as polynomial maps; we are **not** asserting the existence of p-adic logarithms on arbitrary R.

For p≠11 the target functor is H_p(R)=R² with the two principal-report coordinates. The matrix and its inverse are natural in R (coefficient evaluation and linear arithmetic). At p=11 the target functor is the witnessed incidence scheme

    H₁₁(R) = {(F,G,H) in R³ : F=d^(-1)G+11 H}.
    (a,b) -> (a+c b,d a,(c/11)b);
    (F,G,H) -> (d^(-1)G,(c/11)^(-1)H).                (AP-5)

Both compositions are identity on every R, including rings with 11-torsion; the equation alone without H does not imply this. Over F₁₁ the raw F,G map forgets b, whereas the represented incidence functor recovers it. Thus the natural transformation between representable functors is an isomorphism. Yoneda gives the unique inverse isomorphism of representing affine schemes (equivalently evaluate the two transformations on their universal points). This is a witness-preserving Yoneda equivalence, not a claim inferred just from cardinalities. The prime-local coefficient categories differ; the product of these equivalences is legitimate, not a map of p-adic fields of different residue characteristic. Torsion/valuation/actual history marks are attached to both sides and transported identically; restriction to any source-defined legal marked subfunctor is an isomorphism onto its image.

In finite normalized depths k_p, take M=product p^k_p. The rectified charts determine the common exponent pair mod M by CRT; conversely its residues generate the full principal reports. This equivalence is natural for reduction between depth vectors. Its inverse limit is product Z_p², and L maps injectively and densely into it, but not onto it: one coordinate with 2-adic value zero and 3-adic value one cannot be an integer. No observer is allowed to guess that an analytic address came from the actual integer. Attach the signed winding witnesses w_a,w_b in Z with the canonical residues a₀,b₀ in [0,M):

    (a,b)=(a₀,b₀)+M(w_a,w_b).                         (AP-6)

Reduction of depth changes winding by the usual Euclidean division; this gives an exact finite-address-plus-carry realization of L and its positive cone. The ordinary integer windows AP-1 and ordinal time marks are thereby retained. For every affine, source-defined chronological step, transport by conjugating through the chart; this creates a conjugacy of marked transition systems, not an automatic conjugacy with an unrelated Collatz or elliptic time.

**Barrier:** no continuous identity extension from the 5/11 topology on Z to the 2/3 topology on Z: 55^j→0 at 5 and 11 but remains a unit at 2 and 3. The unmarked 5/11 completed lattice does not naturally produce the missing 2/3 digit sequences. Yoneda does not annul this obstruction. The equivalence resides in the common witnessed source and the simultaneous *two* windows at every place. The normalization is also not a continuous injective map of all of N's arithmetic into only the two multiplicative smooth monoids. An ordinal n is carried as source label; in particular the map (a,b) -> n need not be injective without that label.

## AP-06. Bare reverse 5/11 window: exact compatibility and lost freedoms [PROVED LOCAL]

There is a useful tomography of what V alone actually does at 2,3,7. For principal depths r,s≥1 at 2,3 and t≥0 at 7 write its reports

    x=a+lambda b mod 2^r; sigma₂=b mod 2;
    y=alpha a+beta b mod 3^s; sigma₃=a+b mod 2;
    z=5a+4b mod 6; w=c₅ a+c₁₁ b mod 7^t.

Here the sigma entries are signs expressed as bits and the c's are the 7-adic coefficients of AP-2. Exact necessary and sufficient compatibility is

    sigma₃=x mod 2;   z=x−sigma₂ mod 2;   z=2y mod 3.   (AP-7)

Necessity follows from the stated coefficient residues. For sufficiency choose b of parity sigma₂ and a from x−lambda b at 2; at 3 choose b freely and a from y−beta b divided by alpha; at 7 choose b freely and a from w−c₁₁ b divided by c₅. CRT independently patches both integer exponents. The three disjoint relations impose index 12 in the product report group (two parity relations and one ternary relation). Thus the reverse window indeed couples binary and ternary torsion and their common seven report, but leaves actual principal free directions. E.g. at 2 the principal equation alone has a one-dimensional kernel over Z₂ regardless of r. AP-7 is exact closure, not a stochastic mixing statement.

## AP-07. Transport the authentic prime-jet numerator lattice [PROVED LOCAL]

Use AU-05's signed *literal* born ports P*_p(n), p=5,11, on the actual BBP shell. Each delivery is the signed lane lift

    delta_p(n)= sum_{8n-i divisible by cutoff D_p}
                    w_i inv( (8n-i)/p^v mod p^v ) / p^v,

with v=v_p(8n-i), terms v=0 interpreted as zero, poles and coefficients those of the original BBP history. The inverse is the canonical least residue modulo p^v, not an inverse modulo some larger p-power (the latter changes integer winding). P*_p(0)=0, P*_p(n)=16P*_p(n−1)+delta_p(n).

Let E_p(n) be the running max exponent of the included lane denominators (retain it even if a numerator cancels). Define signed integer coordinates

    a_n=5^E₅(n) P*_5(n),   b_n=11^E₁₁(n) P*_11(n).
    v_n=(a_n,b_n)^t,
    A_n=16 diag(5^ΔE₅,11^ΔE₁₁),
    f_n=(5^E₅ delta₅,11^E₁₁ delta₁₁)^t,
    v_n=A_n v_(n−1)+f_n.                              (AP-8)

This is an exact native signed integer lattice driven by the original prime jets, not an independent set of synthetic Euler walks. For fixed shell envelope E_p use the same formula with ΔE=0. The new windows (AP-1) encode these signed coordinates as exponents; they are not the prime factorization of the BBP state or π. Keep the full original cofactor C(n)=U_n−P*_5(n)−P*_11(n), the birth marks (including zero net delivery), Gamma history, all other lanes (including ternary), Talisman and analytic tail. AP-8 and these carried registers reconstruct the original rational U_n row by row; no new information is fabricated.

Inside any rectified local chart M_p, transport exactly:

    Y_n=M_p A_n M_p^(-1) Y_(n−1)+M_p f_n.             (AP-9)

The chart is invertible; the forward chronological step itself need not be a unit at p. At 7 every bare chronological tick with no envelope expansion is scalar multiplication 16. A unit 5-birth or 11-birth (one exponent depth expansion, other unchanged) yields respectively

    M₇ diag(80,16) M₇^(-1) == [1 3; 4 4] mod 7;
    M₇ diag(16,176) M₇^(-1) == [0 3; 4 3] mod 7.     (AP-10)

Both off-diagonal terms are nonzero. This is genuine cross-coordinate transport of a native local event in the normalized observation basis. The full additional translation M₇ f_n must also be carried. It is only a coordinate coupling, not itself statistical independence; simultaneous births, higher increments and exact signed carry obey AP-9 without approximation. In particular HG's distinct elliptic curve clocks are not replaced by a spurious global isogeny.

## AP-08. Selected normalized-report cancellation [PROVED LOCAL, inherited AU-07]

Use AU-05/07's fixed shell envelopes, original good-epoch definition, harmonic range, λ=log(2+B), and exceptional mass ε_B. Take the full union birth partition; on an epoch the signed numerator pair evolves by multiplication 16 each tick. For depth vector k_p all rectified report coordinates are linear functions of those integers modulo p^k_p. At 2, after at most ceil(k₂/4) ticks (and one extra tick for torsion), the coordinates vanish. At the odd places the exact orders of 16 are

    3^(k₃−1), 5^(k₅−1), 3·7^(k₇−1), 5·11^(k₁₁−1).

Proof: reduce mod each prime then use the same binomial valuation induction as AP-02; 16−1=15 and v₇(16³−1)=v₁₁(16⁵−1)=1. Original torsion mod p−1 is constant after its 2-primary factor settles (16=1 mod 3 and 5); attach any legal periodic HG/AU report via its period J_geom. Define

    J=lcm(3^(k₃−1),5^(k₅−1),3·7^(k₇−1),
          5·11^(k₁₁−1),J_geom).

We use normalized AP-4 at depth k₁₁, not additional unrectified higher precision; if also reporting the raw extra digit, increase the 11-period accordingly. After at most ceil(k₂/4)+1 transient rows per epoch, the entire declared finite report is a function of (epoch, absolute time mod J), even at growing precision. For conditioning including epoch labels the stable cells are coarsenings of this finer partition with transient rows removed. Equivalently refine the finer partition by isolating every transient row. The extra projection power cost is at most O((k₂+1)λ²/B): on a cell of size m deleting t entries, the difference in conditional squared means for a bounded unit phase is bounded by 4t/B (by conditional variance or orthogonal projection onto the split cells). There are O(λ²) epochs (AU-05).

Write Z=e(X₅+X₁₁) for AU-07's actual selected born-primary phase, with both fixed nonzero harmonics. AP-8 retains the same X's; passage to the finite normalization report does not change Z. Conditional projection onto the declared report R obeys the AU-13 bound, with the extra transient cost:

    ||E_B[Z|R]||² ≪ λ² J/B+B^(−1/6)λ³+ε_B
                   +(k₂+1)λ²/B.                     (AP-11)

For axes add AU-07's O(J/Q_min), with Q_min ≳ B/λ^(1+.01) on the original good epochs. Thus under λ²(J+k₂+1)/B→0, all nonzero fixed two-primary harmonics vanish conditionally in averaged-cell L²; the axes follow too. Finite trigonometric approximation gives selected torus tests as in AU-07. This extends the inherited bound to actual binary, ternary, seven-adic, rectified eleven, and torsion reports jointly at growing depth (plus legal periodic geometric reports). It does not manufacture a second independent estimate, does not assert equidistribution of the lattice coordinates themselves, and does not apply to arbitrary history-selected partition refinements.

Illustrative growing resolution: choose k₂=⌊log B⌋, k_p=1+⌊log_p(B)/16⌋ for odd p in S, and keep J_geom fixed. Then J=O(B^(1/4)), so AP-11 tends to zero. Winding, exact time and full unwrapped integers are retained in the state but NOT lent to the finite report as unrestricted predictors: conditioning on full-resolution phase/exponent data could reconstruct the tested phase and give projection power one. The common-history Gamma/near-conic conclusions of AU-07 remain for the pure tested ports; no automatic cancellation against the full complementary factor results.

## AP-09. Adversarial boundaries and next gate [OPEN]

1. A bare seven torsion quotient is noninjective; a bare reverse principal window misses a local free direction; raw eleven misses exactly one finite digit. The counterexamples survive every numerical precision unless the correct witnesses are supplied.
2. On the full marked lattice the target is genuinely reconstructible; on unmarked product completions the integral realizability test is not automatic (AP-05). No claim of all-N reconstruction from 5/11 alone.
3. The AU-08 altered-origin same-force suffix preserves literal born deliveries and seeds of the selected born banks, hence every AP finite chart and legal derivative of them, while the complementary completed phase can lock. The absolute origin conditions reject that synthetic restart, but the chart equivalence alone cannot bound the authentic complement. The complete U_n and Gamma/Talisman carry remain in every legal state.
4. The next discriminator is quantitative **cross-primary cofactor leakage** for the true zero-origin history in normalized coordinates: on growing cells prove decay of the conditional correlation between the literal signed paired X₅,X₁₁ phase and e(complement), or its actual floor/selected Gamma derivative, against the selected BBP numerator (not a newly sampled phase). AP-11 handles only report-measurable bounded weights via Cauchy–Schwarz; prove the residual part orthogonal to those reports negligible in the *paired* character, not necessarily in norm. An identity or equality of representable functors does not supply this analytical cancellation. Base-16 π normality remains OPEN.

## Reproduction and controls

Run `python aphexi_probe.py > APHEXI_RESULTS.json` and the dedicated unittest suite. Digit lifting and literal modular powers are independent calculation paths; test signed exponent pairs, all five charts, all four depths, reduction and inverse, raw eleven mutation, CRT signed winding, exact native rational transport in five charts. In the larger modular probe a fixed shell integer numerator is delivered with the inverse modulo its *actual* lane primary power and then transported modulo lcm(shell envelope, report modulus). This is necessary: choosing the inverse modulo the whole shell is phase-equivalent but may alter other-place winding. Small-shell independent rational check audits the lift. The numeric conditional powers over true epochs and full finite report residues (with torsion) at B=256,65536,262144 are finite calibration, including the fully resolved positive control at B=256. The exact controls are not statistical evidence of π normality. See [ledger](APHEXI_CLAIMS.md) and [receipts](APHEXI_RESULTS.json).
