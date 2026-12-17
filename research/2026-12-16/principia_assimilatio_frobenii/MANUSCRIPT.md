# PRINCIPIA ASSIMILATIO FROBENII — manuscript

Base: Main XXXI, `58fc90ef24ef75d0dd070b023979db06a1524b5d`.
Read against [CUCC](../../../docs/CUCC.md), [METHOD](../../../docs/METHOD.md), [frontier](../../../docs/integration/main_xxxi/FRONTIER.md), [GANDALF rotation](../../2026-12-13/principia_gandalf/SUCC_FUCC_ROTATION.md), [UNITATIS foundations](../../2026-12-14/principia_unitatis_cucc/CUCC_FOUNDATIONS.md), [UNITATIS UZ](../../2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md), [ACUUM](../../2026-12-14/principia_acuum/THEOREMS.md). These are read-only conceptual antecedents. No imported theorem/code or archival original is edited. No priority claim for classical results or standard moment / Hodge arguments.

## AF-01 — marked finite-field carrier (CLASSICAL identities / PROVED LOCAL typing)

Let C/F_q be a smooth, projective, geometrically connected curve of genus g, q a prime power. Write F for the q-power Frobenius morphism on C over the algebraic closure (convention: on cohomology choose its action giving the point-count trace formula). Put N_r=#Fix(F^r)=#C(F_(q^r)), r≥1. Each geometric point belongs to a finite Frobenius orbit. The primitive closed points P have orbit length deg(P). If a_d is the number of degree-d closed points, then

```math
N_r=\sum_{d\mid r}d a_d,\qquad
a_d=\frac1d\sum_{e\mid d}\mu(e)N_{d/e}.
```

The first equation counts exactly d points of an orbit whenever its length divides r; Möbius inversion proves the second. The marked realized relation is (P, x in P, r, F^r(x)=x). SUCC is the lawful evolution; FUCC is the orbit/return ledger; CUCC is the common marked relation. Unlabeled point counts alone recover the abstract orbit multiplicities, not a pointed curve, its spatial contacts or its Frobenius graph intersection pairing.

Formally at u=0, expanding log(1-u^d)^(-1) gives

```math
Z_C(u)=\exp\big(\sum_{r\ge1}N_ru^r/r\big)
=\prod_P(1-u^{\deg P})^{-1}.
```

Classical rationality, duality and Lefschetz trace give, **without needing the weight-one purity conclusion**,

```math
Z_C(u)=\frac{\det(I-uF|H^1(C))}{(1-u)(1-qu)},\quad
S_r=q^r+1-N_r=\sum_{a=1}^{2g}\alpha_a^r.
```

The degree-2g monic characteristic polynomial has integer coefficients, real coefficients and the q-reciprocal symmetry: roots α are paired with q/α, with multiplicities. In particular α≠0. Conjugation is also a symmetry. H^0/H^2 give the pole terms 1 and q^r; dropping them produces a *different* signed source. These are the standard Weil curve facts [R1,R2]. Set S_0=2g (not an interpretation of N_0). Genus zero has no H^1 sector; the Gram below is empty and purity vacuous.

**Crucible:** AF-04 proves an honest orbit system can match all these formal counting/Euler/rationality/duality structures without being a curve or being pure. **Next:** preserve the geometric correspondence, not just orbit counts.

## AF-02 — the exact arithmetic Hodge Gram (CLASSICAL method; PROVED LOCAL identification)

On X=C×C over the algebraic closure let A={x0}×C and B=C×{x0}. Their numerical intersections satisfy A²=B²=0, A·B=1. Let Γ_i be the graph of F^i, i≥0. The degrees give Γ_i·A=1, Γ_i·B=q^i. Define the projected, fiber-neutral graph divisor

```math
D_i=\Gamma_i-q^i A-B.
```

Then D_i·A=D_i·B=0. For j>i, the graph intersection consists of the geometric fixed points of F^(j-i), each with multiplicity q^i:

```math
\Gamma_i\cdot\Gamma_j=q^iN_{j-i}.
```

