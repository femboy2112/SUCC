# PRINCIPIA INTERPOSITIONIS CUCC — source-locked arithmetic comparison

2027-01-01; continuation of [DESCENSUS COMPARATIONIS](../principia_descensus_comparationis/README.md), [DISCRIMINATIONIS ARITHMETICAE](../principia_discriminationis_arithmeticae/README.md) and [chronology](../principia_comparationis/CHRONOLOGY_AND_NATIVE_INTERTWINER.md). This is a constructive completion of the rational Kummer sector of the native carrier, not a completion of the full mixed-period comparison or a proof of gamma's transcendence.

## IC-01. A common interior and two exterior charts (disclosed)

Use the actual marked odd rails from DESCENSUS, r_n^-=(2n-1)/(2n), r_n^+=(2n+1)/(2n), for 1<=n<=N. Let q_j be these 2N positive rationals in marked order. Keep both half-rails, their signs, the rational operand identities and the chronological marks. SUCC exponent-count chart W_N=Z^(2N); FUCC prime-valuation chart V_N=Z^P, P={p prime:p<=2N+1}. The map A:W_N->V_N has column a_j=(v_p(q_j))_p. The map on actual rational numbers is multiplication, not a newly fitted coordinate.

There is an integral section B:V_N->W_N, recursively:
- B(e_2)=-e_(1,-), because r_1^-=1/2.
- B(e_p)=e_((p-1)/2,+)+sum_(t<p) v_t(p-1) B(e_t), for every odd prime p in P.

Then product_j q_j^{B(e_p)_j}=p, and AB=I. Every prime in the support occurs; no denominators are introduced by this section. The pivot columns are the first negative rail and the positive rails with prime numerator. Their square restricted matrix is triangular with diagonal -1 or +1 in prime order. Define K=I-BA. Then K^2=K, AK=0, KB=0 and

    W_N = B(V_N) direct_sum ker A
    w -> (Aw, Kw),   inverse (v,k) -> Bv+k.

For every nonpivot j, k_j=e_j-BAe_j is a kernel vector with nonpivot coefficient 1 at j and 0 at every other nonpivot. The k_j form an integral basis of ker A. Thus this is an exact split over Z and after base change to ANY commutative ring, not merely an approximate comparison in R. At N=512, there are 1,024 marked generators, 172 prime pivots and 852 independent relation directions. The finite splits are nested, since B(e_p) depends only on p and earlier primes. Their algebraic direct limit uses all primes and surjects onto Q_{>0}^times.

Important: w is an **abelianized signed exponent-count history**. It is not the full ordered word. To retain all carry, the CUCC source record also retains original ordered occurrence identifiers, paths, winding, original rational coefficients, signs and incidence of repeated operands. The split reindexes the count lattice unitarily on its counting-measure ell^2 basis, not the entire analytic Hilbert carrier. A valid chronological word still has to be matched to its original source; (v,k) alone cannot recover order or distinguish two different words with the same counts. CUCC here is the common marked record, and each exterior reading is a projection of it.

## IC-02. Actual Betti/de Rham arithmetic comparison (disclosed in this sector)

Let T=2*pi*i and take the relative path from 1 to q in G_m(C). In compatible relative bases the period matrix of H_1(G_m,{1,q}) is

    P(q,h) = [[T, log(q)+T h],[0,1]], h in Z,

with the positive real path having h=0. At q=1 use the unit path with the two endpoint labels kept formally distinct (or use the neutral matrix P_0=diag(T,1)); we do not assert that ordinary H_1(G_m,{1}) has rank two. Normalization P(q,h) P_0^{-1} gives C(q,h)=[[1,log(q)+T h],[0,1]].

Concatenate paths after translation by the preceding product in G_m, and reverse signed paths when needed. The differential dt/t is invariant under multiplication by a constant, so integrals add, including winding. For any integer prime winding z=(z_p),

    h_j=(A^t z)_j;
    C(q_j,h_j)=product_p C(p,z_p)^{a_pj}.

This is the actual relative path comparison in the rational sector. It is not reduction of a complex period modulo a prime. Winding shifts preserve all actual rational-linear logarithmic identities:

    sum_j c_j log(q_j)=0  iff  Ac=0, for c in Q^(2N).