Justification: the map (F^i,F^j) factors as (F^i,F^i)∘(id,F^(j-i)); pullback of the diagonal by the simultaneous Frobenius multiplies its Cartier divisor by q^i, and the diagonal intersection with the latter graph is transverse because the derivative of positive Frobenius is zero. Self-intersection follows from the normal bundle of the graph of a morphism, (F^i)^*T_C; its degree is q^i(2-2g). Thus Γ_i²=q^i(2-2g), including i=0. Expanding D_i·D_j subtracts q^i+q^j. Consequently for ALL i,j≥0,

```math
\boxed{-D_i\cdot D_j=q^{\min(i,j)}S_{|i-j|}.}
```

This uses the classical graph intersection proof of Weil [R1]. Because A+B is ample and every D_i is orthogonal to it, the Hodge index theorem implies that minus intersection is positive semidefinite on their real span (and definite upon quotienting the numerical radical). Extend complex sesquilinearly. Hence the raw integer Gram, for every n,

```math
B^{(n)}_{ij}=q^{\min(i,j)}S_{|i-j|},\quad 0\le i,j<n,
\qquad B^{(n)}\succeq0.
```

Half-density is the geometric normalization `v_i=q^{-i/2}[D_i]`. The normalized Gram becomes stationary:

```math
\langle v_i,v_j\rangle =m_{i-j},\quad
m_r=q^{-|r|/2}S_{|r|}.
```

The matrix is a congruence by diag(q^(i/2)) of the raw Toeplitz form. In particular its signs can be certified by exact INTEGERS and rational arithmetic without numerical square roots.

**Bra-ket CUCC:** |v_i> is a two-ended graph with fiber boundary removed, not a state on the permutation of finite points. The same source supplies both chronology Γ_i and retained counts N_r. The actual Hodge theorem is the engine that pays positivity debt. It is not obtained from the fact that an auxiliary inverse Hamiltonian is positive.

### Geometrically realized unitary rail

Let H_graph be the complex span of all v_i modulo the null space of minus intersection inside numerical divisor classes. The space is finite dimensional (finite rank of the numerical divisor space of a smooth projective surface [R1]); alternatively its dimension is bounded by 2g via AF-03. Define U v_i=v_(i+1). Stationarity makes this well-defined and norm preserving on finite sums: a null combination remains null under the shift. A finite-dimensional isometry onto its image is surjective on the same space. Thus U is unitary, determined by the source Gram up to a cyclic unitary equivalence. In mathematical bra-ket notation:

```math
|v_i\rangle=U^i|v_0\rangle,\qquad
\langle v_0|U^r|v_0\rangle=m_r.
```

The spectral measure of v_0 records repeated cohomological roots as weights, not distinct vectors. H_graph is a cyclic representation; do not assert a canonical Hilbert-space identification with all of étale H^1 or a physical quantum state.

**Crucible:** AF-04 supplies orbit/duality counterfeit, AF-05 wrong normalization. **Next:** carry the actual two-ended geometric form, not a fitted positive moment sequence, to the integer carrier.

## AF-03 — finite reciprocal inertia and an exact purity certificate (PROVED LOCAL)

### Statement

Let Q(X) be a monic real polynomial of degree D≥1, nonzero roots, whose multiset is invariant under α↦q/α for q>0. Put S_r=Σα^r for r≥0, S_0=D, and form B^(D) as above. Let d be the number of distinct normalized roots z=α/√q; let f be the number of distinct unit-circle roots, and b the number of distinct nonfixed pairs under σ(z)=1/conj(z), so d=f+2b.

Then the inertia (positive, negative, zero) of B^(D) is exactly

```math
\boxed{(f+b,\ b,\ D-d).}
```

In particular B^(D) is PSD iff ALL roots have modulus √q. Moreover its rank is d. One needs only S_0,…,S_(D-1) to evaluate the certificate given the degree AND genuine reciprocal-conjugate-root hypothesis; the hypothesis is essential. This is an adaptation of elementary Vandermonde moment-matrix inertia, with no priority claimed.

### Proof