Proof: clear denominators, exponentiate, and apply unique prime factorization; the reverse uses the positive real log. Shift by T A^t z changes the sum by T z^t Ac=0. Conversely an integer winding vector h preserves all of these relations iff h annihilates ker A. The split gives h=A^t B^t h, so z=B^t h is integral. The corresponding annihilator identity holds over every residual field, as well.

This is an exact actual-relation guard, with its scope explicitly rational-linear logs and fixed rational coefficients. It replaces the arbitrary shift of finite coordinates by a source-induced path transform. It does NOT show arbitrary polynomial mixed-period relations persist with coefficients held fixed. In particular if a coefficient field already contains log(q), the polynomial X-log(q) vanishes at the original comparison but not at a nonzero winding shift of X alone. If that coefficient is a second occurrence of the same source-path object, the two occurrences must transform together in a covariant diagram. If it really must be held fixed while X changes, the example is an obstruction. This is why provenance/incidence is not dispensable.

## IC-03. Actual arithmetic finite comparison colors (disclosed)

For a residual prime ell and finite P as above, let E=Q(mu_ell) and L=E(p^(1/ell):p in P). Choose positive real roots and a primitive root of unity. This is a finite Galois extension; the phase action embeds Gal(L/E) into (Z/ell)^P by sending each p root to zeta_ell^{z_p} times itself. The image is everything:

If proper, take a nonzero annihilator a in the dual finite vector space. The monomial of roots indexed by a would be fixed by the whole group and hence belong to E, so product p^{a_p} would be an ell-th power in E. At a prime over p the normalized additive valuation is e_p a_p. In E the ramification index is 1 for p!=ell and ell-1 for p=ell, both prime to ell. Hence every a_p=0 mod ell, contradiction. This proof includes ell=2. More generally the argument works after any finite spectator base extension containing mu_ell in which these ramification indices remain prime to ell; it is not a statement for arbitrary spectator fields.

For q_j choose the root product with the complete signed exponents a_pj. Its phase is

    kappa(q_j) = (A^t z)_j mod ell.

The positive real path of q lifts through x->x^ell starting at 1 to the specified chosen root; winding h changes that endpoint by zeta_ell^h. Thus the actual finite arithmetic Galois action and actual path-lift comparison commute for common source colors. All independent prime colors occur, with no fake independent colors for competing copies of one rational source. The split recovers z=B^t kappa(q). This achieves residual color freedom for this particular coefficient family, rather than positing it on an unknown mixed object. The finite script checks the monomial multiplication and phase carries; the field-theoretic surjectivity is proved above, not inferred from the script.

If a spectator contains some of the same roots, independent phase actions fixing that spectator need not exist. In particular L itself as spectator kills the entire group. This hostile case matters for the full paper.

## IC-04. Native profinite arithmetic interior (disclosed on non-residual-prime sector)

Fix ell, E_infty=union_m Q(mu_(ell^m)). For finite P' subset of primes excluding ell, the phase group of E_infty(p^(1/ell^m):p in P')/E_infty is (Z/ell^m)^P'. The extension is finite Galois over E_infty and the above annihilator argument uses the perfect pairing on the finite abelian phase group. Every element of E_infty lies in a finite cyclotomic layer unramified at p!=ell, so at p the valuations of its nonzero elements are integers when normalized by v_p(p)=1. A fixed monomial with representative exponents 0<=a_p<ell^m would give ell^m v_p(x)=a_p, forcing all exponents zero. Every finite phase grid is therefore realized. Compatible real roots and roots of unity, with each raised to ell agreeing with the previous level, give the inverse-limit Galois group

    Gal(E_infty(p^(1/ell^m):p!=ell, m>=1)/E_infty)
      = product_(p!=ell) Z_ell.

Equality here denotes canonical identification after chosen compatible roots. Finite-support integer windings are dense in this product. On every finite marked word the phase transport is exactly A^t applied to the non-ell coordinates, with compatible reduction at all depths. The p=ell lane remains explicitly in the source ledger; we do not claim it is an independent full Z_ell color over E_infty. Example ell=2: sqrt(2)=zeta_8+zeta_8^{-1} already lies in E_infty. At the first-level E=Q(mu_ell), IC-03 includes this prime. This is a true arithmetic completion and comparison on the declared Kummer sector, not an archimedean completion of gamma or pi. The infinite product describes characters acting on finite-support rational sources, not an arbitrary convergent sum across primes.

## IC-05. Fixed tensor guard with carried repeats (disclosed on explicit orbit)

For each prime-color c_p use U(c_p)e_1=e_1+c_p e_0 and U(c_p)e_0=e_0 in a two-dimensional unipotent module. For d_p repeated copies of the same source, the tensor orbit of the all-e_1 vector is

    U(c) v = sum_(0<=k_p<=d_p) (product_p c_p^{k_p}) W_k,

where W_k sums the distinct slot words with exactly k_p lowered entries in each family. W_k have disjoint support. The rank is product_p(d_p+1) over Q, NOT 2^(sum_p d_p) in the presence of repeated colors. Each repeated slot retains an occurrence identifier, not an independent color.

The fixed grid c_p=0,...,d_p spans all these exact coefficient vectors by Vandermonde interpolation. Its inverse is the tensor product of the coefficient rows of the Lagrange polynomials L_j(x)=product_(t!=j)(x-t)/(j-t). At ell>max d_p the same finite grid is invertible mod ell; otherwise rank is product_p min(d_p+1,ell), and finite-field aliasing is real. This is an explicit guard with both a common-source color constraint and a residue-prime size bound. If an exterior E acts on a disjoint factor, 1 tensor U(c) and the inverse interpolation commute with E tensor 1. Verify on the unit-pivot relation 2a+3b+c=0. For the actual source exterior E=A, any winding row h^t=z^t A vanishes on ker A over Z and every residual field. A mutation of a nonpivot coordinate alone produces h(k_j)=1 (checked at eight primes), decisively violating the original diagram.

This is actual Kummer phase freedom from IC-03 coupled with a declared polynomial representation and interpolation guard. The characteristic-zero unipotent orbit is a model for the corresponding fixed coefficient functions, not a constructed characteristic-zero Galois action on arbitrary complex periods. To use arbitrary actual tensor operands, their comparison diagram and representation have to be proved to factor through the same source action. Do not infer arbitrary actual numerical relation lifting from the fact that one explicit representation interpolates.

## IC-06. Exterior rank retains additive carry (disclosed)

Take M=[[1,1],[1,1+p^k]]. Both determinant summands are p-units, but det(M)=p^k, and the rank drops from two over Q to one mod p. Exterior powers/minors must be computed with signed *additive* carry, not by independently summing the valuation of their multiplicative terms. Ker A has an exact unit-pivot basis, so this particular source lock avoids rank loss at every prime; general arithmetic exterior maps do not. Keep the minor's sum as an actual tagged operand (not just the valuations of its terms). This is the native rank ladder distinction: a finite observer can see each term and still miss the depth of their cancellation.

## IC-07. Paper XXIX Rosetta map and remaining boundary

Pinned external source: [Paper XXIX, paper.tex](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex), blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f. Its rational Kummer path comparator and fixed spectator discussions around lines 70520–70618, actual matching/span around 71330–71424, residual density/guard around 71425–71502 (including the interior-signal discussion), and rank contradiction around 71752–71805 are the comparison targets. Line locations refer to the verified blob, not a future main branch. The paper's claims are not independently certified here.