For distinct normalized roots z_a with multiplicities w_a, q-reciprocity and reality imply σ permutes the distinct roots, preserves w, and is an involution. For every integer k, m_k=Σ w_a z_a^k; m_-k=conj(m_k) (real here). Let V be the D×d matrix V_ia=z_a^i, i=0,…,D-1. The normalized Toeplitz matrix is

```math
T_{ij}=m_{i-j}=(V W J V^*)_{ij},
\quad W=\operatorname{diag}(w_a),\quad J_{ab}=1_{b=\sigma(a)}.
```

Indeed conj(z_(σ(a)))=1/z_a. V has full column rank by its first d Vandermonde rows. WJ is Hermitian since W commutes with J. Each fixed point contributes one strictly positive scalar; each two-cycle gives the block [[0,w],[w,0]], with signs + and −. Full rank of V and congruence invariance of inertia give f+b,b,D-d. Multiplying T by diag(q^(i/2)) on both sides gives B and preserves inertia. QED.

For an explicit hostile probe, interpolate a polynomial of degree <d selecting values +1 and −1 on any bad σ pair and zero on all other roots; the associated moment quadratic form is strictly negative. Root locations are used in this existence proof only. The evaluation algorithm never computes them: exact row/column congruence on B suffices. Repeated roots need no perturbation.

### Exact graph shift from point counts (no roots as inputs)

For a genuine curve let d=rank B^(2g). The first d projected graph classes D_0,…,D_(d-1) are independent by the Vandermonde argument. In this basis let A_g act as D_i↦D_(i+1). Its first d-1 columns are the ordinary successor shift, and its last column is the unique solution c of
```math
B^{(d)}c = b,\quad b_i=q^i S_{d-i}\quad(0\le i<d).
```
This is just resolving D_d against the retained dual graph frame; B^(d) is nonsingular. The construction needs the extra contact S_d, either observed or explicitly reconstructed from the reciprocal polynomial; the probe observes it on its three curves. Since B_(i+1,j+1)=q B_(i,j), the reconstructed matrix satisfies the **exact** relation
```math
A_g^* B^{(d)} A_g=q B^{(d)},\qquad
U_g=q^{-1/2} A_g,\qquad
U_g^{\dagger_B}=U_g^{-1}.
```
The dagger is the genuine Gram adjoint, not the Euclidean matrix transpose. SUCC advances; FUCC reverses in the *transported* metric; CUCC is the authenticated contact Gram. This is precisely the distinction between marked adjoint and naive inverse in GA-40–42 / UC-03. For the elliptic calibration over F_5, N_1=8, N_2=32, so B=[[2,-2],[-2,10]], A_g=[[0,-5],[1,-2]]. Their congruence is exact. The two genus-two matrices and the repeated-spectrum case are also reconstructed by rational solves in the receipt. No characteristic coefficients are fitted to external zeros. A reciprocal model with negative Gram may preserve an *indefinite* form under A_g/√q; it cannot be promoted to a Hilbert unitary merely because the adjoint relation is algebraically true. Positivity is still the Hodge engine.

**Recovery of classical curve RH:** AF-01 supplies reciprocal polynomial and AF-02 supplies PSD with the correct source. AF-03 forces purity. Mapping u=q^(-s) gives Re(s)=1/2. This is a finite-field proof using imported algebraic-geometric theorems; no characteristic-zero conclusion.

**Next discriminator:** on any proposed finite arithmetic carrier, first derive genuine reciprocal polynomial and source Gram; if either is missing the finite certificate cannot be transported. Testing PD at a fixed smaller matrix size is not adequate for unknown growing degree.

## AF-04 — reciprocal Euler counterfeit with all orbit counts (REFUTED: orbit counts + duality imply purity)

Let q=16. Consider the bilateral full shift on 16 symbols, restrict to its periodic points, delete the disjoint full subshifts on two and eight disjoint symbols, and add a separate fixed point. The resulting set is a disjoint union of finite cyclic shift orbits. Its exact fixed point counts, ALL r≥1, are

```math
N_r=1+16^r-2^r-8^r.
```

Every primitive count is a nonnegative integer by the actual orbit construction, not merely a finite check. Its Euler/Artin-Mazur zeta function is

```math
Z(u)=\frac{(1-2u)(1-8u)}{(1-u)(1-16u)}.
```

The fake H^1 numerator has degree 2 and reciprocal roots 2,8 whose product is 16. It therefore obeys the same genus-one *formal* rationality and reciprocity as a curve. But it is off the radius-4 circle. Directly from N_1=7,

```math
B^{(2)}=\begin{pmatrix}2&10\\10&32\end{pmatrix},
\qquad \det B^{(2)}=-36.
```

Thus actual finite-periodic source realizability, positivity of counts, Euler product, rationality, integral coefficients, and functional symmetry together do not imply the needed Hodge sign. No assertion that this symbolic source is an algebraic curve.

Further matched control q=5, degree 4, S_1=2:
- unit-circle synthetic direct sum (X²-X+5)^2 gives inertia (2,0,2);
- fake (X²-5X+5)(X²+3X+5) gives (3,1,0).
A separate q=25 complex off-circle quartet (1±2i,5±10i) has inertia (2,2,0); repeating it has inertia (2,2,4), checked independently of root fitting. Both q=5 controls have the same first observed count N_1=4 if interpreted with the genus-two pole terms. Higher counts and true source geometry distinguish them. The direct sum is not claimed to be a connected curve. AF-03 predicts all signs; exact code checks the matrices.

**Verdict:** only the loss of geometric positivity is diagnosed; a sign failure is not a proof of a particular physical mechanism. **Next:** mutant correspondence maps that preserve marginal counts or switch source labels must fail the authentic graph test or receive a declared equivalence.

## AF-05 — excess damping counterfeit (PROVED LOCAL / REFUTED normalization-blind positivity)