| Proof operation | Native result | Status |
|---|---|---|
| Rational path comparator | Explicit source-locked relative comparison P(q,h) and prime-word factorization | Disclosed |
| Common arithmetic color access | Actual finite Kummer Galois phase freedom with compatible path lifts | Disclosed for the declared rational fields |
| Residual completion | Inverse-limit prime-color transport excluding the separately retained residual prime | Disclosed for this sector |
| Fixed coefficient guard | Source-annihilator theorem; explicit common-color polynomial tensor orbit with interpolation; exact commutation on disjoint external factor | Disclosed for the stated objects/relations only |
| Fixed arbitrary mixed spectators and elliptic operand | Source-pinned E:y^2=x^3-x (#976) and prior LH-05 finite torsion pairing; no demonstrated independence of that object's arithmetic comparison from this entire Kummer tower | Open |
| Actual numerical relation to arithmetic rank witness | Need actual full comparison diagram mapping any claimed mixed-period zero to a guard annihilator before residual reduction | Open |
| Infinite analytic endpoints gamma/log(2pi), and leading length/rank contradiction | Earlier finite Wallis/determinant/log identities and signed carries survive; no actual limit relation descent or full passive-set cancellation budget | Open |

No reduction of real or complex periods modulo ell has been asserted. Finite rational logs already lie in the paper's coefficient field as Kummer periods; this does not make their analytic limits elements of that field. No closure under analytic limits was shown. The previous norm UV=2/pi and exact C_N determinant carry are retained, not used to assert transcendence. In particular a source-locked chart change preserves an equality covariantly, but that is logically different from every fixed-coefficient polynomial relation being preserved by an automorphism moving only the target.

Next precise theorem: for a fixed finite actual mixed comparison diagram containing the proposed relation, including fixed coefficients, construct its source-incidence graph and prove that the Kummer/elliptic comparison action admits independent necessary hinge colors **relative to that fixed diagram**. Require a faithful characteristic-zero relation-to-guard map and a unit-pivot or controlled-height integral model of it; prove the kernel restriction and quantitative leading-rank inequality through the actual analytic endpoint. A field containing the relevant radical extension is a negative control; a disjoint unramified spectator satisfying IC-03 is a positive control. One must distinguish a repeated operand from independent explicitly sourced operands. A counterexample with the same observed exterior and a different hidden phase or carry falsifies any claimed source-completeness unless the common source excludes it. This is the exact missing generalization, not an assumption that the comparison acts on gamma as a freely moving variable.

## IC-08. Dated native motivation, not an authorship inference

Selected recovered user prose from prior chats, timestamps UTC, paraphrased here to avoid exporting full private chat text:
- Aug 1 2026: inside and outside observers describe the same information with different time structures; accumulated exterior infinity corresponds to finite interior time.
- Aug 4: loss of differential information distinguished from loss of underlying information.
- Oct 14: a local finite projection of a global embedding can obscure its intertwined geometry.
- Dec 10: FUCC conceived as causally reversed SUCC.
- Dec 11–12: arithmetic/spectral/computation distinction; SUCC can construct FUCC and conversely but constructibility does not guarantee useful information; formally complete CUCC is the objective carrier.
- Dec 21: analytic place as interior, finite place as exterior in the horizon analogy.
- Dec 31: exterior virtual-field effect associated with interior solenoid structure.

Durable mathematics: [Oct 6 prime-jet diagonal](https://github.com/femboy2112/FuckingRH/blob/8da6cf9/research/aletheia_2026-10-06/PRIME_JET_CARRIER_DIAGONAL.md); [Oct 30 reflected N/Z carrier #417](https://github.com/femboy2112/SUCC/blob/1c6ce7d7ee83a0bd751bde8092e46ff798855fd3/research/2026-10-30/universal_nz_carrier/ZETA_ARCHIMEDEAN_PATH.md); [Dec 13 REFLECTED_CUCC #915](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/REFLECTED_CUCC.md); [Dec 19 elliptic solenoid #976](https://github.com/femboy2112/SUCC/blob/4af2919504c6a619b20de03da0cccfd32991884f/research/2026-12-19/principia_elliptica_spectralis/ELLIPTIC_SOLENOID.md). See previous chronology for additional entries. Chat recovery is selective, not an exhaustive history export or a signed archive. These are documented antecedents to the current realization, and the analogies motivate, but do not themselves prove, the arithmetic comparison. No inference of external access or copying.

## Reproduction and claim ledger

Run python3 probe.py > /tmp/succ_ic_receipt.json; cmp /tmp/succ_ic_receipt.json receipt.json. Standard-library exact arithmetic, no fitted numeric constants or rounding. 172 section rows; 1,024 rational relation generators (852 independent), 32,768 residue relation checks, 5,504 split checks, 8,192 winding rows, 23,900 compatible tower checks, 16,866 root monomial/phase checks, 11,659 duplicate-source controls, 151 exterior carry checks, 225 tensor coefficient rows, 361 exact interpolation inverse cells, 8 deliberate source mutations, 12 exhaustive small color grids. Counts label assertions in finite probes, not independent proofs. Code checks the declared discrete operations; path and Galois assertions above follow from the proofs, not from enumerating actual complex period values or calculating arithmetic field extensions in a CAS.

Disclosed: IC-01–06 within stated boundary. Actual arbitrary mixed period guards/analytic descent/leading rank: open, no inference of algebraic independence. Toolkit-relative discrimination improved from formal direction shifts to exact source-locked rational operations; source-map adequacy not established for arbitrary mixed coefficient diagrams. No full checkout, Lean, or CI run is claimed by this connector-backed packet.