Suppose one replaces the required √q by R≥max|α_a| and *defines* negative moments to be the conjugates of the positive ones, regardless of the actual reciprocal action. For r≥0 let m'_r=Σ (α_a/R)^r. The Hermitian sequence with artificed m'_-r=conj(m'_r) is positive definite: each normalized number z inside the unit disk is the moment sequence of the Poisson measure on the circle, and each unit-circle number is a point mass. Sum these positive measures. Yet unless R=√q the reciprocal action used in AF-03 is generally not the actual inversion-conjugation of the transported roots.

For AF-04 choose R=q=16. The incorrectly damped roots 1/8 and 1/2 both lie inside the disk; all such Toeplitz matrices are positive semidefinite while the true graph Gram has a negative axis. The first raw congruence now gives [[2,10],[10,512]], determinant 924, instead of -36. Exact probe checks even size 20 has inertia (20,0,0).
This is an all-size mathematical counterfeit for positivity after excess damping with an invented dual, not just a numerical artifact. It is an arithmetic version of the UC-02 loss ledger: the missing inverse/reciprocal information has not been certified or paid.

**Next:** authenticate the boundary term and half-density from geometry before testing positivity. Do not promote a positive auxiliary Green energy to a completed Weil form.

## AF-06 — two independent native-clock no-go theorems (PROVED LOCAL)

### A. The vanishing-mesh theorem (prime-side obstruction)

Let ν_n be positive locally finite measures supported on h_n N_{>0}, where h_n>0 is a SINGLE log-clock mesh per approximant. Suppose vague convergence on (0,∞) to a locally finite positive measure ν having nonzero atoms at BOTH log 2 and log 3. Then h_n→0.

Proof. If h_n≥ε along a subsequence, a nonnegative continuous bump supported near log 2 with positive ν integral forces eventual support in a bounded interval. Thus h_n is bounded above there. Extract h_n→h>0. For arbitrarily small neighborhoods of log 2 and log 3, positive test mass forces positive integer multiples of h_n inside them. Since the multiplier is bounded for each bounded interval, each of the two locations must belong to h N_{>0} (otherwise positive distance from the limiting lattice gives a neighborhood eventually free of support). Then log 2/log 3 is rational, impossible since 2^a=3^b for positive integers a,b contradicts prime factorization. QED.

For a native curve, the log-length measure weighted by primitive lengths is
`sum_P sum_(k>=1) (deg P log q) delta_(k deg P log q)`.
With or without the half-density its support is on (log q)N_{>0}. For q≥2 that spacing is bounded below by log 2. No sequence of single, unscaled finite-field prime sources can vaguely reach the original prime-power source with both prime atoms. This obstruction already occurs *before* any Gamma factor or analytic continuation. Adding independent clocks, changing the length map, sums over places, or cancellation with an extra channel are outside this theorem. Preserve the positive prime source separately if using signed completion; do not infer the support statement from a signed marginal with hidden cancellation.

### B. Laplace-period obstruction (zero-side, independent of A)

For every nonconstant numerator P_n(u) of a finite-field curve over F_(q_n), the zeros of P_n(q_n^(-s)) are invariant with multiplicity under imaginary translations i T_n, T_n=2π/log q_n. Allow degree-zero polynomials too. Even after multiplication by *any entire zero-free normalizer*, a sequence of these functions cannot converge locally uniformly on C to the classical completed ξ(s).

Proof. Suppose such a sequence did converge. The nonzero limit ξ has zeros (classical Riemann–von Mangoldt zero count [R3]); choose one, ρ. Hurwitz/Rouché gives nearby zeros ρ_n→ρ for all sufficiently large n; degree-zero approximants cannot form an infinite subsequence. Extract a subsequence of T_n bounded in (0,2π/log2] with limit T≥0.

If T>0, all ξ zeros inherit ±iT periodicity by convergence and Hurwitz: a root near any zero gives translated roots converging to its translations. Rouché on small disjoint disks also gives preservation of multiplicity (translation is bijective on the approximants, so counts agree in translated disks for large n; shrink radii to contain only the respective limiting roots). Thus the total ξ zero count in the strip 0<Re(s)<1 up to height H is O(H): bounded per period, since isolated zeros of a nonzero entire function in a compact fundamental strip are finite. This contradicts N(H)~H log H/(2π).

If T=0 then for any real y choose integers k_n with k_n T_n→y. Roots ρ_n+i k_nT_n→ρ+iy force every point of that vertical line to be a zero, contradicting isolation. QED.

The proof uses no zero positions, only existence and the classical count. It does not require RH and does not rule out schemes with a genuinely new clock or a spectral unwrapping/cut. Merely multiplying by a zero-free Gamma/pole-style normalizer cannot remove the inherited zero lattice. An explicit archimedean completion, variable transformation, source matching and phase law are needed.

**Next:** design a deperiodizing scale h_n→0 that simultaneously carries prime log lengths, actual pole/archimedean data and graph positivity. An arbitrary logarithm branch or fitted real-root polynomial is not an authenticated construction.

## AF-07 — a precise distributional transport contract (PROVED CONDITIONAL, not a construction)

Given a reciprocal curve Gram (AF-02) and a declared h>0, the locally finite lattice distribution
`D_h = sum_(r in Z) m_r delta_(rh)`
is of positive type. For any complex f∈C_c^∞(R), put ẑf(x)=conj(f(-x)) and G=f*ẑf. Partition the real integral giving G(rh) into cells of length h. Then ⟨D_h,G⟩ is the integral over one cell of the finite Toeplitz form on the samples f(x+jh). The finite support in j is uniform for x in that cell. The positive sign holds pointwise by AF-02, hence after integration. Nonnegative scalar combinations preserve this property. (The sign orientation is harmless because m is real and even.) This is not positivity of an arbitrary signed boundary subtraction.

A genuine conditional target on the integer line is the *completed* Guinand–Weil distribution W, for F∈C_c^∞(R) and H(t)=∫ F(x)e^(itx)dx:

```math
\begin{aligned}
W(F)={}&H(i/2)+H(-i/2)\\
&+\frac1{2\pi}\int_{\mathbb R}H(t)
\left[\Re\psi(1/4+it/2)-\log\pi\right]dt\\
&-\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
\{F(\log n)+F(-\log n)\}.
\end{aligned}
```

Here ψ=Γ'/Γ (not the Chebyshev function), Λ is the actual von Mangoldt source, conductor one, full pole terms, correct half-density and log phase. The integral is absolutely convergent by rapid decay, and the last sum is finite for compact support. The identity for general F follows by symmetrizing F under x↦-x (each source term and the zero distribution is even), using the classical Guinand formula [R4]. Thus W is defined using original source data, not Riemann zero positions. Classical Weil criterion [R5; repo PA-04] says positivity of W(f*ẑf) for all these tests implies RH and conversely.

**Transport theorem:** If genuinely source-derived positive-type distributions D_n (possibly positive linear combinations, and possibly new marked positive graph forms), after declared scaling, converge in distributions on C_c^∞(R) to W, then for every f the fixed test f*ẑf is smooth compact, so W(f*ẑf)=lim D_n(f*ẑf)≥0. Hence RH. This is a sufficient construction contract and not a claim such D_n exist, nor a new RH-equivalent shortcut. AF-06 rules out naive source transport. If an archimedean counterterm is signed, its addition must be included in the positive certificate before this theorem applies. If only tests up to bounds are approximated, prove genuine cofinal weak convergence with error control per fixed test.

**Original-source mutant:** inserting fake coefficient w at composite 6 changes W(F) by exactly -w(F(log6)+F(-log6))/√6; choosing an even test bump isolated there detects it. Changing a prime weight or log length changes the corresponding contact in the same distributional formulation. These are algebraic contacts, not a computed global positivity test. For matched Euler/non-Euler varying-conductor controls see UZ-2 (not rerun); no proposed characteristic-zero transport has yet been built to subject to those controls. No positive result about W is claimed. Any future handoff must run those controls including the original source and certified Gamma/pole, phase and signed remainder. No fake-six or fitted-zero data enter the finite-field construction.

**Remaining lamp:** construct the source-complete correspondence geometry whose minus intersection form is positive and actually converges to W. Renaming the desired distribution as its own positive Gram is circular.

## AF-08 — normality transport has a separate quantitative debt (PROVED LOCAL)

Any finite pure normalized spectrum with dimension D>0 gives a probability measure ν=(1/D)Σ δ_(α/√q) on the unit circle. For a sequence of curves, tested against integer characters, it converges weakly to Haar iff for each fixed r≥1,

```math
\frac{q^r+1-N_r}{D q^{r/2}}\to0
```

(with q and D allowed to vary). Proof: these are exactly the Fourier moments; the negative moments are conjugates, the zero moment is one; trigonometric polynomials are uniformly dense in continuous circle functions. Purity merely supplies a bound by 1, not convergence to 0. A constant positive-genus curve sequence is a genuine pure but non-Haar counterexample: the spectral measures have finite support. An abstract direct sum repeating one such spectrum increases dimension without improving those normalized moments. No assertion that such a direct sum is a connected curve.

If the normalized spectral moments were authenticated approximations of the literal BBP selected-source moments W_(N,h) in Main XXXI, for each fixed nonzero h with error→0, and if the displayed finite-field normalized moment decay were proved, the Weyl criterion would transfer base-16 normality. Neither hypothesis follows from finite RH or from matrix positivity. This is an explicit bridge contract with two separate unpaid estimates; DI-04/05 and the joint selected carry complement remain the proper source gate.

## AF-09 — periodic-orbit zeta is blind to escape (PROVED LOCAL boundary for Collatz)

Compare directed maps on countable functional graphs: a two-cycle (1↔2) plus, in system A, nothing, in system B a disjoint infinite ray a_0→a_1→… . For every r≥1 the counts of fixed points of the actual r-th iterate agree: 2 when r even and 0 when r odd. Their formal dynamical zeta is identically (1-u²)^(-1). In finite truncations containing the cycle and first L points of the ray, compress the ray shift to zero at its top rather than inventing a return edge. The ray block is nilpotent, hence det(I-uT_ray)=1 and every trace of positive power is zero. Thus even COMPLETE cycle zeta data and all finite characteristic determinants fail to discriminate the ray.

This is not a counterexample to Collatz; it kills the inference that zeta/primitive-cycle exclusion alone proves convergence. The marked source retains which positive state is on the ray; the cycle spectrum discards it. A real Collatz capture proof must cover *every original positive integral source* (the selected-source growth/deep agreement or source-below gate in Main XXXI), not merely remove nontrivial cycles. The legal trajectory and its reciprocal source label, not an artificial loop at a finite truncation boundary, are load-bearing. See GANDALF GA-44–49 for prior strong limit/profinite controls.

## Claim ledger (packet-local; no priority claim)

| ID | Verdict / status | Load-bearing receipt and next probe |
|---|---|---|
| AF-01 | CLASSICAL / PROVED LOCAL, survives | exact closed-point Möbius/trace identities; AF-04 rejects source-free inference; inspect graph contacts |
| AF-02 | PROVED LOCAL from classical Hodge theorem, survives | graph intersections = raw integer Gram, numerical divisor quotient shift; AF-05 correct metric; find authentic integer-carrier counterpart |
| AF-03 | PROVED LOCAL, survives | Vandermonde inertia incl. multiplicity; exact test positive/negative/matched controls; require reciprocal characteristic and full degree |
| AF-04 | REFUTED, productive failure | 16-symbol shift deletion/addition yields same formal zeta architecture, det -36; test geometric form |
| AF-05 | REFUTED normalization-blind implication; damping theorem PROVED LOCAL | Poisson kernels, det 924 while true det -36; authenticate exact normalization |
| AF-06 A/B | PROVED LOCAL no-go | two incommensurate prime atoms force h→0; periodic-zero/Hurwitz contradiction; deperiodize without losing source |
| AF-07 | PROVED CONDITIONAL, construction OPEN | exact distributional positivity transfer; zero-free input source formula incl. arch/poles; need genuine completed positive convergence and matched controls |
| AF-08 | PROVED LOCAL criterion, π link OPEN | Fourier moments/Haar; repeated pure finite spectrum not Haar; prove BBP matched transport and moment decay |
| AF-09 | PROVED LOCAL boundary | countable ray invisible to orbit/zeta spectrum; obtain source-by-source descent evidence |

No status promotion of earlier work. In the user's sense, the finite source-to-geometry map is disclosed, the characteristic-zero source reconstruction is unverified, the available tests distinguish clock and positivity defects, and the proposed global bridge is not yet constructed. RH_PROVED: NO. π normality and Collatz OPEN. No physical claim.

## References and provenance

- [R1] K. S. Kedlaya, [Two approaches to RH for curves](https://kskedlaya.org/weil-cohom/chapter-5.html), classical intersection/Hodge proof; [problem set](https://kskedlaya.org/math203c-spr13/ps5.pdf) provides graph calculations. AF-02 extends the usual single graph calculation to all powers and translates it to the stationary CUCC Gram.
- [R2] K. S. Kedlaya, [Curves and abelian varieties](https://kskedlaya.org/weil-cohom/Weil-cohom-6.html) and [Weil cohomology overview](https://kskedlaya.org/18.726/etale-cohom.pdf); Lefschetz, reciprocity and rationality (not purity as premise of AF-02).
- [R3] [DLMF §25.10](https://dlmf.nist.gov/25.10), zero count; e.g. [Riemann–von Mangoldt formula](https://mathworld.wolfram.com/Riemann-vonMangoldtFormula.html).
- [R4] P. Garrett, [Guinand's explicit formula](https://www-users.cse.umn.edu/~garrett/m/complex/notes_2020-21/12g_guinand_explicit_fml.pdf), §§0.1–; Fourier convention as declared above.
- [R5] A. Weil, criterion and E. Bombieri, [Remarks on Weil's quadratic functional in the theory of prime numbers, I](https://www.bdim.eu/item?fmt=pdf&id=RLIN_2000_9_11_3_183_0) (as used by PA-04; repo source and normalization take precedence for a handoff).
